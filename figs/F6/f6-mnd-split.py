"""F6, Chapter 8, fig:mnd-split. A split coequalizer and its two sections, and the split coequalizer that every algebra of a monad gives.

Left: two maps f, g: A → B, a map e: B → C, and the sections s: C → B and t: B → A. The equations are
e ∘ f = e ∘ g, e ∘ s = 1, f ∘ t = 1 and g ∘ t = s ∘ e, and they make e a coequalizer of f and g. Right: for an
algebra (X, a) of a monad T, the pair μ_X, T(a) with the coequalizer a and the sections η_X and η_T(X). The program
checks the four equations for each of the 6 algebras of the maybe monad and each of the 9 algebras of the power set
monad on sets with 1, 2 or 3 points.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


class Maybe:
    def size(self, n): return n + 1
    def unit(self, n): return tuple(range(n))
    def mult(self, n): return tuple(range(n + 1)) + (n,)
    def map(self, f, m): return tuple(f) + (m,)


class Power:
    def size(self, n): return 1 << n
    def unit(self, n): return tuple(1 << x for x in range(n))

    def mult(self, n):
        return tuple(self._union(s, n) for s in range(1 << (1 << n)))

    @staticmethod
    def _union(s, n):
        u = 0
        for A in range(1 << n):
            if s >> A & 1:
                u |= A
        return u

    def map(self, f, m):
        out = []
        for s in range(1 << len(f)):
            t = 0
            for x, y in enumerate(f):
                if s >> x & 1:
                    t |= 1 << y
            out.append(t)
        return tuple(out)


def comp(g, f):
    return tuple(g[y] for y in f)


def algebras(T, n):
    t = T.size(n)
    eta, mu = T.unit(n), T.mult(n)
    fixed = {i: x for x, i in enumerate(eta)}
    free = [i for i in range(t) if i not in fixed]
    out = []
    for vals in product(range(n), repeat=len(free)):
        a = [0] * t
        for i, x in fixed.items():
            a[i] = x
        for i, x in zip(free, vals):
            a[i] = x
        a = tuple(a)
        if comp(a, mu) == comp(a, T.map(a, n)):
            out.append(a)
    return out


counts = {}
for name, T in (("maybe", Maybe()), ("power", Power())):
    counts[name] = 0
    for n in (1, 2, 3):
        t = T.size(n)
        for a in algebras(T, n):
            counts[name] += 1
            f, g, e = T.mult(n), T.map(a, n), a        # f, g: T(T(X)) → T(X) and e: T(X) → X
            s, tt = T.unit(n), T.unit(t)               # s: X → T(X) and t: T(X) → T(T(X))
            assert comp(e, f) == comp(e, g)            # e ∘ f = e ∘ g
            assert comp(e, s) == tuple(range(n))       # e ∘ s = 1
            assert comp(f, tt) == tuple(range(t))      # f ∘ t = 1
            assert comp(g, tt) == comp(s, e)           # g ∘ t = s ∘ e
assert counts == {"maybe": 6, "power": 9}

ALT = ("Left: A, B and C in a row, with two arrows f and g from A to B, an arrow e from B to C, and curved arrows s "
       "from C back to B and t from B back to A. Right: the same shape with T(T(X)), T(X) and X, the arrows mu_X and "
       "T(a), the arrow a, and the sections eta_X and eta_T(X).")


def fork(c, objs, names):
    d = Diagram(c, size="small", label_size="footnotesize")
    xs = (0.0, 1.7, 3.2)
    for k, x, tex in zip("ABC", xs, objs):
        d.obj(k, (x, 0.5), tex)
    f, g, e, s, t = names
    d.arr("A", "B", f, shift=0.09)
    d.arr("A", "B", g, shift=-0.09, side="right")
    d.arr("B", "C", e)
    d.arr("C", "B", s, bend=-0.55, color="accent", side="right")
    d.arr("B", "A", t, bend=-0.45, color="accent", side="right")


@figure("f6-mnd-split", size=(FULL, 1.5), panels=2, alt=ALT)
def split(a, b):
    fork(a, ("A", "B", "C"), ("f", "g", "e", "s", "t"))
    a.caption = "a split coequalizer"
    fork(b, (r"T(T(X))", r"T(X)", "X"), (r"\mu_X", r"T(a)", "a", r"\eta_X", r"\eta_{T(X)}"))
    b.caption = "the split coequalizer of an algebra"
