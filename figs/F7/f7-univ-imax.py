"""F7, Chapter 10, fig:univ-imax. The table of imax a b for a, b in 0..3, with three types of Lean and their levels.

The program fills the table with f7univ.imax, checks that the column b = 0 is all zeros and that the other columns
agree with max, and computes the levels of the three sample types with f7univ.univ.
"""

from f7univ import NAT, PROP, TYPE, arrow, imax, univ

from mhb.figlib import FULL, figure

N = 4
TABLE = [[imax(a, b) for b in range(N)] for a in range(N)]
assert all(TABLE[a][0] == 0 for a in range(N))
assert all(TABLE[a][b] == max(a, b) for a in range(N) for b in range(1, N))
SAMPLES = [
    (r"\mathbb{N} \to \mathrm{Prop}", arrow(NAT, PROP), (1, 1)),
    (r"\forall n : \mathbb{N},\ n = n", ("pi", "n", NAT, ("prop", "n = n")), (1, 0)),
    (r"\forall \alpha : \mathrm{Type},\ \alpha \to \alpha", ("pi", "a", TYPE, arrow(("var", "a"), ("var", "a"))),
     (2, 1)),
]
for _, t, (a, b) in SAMPLES:
    assert univ(t) == imax(a, b)
assert [univ(t) for _, t, _ in SAMPLES] == [1, 0, 2]

H = 1.9
ALT = ("A table with rows a = 0 to 3 and columns b = 0 to 3 giving imax a b. The column b = 0 is all zeros, in blue."
       " The other entries are the maximum of a and b: row 0 reads 0 1 2 3, row 1 reads 0 1 2 3, row 2 reads 0 2 2 "
       "3, row 3 reads 0 3 3 3. On the right, under the words three types and their levels: N to Prop at imax 1 1 = "
       "1, for all n in N, n = n at imax 1 0 = 0, and for all alpha in Type, alpha to alpha at imax 2 1 = 2.")


@figure("f7-univ-imax", size=(FULL, H), alt=ALT)
def imax_fig(c):
    c.view(0, FULL, 0, H)
    w, x0, y0 = 0.32, 0.45, H - 0.25
    c.label((x0 - 0.05, y0), r"a \backslash b", pos="left", size="scriptsize", color="muted", gap=0)
    for b in range(N):
        c.label((x0 + w * (b + 0.5), y0), str(b), pos="center", size="footnotesize", color="muted")
    c.segment((x0 - 0.35, y0 - 0.15), (x0 + w * N, y0 - 0.15), color="muted", width=0.4)
    c.segment((x0, y0 + 0.12), (x0, y0 - 0.15 - w * N), color="muted", width=0.4)
    for a in range(N):
        y = y0 - 0.15 - w * (a + 0.5)
        c.label((x0 - 0.15, y), str(a), pos="center", size="footnotesize", color="muted")
        for b in range(N):
            c.label((x0 + w * (b + 0.5), y), str(TABLE[a][b]), pos="center", size="footnotesize",
                    color="series1" if b == 0 else "ink")
    xt = 2.2
    c.text((xt, y0), "three types and their levels", pos="right", size="scriptsize", color="muted")
    for i, (lab, _, (a, b)) in enumerate(SAMPLES):
        y = y0 - 0.25 - 0.45 * i
        c.label((xt, y), lab, pos="right", size="footnotesize", gap=0)
        c.label((xt + 0.15, y - 0.2), rf"\mathrm{{imax}}\,{a}\,{b} = {imax(a, b)}", pos="right", size="scriptsize",
                color="series1" if imax(a, b) == 0 else "muted", gap=0)
