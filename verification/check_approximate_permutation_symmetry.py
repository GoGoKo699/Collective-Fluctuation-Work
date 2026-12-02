#!/usr/bin/env python3
"""Check the qutrit partial-swap construction and the twirl identities."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import asin, cos, exp, log, prod, sin, sqrt

import numpy as np

from certify_collective_work import (
    ENERGIES,
    P_DEN,
    P_NUM,
    gt_weight_multiplicities,
    partitions3,
    passive_population_energy_groups,
    schur_exact,
    symmetric_group_multiplicity,
    unrestricted_and_classical_exact,
)


def thermal_work_density():
    """Solve the scalar Gibbs entropy match for the fixed qutrit example."""
    entropy = -sum(p / P_DEN * log(p / P_DEN) for p in P_NUM)
    lower, upper = 0.0, 8.0
    for _ in range(80):
        beta = (lower + upper) / 2
        weights = [exp(-beta * e) for e in ENERGIES]
        partition = sum(weights)
        energy = sum(e * weight for e, weight in zip(ENERGIES, weights)) / partition
        if log(partition) + beta * energy > entropy:
            lower = beta
        else:
            upper = beta
    return beta, 1.0 - energy


def finite_partial_swap(n):
    """Calculate a feasible partial swap using grouped, exact probabilities."""
    powers = [[p ** k for k in range(n + 1)] for p in P_NUM]
    high_states = Counter()
    low_states = Counter()
    initial = 0
    for diagram in partitions3(n):
        multiplicity = symmetric_group_multiplicity(diagram)
        floor = sum(count * energy for count, energy in zip(diagram, ENERGIES))
        population_groups = []
        energy_groups = Counter()
        for weight, count in gt_weight_multiplicities(diagram).items():
            population = prod(powers[i][weight[i]] for i in range(3))
            energy = sum(w * e for w, e in zip(weight, ENERGIES))
            energy_groups[energy] += count
            population_groups.append((population, count))
            initial += population * count * energy * multiplicity
        for population, energy, count in passive_population_energy_groups(
            population_groups, energy_groups
        ):
            if 100 * floor >= 97 * n:
                high_states[population, energy] += count * multiplicity
            if 100 * energy <= 92 * n:
                low_states[energy, population] += count * multiplicity

    high_groups = iter(sorted(high_states.items(), reverse=True))
    low_groups = iter(sorted(low_states.items()))
    high = next(high_groups, None)
    low = next(low_groups, None)
    gain = 0
    while high is not None and low is not None:
        (source_population, source_energy), source_count = high
        (target_energy, target_population), target_count = low
        assert source_energy > target_energy
        pairs = min(source_count, target_count)
        if source_population > target_population:
            gain += pairs * (source_population - target_population) * (source_energy - target_energy)
        high = (high[0], source_count - pairs) if source_count > pairs else next(high_groups, None)
        low = (low[0], target_count - pairs) if target_count > pairs else next(low_groups, None)

    denominator = P_DEN ** n
    assert initial == n * denominator
    return Fraction(gain, denominator)


def fraction_from_record(record):
    return Fraction(int(record["numerator"]), int(record["denominator"]))


def check_twirled_matrices():
    """Check exact mechanism and distance on full three-qutrit matrices."""
    words = list(product(range(3), repeat=3))
    indices = {word: i for i, word in enumerate(words)}
    dimension = len(words)
    eye = np.eye(dimension)
    state = np.array([prod(P_NUM[j] / P_DEN for j in word) for word in words])
    energy = np.array([sum(ENERGIES[j] for j in word) for word in words])
    actions = [np.array([indices[tuple(word[j] for j in perm)] for word in words])
               for perm in permutations(range(3))]

    # This pair has both larger population and larger energy in its first vector.
    endpoints = [indices[(0, 0, 2)], indices[(0, 1, 1)]]
    order = list(range(dimension))
    order[endpoints[0]], order[endpoints[1]] = order[endpoints[1]], order[endpoints[0]]
    swap = eye[order]
    symmetric = np.diag(np.exp(0.17j * energy))
    full_swap_work = np.dot(energy, state - state[order])
    charges = (0.0, 0.03, 0.5, 1.0, sqrt(2.0))
    for radius in charges:
        theta = 2 * asin(radius / 2)
        multiplier = radius ** 2 * (1 - radius ** 2 / 4)
        unitary = (cos(theta) * eye + 1j * sin(theta) * swap) @ symmetric
        averaged = sum(unitary[np.ix_(action, action)] for action in actions) / len(actions)
        residual = unitary - averaged
        defect = eye - averaged.conj().T @ averaged
        residual_square = residual.conj().T @ residual
        averaged_square = sum(residual_square[np.ix_(action, action)] for action in actions) / len(actions)
        assert np.allclose(defect, averaged_square, atol=2e-14)
        assert np.linalg.eigvalsh(defect).min() >= -2e-14
        assert np.linalg.eigvalsh(defect).max() <= multiplier + 2e-14
        assert abs(np.linalg.norm(unitary - symmetric, ord=2) - radius) < 2e-14
        energy_after = np.dot(energy, abs(unitary) ** 2 @ state)
        split_energy = np.dot(energy, (abs(averaged) ** 2 + abs(residual) ** 2) @ state)
        assert abs(energy_after - split_energy) < 2e-14
        assert abs(np.dot(energy, state) - energy_after - multiplier * full_swap_work) < 2e-14


def main():
    beta, density = thermal_work_density()
    assert abs(beta - 0.329924173112609) < 2e-14
    assert abs(density - 0.121139103193076) < 2e-14
    check_twirled_matrices()
    print("PASS: direct twirl, polar defect, distance and partial-swap energy identities.")
    print(f"Entropy-matched Gibbs beta={beta:.12f}, work-density coefficient={density:.12f}.")
    fixed_radius_factor = Fraction(15, 64)  # f(1/2)
    print("copies   collective work   full-swap gain   attained work at radius 1/2")
    for n in (6, 12, 20, 40, 60):
        symmetric = fraction_from_record(schur_exact(n)["work"])
        unrestricted = fraction_from_record(unrestricted_and_classical_exact(n)["unrestricted_work"])
        full_swap_gain = finite_partial_swap(n)
        assert 0 <= full_swap_gain <= unrestricted - symmetric
        if n >= 20:
            assert full_swap_gain > 0
        attained_work = symmetric + fixed_radius_factor * full_swap_gain
        print(f"{n:6d}   {float(symmetric):15.9f}   {float(full_swap_gain):14.9f}   "
              f"{float(attained_work):25.9f}")
    print("PASS: exact finite partial-swap gains fit the unrestricted energy ceiling.")


if __name__ == "__main__":
    main()
