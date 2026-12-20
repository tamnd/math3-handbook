"""F7, Chapter 8, fig:indt-families. Vec α n as a family of types over ℕ.

DECL is the declaration of Vec in examples/F7/indt. The program reads the index that each constructor gives (0 for
nil, n + 1 for cons from an argument at n), and enumerates the vectors of Bool of each length by the constructors,
to label each type with its number of values (2 to the n). It draws the numbers 0 to 3 on a line, the type Vec α n
above each number, nil arriving at Vec α 0, and cons a from each type to the next.
"""

import re

from mhb.figlib import FULL, figure

DECL = ("inductive Vec (α : Type) : Nat → Type | nil : Vec α 0 | cons : (a : α) → {n : Nat} → (v : Vec α n) → "
        "Vec α (n + 1)")
CTORS = dict(re.findall(r"\| (\w+) : ([^|]+)", DECL))
assert CTORS["nil"].strip().endswith("Vec α 0")
assert CTORS["cons"].strip().endswith("Vec α (n + 1)") and "(v : Vec α n)" in CTORS["cons"]


def vectors(n, alpha=(False, True)):
    """The values of Vec alpha n, built by nil and cons."""
    vs = [()]
    for _ in range(n):
        vs = [(a,) + v for a in alpha for v in vs]
    return vs


N = 4
COUNTS = [len(vectors(n)) for n in range(N)]
assert COUNTS == [1, 2, 4, 8]

H = 1.55
ALT = ("A number line with 0, 1, 2 and 3. Above each number n, a box with the type Vec alpha n, and under the box "
       "the number of its values when alpha is Bool: 1, 2, 4 and 8 values. An arrow marked nil arrives at Vec alpha "
       "0 from the left, and arrows marked cons a go from each box to the next one.")


@figure("f7-indt-families", size=(FULL, H), alt=ALT)
def families(c):
    c.view(0, FULL, 0, H)
    xs = [1.05 + 1.2 * n for n in range(N)]
    y0, yb, w, h = 0.25, 0.95, 0.42, 0.17
    c.segment((0.6, y0), (FULL - 0.2, y0), color="muted", width=0.5)
    for n, x in enumerate(xs):
        c.segment((x, y0 - 0.04), (x, y0 + 0.04), color="muted", width=0.5)
        c.label((x, y0 - 0.06), str(n), pos="below", size="footnotesize", color="muted")
        c.helper((x, y0 + 0.05), (x, yb - h - 0.02))
        c.rounded_rect(x - w, yb - h, x + w, yb + h, 0.05, color="series1", width=0.6)
        c.label((x, yb), rf"\mathrm{{Vec}}\,\alpha\,{n}", pos="center", size="footnotesize")
        word = "value" if COUNTS[n] == 1 else "values"
        c.text((x + 0.04, yb - h - 0.16), f"{COUNTS[n]} {word}", pos="right", size="scriptsize", color="muted")
        if n:
            c.arrow((xs[n - 1] + w + 0.02, yb + 0.05), (x - w - 0.02, yb + 0.05), width=0.6, color="series2")
            c.label(((xs[n - 1] + x) / 2, yb + 0.05), r"\mathrm{cons}\,a", pos="above", size="scriptsize",
                    color="series2")
    c.arrow((0.15, yb), (xs[0] - w - 0.02, yb), width=0.6, color="series2")
    c.label((0.32, yb), r"\mathrm{nil}", pos="above", size="scriptsize", color="series2")
    c.text((FULL - 0.05, H - 0.1), r"values counted for $\alpha = \mathrm{Bool}$", pos="below left", size="scriptsize", color="muted")
