"""Direct checks of the stronger block bound and stability via integer arithmetic."""
from argparse import ArgumentParser
from itertools import product
from math import lcm
from random import Random

from examples import maximal, variation


def has_noncontact_peak(x, g, scale):
    """Test each maximal plateau for contact anywhere along it."""
    start = 0
    for end in range(1, len(g)+1):
        if end < len(g) and g[end] == g[start]:
            continue
        if ((start or end < len(g))
                and (not start or g[start-1] < g[start])
                and (end == len(g) or g[end] < g[start])
                and scale*max(x[start:end]) < g[start]):
            return True
        start = end
    return False


def check(f, scale):
    n = len(f)
    g = maximal(f, scale)
    x = tuple(map(abs, f))
    low = min(x)
    T = sum(min(a, b)-low for a,b in zip(x, x[1:]) if a != b)
    crossing = has_noncontact_peak(x, g, scale)
    vg, vx, vf = variation(g), variation(x), variation(f)
    if crossing and n*(n+1)*vg > (n*n-4)*(vx+2*T)*scale:
        raise AssertionError(('noncontact inequality', f))

    # d is the deficit in units of 1/(scale*n). A strict inequality
    # below the threshold forces an endpoint extremizer up to small error.
    d = (n-1)*vf*scale-n*vg
    small = (n-1)*d < vf*scale
    applicable = n <= 18 or (n-1)*(n+2)*T <= vx
    if applicable and small:
        high = max(x)
        if x[0] != high:
            f = f[::-1]
        if abs(f[0]) != high:
            raise AssertionError(('no endpoint maximizer', f))
        if f[0] < 0:
            f = tuple(-a for a in f)
        residual = (0,) + tuple(a-low for a in f[1:])
        if variation(residual)*scale > 2*d:
            raise AssertionError(('stability bound', f))
    return int(crossing), int(applicable and small and d > 0)


def run(limit, trials):
    counts = [0, 0, 0]

    def test(f, scale):
        extra, strict = check(f, scale)
        counts[0] += 1
        counts[1] += extra
        counts[2] += strict

    for n in range(2, limit+1):
        scale = lcm(*range(1,n+1))
        for f in product((-1,0,1,2), repeat=n):
            test(f, scale)
    print(f"Signed inputs through length {limit}: {counts[0]}   PASS")

    rng = Random(20261220)
    for i in range(trials):
        n = rng.randrange(7, 81)
        scale = lcm(*range(1,n+1))
        # Alternate between small perturbations of equality and sparse data.
        if i % 2:
            base = rng.randrange(8)
            f = [base + 100*n**3] + [base]*(n-1)
            f[rng.randrange(1,n)] += rng.randrange(1, 10)
            if rng.randrange(2):
                f.reverse()
            if rng.randrange(2):
                f = [-a for a in f]
        else:
            f = [rng.randrange(-10,11) if rng.randrange(4)==0 else 0 for _ in range(n)]
        test(f, scale)
    print(f"Seeded inputs of lengths 7 to 80: {trials}   PASS")
    print(f"Inputs with a noncontact peak: {counts[1]}")
    print(f"Stability checks with strictly positive deficit: {counts[2]}")

    for n in range(3, 101):
        scale = lcm(*range(1, n+1))
        high = (n-1)*(n+2)
        f = (high, 1) + (0,)*(n-2)
        q = (high,) + (0,)*(n-1)
        d = (n-1)*variation(f)*scale - n*variation(maximal(f, scale))
        error = variation(tuple(a-b for a,b in zip(f, q)))
        if d != scale or (n-1)*d >= variation(f)*scale or error*scale != 2*d:
            raise AssertionError(('sharp stability example', n))
    print("Sharp stability example for lengths 3 to 100: PASS")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=8)
    parser.add_argument('--trials', type=int, default=4000)
    args = parser.parse_args()
    if args.limit < 2 or args.trials < 0:
        parser.error("expected limit >= 2 and trials >= 0")
    run(args.limit, args.trials)
