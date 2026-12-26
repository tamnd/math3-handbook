"""D14, Chapter 4, fig:phie-square. The deterministic classes in two columns, and what alternation adds.

The program keeps the exponent of a bound as a tower: 0 for log n, 1 for a polynomial, 2 for 2 to a polynomial. The
rules of the theorem are ATIME(h) = SPACE(h) and ASPACE(h) = TIME(h + 1), and it checks the three drawn arrows with
them.
"""

from mhb.figlib import WIDE, figure

CLASS = {("space", 0): "L", ("time", 1): "P", ("space", 1): "PSPACE", ("time", 2): "EXP"}


def alternating(kind, h):
    return ("space", h) if kind == "time" else ("time", h + 1)


STEPS = {k: alternating(*k) for k in CLASS if alternating(*k) in CLASS}
assert [(CLASS[a], CLASS[b]) for a, b in STEPS.items()] == [("L", "P"), ("P", "PSPACE"), ("PSPACE", "EXP")]
AT = {("space", 0): (5.0, 0.0), ("time", 1): (0.0, 1.35), ("space", 1): (5.0, 2.7), ("time", 2): (0.0, 4.05)}
OTHER = {("time", 1): r"\mathrm{AL}", ("space", 1): r"\mathrm{AP}", ("time", 2): r"\mathrm{APSPACE}"}

ALT = ("Two columns with the titles deterministic time and deterministic space. The left column has P, with the text "
       "equals AL, and above it EXP, with the text equals APSPACE. The right column has L at the bottom and above it "
       "PSPACE, with the text equals AP. An arrow goes up from L to P, one from P to PSPACE and one from PSPACE to "
       "EXP. The first and the third have the text alternating space, and the second has the text alternating time.")


@figure("d14-phie-square", size=(WIDE, 2.7), alt=ALT)
def square(c):
    half = {"L": 0.45, "P": 0.85, "PSPACE": 1.25, "EXP": 1.5}
    for a, b in STEPS.items():
        (xa, ya), (xb, yb) = AT[a], AT[b]
        d = 1 if xb > xa else -1
        p, q = (xa + d * (half[CLASS[a]] + 0.1), ya + 0.1), (xb - d * (half[CLASS[b]] + 0.1), yb - 0.1)
        c.arrow(p, q, color="accent", width=1.1)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.text((m[0], m[1] + 0.3), "alternating " + a[0], pos="left" if d > 0 else "right",
               size="footnotesize")
    for k, (x, y) in AT.items():
        n = CLASS[k]
        c.rounded_rect(x - half[n], y - 0.3, x + half[n], y + 0.3, 0.08, width=0.7, fill="white")
        name = rf"\mathrm{{{n}}}" + (" = " + OTHER[k] if k in OTHER else "")
        c.label((x, y), name, pos="center", size="footnotesize")
    c.text((0.0, 4.9), "deterministic time", size="footnotesize", color="muted")
    c.text((5.0, 4.875), "deterministic space", size="footnotesize", color="muted")
    c.view(-1.7, 6.6, -0.4, 5.15)
