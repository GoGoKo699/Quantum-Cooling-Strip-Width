"""Exact microscopic and spectral checks for the strip construction."""

import unittest
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def labels(k, table):
    if table == 'A':
        return [()] * k + list(product(range(k), repeat=2))
    return [(i,) for i in range(k)] * (k + 1)


def weight(word, p):
    return prod((p[i] for i in word), start=F(1))


def two_site_bath(p, eta, smoothing):
    """Count full microstates directly, without using length coefficients."""
    k = len(p)
    copies = defaultdict(int)
    extra = [()] + [(i,) for i in range(k)] if smoothing else [()]
    for s0, s1 in product((-1, 1), repeat=2):
        table0 = 'A' if s0 * eta[0] == 1 else 'B'
        table1 = 'A' if s1 * eta[1] == 1 else 'B'
        for a, b, c in product(labels(k, table0), labels(k, table1), extra):
            copies[int(s0 != s1), a + b + c] += 1
    return copies


def shifted_distance(counts):
    mass = sum(counts)
    return F(sum(abs(x-y) for x, y in zip([0]+counts, counts+[0])), 2*mass)


class StripTests(unittest.TestCase):
    def test_partition_and_number_of_labels(self):
        for p in [(F(1, 3), F(2, 3)), (F(1, 6), F(1, 3), F(1, 2))]:
            k = len(p)
            for table in ('A', 'B'):
                words = labels(k, table)
                self.assertEqual(len(words), k*(k+1))
                self.assertEqual(sum(weight(x, p) for x in words), k+1)

    def test_word_multiplicity(self):
        for k in (2, 3):
            p = [F(1, k)] * k
            for eta in product((-1, 1), repeat=2):
                counts = two_site_bath(p, eta, True)
                for wall, length in product(range(2), range(6)):
                    values = {counts[wall, w] for w in product(range(k), repeat=length)}
                    self.assertEqual(len(values), 1)

    def test_chain_profile(self):
        for n in range(1, 121):
            values = [comb(n, j) for j in range(n+1)]
            self.assertEqual(shifted_distance(values), F(comb(n, n//2), 2**n))

    def test_reference_case(self):
        self.assertEqual(shifted_distance([4, 4, 13, 13, 1, 1]), F(13, 36))
        self.assertEqual(shifted_distance([0, 12, 12, 6, 6, 0]), F(12, 36))
        self.assertEqual(shifted_distance([4, 0, 13, 0, 1]), 1)
        self.assertEqual(shifted_distance([0, 12, 0, 6, 0]), 1)

    def test_full_permutation(self):
        p = [F(1, 3), F(2, 3)]
        for smoothing, delta in [(False, F(1)), (True, F(16, 45))]:
            copies = two_site_bath(p, (1, 1), smoothing)
            states = [(i, h, w, r) for (h, w), n in copies.items()
                      for r in range(n) for i in (-1, 0, 1)]
            self.assertEqual(len(states), 1296 if smoothing else 432)

            def swap(i, h, w, r):
                if i == -1:
                    if w and copies[h, w[1:]] > r:
                        return (w[0], h, w[1:], r)
                elif copies[h, (i,)+w] > r:
                    return (-1, h, (i,)+w, r)
                return (i, h, w, r)

            def boltz(i, h, w, r):
                return F(1, 4)**h * weight(w, p) * (1 if i == -1 else p[i])

            matrix = [[F(0)]*3 for _ in range(3)]
            for state in states:
                image = swap(*state)
                self.assertEqual(swap(*image), state)
                self.assertEqual(boltz(*state), boltz(*image))
                i, h, w, r = state
                matrix[i+1][image[0]+1] += boltz(-1, h, w, r)
            matrix = [[x/sum(row) for x in row] for row in matrix]
            self.assertEqual(matrix, [[delta, (1-delta)*p[0], (1-delta)*p[1]],
                                      [1-delta, delta, 0], [1-delta, 0, delta]])

    def test_common_bias_characteristic_identity(self):
        # t with cosine 3/5 and sine 4/5. Complex products use rational pairs.
        def multiply(x, y):
            a, b = x
            c, d = y
            return a*c-b*d, a*d+b*c

        def conjugate(x):
            return (x[0], -x[1])

        def mix(x, y, u):
            return tuple(((1+u)*a+(1-u)*b)/2 for a, b in zip(x, y))

        b = F(3, 5), F(4, 5)
        c, s = multiply(b, b)
        for k in range(2, 8):
            a = (k+c)/(k+1), s/(k+1)
            for u in [F(-1), F(-2, 3), F(0), F(1, 5), F(1)]:
                z = mix(multiply(a, conjugate(b)), multiply(b, conjugate(a)), u)
                self.assertEqual(z, (b[0], -F(k-1, k+1)*u*b[1]))


if __name__ == '__main__':
    unittest.main()
