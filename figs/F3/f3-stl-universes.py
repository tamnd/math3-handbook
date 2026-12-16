"""F3, Chapter 11, fig:stl-universes. The universes Type 0, Type 1 and Type 2.

Each band is a universe, and each name is a type that lives in it. Ordinal.{0}, Cardinal.{0} and ZFSet.{0} are
built from all of Type 0, so they live one level up, in Type 1; they are in colour.
"""

from mhb.figlib import FULL, figure, tint

BANDS = [
    (r"\mathtt{Type}\ 0", [(r"\mathbb{N}", 0), (r"\mathbb{R}", 0), (r"\mathtt{Set}\ \mathbb{N}", 0)]),
    (r"\mathtt{Type}\ 1", [(r"\mathtt{Type}\ 0", 0), (r"\mathtt{Ordinal.\{0\}}", 1), (r"\mathtt{Cardinal.\{0\}}", 1),
                          (r"\mathtt{ZFSet.\{0\}}", 1)]),
    (r"\mathtt{Type}\ 2", [(r"\mathtt{Type}\ 1", 0), (r"\mathtt{Ordinal.\{1\}}", 0)]),
]
H = 0.8
assert [b[0] for b in BANDS] == [rf"\mathtt{{Type}}\ {i}" for i in range(3)]

ALT = ("Three horizontal bands stacked from the bottom, labelled Type 0, Type 1 and Type 2. Type 0 holds N, R and "
       "Set N. Type 1 holds Type 0 and, in colour, Ordinal.{0}, Cardinal.{0} and ZFSet.{0}. Type 2 holds Type 1 and "
       "Ordinal.{1}. An arrow from the bottom band to the coloured names says: built from all of Type 0.")


@figure("f3-stl-universes", size=(FULL * 0.85, 1.9), alt=ALT)
def universes(c):
    for k, (name, members) in enumerate(BANDS):
        y0 = k * (H + 0.15)
        c.rounded_rect(0, y0, 8, y0 + H, 0.1, color="muted", width=0.5, fill=tint("accent", 0.97 - 0.03 * k))
        c.label((0, y0 + H / 2), name, pos="left", size="footnotesize")
        for j, (t, hot) in enumerate(members):
            p = (0.9 + 1.9 * j, y0 + H / 2)
            c.label(p, t, pos="center", size="scriptsize", color="accent" if hot else "ink")
    c.arrow((7.6, H * 0.35), (7.6, H + 0.15 + H * 0.3), color="accent", width=0.6)
    c.label((7.5, H * 0.35), r"\text{built from all of }\mathtt{Type}\ 0", pos="left", size="scriptsize",
            color="accent")
