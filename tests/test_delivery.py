import sys
import os

# Ensure src is on path
sys.path.insert(0, os.path.abspath('src'))

import unittest
from delivery import delivery_days

class TestDeliveryDays(unittest.TestCase):
    def test_up_to_50(self):
        for d in [0, 1, 25, 50]:
            with self.subTest(distance=d):
                self.assertEqual(delivery_days(d), 1)

    def test_up_to_300(self):
        for d in [51, 100, 200, 300]:
            with self.subTest(distance=d):
                self.assertEqual(delivery_days(d), 2)

    def test_above_300(self):
        for d in [301, 500, 1000]:
            with self.subTest(distance=d):
                self.assertEqual(delivery_days(d), 4)

    def test_invalid(self):
        with self.assertRaises(ValueError) as cm:
            delivery_days(-1)
        self.assertEqual(str(cm.exception), 'The distance is not known.')
        with self.assertRaises(ValueError) as cm2:
            delivery_days(None)
        self.assertEqual(str(cm2.exception), 'The distance is not known.')

if __name__ == '__main__':
    unittest.main()
