"""Finite checks for the simultaneous quantum lower bound."""
import argparse
from functools import reduce
from itertools import product
import json
from math import exp, expm1, log, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson

TOL = 1e-10
SEED = 781332


def require(ok, name):
    if not ok:
        raise AssertionError(name)


def local_tests():
    # Each local POVM acts on a two-dimensional signal and two-dimensional memory.
    # A common maximally successful shared state is found by diagonalization.
    rng = np.random.default_rng(SEED)
    worst = 0.
    systems = 0
    for k in range(2, 6):
        for _ in range(24):
            overlaps = rng.uniform(.05, .999, size=k)
            left, right = [], []
            for u in overlaps:
                raw = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
                Q = np.linalg.qr(raw)[0][:, :2]
                effect = Q @ Q.conj().T
                a = np.kron(np.array([[1.], [0.]]), np.eye(2))
                b = np.kron(np.array([[u], [sqrt(1-u*u)]]), np.eye(2))
                left.append(a.T @ effect @ a)
                right.append(b.T @ (np.eye(4)-effect) @ b)
            total = reduce(np.kron, left) + reduce(np.kron, right)
            value = np.linalg.eigvalsh(total)[-1]
            bound = 1 + np.prod((1 + np.sqrt(1-overlaps**2))/2)
            worst = max(worst, float(value-bound))
            systems += 1
    require(worst < TOL, "local effect inequality")
    return dict(product_tests=systems, maximum_positive_violation=worst)


def interval_tests():
    # The reduced Bloch equation gives the transition probability.
    # Project the field onto the unchanged coherent amplitude instead in a
    # second calculation, using its exact driven two-by-two matrix element.
    cases = 0
    max_relative = 0.
    max_changed_distance = 0.
    for alpha, s, d in product([.1, .01, .0001], [.01, .0001, 1e-7],
                               [.1, .4, 1., 4.]):
        bloch = np.array([[-2*alpha, 2*s, -s], [-s/2, 0, 0], [0, 0, 0]])
        p = expm(bloch*d)[1, 2]
        coherent = expm(d*np.array([[0, -1j*s/2], [-1j*s/2, -2*alpha]]))[:, 0]
        q = s*d/2
        relative = abs(p/q**2-1)
        require(0 < p < 1, "nonzero probability")
        require(relative <= 4*(sqrt(alpha*d)+q*q)+TOL, "transition weight")
        distances = [2*(1-abs(a)/sqrt(w)) for a, w in zip(coherent, (1-p, p))]
        require(min(distances) >= -TOL, "normalized projection")
        require(distances[0] <= (4*q*q)**2+TOL, "same-sign vector")
        require(distances[1] <= (4*sqrt(alpha*d)+2*q*q)**2+TOL,
                "changed-sign vector")
        max_relative = max(max_relative, float(relative))
        max_changed_distance = max(max_changed_distance, sqrt(max(0., distances[1])))
        cases += 1
    return dict(intervals=cases, largest_relative_transition_correction=max_relative,
                largest_changed_vector_distance=max_changed_distance)


def boundary_tests():
    # Given N events, the N+1 uniform spacings have equal squared means.
    # Only the N spacings following the first real event contribute.
    worst = 0.
    for nu, T in product([1., 1.6, 1.999], [.5, 3., 20., 300.]):
        N = np.arange(0, int(poisson.ppf(1-1e-14, nu*T))+5)
        by_count = np.dot(poisson.pmf(N, nu*T), 2*T*T*N/((N+1)*(N+2)))
        by_age = 2*T/nu + 4*expm1(-nu*T)/nu**2 + 2*T*exp(-nu*T)/nu
        worst = max(worst, float(abs(by_count/by_age - 1)))
    require(worst < TOL, "Poisson boundary")
    return dict(boundary_tests=12, maximum_relative_gap_moment_residual=worst)


def rare_tests():
    worst = 0.
    for scale in (1e-3, 1e-12, 1e-32):
        p = np.array([.2, .6, .08, .35, .14]) * scale
        single = sum(np.prod(np.where(bits, p, 1-p))
                     for bits in product([0, 1], repeat=len(p)) if sum(bits) == 1)
        odds = sum(p/(1-p))
        paired = np.prod(1-p)*odds
        require(odds < 1, "thinning")
        worst = max(worst, float(abs(paired/single-1)))
    require(worst < TOL, "single change prior")
    # Evaluate the two sides of the time cutoff without allocating R systems.
    R = 10**18
    k = int(R/log(R)**2)
    early, late = [k * exp(-x*log(R)) for x in (.75, 1.25)]
    require(early > 1 and late < 1, "overlap crossover")
    return dict(rare_prior_tests=3, maximum_relative_prior_residual=worst,
                equal_split_overlap_sums=[early, late])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = dict(status="passed", seed=SEED, tolerance=TOL,
                  scope="Finite simultaneous decisions, fields, spacings and priors",
                  **local_tests(), **interval_tests(), **boundary_tests(), **rare_tests())
    text = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text+"\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
