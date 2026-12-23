#!/usr/bin/env python3
"""Finite checks for work with closing populations. Uses only the standard library."""

from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import erf, erfc, exp, pi, prod, sqrt


def insert(word, d):
    """Rows and letter weights via ordinary weak-row RSK insertion."""
    rows = [[] for _ in range(d)]
    for letter in word:
        for row in rows:
            at = bisect_right(row, letter)
            if at == len(row):
                row.append(letter)
                break
            letter, row[at] = row[at], letter
    return tuple(map(len, rows)), tuple(word.count(j) for j in range(d))


def subset_score(word, d, i):
    """Best hit count over coordinatewise nondecreasing i-subsets."""
    values = {s: 0 for s in combinations(range(d), i)}
    for letter in word:
        values = {
            s: (letter in s) + max(v for t, v in values.items()
                                  if all(a <= b for a, b in zip(t, s)))
            for s in values
        }
    return max(values.values())


def patterns(shape):
    """Yield off-diagonal counts m_ab by branching through interlacing rows.

    Keys a,b use zero-based indices. Counts include zeros.
    """
    if len(shape) == 1:
        yield {}
        return
    b = len(shape) - 1
    choices = [range(shape[i + 1], shape[i] + 1) for i in range(b)]
    for lower in product(*choices):
        for counts in patterns(lower):
            yield {**counts, **{(a, b): shape[a] - lower[a] for a in range(b)}}


def clip(shape, k):
    gaps = [min(k, a - b) for a, b in zip(shape, shape[1:])]
    return tuple(sum(gaps[i:]) for i in range(len(shape)))


def dimension(shape):
    return prod(Fraction(shape[a] - shape[b] + b - a, b - a)
                for a, b in combinations(range(len(shape)), 2))


def occupations(shape):
    return {tuple(sorted(m.items())) for m in patterns(shape)}


def check_shapes():
    checked = 0
    for d in (3, 4):
        for row in combinations_with_replacement(range(6), d):
            shape = row[::-1]
            full = occupations(shape)
            assert len(full) == dimension(shape)
            for k in (1, 2, 3):
                mu = clip(shape, k)
                small = occupations(mu)
                assert len(small) == dimension(mu)
                bounded = {m for m in full if sum(v for _, v in m) <= k}
                assert bounded <= small <= full
                checked += 1
            if d == 4:
                # Clusters {0,1} and {2,3}. Remove exactly the cross-cluster
                # symbols and reconstruct the two remaining alphabets.
                for m in map(dict, full):
                    top = tuple(shape[a] - m[a, 2] - m[a, 3] for a in (0, 1))
                    assert 0 <= m[0, 1] <= top[0] - top[1]
                    assert 0 <= m[2, 3] <= shape[2] - shape[3]
    excitations = [sum((b - a) * v for (a, b), v in m.items())
                   for m in patterns((8, 8, 1))]
    assert sum(x <= 8 for x in excitations) == 24
    assert len(occupations(clip((8, 8, 1), 2))) == 6
    assert len(occupations((4, 2, 0))) == 27
    print(f"Clipping inclusions and dimensions passed for {checked} shape/cutoff pairs.")


def sorted_work(pairs):
    raw = sum(p * e for p, e in pairs)
    descending = sorted((p for p, _ in pairs), reverse=True)
    ascending = sorted(e for _, e in pairs)
    return raw - sum(p * e for p, e in zip(descending, ascending))


def ensemble(n, weights, energies):
    """Two independent spectrum calculations, using integer numerators."""
    d = len(weights)
    law = defaultdict(Counter)
    for word in product(range(d), repeat=n):
        shape, counts = insert(word, d)
        law[shape][counts] += 1
        for i in range(1, d):
            assert sum(shape[:i]) == subset_score(word, d, i)
    norm = sum(weights) ** n
    total = surplus = extracted = 0
    for shape, word_counts in law.items():
        # Exactly one insertion tableau has weight equal to its shape.
        multiplicity = word_counts[shape]
        spectrum = []
        branching = Counter()
        for m in patterns(shape):
            counts = list(shape)
            for (a, b), number in m.items():
                counts[a] -= number
                counts[b] += number
            branching[tuple(counts)] += multiplicity
            p = prod(w ** t for w, t in zip(weights, counts))
            e = sum(x * y for x, y in zip(energies, counts))
            floor = sum(x * y for x, y in zip(energies, shape))
            assert e - floor == sum((energies[b] - energies[a]) * t
                                    for (a, b), t in m.items())
            spectrum.append((p, e))
            total += multiplicity * p
            surplus += multiplicity * p * (e - floor)
        assert branching == word_counts
        extracted += multiplicity * sorted_work(spectrum)
    assert total == norm and 0 <= extracted <= surplus
    return Fraction(extracted, norm), Fraction(surplus, norm)


def check_ensembles():
    w, e = (4, 4, 1, 1), (0, 1, 2, 4)
    work, _ = ensemble(2, w, e)
    # Direct swap eigenspaces. Each distinct pair contributes once to each
    # eigenspace, while a repeated pair contributes only to the symmetric one.
    direct = sum(sorted_work([(w[i] * w[j], e[i] + e[j]) for i, j in pairs])
                 for pairs in (combinations_with_replacement(range(4), 2),
                               combinations(range(4), 2)))
    assert work == Fraction(direct, sum(w)**2) == Fraction(3, 100)
    assert 0 < ensemble(5, w, e)[0]
    assert 0 < ensemble(5, (3, 1, 1), (0, 1, 2))[0]
    work, surplus = ensemble(5, (1, 1, 1), (0, 1, 2))
    assert work == 0 < surplus
    print("RSK, subset paths and interlacing spectra agree. Two-copy work is 3/100.")


def check_crossover():
    """Check the reflection integral against the Gaussian Spitzer identity."""
    def phi(x):
        return exp(-x*x/2) / sqrt(2*pi)

    def tail(x):
        return erfc(x/sqrt(2)) / 2

    for a in (0, 0.1, 1, 3, 10):
        normalized = (phi(a) - a * tail(a) + erf(a/sqrt(2)) / (2*a)
                      if a else sqrt(2/pi))
        # Composite Simpson quadrature after t = u^2 removes the singularity.
        steps = 4096
        reference = sum((1 if j in (0, steps) else 4 if j % 2 else 2)
                        * (phi(a*j/steps) - a*j/steps * tail(a*j/steps))
                        for j in range(steps+1)) * 2 / (3*steps)
        assert abs(normalized - reference) < 1e-12
    assert abs(2/sqrt(5*pi) - 0.504626504404) < 1e-12
    print("Isolated-pair crossover checks passed, including the tied qutrit.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization to enable checks.")
    check_shapes()
    check_ensembles()
    check_crossover()
