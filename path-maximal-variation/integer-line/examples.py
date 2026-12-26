"""Evaluate constant extensions directly, including the two infinite tails."""
from fractions import Fraction
from itertools import product
from math import lcm


def variation(z):
    return sum(abs(b-a) for a, b in zip(z, z[1:]))


def full_averages(z):
    """Use the limit and radii 0 through n, with repeated endpoint values."""
    x = tuple(map(abs, z))
    n = len(x)
    scale = lcm(2, *range(1, 2*n+2, 2))
    c = (x[0]+x[-1])*(scale//2)
    g = [max(c, x[0]*scale)]
    for i in range(n):
        total = x[i]
        peak = max(c, scale*total)
        for r in range(1, n+1):
            total += x[max(0, i-r)] + x[min(n-1, i+r)]
            peak = max(peak, (scale//(2*r+1))*total)
        g.append(peak)
    g.append(max(c, x[-1]*scale))
    if g[0] > g[1] or g[-1] > g[-2]:
        raise AssertionError(('nonmonotone exterior', x))
    if variation(g)*2 > (2*variation(x)-abs(x[0]-x[-1]))*scale:
        raise AssertionError(('boundary correction', x))
    return scale, g


if __name__ == '__main__':
    count = 0
    for n in range(2, 9):
        for x in product(range(3), repeat=n):
            full_averages(x)
            count += 1
    print(f'Ternary windows of lengths 2 through 8: {count}   PASS')
    x = (1,2,7,4,1,5,2,9,1,2,6,1,4,3)
    scale, g = full_averages(x)
    print('Window including one site from each constant tail:', x)
    print('Maximal values including the limits:', ', '.join(str(Fraction(v,scale)) for v in g))
    print('Input variation:', variation(x))
    print('Output variation:', Fraction(variation(g), scale))
    print('Upper bound:', variation(x)-Fraction(abs(x[0]-x[-1]), 2))
