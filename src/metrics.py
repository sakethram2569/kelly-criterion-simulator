import numpy as np

def simulate_wealth(outcomes, f, b, W0=1.0):
    """
    Simulate wealth path given outcomes and betting fraction f.
    """
    W = np.zeros(len(outcomes) + 1)
    W[0] = W0

    for t, x in enumerate(outcomes):
        if x == 1:
            W[t + 1] = W[t] * (1 + f * b)
        else:
            W[t + 1] = W[t] * (1 - f)

        # avoid negative or zero wealth
        W[t + 1] = max(W[t + 1], 1e-12)

    return W


def log_growth_rate(W):
    return np.mean(np.diff(np.log(W)))
