import numpy as np

def simulate_outcomes(T, p, rng):
    """
    Simulate T independent bets.
    Returns array of 1 (win) or 0 (loss).
    """
    if not (0.0 < p < 1.0):
        raise ValueError("p must be in (0,1)")
    return rng.binomial(n=1, p=p, size=T)
