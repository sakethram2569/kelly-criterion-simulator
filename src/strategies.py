def kelly_fraction(p, b):
    """
    Kelly optimal betting fraction.
    """
    f = (b * p - (1 - p)) / b
    return max(0.0, f)


def half_kelly_fraction(p, b):
    return 0.5 * kelly_fraction(p, b)


def fixed_fraction(f):
    """
    Always bet a fixed fraction f.
    """
    if not (0.0 <= f <= 1.0):
        raise ValueError("f must be in [0,1]")
    return f


def all_in_fraction():
    return 1.0


def underbet_fraction(p, b):
    """
    Conservative strategy: much smaller than Kelly.
    """
    return 0.25 * kelly_fraction(p, b)
