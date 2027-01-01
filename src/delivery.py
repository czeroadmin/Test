def delivery_days(distance_km):
    """Return the estimated delivery days based on distance.

    Rules:
        * distance <= 50 km  -> 1 day
        * distance <= 300 km -> 2 days
        * distance > 300 km  -> 4 days

    A negative distance or ``None`` is considered unknown and raises a
    :class:`ValueError` with the message ``'The distance is not known.'``.

    Parameters
    ----------
    distance_km: int or float or None
        The distance in kilometres.
    """
    # Validate input
    if distance_km is None or not isinstance(distance_km, (int, float)):
        raise ValueError('The distance is not known.')
    if distance_km < 0:
        raise ValueError('The distance is not known.')

    # Apply rules
    if distance_km <= 50:
        return 1
    if distance_km <= 300:
        return 2
    return 4
