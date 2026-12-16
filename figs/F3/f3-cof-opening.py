"""F3, Chapter 8, fig:cof-opening. Two climbs up the alephs: ω steps reach ℵ_ω, and ω₁ steps reach ℵ_{ω₁}.

The top row lists ℵ_0, ℵ_1, ℵ_2, ... and its limit ℵ_ω: a sequence of length ω reaches it, so cf ℵ_ω = ω. The bottom
row lists the alephs below ℵ_{ω₁}, past ℵ_ω and ℵ_{ω+1}: no sequence of length ω reaches ℵ_{ω₁}.
"""

from mhb.figlib import FULL, figure

TOP = [r"\aleph_0", r"\aleph_1", r"\aleph_2", r"\aleph_3"]
BOTTOM = [r"\aleph_0", r"\aleph_1", r"\aleph_\omega", r"\aleph_{\omega+1}", r"\aleph_{\omega \cdot 2}"]
assert len(TOP) == 4 and len(BOTTOM) == 5

ALT = ("Two rows of points. Top row: aleph 0, aleph 1, aleph 2, aleph 3, then dots, then aleph omega in colour, with "
       "a brace labelled omega steps. Bottom row: aleph 0, aleph 1, aleph omega, aleph omega plus 1, aleph omega times "
       "2, then dots, then aleph omega 1 in colour, with a brace labelled omega 1 steps.")


@figure("f3-cof-opening", size=(FULL * 0.8, 2.0), alt=ALT)
def opening(c):
    for row, names, end, steps in [(1.3, TOP, r"\aleph_\omega", r"\omega \text{ steps}"),
                                   (0.0, BOTTOM, r"\aleph_{\omega_1}", r"\omega_1 \text{ steps}")]:
        xs = [0.9 * i for i in range(len(names))]
        last = 0.9 * len(names) + 0.9
        c.polyline([(0, row), (last, row)], color="muted", width=0.5)
        for x, n in zip(xs, names):
            c.point((x, row), r=1.5)
            c.label((x, row), n, pos="above", size="scriptsize")
        c.label((last - 0.5, row), r"\dots", pos="above", size="scriptsize")
        c.point((last, row), r=2.0, color="accent")
        c.label((last, row), end, pos="above", size="footnotesize", color="accent")
        c.brace((last, row - 0.12), (0, row - 0.12), steps, size="scriptsize")
