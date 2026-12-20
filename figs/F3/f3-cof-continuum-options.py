"""F3, Chapter 8, fig:cof-continuum-options. The alephs that ZFC allows as the value of 2^ℵ₀.

By König's theorem cf 2^ℵ₀ > ℵ₀, so 2^ℵ₀ is not an aleph of cofinality ω, such as ℵ_ω or ℵ_{ω·2}. Each other aleph
from ℵ_1 on is the value of 2^ℵ₀ in some model of ZFC, by Cohen's method. The program marks the alephs whose index
is a limit of cofinality ω.
"""

from mhb.figlib import FULL, figure

ITEMS = [("1", "succ"), ("2", "succ"), ("3", "succ"), (r"\omega", "limit-omega"), (r"\omega+1", "succ"),
         (r"\omega \cdot 2", "limit-omega"), (r"\omega_1", "limit-omega1"), (r"\omega_1+1", "succ")]
ALLOWED = [kind != "limit-omega" for _, kind in ITEMS]
assert ALLOWED.count(False) == 2

ALT = ("A row of alephs: aleph 1, aleph 2, aleph 3, dots, aleph omega, aleph omega plus 1, dots, aleph omega times 2, "
       "dots, aleph omega 1, aleph omega 1 plus 1, dots. Aleph omega and aleph omega times 2 are struck out with a "
       "cross: their cofinality is omega. The others are filled points, possible values of 2 to the aleph 0.")


@figure("f3-cof-continuum-options", size=(FULL * 0.9, 1.2), alt=ALT)
def continuum_options(c):
    xs = [0, 0.9, 1.8, 3.0, 3.9, 5.1, 6.3, 7.2]
    c.polyline([(-0.2, 0), (7.8, 0)], color="muted", width=0.5)
    for gap in (2.4, 4.5, 5.7, 7.65):
        c.label((gap, 0), r"\dots", pos="above", size="scriptsize")
    for xx, (idx, _), ok in zip(xs, ITEMS, ALLOWED):
        c.label((xx, 0), rf"\aleph_{{{idx}}}", pos="above", size="scriptsize", gap=5.5)
        if ok:
            c.point((xx, 0), r=1.8, color="accent")
        else:
            c.polyline([(xx - 0.12, -0.12), (xx + 0.12, 0.12)], color="ink", width=0.8)
            c.polyline([(xx - 0.12, 0.12), (xx + 0.12, -0.12)], color="ink", width=0.8)
            c.label((xx, -0.12), r"\operatorname{cf} = \omega", pos="below", size="scriptsize")
