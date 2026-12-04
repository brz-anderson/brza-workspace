"""As três regras de estado do parecer, cada uma com o caso que a acende e o que a apaga."""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
import check_notes  # noqa: E402


def review(body):
    return "---\nstatus: done\n---\n\n# REV-001: caso\n\n" + body + "\n"


class FindingRules(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="notes-")
        for zone in ("work/reviews", "plans", "wiki"):
            os.makedirs(os.path.join(self.root, zone))

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def put(self, body):
        path = os.path.join(self.root, "work", "reviews", "REV-001-caso.md")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(review(body))

    def rules(self):
        _files, _errors, warnings, _broken = check_notes.check(self.root)
        return [item[0] for item in warnings if item[1].endswith("REV-001-caso.md")]

    def test_finding_without_state(self):
        self.put("### A1 — Sem estado\n\n**Evidência:** `a.py:1`\n")
        self.assertIn("finding-without-state", self.rules())
        self.put("### A1 — Com estado\n\n> bug · Baixa · estado: open\n\n**Evidência:** `a.py:1`\n")
        self.assertNotIn("finding-without-state", self.rules())

    def test_verified_without_evidence(self):
        self.put("### A1 — Visto\n\n> bug · Alta · estado: verified · → corrigido aqui\n")
        self.assertIn("verified-without-evidence", self.rules())
        self.put("### A1 — Visto\n\n> bug · Alta · estado: verified · → corrigido aqui\n\n**Evidência:** `a.py:1`\n")
        self.assertNotIn("verified-without-evidence", self.rules())

    def test_legacy_files_skip_finding_without_state(self):
        body = review("### A1 — Sem estado\n\n**Evidência:** `a.py:1`\n")
        for name in ("REV-026-pln-021-p1-a-p7.md", "REV-027-pln-021-p11.md", "REV-026-qualquer.md"):
            path = os.path.join(self.root, "work", "reviews", name)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(body)
        _files, _errors, warnings, _broken = check_notes.check(self.root)
        bare = [item for item in warnings if item[0] == "finding-without-state"]
        names = [os.path.basename(item[1]) for item in bare]
        self.assertNotIn("REV-026-pln-021-p1-a-p7.md", names)
        self.assertNotIn("REV-027-pln-021-p11.md", names)
        self.assertIn("REV-026-qualquer.md", names)

    def test_fixed_without_sha(self):
        self.put("### A1 — Corrigido\n\n> bug · Alta · estado: fixed · → corrigido aqui\n\n**Evidência:** `a.py:1`\n")
        self.assertIn("fixed-without-sha", self.rules())
        self.put("### A1 — Corrigido\n\n> bug · Alta · estado: fixed · → corrigido aqui\n\n**Evidência:** `brza-workspace@a1b2c3d`\n")
        self.assertNotIn("fixed-without-sha", self.rules())


if __name__ == "__main__":
    unittest.main()
