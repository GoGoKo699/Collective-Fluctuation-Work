#!/usr/bin/env python3
"""Exact five-copy work and simplex rank checks for the near-uniform law."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod
import sys

N = 5
D = 3
ROOTS = (10, 5, 2, 0, -2)


def exchange_minus(vector, root):
    """Apply the sum of all copy exchanges minus a scalar identity."""
    result = defaultdict(int)
    for word, value in vector.items():
        result[word] -= root * value
        for i, j in combinations(range(N), 2):
            target = list(word)
            target[i], target[j] = target[j], target[i]
            result[tuple(target)] += value
    return {w: x for w, x in result.items() if x}


def exchange_sectors(words):
    """Resolve exchange eigenspaces on the full tensor product by exact arithmetic.

    The sum of exchanges is central in the permutation algebra. Five partitions
    of five have at most three rows. Finding exactly five distinct eigenvalues
    proves that each eigenspace here coincides with one Schur sector.
    """
    sizes = Counter(tuple(sorted(w)) for w in words)
    sectors = {r: [] for r in ROOTS}
    for word, count in sizes.items():
        # Every vector in the word orbit has the same diagonal projector entry.
        for r in ROOTS:
            vector = {word: 1}
            denominator = 1
            for t in ROOTS:
                if t != r:
                    vector = exchange_minus(vector, t)
                    denominator *= r - t
            assert not exchange_minus(vector, r)  # polynomial annihilation
            rank = Fraction(count * vector.get(word, 0), denominator)
            assert rank.denominator == 1 and rank >= 0
            sectors[r].extend([word] * int(rank))
    assert [len(s) for s in sectors.values()] == [21, 96, 75, 36, 15]
    assert sum(map(len, sectors.values())) == D**N
    return sectors.values()


def work_numerator(states, p):
    # Energy levels 0,1,2. An additive shift leaves the work unchanged.
    energies = [sum(w) for w in states]
    populations = [prod(p[i] for i in w) for w in states]
    initial = sum(x * y for x, y in zip(energies, populations))
    final = sum(x * y for x, y in zip(sorted(energies), sorted(populations, reverse=True)))
    return initial - final


def interlacing_work(p):
    """Evaluate the conditional quantile sum using interlacing integer rows."""
    gain = 0
    normalization = 0
    for x in range(N + 1):
        for y in range(x + 1):
            z = N - x - y
            if not 0 <= z <= y:
                continue
            multiplicity = (factorial(N) * (x - y + 1) * (x - z + 2) * (y - z + 1)
                            // (factorial(x + 2) * factorial(y + 1) * factorial(z)))
            pairs = []
            for u in range(y, x + 1):
                for v in range(z, y + 1):
                    for w in range(v, u + 1):
                        pop = p[0]**w * p[1]**(u + v - w) * p[2]**(N - u - v)
                        energy = 2 * N - u - v - w
                        pairs.append((pop, energy))
            normalization += multiplicity * sum(p0 for p0, _ in pairs)
            # Break ties deterministically. Centering cancels separately in each sector.
            energies = sorted(e for _, e in pairs)
            offset = p[2]**N
            for (pop, energy), target in zip(sorted(pairs, reverse=True), energies):
                gain += multiplicity * (pop - offset) * (energy - target)
    assert normalization == sum(p)**N
    return gain


def check_work():
    words = list(product(range(D), repeat=N))
    sectors = exchange_sectors(words)
    # exp(h)=(q+1)/q on the strict ray a=(2,1,-3).
    rays = [((q + 1)**5, q * (q + 1)**4, q**5) for q in (1, 10, 100, 1000)]
    for p in [(1, 1, 1), (4, 2, 1), (2, 2, 1), *rays]:
        symmetric = sum(work_numerator(s, p) for s in sectors)
        unrestricted = work_numerator(words, p)
        assert symmetric == interlacing_work(p)
        assert 0 <= symmetric <= unrestricted
        if p[0] * p[2] == p[1]**2:
            assert unrestricted == 0
        if p == (32, 16, 1):
            assert (symmetric, unrestricted) == (25769984, 26294272)
        if p in rays:
            assert 0 < symmetric < unrestricted
    print("PASS: exchange projectors and interlacing agree on seven exact sources.")


def costs(weights, cutoff):
    """All costs up through the cutoff, with multiplicities."""
    axes = [range(cutoff // w + 1) for w in weights]
    result = []
    for m in product(*axes):
        value = sum(w * k for w, k in zip(weights, m))
        if value <= cutoff:
            result.append(value)
    return sorted(result)


def check_ranks():
    r, omega = (1, 5, 4), (1, 2, 1)
    # Mesh one is equivalent to general h after rescaling both cost lists.
    tilt, energy = costs(r, 40), costs(omega, 40)
    assert len(energy) >= len(tilt)
    for j, (s, e) in enumerate(zip(tilt, energy), start=1):
        for weights, value in ((r, s), (omega, e)):
            dimension = len(weights)
            volume = factorial(dimension) * j * prod(weights)
            assert value**dimension <= volume <= (value + sum(weights))**dimension
        assert e <= s  # max(omega/r) is one
    print(f"PASS: {len(tilt)} paired simplex ranks including ties.")


if __name__ == "__main__":
    if sys.flags.optimize:
        raise SystemExit("Run with assertions enabled.")
    check_work()
    check_ranks()
