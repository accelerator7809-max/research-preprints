"""Direct checks on bounded alphabets, independent of the certificate programs.

For each length, multiply every output and estimate by lcm(1, ..., n).
This is a regression test for the formulas and is not a proof for real data.
"""
from fractions import Fraction
from itertools import product
from math import lcm
import argparse


def variation(values):
    return sum(abs(a-b) for a,b in zip(values, values[1:]))


def maximal(x, scale):
    n = len(x)
    sums = [0]
    for t in x:
        sums.append(sums[-1]+abs(t))
    result = []
    for i in range(n):
        averages = []
        for r in range(max(i, n-1-i)+1):
            lo, hi = max(0,i-r), min(n,i+r+1)
            averages.append((sums[hi]-sums[lo]) * (scale//(hi-lo)))
        result.append(max(averages))
    return result


def block_bound(x, scale):
    n = len(x)
    low = min(x)
    first = 0
    bound = 0
    for end in range(1,n+1):
        if end < n and x[end] == x[first]:
            continue
        width = end-first
        cost = 2*scale-width*(scale//end+scale//(n-first))
        bound += (x[first]-low)*cost
        first = end
    return bound


def peak_count(g):
    slopes = [a < b for a,b in zip(g, g[1:]) if a != b]
    if not slopes:
        return 0
    return int(not slopes[0]) + int(slopes[-1]) + sum(
        a and not b for a,b in zip(slopes, slopes[1:]))


def extremizer(x):
    return ((x[0] > x[1] and min(x[1:]) == max(x[1:]))
            or (x[-1] > x[-2] and min(x[:-1]) == max(x[:-1])))


def check_alphabet(limit):
    total = 0
    for n in range(2, limit+1):
        scale = lcm(*range(1,n+1))
        for x in product(range(3), repeat=n):
            total += 1
            g = maximal(x,scale)
            v, w = variation(g), variation(x)*scale
            if v > block_bound(x,scale):
                raise AssertionError(("block bound", x))
            if peak_count(g) >= 2 and (n-1)*v > (n-2)*w:
                raise AssertionError(("multiple peaks", x))
            if n*v > (n-1)*w:
                raise AssertionError(("sharp constant", x))
            if w and (n*v == (n-1)*w) != extremizer(x):
                raise AssertionError(("equality case", x))
    print(f"All ternary inputs of lengths 2 to {limit}: {total}   PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if args.limit < 2:
        parser.error("expected a limit of at least 2")
    x = (0,1,0,0,0,1,0)
    scale = lcm(*range(1, len(x)+1))
    g = maximal(x, scale)
    print("Input:", x)
    print("Output:", ", ".join(str(Fraction(t, scale)) for t in g))
    print("Output variation:", Fraction(variation(g),scale))
    print("Block bound:", Fraction(block_bound(x,scale),scale))
    check_alphabet(args.limit)
