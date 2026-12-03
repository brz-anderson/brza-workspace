#!/usr/bin/env python3
"""Achados do parecer e o registro da revisão no manifesto.

Cada achado sai do parecer com id, gravidade, bloqueio, confiança, destino, estado e rodada. A gravidade gravada é
`high`, `medium` ou `low` (rótulos Alta, Média e Baixa). O estado gravado é `open`, `fixed`, `verified`, `false` ou
`deferred`. O parecer é a fonte; `mirror` copia a lista para `findings` em `execution.json`.

O mapa lê o parecer antigo sem reescrevê-lo: `importante` vira Alta não bloqueante e `sugestão` vira Baixa. Gravidade
ausente ou desconhecida não vira Baixa e não é ignorada: o fechamento a recusa numa linha. Achado bloqueante em
`open` ou `fixed`, ou sem estado, também trava até `verified`.

`review_log` guarda `review_requested`, `review_verdict`, `finding_state_changed` e `round_closed`. Cada evento tem
`timestamp`, `round` e `tokens`. `tokens` fica null enquanto o runtime não informar o consumo, e null não é erro.
"""
import os
import re

import plan_panel

RE_LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
RE_HEAD = re.compile(r"^#{2,4}\s+(A\d+)\b(.*)$")
RE_BLOCK = re.compile(r"bloqueante\s*:\s*(sim|n[aã]o|yes|no|true|false)", re.I)
RE_CONF = re.compile(r"(?:confian[cç]a|confidence)\s*:?\s*(\d+)", re.I)
RE_STATE = re.compile(r"(?:estado|state)\s*:\s*([A-Za-zÀ-ÿ]+)", re.I)
RE_ROUND = re.compile(r"(?:rodada|round)\s*:\s*(\d+)", re.I)
RE_DEST = re.compile(r"→\s*(.+?)\s*$")

TYPE_WORDS = {"bug", "desvio", "lacuna", "convenção", "convencao"}
META_HEADS = {"bloqueante", "confiança", "confianca", "confidence", "estado", "state", "rodada", "round"}
SEVERITY = {
    "alta": "high", "high": "high",
    "média": "medium", "médio": "medium", "medio": "medium", "media": "medium", "medium": "medium",
    "baixa": "low", "low": "low",
}
LEGACY_SEVERITY = {"importante": "high", "sugestão": "low", "sugestao": "low"}
LABEL = {"high": "Alta", "medium": "Média", "low": "Baixa"}
STATE = {
    "open": "open", "aberto": "open",
    "fixed": "fixed", "corrigido": "fixed",
    "verified": "verified", "verificado": "verified",
    "false": "false", "falso": "false",
    "deferred": "deferred", "adiado": "deferred",
}
REVIEW_EVENTS = ("review_requested", "review_verdict", "finding_state_changed", "round_closed")
BLOCKING_OPEN = "bloqueante em open, sem verified"
BLOCKING_FIXED = "bloqueante em fixed, sem verified"


def severity_label(code):
    """Rótulo de exibição da gravidade gravada. Código desconhecido não vira Baixa."""
    return LABEL.get(code)


def _meta(part):
    head = part.split(":", 1)[0].strip().lower()
    if head in META_HEADS:
        return True
    return bool(re.match(r"(?:confian[cç]a|confidence)\b", part, re.I))


def _severity_token(parts):
    for part in parts:
        if _meta(part) or part.lower() in TYPE_WORDS:
            continue
        return part.strip(".,;")
    return None


def _blocking(text, severity, legacy):
    if legacy in LEGACY_SEVERITY or severity == "low":
        return False
    match = RE_BLOCK.search(text or "")
    if not match:
        return False
    return match.group(1).lower() in ("sim", "yes", "true")


def _dest_base(dest):
    if not dest:
        return ""
    cleaned = dest.strip().strip("`").strip()
    return re.split(r"\s+[—-]\s+|[:;,]", cleaned, maxsplit=1)[0].strip().lower()


def _state(text, dest):
    match = RE_STATE.search(text or "")
    if match:
        word = match.group(1).lower()
        if word in STATE:
            return STATE[word], None
        return None, word
    if _dest_base(dest) == "falso":
        return "false", None
    return None, None


def _confidence(text):
    match = RE_CONF.search(text or "")
    return int(match.group(1)) if match else None


def _round(text):
    match = RE_ROUND.search(text or "")
    return int(match.group(1)) if match else None


def parse_block(rev_id, aid, heading_rest, block):
    quote = None
    for line in block[1:]:
        if line.lstrip().startswith(">"):
            quote = line.strip()
            break
        if re.match(r"^#{1,4}\s", line):
            break
    dest = None
    # A seta no título é prosa. O destino é o da citação, quando ela traz uma.
    if quote:
        quote_match = RE_DEST.search(quote)
        if quote_match:
            dest = quote_match.group(1).strip()
    if dest is None:
        heading_match = RE_DEST.search(heading_rest or "")
        if heading_match:
            dest = heading_match.group(1).strip()
    token = None
    severity = None
    legacy = None
    if quote:
        body = quote.lstrip(">").strip()
        if "→" in body:
            body = body.split("→", 1)[0]
        parts = [p.strip() for p in body.split("·") if p.strip()]
        token = _severity_token(parts)
        if token is not None:
            key = token.lower()
            if key in LEGACY_SEVERITY:
                severity = LEGACY_SEVERITY[key]
                legacy = key
            elif key in SEVERITY:
                severity = SEVERITY[key]
    state, state_raw = _state(quote or "", dest)
    return {
        "id": "%s/%s" % (rev_id, aid),
        "review": rev_id,
        "heading": aid,
        "severity": severity,
        "severity_token": None if severity else token,
        "legacy": legacy,
        "blocking": _blocking(quote or "", severity, legacy),
        "confidence": _confidence(quote or ""),
        "destination": dest,
        "state": state,
        "state_raw": state_raw,
        "round": _round(quote or ""),
    }


def parse_review(text, rev_id):
    lines = text.splitlines()
    heads = []
    for index, line in enumerate(lines):
        match = RE_HEAD.match(line)
        if match:
            heads.append((index, match.group(1), match.group(2)))
    findings = []
    for pos, (index, aid, rest) in enumerate(heads):
        end = heads[pos + 1][0] if pos + 1 < len(heads) else len(lines)
        findings.append(parse_block(rev_id, aid, rest, lines[index:end]))
    return findings


def linked_reviews(pl, read_note):
    """Os pareceres ligados em `## Revisões`. `read_note(root, path)` devolve o texto ou None."""
    sec = pl.section(r"^Revisões\b")
    if not sec:
        return []
    found = []
    for line in sec.body_text:
        for label, target in RE_LINK.findall(line):
            if not re.match(r"REV-\d+", label):
                continue
            rel = target.split("#")[0]
            path = os.path.normpath(os.path.join(pl.dir, rel))
            rev_id = label.split(":")[0].strip()
            text = read_note(pl.root, path)
            if text is None:
                found.append({"id": rev_id, "path": rel, "missing": True, "findings": []})
            else:
                found.append({"id": rev_id, "path": rel, "missing": False, "findings": parse_review(text, rev_id)})
    return found


def public(finding):
    return {
        "id": finding["id"],
        "severity": finding["severity"],
        "blocking": bool(finding["blocking"]),
        "confidence": finding["confidence"],
        "destination": finding["destination"],
        "state": finding["state"],
        "round": finding["round"],
    }


def severity_problem(finding):
    """Uma linha, ou None. Desconhecida e ausente recusam; nenhuma das duas vira Baixa."""
    if finding["severity"]:
        return None
    if finding["severity_token"]:
        return "%s: severidade desconhecida (%s)" % (finding["id"], finding["severity_token"])
    return "%s: severidade ausente" % finding["id"]


def state_problem(finding):
    if finding["state_raw"]:
        return "%s: estado desconhecido (%s)" % (finding["id"], finding["state_raw"])
    return None


def blocking_problem(finding):
    """Bloqueante em open ou fixed, ou sem estado, não fecha. verified, false e deferred não travam por isto."""
    if finding["state_raw"] or not finding["blocking"]:
        return None
    if finding["state"] == "fixed":
        return "%s: %s" % (finding["id"], BLOCKING_FIXED)
    if finding["state"] in (None, "open"):
        return "%s: %s" % (finding["id"], BLOCKING_OPEN)
    return None


def finding_problems(finding):
    return [msg for msg in (severity_problem(finding), state_problem(finding), blocking_problem(finding)) if msg]


def mirror(pl, findings, warn=None):
    """Copia os achados para `execution.json`. Não cria manifesto se não há achado nem arquivo."""
    new = plan_panel.manifest_path(pl.root, pl.id)
    old = plan_panel.legacy_manifest_path(pl.root, pl.id)
    if not findings and not os.path.isfile(new) and not os.path.isfile(old):
        return None
    man = plan_panel.load_manifest(pl.root, pl.id, warn=warn)
    if not isinstance(man, dict):
        man = {}
    man["plan"] = pl.id
    man.setdefault("steps", {})
    man["findings"] = [public(f) for f in findings]
    man.setdefault("review_log", [])
    plan_panel.write_json(new, man)
    return man


def append_review_event(manifest, event, round_n, timestamp, tokens=None):
    """Acrescenta um evento. `tokens` null é válido e não é recusado."""
    if event not in REVIEW_EVENTS:
        raise ValueError("evento de revisão desconhecido: %s" % event)
    if tokens is not None and not isinstance(tokens, int):
        raise ValueError("tokens é um inteiro ou null")
    row = {"event": event, "timestamp": timestamp, "round": round_n, "tokens": tokens}
    manifest.setdefault("review_log", []).append(row)
    return row
