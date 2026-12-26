import unittest
from origin import protocol, DIVISIONS
class TestProtocol(unittest.TestCase):
    def test_all_divisions(self):
        for division in DIVISIONS:
            self.assertEqual(protocol(division,'Question?')['division'],division)
    def test_unknown(self):
        with self.assertRaises(ValueError): protocol('UNKNOWN','Question?')
    def test_blank(self):
        with self.assertRaises(ValueError): protocol('EXODUS',' ')
    def test_length(self):
        with self.assertRaises(ValueError): protocol('EXODUS','x'*4001)
    def test_safe_defaults(self):
        p=protocol('EXODUS','Question?')
        self.assertFalse(p['limits']['network']); self.assertEqual(p['limits']['paid_calls'],0)
        self.assertEqual(p['findings'],[]); self.assertTrue(p['human_review_required'])
        self.assertEqual(p['status'],'planned_not_executed')
