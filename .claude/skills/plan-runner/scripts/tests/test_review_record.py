import io
import json
import os
import shutil
import unittest
from contextlib import redirect_stderr

import _paths  # noqa: F401
import close_check
import plan_panel
import plan_state
import review_record
from mini import DESIGN, ROUND1, step, plan

EV = "`brza-workspace@a1b2c3d` · `python3 -m unittest` → 12 OK"
DONE = step("P1", estimate="5", exe="1 h", checks="- [x] **1. A**", evidence=EV)
FM = "---\nstatus: done\nphase: closed\nready: sim\nestimate_h: 5\nexecuted_h: 1\nremaining_h: 0\n---\n"


def fixture(name):
    with open(_paths.fixture(name), encoding="utf-8") as f:
        return f.read()


class Base(unittest.TestCase):
    def setUp(self):
        self.dirs = []

    def tearDown(self):
        for d in self.dirs:
            shutil.rmtree(d, ignore_errors=True)

    def plant(self, review_name, filename, source=None):
        text = fixture(os.path.join("reviews", source or filename))
        rev = "\n## Revisões\n\n- [%s: o parecer](../../work/reviews/%s) — 2026-12-03.\n" % (review_name, filename)
        extra = {"work/reviews/%s" % filename: text,
                 "work/issues/a-boa.md": "---\nstatus: open\n---\n\n# Uma issue\n"}
        root, path = _paths.plan_tmp(plan(DONE, ROUND1, fm=FM, extra=rev), design=DESIGN, extra=extra)
        self.dirs.append(root)
        return root, path

    def details(self, result):
        return result["items"][1]["detail"]


class Formats(Base):
    def test_new_format_mirrors_fields_and_closes(self):
        root, path = self.plant("REV-901", "REV-901-novo.md")
        result = close_check.check(path)
        self.assertTrue(result["clean"], result["items"][1])
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            man = json.load(f)
        by_id = {f["id"]: f for f in man["findings"]}
        a1 = by_id["REV-901/A1"]
        self.assertEqual(a1["severity"], "high")
        self.assertEqual(review_record.severity_label(a1["severity"]), "Alta")
        self.assertTrue(a1["blocking"])
        self.assertEqual(a1["confidence"], 90)
        self.assertEqual(a1["destination"], "corrigido aqui")
        self.assertEqual(a1["state"], "verified")
        self.assertEqual(a1["round"], 1)
        a2 = by_id["REV-901/A2"]
        self.assertEqual((a2["severity"], review_record.severity_label(a2["severity"]), a2["state"]),
                         ("medium", "Média", "deferred"))
        self.assertFalse(a2["blocking"])
        a3 = by_id["REV-901/A3"]
        self.assertEqual(a3["severity"], "low")
        self.assertEqual(review_record.severity_label(a3["severity"]), "Baixa")
        self.assertFalse(a3["blocking"])
        self.assertEqual(a3["state"], "open")
        self.assertEqual(by_id["REV-901/A5"]["state"], "false")
        self.assertFalse(by_id["REV-901/A5"]["blocking"])
        self.assertFalse(by_id["REV-901/A4"]["blocking"])
        self.assertEqual(by_id["REV-901/A4"]["state"], "deferred")
        overview = plan_state.state(path)
        self.assertEqual(overview["findings"][0]["id"], "REV-901/A1")
        self.assertNotIn("finding-blocking", {p["code"] for p in overview["problems"]})

    def test_blocking_false_state_does_not_refuse(self):
        """False não bloqueante fecha. O bloqueante em false é o teste que recusa o aceite forjado."""
        _, path = self.plant("REV-901", "REV-901-novo.md")
        result = close_check.check(path)
        self.assertTrue(result["clean"], self.details(result))

    def test_heading_arrow_does_not_shadow_the_quote_destination(self):
        text = """# REV-910: seta no título

### A1 — O caminho `parado` → `close` → `open`

> bug · importante · confiança 90 · → falso

**Por que é falso:** o passo reabre.

**Evidência:** `a.py:1`

### A2 — Título → descartado, por custo

> lacuna · Baixa · bloqueante: não · confiança 90 · estado: deferred

**Evidência:** `a.py:2`
"""
        findings = {f["heading"]: f for f in review_record.parse_review(text, "REV-910")}
        self.assertEqual(findings["A1"]["destination"], "falso")
        self.assertEqual(findings["A1"]["state"], "false")
        self.assertNotIn("close", findings["A1"]["destination"])
        self.assertEqual(findings["A2"]["destination"], "descartado, por custo")
        self.assertEqual(findings["A2"]["state"], "deferred")

    def test_old_format_maps_importante_and_sugestao(self):
        root, path = self.plant("REV-026", "REV-026-pln-021-p1-a-p7.md", source="REV-902-antigo.md")
        result = close_check.check(path)
        self.assertTrue(result["clean"], self.details(result))
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            man = json.load(f)
        by_id = {f["id"]: f for f in man["findings"]}
        self.assertEqual(by_id["REV-026/A1"]["severity"], "high")
        self.assertFalse(by_id["REV-026/A1"]["blocking"])
        self.assertEqual(review_record.severity_label(by_id["REV-026/A1"]["severity"]), "Alta")
        self.assertIsNone(by_id["REV-026/A1"]["state"])
        self.assertEqual(by_id["REV-026/A2"]["severity"], "low")
        self.assertFalse(by_id["REV-026/A2"]["blocking"])
        self.assertEqual(review_record.severity_label(by_id["REV-026/A2"]["severity"]), "Baixa")
        self.assertEqual(by_id["REV-026/A3"]["state"], "false")
        overview = plan_state.state(path)
        self.assertNotIn("finding-severity", {p["code"] for p in overview["problems"]})
        self.assertNotIn("finding-blocking", {p["code"] for p in overview["problems"]})


class Mutants(Base):
    """Cada teste mata um checador que aceitaria o caso. Se o teste passar, o mutante morre."""

    def test_mutant_blocking_open_is_refused_in_one_line(self):
        _, path = self.plant("REV-903", "REV-903-bloqueante-open.md")
        result = close_check.check(path)
        self.assertFalse(result["clean"])
        lines = [d for d in self.details(result) if "REV-903/A1" in d and "bloqueante" in d]
        self.assertEqual(lines, ["REV-903/A1: bloqueante em open, sem verified"])
        overview = plan_state.state(path)
        codes = [p for p in overview["problems"] if p["code"] == "finding-blocking"]
        self.assertEqual([p["msg"] for p in codes], lines)

    def test_mutant_blocking_fixed_is_refused_in_one_line(self):
        _, path = self.plant("REV-904", "REV-904-bloqueante-fixed.md")
        result = close_check.check(path)
        self.assertFalse(result["clean"])
        lines = [d for d in self.details(result) if "bloqueante" in d]
        self.assertEqual(lines, ["REV-904/A1: bloqueante em fixed, sem verified"])
        self.assertNotIn("\n", lines[0])

    def test_mutant_missing_severity_in_new_format_is_refused(self):
        root, path = self.plant("REV-905", "REV-905-severidade-ausente.md")
        result = close_check.check(path)
        self.assertFalse(result["clean"])
        lines = [d for d in self.details(result) if "severidade" in d]
        self.assertEqual(lines, ["REV-905/A1: severidade ausente"])
        self.assertNotIn("Baixa", lines[0])
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            finding = json.load(f)["findings"][0]
        self.assertIsNone(finding["severity"])
        self.assertNotEqual(finding["severity"], "low")
        overview = plan_state.state(path)
        self.assertIn("finding-severity", {p["code"] for p in overview["problems"]})

    def test_mutant_unknown_severity_in_new_format_is_refused(self):
        root, path = self.plant("REV-906", "REV-906-severidade-desconhecida.md")
        result = close_check.check(path)
        self.assertFalse(result["clean"])
        lines = [d for d in self.details(result) if "severidade" in d]
        self.assertEqual(lines, ["REV-906/A1: severidade desconhecida (crítica)"])
        self.assertNotIn("Baixa", lines[0])
        self.assertNotIn("\n", lines[0])
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            self.assertIsNone(json.load(f)["findings"][0]["severity"])

    def test_mutant_missing_severity_in_old_format_is_refused(self):
        _, path = self.plant("REV-907", "REV-907-severidade-ausente-antiga.md")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "severidade" in d]
        self.assertEqual(lines, ["REV-907/A1: severidade ausente"])
        self.assertFalse(result["clean"])

    def test_mutant_unknown_state_is_refused_in_one_line(self):
        _, path = self.plant("REV-909", "REV-909-estado-desconhecido.md")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "estado" in d]
        self.assertEqual(lines, ["REV-909/A1: estado desconhecido (banana)"])
        self.assertFalse(result["clean"])

    def test_mutant_unknown_severity_in_old_format_is_refused(self):
        root, path = self.plant("REV-908", "REV-908-severidade-desconhecida-antiga.md")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "severidade" in d]
        self.assertEqual(lines, ["REV-908/A1: severidade desconhecida (grave)"])
        self.assertFalse(result["clean"])
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            self.assertIsNone(json.load(f)["findings"][0]["severity"])


class ManifestNames(Base):
    def test_fixture_files_of_both_names(self):
        root, _ = self.plant("REV-901", "REV-901-novo.md")
        folder = os.path.join(root, ".sessions", "pln-900")
        os.makedirs(folder, exist_ok=True)
        old = os.path.join(folder, "execucao.json")
        with open(old, "w", encoding="utf-8") as f:
            f.write(fixture(os.path.join("sessions", "execucao.json")))
        err = io.StringIO()
        with redirect_stderr(err):
            data = plan_panel.load_manifest(root, "PLN-900")
        self.assertEqual(
            err.getvalue(),
            "aviso: lendo o nome antigo .sessions/pln-900/execucao.json; o conteúdo foi gravado em execution.json\n")
        self.assertEqual(data["mark"], "legacy")
        self.assertTrue(os.path.isfile(old))
        new = plan_panel.manifest_path(root, "PLN-900")
        with open(new, "w", encoding="utf-8") as f:
            f.write(fixture(os.path.join("sessions", "execution.json")))
        err2 = io.StringIO()
        with redirect_stderr(err2):
            chosen = plan_panel.load_manifest(root, "PLN-900")
        self.assertEqual(err2.getvalue(), "")
        self.assertEqual(len(chosen["review_log"]), 4)
        self.assertTrue(all(row["tokens"] is None for row in chosen["review_log"]))

    def test_null_tokens_do_not_block_close(self):
        root, path = self.plant("REV-901", "REV-901-novo.md")
        folder = os.path.join(root, ".sessions", "pln-900")
        os.makedirs(folder)
        dest = plan_panel.manifest_path(root, "PLN-900")
        man = json.loads(fixture(os.path.join("sessions", "execution.json")))
        for event in review_record.REVIEW_EVENTS:
            review_record.append_review_event(man, event, 1, "2026-12-03T12:00:00+00:00", tokens=None)
        plan_panel.write_json(dest, man)
        result = close_check.check(path)
        self.assertTrue(result["clean"], self.details(result))
        with open(dest, encoding="utf-8") as f:
            saved = json.load(f)
        self.assertGreaterEqual(len(saved["review_log"]), 4)
        self.assertTrue(all(row["tokens"] is None for row in saved["review_log"]))
        self.assertEqual({row["event"] for row in saved["review_log"]}, set(review_record.REVIEW_EVENTS))
        overview = plan_state.state(path)
        self.assertTrue(all(p["code"] != "finding-blocking" for p in overview["problems"]))

    def test_unknown_severity_label_is_not_baixa(self):
        self.assertIsNone(review_record.severity_label("critica"))
        self.assertIsNone(review_record.severity_label(None))
        self.assertNotEqual(review_record.severity_label("critica"), "Baixa")

    def test_only_a_third_level_heading_starts_a_finding(self):
        text = (
            "### A1 — Vale\n\n> bug · Baixa · bloqueante: não · estado: open · → descartado\n\n"
            "## A2 — Não\n\n> bug · Baixa · bloqueante: não · estado: open · → descartado\n\n"
            "#### A3 — Também não\n\n> bug · Baixa · bloqueante: não · estado: open · → descartado\n")
        findings = review_record.parse_review(text, "REV-970")
        self.assertEqual([item["heading"] for item in findings], ["A1"])

    def test_tokens_are_null_or_a_non_negative_integer(self):
        man = {"review_log": []}
        review_record.append_review_event(man, "round_closed", 1, "2026-12-03T00:00:00+00:00", tokens=None)
        review_record.append_review_event(man, "round_closed", 1, "2026-12-03T00:00:00+00:00", tokens=0)
        for bad in (True, False, -1):
            with self.assertRaises(ValueError):
                review_record.append_review_event(man, "round_closed", 1, "2026-12-03T00:00:00+00:00", tokens=bad)

    def test_append_review_event_accepts_null_tokens(self):
        man = {"review_log": []}
        for event in review_record.REVIEW_EVENTS:
            row = review_record.append_review_event(man, event, 2, "2026-12-03T00:00:00+00:00")
            self.assertIsNone(row["tokens"])
        with self.assertRaises(ValueError):
            review_record.append_review_event(man, "review_open", 1, "2026-12-03T00:00:00+00:00")
        with self.assertRaises(ValueError):
            review_record.append_review_event(man, "round_closed", 1, "2026-12-03T00:00:00+00:00", tokens="muitos")


class Round2(Base):
    def test_blocking_value_is_the_whole_token(self):
        body = ("### A1 — Quase\n\n> bug · Alta · bloqueante: simulado · confiança 90 · estado: open · → corrigido aqui\n\n"
                "**Evidência:** `a.py:1`\n")
        _, path = self.caso("REV-953", body)
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante" in d]
        self.assertEqual(lines, ["REV-953/A1: bloqueante inválido (simulado)"])
        self.assertFalse(result["clean"])

    def caso(self, rev_id, body, filename=None, label=None):
        filename = filename or ("%s-caso.md" % rev_id.lower())
        label = label or rev_id
        text = "---\nstatus: done\n---\n\n# %s: caso\n\n%s\n" % (label, body)
        rev = "\n## Revisões\n\n- [%s: o parecer](../../work/reviews/%s) — 2026-12-03.\n" % (label, filename)
        extra = {"work/reviews/%s" % filename: text,
                 "work/issues/a-boa.md": "---\nstatus: open\n---\n\n# Uma issue\n"}
        root, path = _paths.plan_tmp(plan(DONE, ROUND1, fm=FM, extra=rev), design=DESIGN, extra=extra)
        self.dirs.append(root)
        return root, path

    def test_state_token_is_compared_whole(self):
        chunks = []
        for index, word in enumerate(("verified_pending", "verified-nao", "verified2"), 1):
            chunks.append("### A%d — Caso\n\n> bug · Baixa · bloqueante: não · confiança 90 · estado: %s · → descartado\n\n**Evidência:** `a.py:%d`\n" % (index, word, index))
        _, path = self.caso("REV-940", "\n".join(chunks))
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "estado desconhecido" in d]
        self.assertEqual(
            lines,
            ["REV-940/A1: estado desconhecido (verified_pending)",
             "REV-940/A2: estado desconhecido (verified-nao)",
             "REV-940/A3: estado desconhecido (verified2)"])
        for line in lines:
            self.assertNotIn("\n", line)
        self.assertFalse(result["clean"])
        review_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(path))),
                                   "work", "reviews", "rev-940-caso.md")
        with open(review_path, encoding="utf-8") as handle:
            parsed = review_record.parse_review(handle.read(), "REV-940")
        self.assertTrue(all(item["state"] is None for item in parsed))

    def test_high_and_medium_without_the_blocking_field_fail_closed(self):
        body = (
            "### A1 — Alta\n\n> bug · Alta · confiança 90 · estado: verified · → corrigido aqui\n\n**Evidência:** `a.py:1`\n\n"
            "### A2 — Media\n\n> bug · Média · confiança 90 · estado: verified · → corrigido aqui\n\n**Evidência:** `a.py:2`\n")
        _, path = self.caso("REV-950", body)
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante ausente" in d]
        self.assertEqual(lines, ["REV-950/A1: bloqueante ausente", "REV-950/A2: bloqueante ausente"])
        self.assertFalse(result["clean"])

    def test_importante_with_sim_blocks_outside_legacy_reviews(self):
        body = "### A1 — Novo\n\n> bug · importante · bloqueante: sim · confiança 90 · estado: open · → corrigido aqui\n\n**Evidência:** `a.py:1`\n"
        _, path = self.caso("REV-951", body)
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante em open" in d]
        self.assertEqual(lines, ["REV-951/A1: bloqueante em open, sem verified"])
        self.assertFalse(result["clean"])

    def test_baixa_with_sim_does_not_block_and_is_accused(self):
        body = "### A1 — Baixa\n\n> bug · Baixa · bloqueante: sim · confiança 90 · estado: open · → descartado\n\n**Evidência:** `a.py:1`\n"
        _, path = self.caso("REV-952", body)
        result = close_check.check(path)
        accused = [d for d in self.details(result) if "Baixa com bloqueante sim" in d]
        self.assertEqual(accused, ["REV-952/A1: Baixa com bloqueante sim não bloqueia"])
        self.assertFalse(any("bloqueante em open" in d for d in self.details(result)))
        self.assertFalse(result["clean"])

    def _release(self, rev_id, state):
        extra = ""
        if state == "false":
            extra = "**Por que é falso:** x.\n\n"
        body = (
            "### A1 — Caso\n\n> bug · Alta · bloqueante: sim · confiança 90 · estado: %s · "
            "aceite: Anderson · issue: a-boa · → descartado\n\n%s**Evidência:** `a.py:1`\n" % (state, extra))
        _, path = self.caso(rev_id, body)
        result = close_check.check(path)
        return [d for d in self.details(result) if "não fecha nesta entrega" in d], result

    def test_blocking_deferred_never_closes_even_with_acceptance_and_issue(self):
        lines, result = self._release("REV-960", "deferred")
        self.assertEqual(lines, [
            "REV-960/A1: bloqueante em deferred não fecha nesta entrega; o aceite vem pelo verbo da entrega 2"])
        self.assertFalse(result["clean"])

    def test_blocking_false_never_closes_even_with_acceptance_and_issue(self):
        lines, result = self._release("REV-961", "false")
        self.assertEqual(lines, [
            "REV-961/A1: bloqueante em false não fecha nesta entrega; o aceite vem pelo verbo da entrega 2"])
        self.assertFalse(result["clean"])

    def test_blocking_accepted_risk_never_closes_even_with_acceptance_and_issue(self):
        lines, result = self._release("REV-962", "accepted_risk")
        self.assertEqual(lines, [
            "REV-962/A1: bloqueante em deferred não fecha nesta entrega; o aceite vem pelo verbo da entrega 2"])
        self.assertFalse(any("estado desconhecido" in d for d in self.details(result)))
        self.assertFalse(result["clean"])
        parsed = review_record.parse_review(
            "### A1 — Caso\n\n> bug · Alta · bloqueante: sim · estado: accepted_risk · → descartado\n", "REV-962")
        self.assertEqual(parsed[0]["state"], "deferred")

    def test_link_label_does_not_exempt_the_old_map(self):
        body = "### A1 — Novo\n\n> bug · importante · bloqueante: sim · confiança 90 · estado: open · → corrigido aqui\n\n**Evidência:** `a.py:1`\n"
        _, path = self.caso("REV-970", body, filename="REV-900-novo.md", label="REV-027")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante em open" in d]
        self.assertEqual(lines, ["REV-027/A1: bloqueante em open, sem verified"])
        self.assertFalse(result["clean"])

    def test_rev_026_qualquer_is_not_exempt(self):
        body = "### A1 — Novo\n\n> bug · importante · bloqueante: sim · confiança 90 · estado: open · → corrigido aqui\n\n**Evidência:** `a.py:1`\n"
        _, path = self.caso("REV-971", body, filename="REV-026-qualquer.md", label="REV-026")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante em open" in d]
        self.assertEqual(lines, ["REV-026/A1: bloqueante em open, sem verified"])
        self.assertFalse(result["clean"])

    def test_rev_02_prefix_is_not_exempt(self):
        body = "### A1 — Novo\n\n> bug · importante · bloqueante: sim · confiança 90 · estado: open · → corrigido aqui\n\n**Evidência:** `a.py:1`\n"
        _, path = self.caso("REV-972", body, filename="REV-02-prefixo.md", label="REV-02")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante em open" in d]
        self.assertEqual(lines, ["REV-02/A1: bloqueante em open, sem verified"])
        self.assertFalse(result["clean"])

    def test_only_the_two_on_disk_names_are_exempt(self):
        body = "### A1 — Antigo\n\n> bug · importante · bloqueante: sim · confiança 90 · → corrigido aqui\n\n**Evidência:** `a.py:1`\n"
        for name in ("REV-026-pln-021-p1-a-p7.md", "REV-027-pln-021-p11.md"):
            with self.subTest(name=name):
                _, path = self.caso("REV-973", body, filename=name, label="REV-980")
                result = close_check.check(path)
                self.assertFalse(any("bloqueante" in d for d in self.details(result)), self.details(result))
                self.assertTrue(result["clean"], self.details(result))

    def test_high_or_medium_with_nao_and_no_state_is_refused(self):
        body = (
            "### A1 — Alta\n\n> bug · Alta · bloqueante: não · confiança 90 · → corrigido aqui\n\n**Evidência:** `a.py:1`\n\n"
            "### A2 — Media\n\n> bug · Média · bloqueante: não · confiança 90 · → descartado\n\n**Evidência:** `a.py:2`\n\n"
            "### A3 — Com estado\n\n> bug · Alta · bloqueante: não · confiança 90 · estado: open · → descartado\n\n**Evidência:** `a.py:3`\n")
        _, path = self.caso("REV-974", body)
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "bloqueante não sem estado" in d]
        self.assertEqual(lines, [
            "REV-974/A1: Alta com bloqueante não sem estado",
            "REV-974/A2: Média com bloqueante não sem estado"])
        self.assertFalse(any("REV-974/A3" in d for d in self.details(result)))
        self.assertFalse(result["clean"])

    def test_review_without_findings_needs_the_mark(self):
        _, path = self.caso("REV-930", "Texto sem achado.\n")
        result = close_check.check(path)
        lines = [d for d in self.details(result) if "sem a marca" in d]
        self.assertEqual(lines, ["REV-930: parecer sem achados e sem a marca"])
        self.assertFalse(result["clean"])
        _, path = self.caso("REV-931", "sem achados\n")
        result = close_check.check(path)
        self.assertTrue(result["clean"], self.details(result))

    def test_arrow_on_a_long_line_stays_fast(self):
        import inspect
        import time
        source = inspect.getsource(review_record.arrow_destination)
        self.assertNotIn("re.", source)
        self.assertNotIn(r"\s*", source)
        line = "→" + (" " * 200000) + "falso"
        started = time.perf_counter()
        self.assertEqual(review_record.arrow_destination(line), "falso")
        self.assertLess(time.perf_counter() - started, 1.0)
        self.assertEqual(review_record.arrow_destination("> bug · → corrigido aqui (P11)"), "corrigido aqui (P11)")

    def test_invalid_json_is_one_line_and_does_not_overwrite(self):
        root, _ = self.plant("REV-901", "REV-901-novo.md")
        folder = os.path.join(root, ".sessions", "pln-900")
        os.makedirs(folder)
        path = os.path.join(folder, "execution.json")
        original = "{nao e json"
        with open(path, "w", encoding="utf-8") as f:
            f.write(original)
        with self.assertRaises(plan_panel.ManifestError) as caught:
            plan_panel.load_manifest(root, "PLN-900")
        self.assertNotIn("\n", str(caught.exception))
        self.assertIn("JSON inválido", str(caught.exception))
        with open(path, encoding="utf-8") as f:
            self.assertEqual(f.read(), original)
        old = os.path.join(folder, "execucao.json")
        os.remove(path)
        with open(old, "w", encoding="utf-8") as f:
            f.write(original)
        with self.assertRaises(plan_panel.ManifestError):
            plan_panel.load_manifest(root, "PLN-900")
        self.assertFalse(os.path.isfile(path))
        with open(old, encoding="utf-8") as f:
            self.assertEqual(f.read(), original)

    def test_migration_locks_and_renames_atomically(self):
        root, _ = self.plant("REV-901", "REV-901-novo.md")
        folder = os.path.join(root, ".sessions", "pln-900")
        os.makedirs(folder)
        old = os.path.join(folder, "execucao.json")
        with open(old, "w", encoding="utf-8") as f:
            json.dump({"plan": "PLN-900", "steps": {"P1": {"state": "aberto"}}}, f)
        replaced, locked = [], []
        real_replace, real_flock = plan_panel.os.replace, plan_panel.fcntl.flock

        def spy_replace(src, dst):
            replaced.append((src, dst))
            return real_replace(src, dst)

        def spy_flock(fd, op):
            locked.append(op)
            return real_flock(fd, op)

        plan_panel.os.replace = spy_replace
        plan_panel.fcntl.flock = spy_flock
        try:
            data = plan_panel.load_manifest(root, "PLN-900")
        finally:
            plan_panel.os.replace = real_replace
            plan_panel.fcntl.flock = real_flock
        self.assertEqual(data["steps"]["P1"]["state"], "aberto")
        self.assertTrue(any(src.endswith(".tmp") and dst.endswith("execution.json") for src, dst in replaced))
        self.assertIn(plan_panel.fcntl.LOCK_EX, locked)

    def test_both_names_go_through_the_checker(self):
        root, path = self.plant("REV-901", "REV-901-novo.md")
        folder = os.path.join(root, ".sessions", "pln-900")
        os.makedirs(folder)
        new = os.path.join(folder, "execution.json")
        old = os.path.join(folder, "execucao.json")
        same = {"plan": "PLN-900", "steps": {"P1": {"state": "aberto"}}}
        with open(new, "w", encoding="utf-8") as f:
            json.dump(same, f)
        with open(old, "w", encoding="utf-8") as f:
            json.dump(same, f)
        result = close_check.check(path)
        self.assertFalse(result["clean"])
        self.assertEqual(len(result["legacy_lines"]), 1)
        self.assertNotIn("diverge", result["legacy_lines"][0])
        self.assertIn("execucao.json", result["legacy_lines"][0])
        chosen = plan_panel.load_manifest(root, "PLN-900")
        self.assertEqual(chosen["steps"]["P1"]["state"], "aberto")
        with open(old, "w", encoding="utf-8") as f:
            json.dump({"plan": "PLN-900", "steps": {"P1": {"state": "parado"}}}, f)
        result = close_check.check(path)
        self.assertEqual(result["legacy_lines"], [
            ".sessions/pln-900/execucao.json: diverge de execution.json, que é o que vale. "
            "Apague este arquivo, a coordenação, antes de fechar o plano."])
        err = io.StringIO()
        with redirect_stderr(err):
            chosen = plan_panel.load_manifest(root, "PLN-900")
        self.assertEqual(err.getvalue(), "")
        self.assertEqual(chosen["steps"]["P1"]["state"], "aberto")


if __name__ == "__main__":
    unittest.main()
