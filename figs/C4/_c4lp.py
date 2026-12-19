"""C4, helpers shared by the figure programs of Chapter 5: a Python copy of the tableau simplex method of
examples/C4/simplex in exact rational arithmetic, with Dantzig's rule and Bland's rule, the two-phase method, the
dual prices of a basis, and the Klee-Minty problems."""

from fractions import Fraction as Fr


class Tableau:
    """The simplex tableau of "minimize c x subject to A x = b, x >= 0" for a feasible basis (as Tableau in Go).

    T holds the rows of B^-1 [A | b] and R the row of reduced costs, with -c_B B^-1 b in its last place."""

    def __init__(self, A, b, c, basis):
        self.m, self.n = len(A), len(A[0])
        self.T = [[Fr(v) for v in row] + [Fr(b[i])] for i, row in enumerate(A)]
        self.R = [Fr(v) for v in c] + [Fr(0)]
        self.basis = list(basis)
        for i, j in enumerate(self.basis):
            self.pivot(i, j, record=False)
        self.pivots = 0

    def value(self):
        return -self.R[self.n]

    def point(self):
        x = [Fr(0)] * self.n
        for i, j in enumerate(self.basis):
            x[j] = self.T[i][self.n]
        return x

    def pivot(self, r, s, record=True):
        p = self.T[r][s]
        self.T[r] = [v / p for v in self.T[r]]
        for i in range(self.m):
            if i != r and self.T[i][s] != 0:
                f = self.T[i][s]
                self.T[i] = [a - f * b for a, b in zip(self.T[i], self.T[r])]
        if self.R[s] != 0:
            f = self.R[s]
            self.R = [a - f * b for a, b in zip(self.R, self.T[r])]
        self.basis[r] = s
        if record:
            self.pivots += 1

    def entering(self, rule):
        """The entering column: the most negative reduced cost (Dantzig) or the first negative one (Bland)."""
        cand = [j for j in range(self.n) if self.R[j] < 0]
        if not cand:
            return None
        if rule == "bland":
            return cand[0]
        return min(cand, key=lambda j: (self.R[j], j))

    def leaving(self, s):
        """The row of the ratio test; ties go to the basic variable of smallest index. None when unbounded."""
        rows = [i for i in range(self.m) if self.T[i][s] > 0]
        if not rows:
            return None
        return min(rows, key=lambda i: (self.T[i][self.n] / self.T[i][s], self.basis[i]))

    def solve(self, rule="dantzig", limit=10_000, path=None):
        """Pivot until optimal or unbounded. Returns "optimal", "unbounded" or "limit"."""
        while self.pivots < limit:
            if path is not None:
                path.append((tuple(self.basis), self.point(), self.value()))
            s = self.entering(rule)
            if s is None:
                return "optimal"
            r = self.leaving(s)
            if r is None:
                return "unbounded"
            self.pivot(r, s)
        return "limit"


def solve_square(M, r):
    """The solution of M x = r over the rationals (M square and invertible)."""
    n = len(M)
    G = [[Fr(v) for v in row] + [Fr(r[i])] for i, row in enumerate(M)]
    for c in range(n):
        p = next(i for i in range(c, n) if G[i][c] != 0)
        G[c], G[p] = G[p], G[c]
        G[c] = [v / G[c][c] for v in G[c]]
        for i in range(n):
            if i != c and G[i][c] != 0:
                f = G[i][c]
                G[i] = [a - f * b for a, b in zip(G[i], G[c])]
    return [G[i][n] for i in range(n)]


def prices(A, c, basis):
    """The dual prices y with B^T y = c_B, for the basis columns of A."""
    m = len(A)
    BT = [[A[i][j] for i in range(m)] for j in basis]
    return solve_square(BT, [c[j] for j in basis])


def two_phase(A, b, c, rule="dantzig", path1=None, path2=None):
    """The two-phase method (as TwoPhase in Go). Returns (status, tableau, pivots of phase one)."""
    m, n = len(A), len(A[0])
    A = [list(row) if b[i] >= 0 else [-v for v in row] for i, row in enumerate(A)]
    b = [abs(v) for v in b]
    aux = [row + [1 if k == i else 0 for k in range(m)] for i, row in enumerate(A)]
    t = Tableau(aux, b, [0] * n + [1] * m, range(n, n + m))
    t.solve(rule, path=path1)
    if t.value() > 0:
        return "infeasible", t, t.pivots
    p1 = t.pivots
    keep = []
    for i in range(m):
        if t.basis[i] >= n:
            j = next((j for j in range(n) if t.T[i][j] != 0), None)
            if j is None:
                continue
            t.pivot(i, j, record=False)
        keep.append(i)
    rows = [t.T[i][:n] for i in keep]
    rhs = [t.T[i][n + m] for i in keep]
    t2 = Tableau(rows, rhs, c, [t.basis[i] for i in keep])
    status = t2.solve(rule, path=path2)
    return status, t2, p1


def klee_minty(n):
    """The Klee-Minty problem in standard form: minimize -sum 10^(n-j) x_j subject to
    2 sum_{j<i} 10^(i-j) x_j + x_i + s_i = 100^(i-1), x, s >= 0, with the slack basis."""
    A, b = [], []
    for i in range(n):
        row = [2 * 10 ** (i - j) for j in range(i)] + [1] + [0] * (n - i - 1)
        row += [1 if k == i else 0 for k in range(n)]
        A.append(row)
        b.append(100 ** i)
    c = [-(10 ** (n - 1 - j)) for j in range(n)] + [0] * n
    return A, b, c


BEALE_A = [[1, 0, 0, Fr(1, 4), -8, -1, 9], [0, 1, 0, Fr(1, 2), -12, Fr(-1, 2), 3], [0, 0, 1, 0, 0, 1, 0]]
BEALE_B = [0, 0, 1]
BEALE_C = [0, 0, 0, Fr(-3, 4), 20, Fr(-1, 2), 6]
