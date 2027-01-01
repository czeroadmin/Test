import unittest

from src.inventory.pickup import can_pick_up, pickup_message


class TestCanPickUp(unittest.TestCase):
    def test_positive_integer(self):
        self.assertTrue(can_pick_up(5))
        self.assertTrue(can_pick_up(1))

    def test_zero(self):
        self.assertFalse(can_pick_up(0))

    def test_negative_integer(self):
        self.assertFalse(can_pick_up(-3))

    def test_none(self):
        self.assertFalse(can_pick_up(None))

    def test_non_integer(self):
        # Should be False for non-int types like float or string
        self.assertFalse(can_pick_up(2.5))
        self.assertFalse(can_pick_up("10"))


class TestPickupMessage(unittest.TestCase):
    def test_message_can_pick_up(self):
        msg = pickup_message("Widget", "Main Street Store", True)
        self.assertEqual(msg, "The item Widget can be picked up at Main Street Store.")

    def test_message_cannot_pick_up(self):
        msg = pickup_message("Widget", "Main Street Store", False)
        self.assertEqual(msg, "The item Widget cannot be pick up at Main Street Store.")

    def test_message_with_various_inputs(self):
        self.assertEqual(
            pickup_message("Gadget", "Downtown", True),
            "The item Gadget can be picked up at Downtown."
        )
        self.assertEqual(
            pickup_message("Gadget", "Downtown", False),
            "The item Gadget cannot be pick up at Downtown."
        )


if __name__ == "__main__":
    unittest.main()
