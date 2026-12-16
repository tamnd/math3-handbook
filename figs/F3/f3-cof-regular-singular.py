"""F3, Chapter 8, fig:cof-regular-singular. The cardinals up to ℵ_{ω+1}, each regular or singular.

The program computes cf ℵ_α from α: ℵ_0 and each successor aleph are regular, and cf ℵ_ω = cf ω = ω, so ℵ_ω is the
only singular one in the list.
"""

from mhb.figlib import FULL, figure

# (index name, kind of index, cofinality name)
ALEPHS = [("0", "zero", r"\aleph_0"), ("1", "succ", r"\aleph_1"), ("2", "succ", r"\aleph_2"),
          ("3", "succ", r"\aleph_3"), (r"\omega", "limit", r"\aleph_0"), (r"\omega+1", "succ", r"\aleph_{\omega+1}")]
REGULAR = [k != "limit" for _, k, _ in ALEPHS]
assert REGULAR == [True, True, True, True, False, True]

ALT = ("Points in a row for aleph 0, aleph 1, aleph 2, aleph 3, dots, aleph omega and aleph omega plus 1. Below each "
       "point is its cofinality. Aleph omega is a hollow point marked singular, with cofinality aleph 0. The others "
       "are filled points marked regular, and each is its own cofinality.")


@figure("f3-cof-regular-singular", size=(FULL * 0.85, 1.4), alt=ALT)
def regular_singular(c):
    xs = [0, 1, 2, 3, 4.6, 5.8]
    c.polyline([(-0.2, 0), (6.2, 0)], color="muted", width=0.5)
    c.label((3.8, 0), r"\dots", pos="above", size="scriptsize")
    for xx, (idx, kind, cf), reg in zip(xs, ALEPHS, REGULAR):
        c.point((xx, 0), r=2.0, color="accent" if reg else "ink", hollow=not reg)
        c.label((xx, 0), rf"\aleph_{{{idx}}}", pos="above", size="footnotesize")
        c.label((xx, -0.38), rf"\operatorname{{cf}} = {cf}", pos="center", size="scriptsize")
        c.text((xx, -0.75), "regular" if reg else "singular", pos="center", size="scriptsize")
