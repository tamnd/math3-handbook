"""F7, Chapter 13, fig:tstr-opening. A ladder of theories by consistency strength, with the type theories beside it.

RUNGS lists the theories of arithmetic and of sets from the bottom up; each one proves the consistency of the rungs
below it (Section 13.1 and F3). TYPES places the type theories of the volume: System T beside Peano arithmetic
(Chapter 8), System F beside second-order arithmetic (Chapter 6), and Lean with n + 2 universes above ZFC with n
inaccessibles (prop:tstr-lean-zfc). Carneiro does not fix how far below the next rung Lean is, so the figure puts it
just above its rung. The program checks that the rungs rise and that only Lean has no rung above it.
"""

from mhb.figlib import FULL, figure, tint

RUNGS = [r"\mathsf{HA}, \mathsf{PA}", r"\mathsf{PA}_2", r"\mathsf{ZFC}", r"\mathsf{ZFC}_1", r"\mathsf{ZFC}_n"]
Y = [0.3, 0.85, 1.4, 1.95, 2.65]
# (label, rung below, rung above): the same rung twice means the same strength
TYPES = [("System T", 0, 0), ("System F", 1, 1), ("Lean, $n + 2$ universes", 4, None)]
assert all(a < b for a, b in zip(Y, Y[1:]))
assert all(hi is None or lo <= hi for _, lo, hi in TYPES)
assert [t for t, lo, hi in TYPES if hi is None] == ["Lean, $n + 2$ universes"]

H = 3.0
XL, XR = 0.35, 2.35
XT = 3.1
ALT = ("A ladder with five rungs, from the bottom: Heyting and Peano arithmetic, second-order arithmetic, ZFC, ZFC with "
       "one inaccessible cardinal, and, after a gap, ZFC with n inaccessibles. To the right stand the type theories: "
       "System T level with Peano arithmetic, System F level with second-order arithmetic, and Lean with n + 2 "
       "universes just above ZFC with n inaccessibles.")


def level(lo, hi):
    if hi is None:
        return Y[lo] + 0.2
    return (Y[lo] + Y[hi]) / 2


@figure("f7-tstr-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    c.segment((XL, 0.1), (XL, H - 0.17), color="muted", width=0.6)
    c.segment((XR, 0.1), (XR, H - 0.17), color="muted", width=0.6)
    for k, (name, y) in enumerate(zip(RUNGS, Y)):
        c.segment((XL, y), (XR, y), color="ink", width=0.8)
        c.label(((XL + XR) / 2, y + 0.13), name, pos="center", size="scriptsize")
    c.text(((XL + XR) / 2, (Y[3] + Y[4]) / 2), "$\\vdots$", size="scriptsize", color="muted")
    c.arrow((0.15, 0.3), (0.15, H - 0.3), color="muted", width=0.5)
    c.text((0.1, H - 0.07), "stronger", pos="right", size="scriptsize", color="muted")
    for name, lo, hi in TYPES:
        y = level(lo, hi)
        col = "series1" if name.startswith("Lean") else "series2"
        c.segment((XR, y), (XT - 0.05, y), color=col, width=0.45, dash="dotted")
        c.rounded_rect(XT, y - 0.12, XT + 2.05, y + 0.12, 0.05, color=col, width=0.5, fill=tint(col, 0.88))
        c.text((XT + 1.025, y), name, size="scriptsize", color=col)
