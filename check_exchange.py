"""Finite checks for the exchange argument in Erdős problem 616.

Run with Python 3.10 or later. No dependencies or data files are needed.
These are local tests of the proof. They do not enumerate hypergraphs
or establish the theorem. Cardinalities here are unnormalized integers.
"""
from itertools import product


def require(condition):
    if not condition:
        raise AssertionError("exchange check failed")


def bits(t):
    return (1 << t) - 1


def size(x):
    return x.bit_count()


def meet(row, other):
    return sum(size(x & y) for x, y in zip(row, other))


def row_checks():
    # Each tuple contains independent masks on X, Y, Z and the exterior.
    # Relabel within each unit to put the nested sets I <= I' and the
    # two single test sets J, N in initial segments.
    checked = 0
    for t in range(1, 5):
        unit = bits(t)
        choices = [(d, e) for d, e in product(range(1 << t), repeat=2)
                   if size(d) == size(e)]
        for q in range(1, t // 2 + 1):
            for p in range(1, q + 1):
                i, j, ip, n = bits(p), bits(p), bits(q), bits(q)
                for (dz, ez), (dy, ey) in product(choices, repeat=2):
                    s = (unit ^ i, j, unit ^ dz, ez)
                    sc = (i, unit ^ j, unit ^ dz, ez)
                    r = (ip, unit ^ dy, unit ^ n, ey)
                    rc = (unit ^ ip, unit ^ dy, n, ey)
                    gap = size(j & dy) - size(n & dz)
                    e = size(ez & ey)
                    require(t - meet(s, r) == gap + size(dz) - e)
                    require(t - meet(sc, rc) == -gap + size(dy) - e - (q-p))
                    require(t - meet(s, (0, unit, unit, 0)) == size(dz) - p)
                    if p == q:
                        eta = max(0, t - meet(s, r), t - meet(sc, rc))
                        require(abs(gap) <= eta)
                        require(abs(size(dz) - size(dy)) <= 2 * eta)
                    checked += 1
    # Negative control. Dropping I <= I' gives an extra hit in X.
    require(meet((2, 1, 3, 0), (2, 2, 2, 1)) == 2)
    require(size(1 & 1) - size(1 & 0) > 0)  # putative deficit at eta = 0
    return checked


def adjacent_checks():
    checked = 0
    for t in range(2, 8):
        a = t // 2
        subsets = range(1 << t)
        tests = [j for j in subsets if size(j) == a]
        profiles = set()
        for d, f in product(subsets, repeat=2):
            # Maximize the sum of hits by taking the intersection first.
            best = max(size(j & d) + size(j & f) for j in tests)
            overlap, union = size(d & f), size(d | f)
            require(best == min(a, overlap) + min(a, union))
            for j in tests:
                v, w = size(j & d), size(j & f)
                if v + w == best:
                    profiles.add((size(d), size(f), overlap, union, v, w))

        # A third missing set has size x. Its hits n,m on the two
        # arguments satisfy n+m <= x+u, where u is their overlap.
        # Minimize n,m using the two cross comparisons separately.
        # Allow exterior overlap as large as min(x,d) and min(x,f).
        for d, f, overlap, union, v, w in sorted(profiles):
            for eta, x in product(range(3), range(t + 1)):
                n = max(0, v + max(0, x-d) - eta, x+a-t)
                m = max(0, w + max(0, x-f) - eta, x+a-t)
                if n > min(x, a, v+eta-max(0, d-x)):
                    continue
                if m > min(x, a, w+eta-max(0, f-x)):
                    continue
                for u in range(max(0, n+m-x), a+1):
                    require(v+w <= 2*eta + u + min(x, d, f, d+f-x))
                    if u == 0:
                        if union <= a:
                            require(max(d, f) <= 2*eta)
                        else:
                            require(min(d, f) >= a-2*eta)
                    if overlap <= a <= union:
                        require(2*overlap <= 4*eta + 2*u + d + f - 2*a)
                    checked += 1
    return checked


def diagonal_checks():
    # A nested exchange of size p inside the common arguments and
    # the common missing set gives p-eta hits on EACH of N1,N2.
    # Enumerate the smaller missing set D inside Z. Relabel the two
    # disjoint a-subsets N1,N2 as consecutive blocks.
    checked = 0
    for t in range(2, 13):
        a = t // 2
        n1, n2 = bits(a), bits(a) << a
        for eta in range(3):
            b = 3*eta + 1
            for p in range(1, min(a, b) + 1):
                for d in range(1 << t):
                    if size(d) > p + eta:
                        continue
                    if min(size(d & n1), size(d & n2)) >= p - eta:
                        require(p <= 3*eta and p < b)
                        checked += 1
    # With t=8, eta=1 and p=3, a set of size 4 hits each block twice.
    # Thus the relaxed local test alone cannot give p <= 2 eta.
    d = 0b00110011
    require(size(d) == 4 and size(d & 15) == size(d & 240) == 2)
    # Without disjointness the same test can even pass at p=b=4.
    require(min(size(15 & n) for n in (15, 23)) >= 4 - 1)
    return checked


ROWS = ((0, 1), (2, 3))
COLUMNS = ((0, 2), (1, 3))
DIAGONALS = ((0, 3), (1, 2))


def grid_check(grid, a, eta):
    b = 3*eta + 1
    d = list(map(size, grid))
    union = size(grid[0] | grid[1] | grid[2] | grid[3])
    hits = {(i, j): size(grid[i] & grid[j])
            for i, j in ROWS + COLUMNS + DIAGONALS}
    require(union >= sum(d) - sum(hits.values()))
    if any(hits[p] > 3*eta for p in DIAGONALS):
        return False
    for u, pairs in ((0, ROWS), (b, COLUMNS)):
        for i, j in pairs:
            if 2*hits[i, j] > 4*eta + 2*u + d[i] + d[j] - 2*a:
                return False
    require(sum(hits[p] for p in ROWS + COLUMNS) <= sum(d) - 4*a + 8*eta + 2*b)
    require(union >= 4*a - 20*eta - 2)
    return True


def cancellation_checks():
    # Check every grid on up to four points, including triple and
    # quadruple overlaps. Then build tight grids at the larger scales.
    checked = 0
    for t in range(2, 5):
        for grid in product(range(1 << t), repeat=4):
            checked += grid_check(grid, t // 2, 0)
    require(checked > 0)
    for eta in (1, 2, 5, 250):
        # Negative control for replacing the strict threshold by >=.
        # Use a disjoint pool for each of the six pair intersections.
        t = 20*eta + 2
        grid = [0] * 4
        start = 0
        for pairs, k in ((ROWS, 2*eta), (COLUMNS, 5*eta+1), (DIAGONALS, 3*eta)):
            for i, j in pairs:
                grid[i] |= bits(k) << start
                grid[j] |= bits(k) << start
                start += k
        require(start == t == 4*(t//2) - 20*eta - 2)
        require(all(size(x) == t//2 for x in grid))
        require(grid_check(grid, t//2, eta))
    return checked


def threshold_checks():
    checked = 0
    for z, slack in product(range(1, 101), range(101)):
        t, eta = 5500*z + slack, 250*z
        a, b = t // 2, 3*eta + 1
        require(0 < b <= a and a > 6*eta)
        require(min(2*a, 2*(a-2*eta)) > a + 3*eta + b)
        require(4*a - 20*eta - 2 > t)
        checked += 1
    return checked


if __name__ == "__main__":
    print("Nested row comparisons", row_checks())
    print("Admissible adjacent profiles with parameters", adjacent_checks())
    print("Admissible diagonal profiles with parameters", diagonal_checks())
    print("Small grids passing the overlap tests", cancellation_checks())
    print("Threshold samples", threshold_checks())
    print("All local checks and negative controls passed.")
