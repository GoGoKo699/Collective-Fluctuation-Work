#!/usr/bin/env python3
"""Check the moment test, independent sector counts and changing partitions."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, isqrt

import numpy as np


def neg_log_bounds(x):
    """Rational enclosure of -ln x from 2 atanh((1-x)/(1+x))."""
    assert 0 < x <= 1
    z = (1 - x) / (1 + x)
    # Round the series argument outwards to keep the rational powers small.
    lo = int(z * 10**10)
    a, b = Q(lo, 10**10), Q(lo + 1, 10**10)
    count = 150

    def series(y):
        return 2 * sum(y**i / i for i in range(1, 2*count, 2))

    tail = 2*b**(2*count+1) / ((2*count+1)*(1-b*b))
    return series(a), series(b) + tail


def entropy_bounds(intervals):
    lo, hi = Q(0), Q(0)
    for a, b in intervals:
        lo += a * neg_log_bounds(b)[0]
        hi += b * neg_log_bounds(a)[1]
    return lo, hi


def prove_bracket():
    """Bracket an exact root without assuming that rounded spectra coincide."""
    g = [Q(i, 200) for i in (108, 60, 29, 3)]
    left, right = Q(43010, 100000), Q(43012, 100000)
    a = Q(46, 100)
    purity = sum(x*x for x in g)
    gl, gu = entropy_bounds([(x, x) for x in g])
    for x, sign in [(left, -1), (right, 1)]:
        total = 1-a-x
        diff2 = 2*(purity-a*a-x*x) - total*total
        scale = 10**12
        k = isqrt(int(diff2*scale**2))
        dl, du = Q(k, scale), Q(k+1, scale)
        assert dl**2 <= diff2 < du**2
        # diff2 decreases across the bracket since 2*total - 4*x < 0.
        assert Q(2, 100) < dl < du < Q(3, 100)
        assert Q(10, 100) < total < Q(12, 100)
        pl, pu = entropy_bounds([(a, a), (x, x),
                                 ((total+dl)/2, (total+du)/2),
                                 ((total-du)/2, (total-dl)/2)])
        if sign == -1:
            assert pu-gl < -Q(3, 100000)
        else:
            assert pl-gu > Q(6, 100000)
    print("PASS: rational bounds certify opposite entropy signs.")


def root(f, lo, hi):
    assert f(lo) < 0 < f(hi)
    for _ in range(55):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def entropy(q):
    return -q @ np.log(q)


def relative(p, q):
    return p @ (np.log(p) - np.log(q))


def gibbs(energies, t):
    x = np.exp(-t * (energies - energies.min()))
    return x / x.sum()


def labels(x, m):
    """Cycle traces and the symmetric group character table for m <= 3."""
    s, u = x @ x, (x**3).sum()
    if m == 1:
        return np.ones(1)
    if m == 2:
        return np.array([1+s, 1-s])/2
    assert m == 3
    return np.array([1+3*s+2*u, 1-3*s+2*u, 4*(1-u)])/6


def sectors(p, energies, m):
    """A second route via multiset orbits, without power sums."""
    for rep in range(m):
        es, weights = [], []
        for a in combinations_with_replacement(range(len(p)), m):
            k = len(set(a))
            # One symmetric vector. Alternating iff distinct. At m=3 the
            # remaining orbit dimension is twice the standard multiplicity.
            copies = (1, int(k == m), k-1)[rep]
            es.extend([sum(energies[list(a)])] * copies)
            weights.extend([p[list(a)].prod()] * copies)
        norm = sum(weights)
        yield norm * (2 if rep == 2 else 1), np.array(es), np.array(weights)/norm


def sorted_work(groups):
    """Finite optimization, with a separate sort in each tuple."""
    work = 0.0
    for row in product(*groups):
        mass = 1.
        ev, prob = np.zeros(1), np.ones(1)
        for w, e, q in row:
            mass *= w
            prob = np.multiply.outer(prob, q).ravel()
            ev = np.add.outer(ev, e).ravel()
        work += mass * (prob @ ev - np.sort(prob)[::-1] @ np.sort(ev))
    return work


def check_static():
    g = np.array([.54, .30, .145, .015])
    energies = -np.log(g)

    def fuel(x):
        total = .54-x
        gap = np.sqrt(2*(g@g-.46**2-x*x)-total**2)
        return np.array([.46, x, (total+gap)/2, (total-gap)/2])

    p = fuel(root(lambda x: entropy(fuel(x))-entropy(g), .43010, .43012))
    assert max(abs(labels(p, 2)-labels(g, 2))) < 1e-13
    assert max(abs(labels(p, 3)-labels(g, 3))) > .006
    rates = []
    for sizes in [(1,), (2,), (3,), (1, 2, 3)]:
        groups = [list(sectors(p, energies, m)) for m in sizes]
        for m, group in zip(sizes, groups):
            np.testing.assert_allclose([w for w, e, q in group], labels(p, m), atol=1e-13)
        blocks = [block for group in groups for block in group]
        t = root(lambda v: sum(w*(entropy(q)-entropy(gibbs(e, v)))
                               for w, e, q in blocks), .3, 2)
        work = sum(w*(q-gibbs(e, t)) @ e for w, e, q in blocks)
        gt = gibbs(energies, t)
        dual = sum(m*relative(p, gt)-relative(labels(p, m), labels(gt, m))
                   for m in sizes)/t
        assert abs(work-dual) < 1e-12
        assert sorted_work(groups) <= dual + 1e-12
        rates.append(work / sum(sizes))
    np.testing.assert_allclose(rates[:3], [.07744843, .07744843, .07735624],
                               atol=5e-9, rtol=0)
    # Pooling the label laws would incorrectly predict the singleton rate.
    assert rates[0] - rates[2] > 9e-5
    pairs = list(sectors(p, energies, 2))
    single = sorted_work([pairs])/2
    joint = sorted_work([pairs, pairs])/4
    assert abs(single - .012077676469) < 1e-11
    assert abs(joint - .049945268070) < 1e-11
    print("PASS: singleton, pair, triple rates", *(f"{x:.8f}" for x in rates[:3]))
    print(f"PASS: isolated pair {single:.8f} vs two interacting pairs {joint:.8f} per site.")


def check_changing():
    """Direct three-qutrit dynamics, followed by a group integral check."""
    p = np.array([.6, .25, .15])
    e = np.array([0., 1., 5.])
    axis = np.eye(9)
    diff = (axis[2] + axis[6])/np.sqrt(2) - axis[4]
    swap = np.eye(9) - np.outer(diff, diff)
    exchange = np.eye(9).reshape(3, 3, 9).swapaxes(0, 1).reshape(9, 9)
    assert np.allclose(swap @ exchange, exchange @ swap)
    u, v = np.kron(swap, np.eye(3)), np.kron(np.eye(3), swap)
    assert not np.allclose(u @ v, v @ u)
    labels3 = np.array(list(product(range(3), repeat=3)))
    energy = e[labels3].sum(axis=1)
    source = p[labels3].prod(axis=1)
    assert abs(energy @ (source - (u*u) @ source) - 33/400) < 1e-13
    prob = (v @ u)**2 * source[None, :]
    t = min(-np.diff(np.log(p))/np.diff(e))
    gain = energy[None, :] - energy[:, None]
    moment = np.sum(prob * np.exp(t * gain))
    tilted = (v @ u) * np.sqrt(source*np.exp(t*energy))[None, :]
    tilted *= np.exp(-t*energy/2)[:, None]
    assert abs((tilted**2).sum()-moment) < 1e-12
    assert np.exp(t*(prob*gain).sum()) <= moment <= (comb(10, 8)*9)**2
    assert np.all(np.diff(p*np.exp(t*e)) <= 1e-14)
    assert np.max(np.diff(p*np.exp(1.1*t*e))) > 0

    # The 24 one-qubit Clifford rotations integrate second moments.
    # Reconstruct an exchange-invariant entangling two-qubit phase.
    h = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    s = np.diag([1, 1j])
    rotations = [np.eye(2)]
    for x in rotations:
        for gate in (h, s):
            y = gate @ x
            if all(abs(np.vdot(y, z)) < 2-1e-10 for z in rotations):
                rotations.append(y)
        assert len(rotations) <= 24
    assert len(rotations) == 24
    flip = np.eye(4)[[0, 2, 1, 3]]
    plus, minus = (np.eye(4)+flip)/2, (np.eye(4)-flip)/2
    target = np.diag([1, 1, 1, -1])
    powers = np.array([np.kron(x, x) for x in rotations])
    coeff = np.array([np.vdot(r, (3*plus+minus) @ target) for r in powers])
    reconstruction = (powers * coeff[:, None, None]).mean(axis=0)
    np.testing.assert_allclose(reconstruction, target, atol=1e-13)
    assert abs(np.mean(abs(coeff)**2)-comb(5, 3)) < 1e-12
    assert np.linalg.norm((powers * abs(coeff[:, None, None])).mean(axis=0)-target) > .1
    print("PASS: overlapping pair operations, energy moment and coherent reconstruction.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the scientific assertions are checked.")
    prove_bracket()
    check_static()
    check_changing()
