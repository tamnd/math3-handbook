"""F7, Chapter 10, fig:univ-cumulative. A cumulative tower of universes beside the tower of Lean with ULift.

On the left each universe contains the one below it, so ℕ lies in all three. On the right each type has one
universe: the program computes the universe of ℕ with f7univ.univ and of ULift.{1} ℕ as max of it and 1, by the
signature ULift.{r, s} : Type s → Type (max s r), and checks that they are Type and Type 1.
"""

from f7univ import NAT, univ

from mhb.figlib import FULL, figure

S = univ(NAT) - 1                # ℕ : Type s
LIFT = max(S, 1)                 # ULift.{1} ℕ : Type (max s 1)
assert (S, LIFT) == (0, 1)
NAMES = [r"\mathrm{Type}", r"\mathrm{Type}\ 1", r"\mathrm{Type}\ 2"]

H = 2.15
ALT = ("Left, titled cumulative: three nested rounded boxes, Type inside Type 1 inside Type 2, with N drawn once in "
       "the smallest box. Right, titled Lean: three separate bands Type, Type 1 and Type 2 stacked from the bottom. "
       "N is in the band Type, and ULift.{1} N is in the band Type 1. An arrow up from N to ULift.{1} N is marked "
       "ULift.up, and an arrow down is marked ULift.down.")


@figure("f7-univ-cumulative", size=(FULL, H), alt=ALT)
def cumulative(c):
    c.view(0, FULL, 0, H)
    cx = 1.3
    c.text((cx, H - 0.05), "cumulative", pos="below", size="footnotesize")
    for i in range(3):
        w, y0, y1 = 0.45 + 0.35 * i, 0.3 - 0.12 * i, 0.85 + 0.5 * i
        c.rounded_rect(cx - w, y0, cx + w, y1, 0.08, color="muted", width=0.5)
        c.label((cx - w + 0.05, y1 - 0.02), NAMES[i], pos="below right", size="scriptsize", gap=1)
    c.label((cx, 0.47), r"\mathbb{N}", pos="center", size="footnotesize", color="series1")
    c.text((3.9, H - 0.05), "Lean", pos="below", size="footnotesize")
    x0, x1, h, gap = 2.9, 4.9, 0.42, 0.13
    ys = [0.08 + i * (h + gap) for i in range(3)]
    for i, y in enumerate(ys):
        c.rounded_rect(x0, y, x1, y + h, 0.08, color="muted", width=0.5)
        c.label((x0 + 0.05, y + h / 2), NAMES[i], pos="right", size="scriptsize", gap=1)
    xa = 4.15
    c.label((xa, ys[S] + h / 2), r"\mathbb{N}", pos="center", size="footnotesize", color="series1")
    c.label((xa, ys[LIFT] + h / 2), r"\mathrm{ULift}.\{1\}\ \mathbb{N}", pos="center", size="footnotesize",
            color="series2")
    c.arrow((xa - 0.35, ys[S] + h - 0.05), (xa - 0.35, ys[LIFT] + 0.05), color="muted", width=0.5)
    c.arrow((xa + 0.5, ys[LIFT] + 0.05), (xa + 0.5, ys[S] + h - 0.05), color="muted", width=0.5)
    c.label((xa - 0.37, ys[S] + h + gap / 2), r"\mathrm{up}", pos="left", size="scriptsize", color="muted", gap=0)
    c.label((xa + 0.52, ys[S] + h + gap / 2), r"\mathrm{down}", pos="right", size="scriptsize", color="muted",
            gap=0)
