#!/usr/bin/env python3
"""Verify the joint imperfect-counting law using the full block generator."""

from __future__ import annotations

import argparse
from itertools import product
import json
from math import exp, fsum, lgamma, log, sqrt
from pathlib import Path

import numpy as np

from verify_unanimity import (
    augmented_generator,
    exact_wrong_set_probabilities,
    stationary_blocks,
    subset_probabilities,
    wrong_set_probabilities,
)


TOLERANCE = 1e-10


def agreement_moments(
    omega: float,
    total: float,
    branches: tuple[float, ...],
    beta: float,
    dark: float,
    constant_flip_rate: float | None = None,
) -> np.ndarray:
    """Evaluate the subset hierarchy for the quantum or comparison model."""
    resets = [2 * gamma * (1 + beta**2) + 2 * dark for gamma in branches]
    signed_rates = [4 * gamma * beta for gamma in branches]
    moments = np.ones(1 << len(branches))
    for subset in range(1, len(moments)):
        indices = [i for i in range(len(branches)) if subset & (1 << i)]
        denominator = sum(resets[i] for i in indices)
        if len(indices) % 2:
            if constant_flip_rate is None:
                coherence = total + sum(branches[i] * (beta**2 - 1) for i in indices)
                coherence += len(indices) * dark
                denominator += omega**2 / (2 * coherence)
            else:
                denominator += 2 * constant_flip_rate
        moments[subset] = sum(
            signed_rates[i] * moments[subset ^ (1 << i)] for i in indices
        ) / denominator
    return moments


def pattern_probabilities(moments: np.ndarray) -> np.ndarray:
    """Recover the distribution of wrong observers from the sign moments."""
    probabilities = np.empty_like(moments)
    for wrong in range(len(moments)):
        weighted_moments = [
            (-1) ** (wrong & subset).bit_count() * moment
            for subset, moment in enumerate(moments)
        ]
        probabilities[wrong] = np.mean(weighted_moments)
    return probabilities


def full_generator_checks() -> list[dict]:
    records = []
    rng = np.random.default_rng(20261204)
    for count, beta, omega, dark in product(
        range(1, 5), (0.8, 1.0, 1.12), (0.03, 0.7), (0.0, 0.02)
    ):
        total, efficiency = 1.0, 0.83
        branches = tuple(efficiency * rng.dirichlet(np.ones(count)))
        physical = augmented_generator(omega, total, branches, beta=beta, dark=dark)
        blocks, diagnostics = stationary_blocks(physical)
        exact = exact_wrong_set_probabilities(blocks)
        moments = agreement_moments(omega, total, branches, beta, dark)
        proposed = pattern_probabilities(moments)

        w_max = total + efficiency * total * max(beta**2 - 1, 0) + count * dark
        w_min = total - efficiency * total * max(1 - beta**2, 0)
        lower_rate, upper_rate = omega**2 / (4 * w_max), omega**2 / (4 * w_min)
        most_success = float(np.mean(agreement_moments(
            omega, total, branches, beta, dark, lower_rate
        )))
        least_success = float(np.mean(agreement_moments(
            omega, total, branches, beta, dark, upper_rate
        )))
        records.append({
            "observers": count,
            "beta": beta,
            "omega": omega,
            "dark": dark,
            "maximum_pattern_gap": float(np.max(np.abs(exact - proposed))),
            "bracket_violation": float(max(0, exact[0] - most_success, least_success - exact[0])),
            "stationary_residual": diagnostics["stationary_residual"],
            "source_state_residual": diagnostics["unconditional_state_residual"],
            "hermiticity_residual": diagnostics["hermiticity_residual"],
            "positivity_violation": max(0, -diagnostics["minimum_block_eigenvalue"]),
        })
    return records


def endpoint_checks() -> dict[str, float]:
    errors = {"ideal_pattern_gap": 0.0, "one_detector_error_gap": 0.0}
    for count in range(1, 5):
        split = tuple(0.9 * i / sum(range(1, count + 1)) for i in range(1, count + 1))
        old = wrong_set_probabilities(subset_probabilities(0.4, 1.0, split))
        new = pattern_probabilities(agreement_moments(0.4, 1.0, split, 1.0, 0.0))
        errors["ideal_pattern_gap"] = max(errors["ideal_pattern_gap"], float(np.max(abs(old - new))))

    for gamma, beta, dark in product((0.05, 0.4), (0.7, 1.0, 1.3), (0.0, 0.1)):
        omega, total = 0.4, 1.0
        alpha = total + gamma * (beta**2 - 1) + dark
        b = 1 + beta**2
        correction = dark / gamma + omega**2 / (4 * gamma * alpha)
        expected = ((1 - beta)**2 + correction) / (2 * (b + correction))
        exact = pattern_probabilities(agreement_moments(omega, total, (gamma,), beta, dark))[1]
        errors["one_detector_error_gap"] = max(errors["one_detector_error_gap"], abs(expected - exact))
    return errors


def equal_split_failure(
    count: int, omega: float, total: float, efficiency: float, beta: float, dark: float
) -> float:
    """Use R+1 subset sizes and binomial weights for an equal split."""
    gamma = efficiency * total / count
    reset = 2 * gamma * (1 + beta**2) + 2 * dark
    signed_rate = 4 * gamma * beta
    log_binomial_total = count * log(2)

    moment = 1.0
    failure = 0.0
    for size in range(1, count + 1):
        denominator = size * reset
        if size % 2:
            coherence = total + size * (gamma * (beta**2 - 1) + dark)
            denominator += omega**2 / (2 * coherence)
        moment *= size * signed_rate / denominator
        weight = exp(
            lgamma(count + 1) - lgamma(size + 1)
            - lgamma(count - size + 1) - log_binomial_total
        )
        failure += weight * (1 - moment)
    return failure


def crossover_examples() -> list[dict]:
    total, efficiency = 1.0, 0.74
    examples = []
    for count in (8, 64, 512, 4096):
        target = 0.35 / sqrt(count)
        harmonic = fsum(1 / k for k in range(1, count + 1))
        omega = sqrt(16 * efficiency * total**2 * target / (3 * count * harmonic))
        dark = 4 * efficiency * total * target / (3 * count**2)
        beta = 1 + sqrt(4 * target / (3 * count))
        exact = equal_split_failure(count, omega, total, efficiency, beta, dark)
        examples.append({
            "observers": count,
            "omega_over_gamma": omega / total,
            "dark_over_gamma": dark / total,
            "beta": beta,
            "efficiency": efficiency,
            "exact_group_failure": exact,
            "leading_group_failure": target,
            "ratio": exact / target,
        })
    return examples


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    cases = full_generator_checks()
    error_keys = (
        "maximum_pattern_gap", "bracket_violation", "stationary_residual",
        "source_state_residual", "hermiticity_residual", "positivity_violation",
    )
    maxima = {key: max(row[key] for row in cases) for key in error_keys}
    endpoints = endpoint_checks()
    examples = crossover_examples()
    last_relative_error = abs(examples[-1]["ratio"] - 1)
    reads = [*maxima.values(), *endpoints.values()]
    passed = all(np.isfinite(v) and v <= TOLERANCE for v in reads)
    passed = passed and np.isfinite(last_relative_error) and last_relative_error < 0.01
    report = {
        "passed": bool(passed),
        "tolerance": TOLERANCE,
        "full_generator_count": len(cases),
        "maxima": maxima,
        "endpoint_checks": endpoints,
        "crossover_examples": examples,
        "cases": cases,
    }
    payload = json.dumps(report, indent=2) + "\n"
    print(payload, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
