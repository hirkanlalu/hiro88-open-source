import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bridge import Bounty, expected_value, is_verified_free, pick_role


class TestExpectedValue(unittest.TestCase):
    def test_free_bounty_positive(self):
        self.assertGreater(expected_value(Bounty("A", 100, 10, 100)), 0)

    def test_fee_reduces_ev(self):
        free = expected_value(Bounty("A", 100, 10, 100))
        paid = expected_value(Bounty("A", 100, 10, 100, entry_fee_usd=1.75))
        self.assertAlmostEqual(free - paid, 1.75)

    def test_no_paid_places(self):
        self.assertEqual(expected_value(Bounty("A", 100, 0, 100)), 0.0)

    def test_skill_multiplier_caps_chance(self):
        ev = expected_value(Bounty("A", 100, 10, 10), skill_multiplier=99)
        self.assertLessEqual(ev, 10.0)


class TestVerifiedFree(unittest.TestCase):
    def test_cost_zero(self):
        self.assertTrue(is_verified_free({"usage": {"cost": 0}}))
        self.assertTrue(is_verified_free({"cost": 0.0}))

    def test_cost_positive(self):
        self.assertFalse(is_verified_free({"usage": {"cost": 0.01}}))

    def test_missing_cost_is_not_free(self):
        self.assertFalse(is_verified_free({"usage": {}}))
        self.assertFalse(is_verified_free({}))


class TestPickRole(unittest.TestCase):
    def test_pick_first(self):
        cfg = {"roles": {"coder": ["model-a", "model-b"]}}
        self.assertEqual(pick_role(cfg, "coder"), "model-a")

    def test_missing_role(self):
        self.assertIsNone(pick_role({}, "coder"))


if __name__ == "__main__":
    unittest.main()
