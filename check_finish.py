"""Arithmetic and small-set tests for Sections 4-6. Python 3.10+."""
from fractions import Fraction as Q
from itertools import product, combinations


def check(ok, claim):
    if not ok:
        raise ArithmeticError(claim)


def coefficients():
    # Normalize z=1. The endpoint s=0 is included as a relaxation.
    # All expressions compared below are affine for each trimming case.
    count = 0
    for trim in (False, True):
        for s, a, cost in product((0, Q(1, 3)), (0, 22) if not trim else (0,), (31, 179)):
            delta = 1 - 3*s
            alpha = (1 + trim)*delta
            c = a + s + (1 + 2*trim)*delta
            var = delta + Q("3.03")*s + Q("4.03")*alpha
            check(var <= Q("9.1"), "exterior second moment")
            # Sum the three regions in the recovery of L0, deduct s.
            loss_l = 2*(c+delta) + 2*a + s + 4*delta + var - s
            check(loss_l <= 4*a + Q("5.03")*s +
                  (Q("21.06") if trim else Q("13.03"))*delta, "L0 recovery")
            loss_t = a + s + (4 if trim else 2)*delta
            # Suppress j on both sides.
            loss = loss_t + loss_l + delta
            check(loss + c + delta <= 6*a + 31, "completed target")
            check(loss + a + delta + cost/100 <= 6*a + 31, "non-high entry")
            check(2*a + 2*s + 11*delta <= 6*a + 31 - 12, "high entry")
            for n in range(3):
                extra = 2*s + 3*delta + Q(17,2)*n*delta + 2*delta - 12*n
                check(extra <= 10, "comparison including oversized pairs")
            check(s + 6*delta <= 10, "exceptional low neighbour")
            count += 1
    print("Endpoint checks for split costs and pair comparison", count)


def all_traces(t):
    # Test the correction for extra points of D in X outside W.
    # Permute within X to take W to be its first a points. Only the
    # exterior triple size matters, so no exterior masks are necessary.
    a = t//3
    W = (1 << a)-1
    trials = 0
    negative = False
    for triple_x in range(0, 1 << t, 1 << a):
        w = triple_x.bit_count()
        for v in range(a-w+1):
            omissions = triple_x | ((1 << (a-v-w))-1)
            check(omissions.bit_count()+2*a+v == 3*a <= t, "budget")
            check(triple_x & ~omissions == 0, "triple avoided")
            check((W & ~omissions).bit_count() == w+v, "uncovered part of W")
            check(w - (w+v) + 2*v >= 0, "excess accounting")
            if triple_x and triple_x & ~W:
                negative = True  # Omitting W, J, N alone can miss this triple.
            trials += 1
    check(negative, "negative control for triple in X")
    return trials


def final_count():
    # Uniform estimates, using z=1 for the ratios and 1/z <= 1 on rounding.
    t = 5500
    check(Q("3.03")*Q("5.001")/t < Q(".054")**2, "exterior overlap")
    check(Q("13.1")/55 + Q(".054")/Q(".08") < 1, "simultaneous choice")
    check(Q(".08") + Q(56,t) <= Q(".1"), "triple count")
    check(Q(t,3)-1-Q(t,10) > max(56, 5*250), "exchange sizes")
    check(3*420+55+1+10+(198-62)+2*99+(99-31) == 1728 < Q(t,3)-1,
          "final contradiction")
    check(27501*40000 - 5500*200001 == 34500, "comparison on the progression")
    trials = 0
    for n in range(3, 101):
        for x, y in combinations(range(n+2), 2):
            y -= 1
            b = min(n//2, n-y)
            check(x <= b or b == n-y, "fourth edge including odd t")
            trials += 1
    print("Fourth-edge integer profiles", trials)
    print("Triple-omission profiles", sum(all_traces(n) for n in range(3, 19)))
    print("At r = 27501 k - 2, the new bound saves ceil(34500 k / 200001).")
    print("Final contradiction: floor(t/3) > 1728 z.")


if __name__ == "__main__":
    coefficients()
    final_count()
