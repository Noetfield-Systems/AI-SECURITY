import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_baseline(self):
        r=evaluate(FIXTURE); self.assertTrue(all(x["matches"] for x in r["cases"])); self.assertFalse(r["production_authorized"])
    def test_false_scope_match(self):
        d=copy.deepcopy(FIXTURE); d["cases"][0]["input"]["seen_nonces"]=[]
        self.assertEqual(evaluate(d)["false_scope_match"],["replay"])
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["cases"]*=2
        with self.assertRaises(ValueError): evaluate(d)
