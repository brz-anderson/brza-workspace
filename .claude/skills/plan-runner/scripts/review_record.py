#!/usr/bin/env python3
"""Achados do parecer e o registro da revisão no manifesto.

Cada achado sai do parecer com id, gravidade, bloqueio, confiança, destino, estado e rodada. A gravidade gravada é
`high`, `medium` ou `low` (rótulos Alta, Média e Baixa). O estado gravado é `open`, `fixed`, `verified`, `false` ou
`deferred`. O parecer é a fonte; `mirror` copia a lista para `findings` em `execution.json`.

O mapa que lê `importante` como Alta não bloqueante e `sugestão` como Baixa vale só para os arquivos
`REV-026-pln-021-p1-a-p7.md` e `REV-027-pln-021-p11.md`. O rótulo do link e um prefixo não isentam. Fora deles,
Alta e Média sem `bloqueante:` recusam o fechamento, e `importante` com `bloqueante: sim` bloqueia. Alta ou Média
com `bloqueante: não` e sem estado também recusam. Baixa com `bloqueante: sim` não bloqueia, e o checador acusa
isso numa linha. Gravidade ausente ou desconhecida não vira Baixa. O estado é o token inteiro, comparado por
igualdade com a lista fechada. A entrada `accepted_risk` grava `deferred`. Bloqueante em `deferred` ou `false`
não fecha nesta entrega: o texto do parecer não prova o aceite, e a linha aponta o verbo da entrega 2.

`review_log` guarda `review_requested`, `review_verdict`, `finding_state_changed` e `round_closed`. Cada evento tem
`timestamp`, `round` e `tokens`. `tokens` fica null enquanto o runtime não informar o consumo, e null não é erro.
"""
import os
import re

import plan_panel

RE_LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
RE_HEAD = re.compile(r"^###\s+(A\d+)\b(.*)$")
RE_BLOCK = re.compile(r"bloqueante\s*:\s*(\S+)", re.I)
RE_CONF = re.compile(r"(?:confian[cç]a|confidence)\s*:?\s*(\d+)", re.I)
RE_STATE = re.compile(r"(?:estado|state)\s*:\s*([^\s·,;]+)", re.I)
RE_ROUND = re.compile(r"(?:rodada|round)\s*:\s*(\d+)", re.I)
RE_ACCEPT = re.compile(r"(?:aceite|acceptance)\s*:\s*(\S+)", re.I)
RE_ISSUE = re.compile(r"\bissue\s*:\s*`?([A-Za-z0-9][\w.-]*)`?", re.I)

TYPE_WORDS = {"bug", "desvio", "lacuna", "convenção", "convencao"}
META_HEADS = {"bloqueante", "confiança", "confianca", "confidence", "estado", "state", "rodada", "round",
              "aceite", "acceptance", "issue"}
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
    "deferred": "deferred", "adiado": "deferred", "accepted_risk": "deferred",
}
LEGACY_FILES = frozenset({
    "REV-026-pln-021-p1-a-p7.md",
    "REV-027-pln-021-p11.md",
})
REVIEW_EVENTS = ("review_requested", "review_verdict", "finding_state_changed", "round_closed")
BLOCKING_OPEN = "bloqueante em open, sem verified"
BLOCKING_FIXED = "bloqueante em fixed, sem verified"
BLOCK_YES = {"sim", "yes", "true"}
BLOCK_NO = {"não", "nao", "no", "false"}


def severity_label(code):
    """Rótulo de exibição da gravidade gravada. Código desconhecido não vira Baixa."""
    if code not in LABEL:
        return None
    return LABEL[code]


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


def legacy_file(path):
    """A isenção é o nome do arquivo no disco, não o rótulo do link nem um prefixo."""
    return os.path.basename(os.path.normpath(path or "")) in LEGACY_FILES


def arrow_destination(line):
    """O texto depois da primeira seta, sem regex. Vazio vira None."""
    if not line:
        return None
    at = line.find("→")
    if at < 0:
        return None
    rest = line[at + 1:].strip()
    return rest or None


def _blocking_word(text):
    """O valor inteiro depois de `bloqueante:`. `simulado` não é `sim`."""
    match = RE_BLOCK.search(text or "")
    if not match:
        return None
    return match.group(1).strip(".,;").lower()


def _said_blocking(text):
    word = _blocking_word(text)
    if word in BLOCK_YES:
        return True
    if word in BLOCK_NO:
        return False
    return None


def _blocking(text, severity, legacy, legacy_file):
    """None quando Alta ou Média não trazem um sim ou não reconhecido. Baixa e o mapa antigo não bloqueiam."""
    if legacy_file and legacy in LEGACY_SEVERITY:
        return False
    if severity == "low":
        return False
    if severity not in ("high", "medium"):
        return False
    word = _blocking_word(text)
    if word in BLOCK_YES:
        return True
    if word in BLOCK_NO:
        return False
    return None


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


def _acceptance(text):
    match = RE_ACCEPT.search(text or "")
    return match.group(1) if match else None


def _issue_slug(text):
    match = RE_ISSUE.search(text or "")
    return match.group(1) if match else None


def _confidence(text):
    match = RE_CONF.search(text or "")
    return int(match.group(1)) if match else None


def _round(text):
    match = RE_ROUND.search(text or "")
    return int(match.group(1)) if match else None


def parse_block(rev_id, aid, heading_rest, block, legacy_file=False):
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
        dest = arrow_destination(quote)
    if dest is None:
        dest = arrow_destination(heading_rest or "")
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
        "legacy_file": bool(legacy_file),
        "blocking": _blocking(quote or "", severity, legacy, legacy_file),
        "blocking_said": _said_blocking(quote or "") is True,
        "blocking_word": _blocking_word(quote or ""),
        "acceptance": (_acceptance(quote or "")),
        "issue": _issue_slug(quote or ""),
        "confidence": _confidence(quote or ""),
        "destination": dest,
        "state": state,
        "state_raw": state_raw,
        "round": _round(quote or ""),
    }


def parse_review(text, rev_id, legacy_file=False):
    lines = text.splitlines()
    heads = []
    for index, line in enumerate(lines):
        match = RE_HEAD.match(line)
        if match:
            heads.append((index, match.group(1), match.group(2)))
    findings = []
    for pos, (index, aid, rest) in enumerate(heads):
        end = heads[pos + 1][0] if pos + 1 < len(heads) else len(lines)
        findings.append(parse_block(rev_id, aid, rest, lines[index:end], legacy_file=legacy_file))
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
                found.append({"id": rev_id, "path": rel, "missing": True, "findings": [], "empty_mark": False})
            else:
                found.append({"id": rev_id, "path": rel, "missing": False,
                              "findings": parse_review(text, rev_id, legacy_file=legacy_file(path)),
                              "empty_mark": has_empty_mark(text)})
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


def has_empty_mark(text):
    """A marca explícita de um parecer que não tem achados."""
    for line in (text or "").splitlines():
        if line.strip().lower().rstrip(".") == "sem achados":
            return True
    return False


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


def blocking_field_problem(finding):
    """Alta ou Média sem um sim/não inteiro recusam. O mapa antigo não passa por aqui."""
    if finding["severity"] not in ("high", "medium") or finding["blocking"] is not None:
        return None
    word = finding.get("blocking_word")
    if word and word not in BLOCK_YES and word not in BLOCK_NO:
        return "%s: bloqueante inválido (%s)" % (finding["id"], word)
    return "%s: bloqueante ausente" % finding["id"]


def low_blocking_problem(finding):
    """Baixa com bloqueante sim não bloqueia, e mesmo assim é acusada numa linha."""
    if finding["severity"] == "low" and finding.get("blocking_said"):
        return "%s: Baixa com bloqueante sim não bloqueia" % finding["id"]
    return None


def nonblocking_without_state_problem(finding):
    """Alta ou Média com bloqueante não e sem estado recusam, na mesma forma da acusação da Baixa."""
    if finding.get("legacy_file"):
        return None
    if finding["severity"] not in ("high", "medium") or finding["blocking"] is not False:
        return None
    if finding["state"] is not None or finding["state_raw"]:
        return None
    return "%s: %s com bloqueante não sem estado" % (finding["id"], severity_label(finding["severity"]))


def blocking_problem(finding):
    """Bloqueante em open ou fixed, ou sem estado, não fecha. verified fecha. deferred e false passam por release_problem."""
    if finding["state_raw"] or not finding["blocking"]:
        return None
    if finding["state"] == "fixed":
        return "%s: %s" % (finding["id"], BLOCKING_FIXED)
    if finding["state"] in (None, "open"):
        return "%s: %s" % (finding["id"], BLOCKING_OPEN)
    return None


def release_problem(finding, issue_exists):
    """Bloqueante em deferred ou false não fecha nesta entrega.

    `accepted_risk` entra como `deferred`. Aceite e issue no texto do parecer não liberam, e `issue_exists`
    fica na assinatura sem abrir esse caminho.
    """
    if not finding["blocking"] or finding["state"] not in ("deferred", "false"):
        return None
    return "%s: bloqueante em %s não fecha nesta entrega; o aceite vem pelo verbo da entrega 2" % (
        finding["id"], finding["state"])


def finding_problems(finding, issue_exists=False):
    return [msg for msg in (
        severity_problem(finding), state_problem(finding), blocking_field_problem(finding),
        low_blocking_problem(finding), nonblocking_without_state_problem(finding),
        blocking_problem(finding), release_problem(finding, issue_exists),
    ) if msg]


def issue_on_disk(root, finding, read_note):
    slug = finding.get("issue")
    if not slug:
        return False
    path = os.path.join(root, "work", "issues", slug + ".md")
    return read_note(root, path) is not None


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
    if tokens is not None and (type(tokens) is not int or tokens < 0):
        raise ValueError("tokens é null ou um inteiro maior ou igual a zero")
    row = {"event": event, "timestamp": timestamp, "round": round_n, "tokens": tokens}
    manifest.setdefault("review_log", []).append(row)
    return row
