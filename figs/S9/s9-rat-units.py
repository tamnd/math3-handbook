"""S9, Chapter 1, fig:rat-units. A stick of 50 cm and a rope of 2 m, drawn to one scale over a ruler in centimetres.
The rope is four sticks long, so the ratio is 50 : 200 and not 50 : 2."""

from mhb.figlib import FULL, figure

STICK, ROPE = 50, 200      # cm
U = 0.045                  # canvas cm for 1 cm


@figure("s9-rat-units", size=(FULL, 1.45), alt="A stick of 50 cm and a rope of 200 cm drawn to scale over a ruler from 0 to 200 cm; four sticks fit along the rope.")
def units(c):
    assert ROPE % STICK == 0
    c.path([(0, 1.1), (STICK * U, 1.1)], color="accent", width=3.0)
    c.text((-0.2, 1.1), "stick", pos="left", size="small")
    c.label((STICK * U / 2, 1.1), r"50\ \text{cm}", pos="above", size="small", gap=4)
    c.path([(0, 0.45), (ROPE * U, 0.45)], color="ink", width=1.6)
    c.text((-0.2, 0.45), "rope", pos="left", size="small")
    c.label((ROPE * U, 0.45), r"2\ \text{m}", pos="right", size="small", gap=4)
    for k in range(1, ROPE // STICK):
        c.path([(k * STICK * U, 0.3), (k * STICK * U, 0.6)], color="muted", width=0.5, dash="dashed")
    c.path([(0, 0), (ROPE * U + 0.3, 0)], color="ink", width=0.5, arrow="->")
    for v in range(0, ROPE + 1, 10):
        big = v % 50 == 0
        c.path([(v * U, 0), (v * U, -0.18 if big else -0.09)], color="ink", width=0.5)
        if big:
            c.label((v * U, -0.18), str(v), pos="below", size="footnotesize", gap=1.5)
    c.text((ROPE * U + 0.45, 0), "cm", pos="right", size="small")
