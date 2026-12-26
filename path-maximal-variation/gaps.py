"""Exact tests of the local estimates on paths and sampled step functions.

Samples on the real line only test lower bounds for total variation.
The proof in the paper works for every finite sample.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random

from examples import maximal, variation


def path_tests():
    count = 0
    for n in range(2, 10):
        scale = lcm(*range(1, n+1))
        for x in product(range(3), repeat=n):
            g = maximal(x, scale)
            for a in range(n-1):
                top, bottom = 0, g[a]
                total = 0
                for b in range(a+1, n):
                    bottom = min(bottom, g[b])
                    total += abs(g[b]-g[b-1])
                    if scale*top <= bottom:
                        count += 1
                        if (g[a]+g[b]-total)*(b-a+1) < scale*(x[a]+x[b]):
                            raise AssertionError(('local path bound', x, a, b))
                    top = max(top, x[b])
    print(f'Admissible intervals in ternary inputs of lengths 2 to 9: {count}   PASS')
    for k in range(1, 21):
        x = (20,5,0,4)*k + (20,)
        n = len(x)
        scale = lcm(*range(1, n+1))
        if (n-1)*variation(maximal(x, scale)) > (n-2)*scale*variation(x):
            raise AssertionError(('high runs', k))
    print('Repeated four-site pattern with 2 to 21 high runs: PASS')


def sampled_profile(values, left_tail, right_tail, start, stop, mesh=4):
    """On each cell [i,i+1), x has value values[i]. Outside, use two constants.

    Use integer ticks so breakpoint radii are exact. The integral is affine
    between consecutive breakpoint radii, hence a mean is monotone or constant.
    """
    n = len(values)*mesh
    prefix = [0]
    for h in values:
        for _ in range(mesh):
            prefix.append(prefix[-1]+h)

    def primitive(t):
        if t < 0:
            return t*left_tail
        if t > n:
            return prefix[n]+(t-n)*right_tail
        return prefix[t]

    def peak(t):
        best_num, best_den = left_tail+right_tail, 2
        for endpoint in range(0, n+1, mesh):
            r = abs(t-endpoint)
            if r:
                num = primitive(t+r)-primitive(t-r)
                if num*best_den > best_num*(2*r):
                    best_num, best_den = num, 2*r
        return F(best_num, best_den)

    return [peak(t) for t in range(start*mesh, stop*mesh+1)]


def remainder(rho):
    if not 0 <= rho <= 1:
        raise AssertionError(('bad ratio', rho))
    return rho**2/(1-rho) if rho <= F(1,2) else 3*rho-1


def test_gap(x, left, right, start, stop):
    g = sampled_profile(x, left, right, start, stop)
    H = max(max(x), left, right)
    inside = x[start:stop]
    q = min(g)
    if not 0 < q < H or max(inside)>q:
        return False
    m = F(sum(inside), len(inside))
    rho = (q-m)/(H-m)
    if variation(g) > g[0]+g[-1]-q*remainder(rho):
        raise AssertionError(('local real bound', x, left, right, start, stop))
    return True


def real_tests():
    count = 0
    for n in range(1, 6):
        for gap in product((0, 1, 2), repeat=n):
            for a, b in product((0, 3, 5), repeat=2):
                count += test_gap((a,)+gap+(b,), 0, 0, 1, n+1)
    print(f'Sampled local bounds with short step profiles: {count}   PASS')

    rng = Random(93017)
    for j in range(2000):
        d = rng.randrange(1, 10)
        gap = tuple(rng.randrange(1, 65) for _ in range(d))
        if j % 10 == 0:
            gap = (64,)*d
        u, v = rng.randrange(d, 2*d+1), rng.randrange(d, 2*d+1)
        left, right = rng.choice((0, 640)), rng.choice((0, 640))
        x = (640,)*u + gap + (640,)*v
        g = sampled_profile(x, left, right, u, u+d)
        q = F(640*(u+v)+sum(gap), 2*(d+max(u,v)))
        rho = (q-F(sum(gap), d))/(640-F(sum(gap), d))
        # The uniform H/10 corollary uses only d cells from each plateau.
        q0 = F(1280*d+sum(gap), 4*d)
        rho0 = (q0-F(sum(gap), d))/(640-F(sum(gap), d))
        if q0*remainder(rho0) <= 128:
            raise AssertionError(('uniform H/10 bound', x))
        # Unequal u,v can give a weaker sufficient condition than u=v=d.
        if q < q0:
            q, rho = q0, rho0
        local_cost = 1280 - g[0] - g[-1] + variation(g)
        if (min(g)<q or local_cost>1280-q*remainder(rho)
                or local_cost>variation((640,)+gap+(640,))):
            raise AssertionError(('positive-gap estimate', x, left, right))
    print('Seeded positive gaps with equal high plateaus and arbitrary outer ray types: 2000   PASS')


if __name__ == '__main__':
    path_tests()
    real_tests()
