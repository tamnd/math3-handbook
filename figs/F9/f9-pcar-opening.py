"""F9, Chapter 7, fig:pcar-opening. Finite conditions make omega_1 countable, countable ones fill the line below it."""

from mhb.figlib import FULL, figure

VALUES = [0.9, 2.1, 1.4, 2.7, 3.2, 3.0, 3.6]     # g(0), g(1), ... as heights below omega_1
TOP = 4.0
STEP = 0.62
BITS = [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
CUT = 7                                          # the condition p decides the first CUT places
assert max(VALUES) < TOP and VALUES[-1] == max(VALUES) and set(BITS) == {0, 1}

ALT = ("Two panels. Left: the numbers 0 to 6 of omega on a horizontal line, and a vertical line that goes a little "
       "above omega_1. A dot above each number shows the value g(n). The first four dots have a frame with the name "
       "p. The heights come close to a dashed line at omega_1. Right: a horizontal line from 0 to omega_1 with a row "
       "of zeros and ones above it. The first seven digits have a frame with the name p, and dots stand before "
       "omega_1.")


@figure("f9-pcar-opening", size=(FULL * 0.95, 2.2), panels=2, alt=ALT)
def opening(a, b):
    a.segment((-0.5, 0), (4.6, 0), color="muted", width=0.6)
    a.segment((-0.5, 0), (-0.5, TOP + 0.25), color="muted", width=0.6)
    a.segment((-0.5, TOP), (4.6, TOP), color="muted", width=0.6, dash="dashed")
    a.label((-0.5, TOP), r"\omega_1^M", pos="left", size="footnotesize", gap=5)
    a.label((4.6, 0), r"\omega", pos="right", size="footnotesize", gap=5)
    a.rounded_rect(-0.25, 0.55, 3 * STEP + 0.25, 3.0, 0.12, color="muted", width=0.6)
    a.label((-0.25 + 0.15, 3.0), "p", pos="above", size="footnotesize", gap=3)
    for n, v in enumerate(VALUES):
        a.tick((n * STEP, 0), length=4)
        a.label((n * STEP, 0), str(n), pos="below", size="scriptsize", gap=5)
        a.point((n * STEP, v), color="accent", r=2.0)
    a.label((6 * STEP, VALUES[-1]), "g(6)", pos="right", size="scriptsize", gap=5)
    y, w = 2.0, 0.36
    end = len(BITS) * w + 1.1
    b.segment((0, y), (end, y), color="muted", width=0.6)
    for x, s in ((0, "0"), (end, r"\omega_1^M")):
        b.tick((x, y), length=6)
        b.label((x, y), s, pos="below", size="footnotesize", gap=6)
    for k, e in enumerate(BITS):
        b.label(((k + 0.5) * w, y + 0.35), str(e), pos="center", size="footnotesize",
                color="accent" if e else "ink")
    b.label((len(BITS) * w + 0.55, y + 0.35), r"\cdots", pos="center", size="footnotesize")
    b.rounded_rect(0.02, y + 0.08, CUT * w, y + 0.62, 0.1, color="muted", width=0.6)
    b.label((CUT * w / 2, y + 0.62), "p", pos="above", size="footnotesize", gap=3)
    b.point((0, 0.0), r=0.1, color="white")
    b.point((0, TOP + 0.25), r=0.1, color="white")
    a.caption = "finite conditions"
    b.caption = "countable conditions"
