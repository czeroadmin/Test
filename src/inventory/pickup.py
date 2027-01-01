def can_pick_up(count):
    """Return True if the item can be picked up, i.e., count is a positive integer.

    Args:
        count (int or None): The inventory count for the item.

    Returns:
        bool: True if count is a positive integer, False otherwise.
    """
    # Must be an int and greater than zero
    return isinstance(count, int) and count > 0


def pickup_message(item, store, can_pick_up_flag):
    """Generate a user-facing message about pickup eligibility.

    Args:
        item (str): Name of the item.
        store (str): Name of the store.
        can_pick_up_flag (bool): Result of can_pick_up.

    Returns:
        str: A sentence describing whether the item can be picked up.
    """
    if can_pick_up_flag:
        return f"The item {item} can be picked up at {store}."
    else:
        return f"The item {item} cannot be pick up at {store}."
