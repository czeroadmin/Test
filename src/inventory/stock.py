def can_pick_up(count):
    """Return True if a shopper can pick up an item given the stock count.

    The shopper can pick up the item only when ``count`` is a known integer
    greater than zero. ``None``, zero, or any negative value results in ``False``.
    """
    # Ensure ``count`` is a number and greater than zero.
    if count is None:
        return False
    try:
        return count > 0
    except TypeError:
        # ``count`` is of a type that cannot be compared to an int (e.g., a string).
        return False
