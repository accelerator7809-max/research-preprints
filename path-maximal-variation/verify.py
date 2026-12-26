"""Rebuild the proof's measures and check every cut with exact fractions.

Only the Python standard library is needed. The tests check the formulas on
finite families. The proof in the manuscript works for arbitrary length.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import argparse


def require(ok, message):
    if not ok:
        raise ValueError(message)


def correction(radius, near, far, tau):
    """Return (mass, radius) of the inner ball at a valley."""
    t = radius - near
    if t <= 0:
        return F(0), 0
    density = max(F(0), F(1, 2 * radius + 1) - tau * (far - 1) / t)
    return (2 * t + 1) * density, t


def check(n, peaks, valleys, radii):
    """Check one geometric configuration. Coordinates run from 0 to n-1."""
    m = len(peaks)
    require(m >= 2 and len(valleys) == m - 1 and len(radii) == m, "shape")
    require(0 <= peaks[0] < peaks[-1] < n and radii[0] == radii[-1] == 0, "ends")
    tau = F(1, n - 1)
    diff = [F(0)] * n
    budget = Counter()

    def add(center, radius, weight, sign):
        require(weight >= 0 and radius >= 0, "negative coefficient or radius")
        if sign < 0:
            budget[center] += weight
        start = max(0, center - radius)
        stop = min(n, center + radius + 1)
        density = sign * weight / (stop - start)
        for i in range(start, stop):
            diff[i] += density

    for p, r in zip(peaks, radii):
        add(p, r, F(1), 1)
    left, right = peaks[0], peaks[-1]
    left_leak = right_leak = F(0)
    for i, v in enumerate(valleys):
        p, q = peaks[i:i+2]
        a, b = v - p, q - v
        require(a > 0 and b > 0 and max(radii[i:i+2]) < a+b, "interlacing")
        cover_radius = max(v - left, right - v)
        low = max(0, v - cover_radius)
        high = min(n - 1, v + cover_radius)
        wide = (a+b) * tau
        add(v, cover_radius, wide, -1)
        left_leak += wide * (left - low) / (high - low + 1)
        right_leak += wide * (high - right) / (high - low + 1)
        mass1, inner1 = correction(radii[i], a, b, tau)
        mass2, inner2 = correction(radii[i+1], b, a, tau)
        add(v, inner1, mass1, -1)
        add(v, inner2, mass2, -1)
        add(v, 0, 1 - wide - mass1 - mass2, -1)
        require(budget[v] == 1, "valley mass")
    for center, size, leak in ((0, right+1, left_leak), (n-1, n-left, right_leak)):
        mass = (tau / 2 + leak) * size / (right - left + 1)
        add(center, size-1, mass, -1)
        add(center, 0, F(1, 2)-mass, -1)
        require(budget[center] == F(1, 2), "endpoint mass")
    prefix = F(0)
    for k, x in enumerate(diff, 1):
        prefix += x
        require(abs(prefix) <= (1 - tau) / 2,
                (n, peaks, valleys, radii, k, prefix))
    require(prefix == 0, "unbalanced")


def configurations(n):
    for m in range(2, (n+1)//2 + 1):
        for turns in combinations(range(n), 2*m-1):
            p, v = turns[::2], turns[1::2]
            limits = [min(p[i] - p[i-1], p[i+1] - p[i]) for i in range(1, m-1)]
            for mid in product(*(range(r) for r in limits)):
                yield p, v, (0,) + mid + (0,)


def run(limit, trials):
    total = 0
    for n in range(3, limit+1):
        count = 0
        for p, v, r in configurations(n):
            check(n, p, v, r)
            count += 1
        print(f"n={n:2d}   {count:7d} configurations   PASS", flush=True)
        total += count
    print(f"Exhaustive total: {total}")
    rng = Random(20261220)
    for i in range(trials):
        m = rng.randint(2, 14)
        n = rng.randint(3*m, 200)
        choices = sorted(rng.sample(range(n-m+1), m))
        p = tuple(x+j for j, x in enumerate(choices))
        v = tuple(rng.randrange(a+1,b) for a,b in zip(p,p[1:]))
        limits = [min(b-a,c-b) for a,b,c in zip(p,p[1:],p[2:])]
        r = (0,) + tuple(d-1 if i%2 else rng.randrange(d) for d in limits) + (0,)
        check(n,p,v,r)
    print(f"Seeded larger configurations: {trials}   PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--trials", type=int, default=500)
    opt = parser.parse_args()
    require(opt.limit >= 3 and opt.trials >= 0, "expected limit >= 3 and trials >= 0")
    run(opt.limit, opt.trials)
