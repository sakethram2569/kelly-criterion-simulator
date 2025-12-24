import numpy as np
from simulate import simulate_outcomes
from strategies import (
    kelly_fraction,
    half_kelly_fraction,
    fixed_fraction,
    all_in_fraction,
    underbet_fraction,
)
from metrics import simulate_wealth, log_growth_rate

def run_monte_carlo(
    N_paths=2000,
    T=500,
    p=0.55,
    b=1.0,
    seed=0,
):
    rng = np.random.default_rng(seed)

    fractions = {
        "Kelly": kelly_fraction(p, b),
        "HalfKelly": half_kelly_fraction(p, b),
        "Fixed0.1": fixed_fraction(0.1),
        "Underbet": underbet_fraction(p, b),
        "AllIn": all_in_fraction(),
    }

    log_growths = {k: [] for k in fractions}

    for _ in range(N_paths):
        outcomes = simulate_outcomes(T, p, rng)
        for name, f in fractions.items():
            W = simulate_wealth(outcomes, f, b)
            log_growths[name].append(log_growth_rate(W))

    print(f"Monte Carlo over {N_paths} paths, T={T}\n")
    for name in fractions:
        print(
            f"{name:10s} "
            f"avg log growth = {np.mean(log_growths[name]):.6f}"
        )

if __name__ == "__main__":
    run_monte_carlo()
