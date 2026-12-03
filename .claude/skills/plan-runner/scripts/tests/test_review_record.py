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

    def plant(self, review_name, filename):
        text = fixture(os.path.join("reviews", filename))
        rev = "\n## Revisões\n\n- [%s: o parecer](../../work/reviews/%s) — 2026-12-03.\n" % (review_name, filename)
        root, path = _paths.plan_tmp(plan(DONE, ROUND1, fm=FM, extra=rev), design=DESIGN,
                                     extra={"work/reviews/%s" % filename: text})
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
        self.assertTrue(by_id["REV-901/A5"]["blocking"])
        self.assertTrue(by_id["REV-901/A4"]["blocking"])
        self.assertEqual(by_id["REV-901/A4"]["state"], "deferred")
        overview = plan_state.state(path)
        self.assertEqual(overview["findings"][0]["id"], "REV-901/A1")
        self.assertNotIn("finding-blocking", {p["code"] for p in overview["problems"]})

    def test_blocking_false_state_does_not_refuse(self):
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
        root, path = self.plant("REV-902", "REV-902-antigo.md")
        result = close_check.check(path)
        self.assertTrue(result["clean"], self.details(result))
        with open(plan_panel.manifest_path(root, "PLN-900"), encoding="utf-8") as f:
            man = json.load(f)
        by_id = {f["id"]: f for f in man["findings"]}
        self.assertEqual(by_id["REV-902/A1"]["severity"], "high")
        self.assertFalse(by_id["REV-902/A1"]["blocking"])
        self.assertEqual(review_record.severity_label(by_id["REV-902/A1"]["severity"]), "Alta")
        self.assertIsNone(by_id["REV-902/A1"]["state"])
        self.assertEqual(by_id["REV-902/A2"]["severity"], "low")
        self.assertFalse(by_id["REV-902/A2"]["blocking"])
        self.assertEqual(review_record.severity_label(by_id["REV-902/A2"]["severity"]), "Baixa")
        self.assertEqual(by_id["REV-902/A3"]["state"], "false")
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

    def test_append_review_event_accepts_null_tokens(self):
        man = {"review_log": []}
        for event in review_record.REVIEW_EVENTS:
            row = review_record.append_review_event(man, event, 2, "2026-12-03T00:00:00+00:00")
            self.assertIsNone(row["tokens"])
        with self.assertRaises(ValueError):
            review_record.append_review_event(man, "review_open", 1, "2026-12-03T00:00:00+00:00")
        with self.assertRaises(ValueError):
            review_record.append_review_event(man, "round_closed", 1, "2026-12-03T00:00:00+00:00", tokens="muitos")


if __name__ == "__main__":
    unittest.main()
