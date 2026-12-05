import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_matching_not_auth(self):
        r=analyze(FIXTURE); self.assertEqual(r["policy_candidate"],"scope_matches"); self.assertFalse(r["authorized"])
    def test_scope(self):
        d=copy.deepcopy(FIXTURE); d["request"]["action"]="write"
        self.assertIn("action_not_granted",analyze(d)["reasons"])
    def test_expiry_replay(self):
        d=copy.deepcopy(FIXTURE); d["now"]=200; d["seen_nonces"]=["n1"]
        self.assertEqual(analyze(d)["reasons"],["expired","replay"])
