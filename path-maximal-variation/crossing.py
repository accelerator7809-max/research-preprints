"""Check the single-gap lemma, including balls that cross either anchor."""
import argparse
from fractions import Fraction as F
from itertools import combinations
from random import Random


def check(A, B, y, p, z, r):
    """Integers may be translated. The ball [l,h] need not be inside [A,B]."""
    a, b = p - y, z - p
    if not (A < y < p < z < B and r > max(a, b)):
        raise ValueError("bad geometry")
    l, h = p-r, p+r
    L = h-l+1
    def ratio(d, step):
        return F(max(0, d - 2*step), d) if d > 0 else F(0)
    c, d = ratio(A-l, b), ratio(h-B, a)
    u, v = (1-c)/(1-c*d), (1-d)/(1-c*d)
    al, be = u*(L-2*a)/L, v*(L-2*b)/L
    if not (0 <= al <= 1 and 0 <= be <= 1):
        raise AssertionError("bad coefficients")
    start, end = min(l, A), max(h, B)
    # Work in units of 1/den to avoid rounding.
    den = L*u.denominator*v.denominator
    def scale(q):
        t = den*q
        if t.denominator != 1:
            raise ArithmeticError("inexact rescaling")
        return t.numerator
    mass = [0] * (end-start+1)
    for left,right,total in ((l,h,F(-1)),(l,h-2*a,al),(l+2*b,h,be),
                              (y,y,1-al),(z,z,1-be)):
        increment = scale(total/(right+1-left))
        for i in range(left,right+1):
            mass[i-start] += increment
    prefix = 0
    for k in range(start, end+2):
        lo, hi = ((-1,0) if k <= A else (0,1) if k <= y else (0,2)
                  if k <= z else (1,2) if k <= B else (2,3))
        if not lo*den <= 2*prefix <= hi*den:
            raise AssertionError((A,B,y,p,z,r,k,prefix,den))
        if k <= end:
            prefix += mass[k-start]
    if prefix != den:
        raise AssertionError("mass is not one")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=24)
    parser.add_argument("--trials", type=int, default=2000)
    opt = parser.parse_args()
    if opt.limit < 7 or opt.trials < 0:
        parser.error("expected limit >= 7 and trials >= 0")
    count = 0
    for B in range(4, opt.limit):
        for y,p,z in combinations(range(1,B),3):
            for r in range(max(p-y,z-p)+1, opt.limit+1):
                check(0,B,y,p,z,r)
                count += 1
    print(f"Local configurations (B < {opt.limit}, radius <= {opt.limit}): {count}   PASS")
    rng = Random(20261220)
    for _ in range(opt.trials):
        A,y,p,z,B = sorted(rng.sample(range(240),5))
        check(A,B,y,p,z,rng.randint(max(p-y,z-p)+1, 500))
    print(f"Seeded larger configurations: {opt.trials}   PASS")
