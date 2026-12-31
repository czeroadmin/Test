import sys
import os
# Ensure the src directory is on the import path.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

import unittest
from inventory.stock import can_pick_up

class TestCanPickUp(unittest.TestCase):
    def test_positive_count(self):
        self.assertTrue(can_pick_up(5))
        self.assertTrue(can_pick_up(1))

    def test_zero(self):
        self.assertFalse(can_pick_up(0))

    def test_negative(self):
        self.assertFalse(can_pick_up(-1))
        self.assertFalse(can_pick_up(-100))

    def test_none(self):
        self.assertFalse(can_pick_up(None))

    def test_non_int(self):
        # Non-integer types should also result in False.
        self.assertFalse(can_pick_up("10"))
        self.assertFalse(can_pick_up([1, 2, 3]))
        self.assertFalse(can_pick_up({"count": 5}))

if __name__ == '__main__':
    unittest.main()
