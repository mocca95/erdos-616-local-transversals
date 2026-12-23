#!/usr/bin/env python3
"""Reproduce the numerical estimates through the selection of three rows.

Run with Python 3 and the standard library. All comparisons use fractions.
The inputs are the inequalities from the proof, so this checks their
numerical consequences, not the underlying combinatorial assertions.
"""

from fractions import Fraction as F


MIN_T = 5500  # t/z
EXCLUDED = 38  # maximum number of points excluded from a list, divided by z
DIAGONAL = F("3.03")
KEEP = F(".989")
ONE = F(1)
ZERO = F(0)


def certify(condition, name):
    """Keep the checks active even when Python runs with -O."""
    if not condition:
        raise ArithmeticError(name)


def check_lists():
    # Normalize z to 1. Then 3s + Delta = 1. Throughout all lists,
    # s + x <= s + 2 Delta <= 2. Lower bounds below use the smallest t.
    # Each ratio (3t + c)/(t - 38) with c >= 0 decreases in t.
    gap = MIN_T - EXCLUDED
    min_n = F(gap, 2)
    certify(min_n >= 2731, "list length")
    # For exterior second moments the diagonal correction has numerator
    # 3t + 2s - 2 (in original units). For the pair deficit, M=2t+Delta-x
    # gives r-M = 3t + 3s + x - 2. Use 3s + x <= 3s + 2 Delta <= 2.
    exterior = (3 * MIN_T + F(2, 3)) / gap
    deficit = F(3 * MIN_T + 2, gap)
    certify(max(exterior, deficit) <= DIAGONAL, "diagonal constants")
    distinct = ONE - ONE / min_n
    retained = ONE - ONE / (100 * distinct)
    certify(retained >= KEEP, "retention of ordered distinct pairs")
    certify(min_n / 100 >= 7, "enough neighbours after five exceptions")
    print(f"List length >= {min_n}, distinct probability >= {distinct}")
    print(f"Diagonal coefficients <= {exterior} and {deficit}, both <= {DIAGONAL}")
    print(f"Retention given distinct indices >= {retained} >= {KEEP}")
    return distinct


def vertices():
    # With z=1 the domain is the convex hull of a simplex and a segment.
    # At s=0 we have q=0 and x >= 0 with sum(x) <= 1/2.
    # At s=1/3 we have x=0 and 0 <= q <= 1/3.
    # An intermediate point is a mixture with weights Delta and 3s,
    # by scaling its x-vector and q separately. We allow all three x_i
    # to vary, even though a minimum pair makes one of them zero.
    origin = (ZERO,) * 3
    yield ZERO, ZERO, origin
    for i in range(3):
        yield ZERO, ZERO, tuple(F(int(i == k), 2) for k in range(3))
    for q in (ZERO, F(1, 3)):
        yield F(1, 3), q, origin


def bounds_at(s, q, x):
    """Evaluate the affine bounds at a point of the normalized domain."""
    delta = ONE - 3 * s
    total_x = sum(x)
    w = delta + q - total_x
    d = [w + 2 * xi for xi in x]
    v = [delta + xi + DIAGONAL * (s + xi) for xi in x]
    # For each ordered choice of distinct i,j, k is the third index.
    # On G_k the two-list rounding lemma bounds the loss of list i by
    # beta_ij + e_j + 1 in original units. Replace 1/z by s/z.
    single = []
    for i in range(3):
        loss = ZERO
        for j in range(3):
            if j == i:
                continue
            k = 3 - i - j
            beta = d[i] + d[j] + (v[i] + v[j]) / 2
            e_j = w + d[k] + (v[j] + v[k]) / 2
            loss += beta + e_j + s
        single.append(loss)
        certify(loss <= 8 * w + 4 + F("2.12") * s + F("10.045") * total_x,
                "one-entry estimate")

    # For M_i=2t+Delta-x_i, the sum of M_i minus the three iid mean
    # intersections is at most the first expression. Excluding equal
    # indices adds (r-M_i)/N_i per list to the weighted deficit.
    iid = 3 * delta - total_x - 6 * s + 4 * sum(d) + sum(v)
    weighted = iid + DIAGONAL * (3 * s + total_x)
    certify(weighted == 6 * delta + 12 * w + F("12.18") * s + F("14.06") * total_x,
            "sum of pair deficits")
    certify(weighted <= F("19.03") * delta + F("24.18") * s,
            "substitution of q <= s and sum(x) <= Delta/2")
    return max(single), weighted


def main():
    distinct = check_lists()
    bounds = [bounds_at(*point) for point in vertices()]
    b0, weighted = map(max, zip(*bounds))
    certify(b0 <= F("13.1"), "mean loss of one entry")
    certify(weighted <= F("19.03"), "weighted deficit")
    # Both entries have uniform marginals before retention. Trimming
    # loses at most Delta <= z. For j we allow the rounded bound 13.1.
    mean_j = (2 * F("13.1") + ONE) / KEEP
    total_a = weighted / (distinct * KEEP)
    certify(mean_j <= 28, "mean target loss")
    certify(total_a <= 20, "sum of mean row deficits")
    print(f"Checked {len(bounds)} vertices of the normalized parameter domain")
    print(f"Single-entry loss / z <= {b0} <= 13.1")
    print(f"Weighted sum of pair deficits / z <= {weighted}")
    print(f"Each retained mean j / z <= {mean_j} <= 28")
    print(f"Sum of retained mean a / z <= {total_a} <= 20")


if __name__ == "__main__":
    main()
