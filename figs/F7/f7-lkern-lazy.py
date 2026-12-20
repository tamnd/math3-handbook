"""F7, Chapter 12, fig:lkern-lazy. Lazy unfolding by height on two checks about two := twice s z.

In the file Tiny.lean of Section 12.6, twice := λf. λx. f (f x) has the height 1 and two := twice s z has the height
2; s and z are axioms. LEFT is the check two ≡ s (s z): the right side has no definition at its head, so the kernel
unfolds two, then twice, and makes two β-steps. Its steps are those of the trace that the command lkern -check prints
for the theorem two_eq, copied here as TRACE. RIGHT is the check two ≡ twice s z: two has the greater height and is
unfolded first, after which both sides have the head twice and their arguments are compared, so twice is never
unfolded. The program checks the steps of LEFT against TRACE, that each row of a panel follows from the row above by
its step, and that the last row of each panel has equal sides.
"""

from f7cic import ktex
from mhb.figlib import FULL, figure

TWICE = "λf. λx. f (f x)"
HEIGHT = {"twice": 1, "two": 2}
TRACE = "δ two, δ twice, β, β"
LEFT = [(None, "two", "s (s z)"), ("δ two", "twice s z", "s (s z)"),
        ("δ twice", f"({TWICE}) s z", "s (s z)"), ("β, β", "s (s z)", "s (s z)")]
RIGHT = [(None, "two", "twice s z"), ("δ two", "twice s z", "twice s z"),
         ("same head: compare arguments", "s ≡ s", "z ≡ z")]
assert ", ".join(st for st, *_ in LEFT[1:]) == TRACE
assert HEIGHT["two"] > HEIGHT["twice"]


def step(name, t):
    """The left side t after the step name, by the definitions above."""
    if name == "δ two":
        return t.replace("two", "twice s z", 1) if t == "two" else None
    if name == "δ twice":
        return t.replace("twice", f"({TWICE})", 1)
    if name == "β, β":
        assert t == f"({TWICE}) s z"
        return "s (s z)"
    return None


for rows in (LEFT, RIGHT[:2]):
    for (_, t0, s0), (name, t1, s1) in zip(rows, rows[1:]):
        assert step(name, t0) == t1 and s0 == s1, (name, t0, t1)
assert LEFT[-1][1] == LEFT[-1][2] and RIGHT[1][1] == RIGHT[1][2]

H = 1.75
ROW = 0.38
ALT = ("Two panels. On the left, the check of two against s (s z): delta two gives twice s z, delta twice gives the "
       "lambda term applied to s and z, and two beta steps give s (s z) on both sides, four steps in all. On the right, "
       "the check of two against twice s z: two has height 2 and twice height 1, so delta two is taken first, and then "
       "both sides have the head twice, so the arguments s and s, z and z are compared and found equal, and twice is "
       "never unfolded.")


def panel(c, x0, title, rows, last):
    c.text((x0, H - 0.12), title, pos="right", size="scriptsize", color="muted")
    for i, (name, t, s) in enumerate(rows):
        y = H - 0.42 - i * ROW
        if i < len(rows) - 1 or not last:
            c.label((x0 + 0.1, y), ktex(t) + r" \equiv " + ktex(s), pos="right", size="scriptsize",
                    color="series2" if i == len(rows) - 1 else "ink")
        if name:
            c.arrow((x0 + 0.2, y + ROW - 0.1), (x0 + 0.2, y + 0.1), width=0.5, color="series1")
            greek = name[0] in "δβ"
            c.label((x0 + 0.28, y + ROW / 2), ktex(name) if greek else name, pos="right", size="scriptsize",
                    color="series1", math=greek)


@figure("f7-lkern-lazy", size=(FULL, H), alt=ALT)
def lazy(c):
    c.view(0, FULL, 0, H)
    panel(c, 0.05, r"$\mathrm{two} \equiv s\,(s\,z)$: four steps", LEFT, False)
    panel(c, 2.85, r"$\mathrm{two} \equiv \mathrm{twice}\,s\,z$: heights 2 and 1", RIGHT, True)
    y = H - 0.42 - 2 * ROW
    c.label((2.95, y), ktex("s ≡ s") + r",\quad " + ktex("z ≡ z"), pos="right", size="scriptsize", color="series2")
    c.text((2.95, y - 0.3), "twice is never unfolded", pos="right", size="scriptsize", color="muted")
