
import json, re, sys, unittest
from pathlib import Path
sys.path.insert(0, "src")
from workplace_rights_guide.core import analyze, demo, grafico_series
from workplace_rights_guide.cli import handle, health
from workplace_rights_guide.web import PAGINA

class TestAgent(unittest.TestCase):
    def test_demo_exact_and_deterministic(self):
        d = demo()
        # hourly = 3200 / (44*52/12) = 16.7832; expected OT = hourly*1.5*12
        self.assertEqual(d["hourlyRate"], 16.78)
        self.assertEqual(d["expectedOvertime"], 302.1)
        self.assertEqual(d["overtimeShortfall"], 122.1)
        self.assertEqual(d["deductionRate"], 20.0)
        self.assertEqual(d["vacationEntitlement"], 30.0)
        self.assertEqual(d["score"], 80)
        self.assertIn("overtime_underpaid", d["flags"])
        self.assertEqual(demo(), d)

    def test_clean_case_scores_100(self):
        r = analyze({"monthlySalary": 4000, "weeklyHours": 40,
                     "hasWrittenContract": True, "payslipReceived": True,
                     "monthsWorked": 24, "vacationDaysTaken": 30})
        self.assertEqual(r["score"], 100)
        self.assertEqual(r["flags"], ["looks_in_order"])

    def test_penalties_stack(self):
        r = analyze({"monthlySalary": 2000, "weeklyHours": 50,
                     "deductionsTotal": 1200})
        self.assertLessEqual(r["score"], 35)
        for f in ("no_written_contract", "no_payslip", "deductions_high", "weekly_hours_over"):
            self.assertIn(f, r["flags"])

    def test_validation(self):
        with self.assertRaises(ValueError): analyze({"monthlySalary": 0})
        with self.assertRaises(ValueError): analyze({"monthlySalary": 100, "weeklyHours": 99})

    def test_rows_and_chart(self):
        self.assertEqual(len(demo()["rows"]), 6)
        self.assertEqual(len(grafico_series()), 4)

    def test_post_endpoint(self):
        status, body, _ = handle("POST", "/api/check",
            json.dumps({"monthlySalary": 3000, "hasWrittenContract": True, "payslipReceived": True}))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["score"], 100)
        self.assertEqual(handle("POST", "/api/check", "oops")[0], 400)

    def test_i18n_three_languages_same_keys(self):
        m = re.search(r"/\*I18N\*/(.*?)/\*\\/I18N\*/", PAGINA, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d), ["en", "es", "pt"])
        self.assertEqual(sorted(d["pt"]), sorted(d["en"]))
        self.assertEqual(sorted(d["es"]), sorted(d["en"]))
        self.assertGreaterEqual(len(d["en"]), 20)
        self.assertIn("not legal advice", d["en"]["disclaimer"])
        self.assertIn("não substitui advogado", d["pt"]["disclaimer"])
        self.assertIn("no sustituye a un abogado", d["es"]["disclaimer"])
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGINA)
        self.assertIn("localStorage", PAGINA)
        self.assertIn('||"en"', PAGINA)

    def test_readmes_trilingual_and_disclaimer(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(Path(f).exists(), f)
        en = Path("README.md").read_text(encoding="utf-8")
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        self.assertIn("assets/demo.gif", en)
        self.assertIn("not legal advice", en)
        self.assertIn("não substitui advogado", Path("README.pt-BR.md").read_text(encoding="utf-8"))
        self.assertIn("no sustituye a un abogado", Path("README.es.md").read_text(encoding="utf-8"))

    def test_health_and_demo_endpoints(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1506", "porta": 15060})
        status, body, _ = handle("GET", "/api/demo", "")
        self.assertEqual(status, 200); self.assertTrue(json.loads(body))
        self.assertEqual(handle("GET", "/nope", "")[0], 404)

if __name__ == "__main__":
    unittest.main()
