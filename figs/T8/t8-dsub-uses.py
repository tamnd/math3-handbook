"""T8, Chapter 9, fig:dsub-uses. The results that rest on the subspace theorem.

Solid boxes rest on the case n = 3, which the chapter proves; dashed boxes rest on the stated parts. The program
checks that a box is solid exactly when every source of its arrows is solid.
"""

from mhb.figlib import figure, tint

SOURCES = {"n3": ("theorem, n = 3", True, 6.0), "n4": ("theorem, n ≥ 4", False, 0.0),
           "padic": ("several places, 9.8", False, -6.0)}
USES = {
    "two": ("two numbers, 9.2", "n3", 8.0),
    "norm": ("norm forms in three variables, 9.9", "n3", 4.2),
    "more": ("three or more numbers, 9.2", "n4", 0.4),
    "digits": ("digits, 9.9", "padic", -3.4),
    "recur": ("recurrences, 9.9", "padic", -6.0),
    "units": ("unit equations, Chapter 10", "padic", -8.6),
}
SOLID = {k for k, (_, src, _) in USES.items() if SOURCES[src][1]}
assert SOLID == {"two", "norm"}
assert all(USES[k][1] in SOURCES for k in USES)
X0, X1, U0, U1 = 0.0, 14.0, 23.0, 50.0
HS, HU = 1.9, 1.15

ALT = ("Three boxes on the left: the theorem for n = 3, solid; the theorem for n at least 4, dashed; and the theorem with "
       "several places of Section 9.8, dashed. Arrows go to six boxes on the right. From n = 3, solid boxes for the "
       "approximation to two numbers and for norm forms in three variables. From n at least 4, a dashed box for three "
       "or more numbers. From several places, dashed boxes for digits, recurrences and the unit equations of Chapter 10.")


def word_label(c, p, text, **kw):
    if "≥" in text or "n = 3" in text:
        head, n = text.split(", ")
        c.label(p, r"\text{" + head + r",\ }" + n.replace("≥", r"\geq"), pos="center", **kw)
    else:
        c.text(p, text, **kw)


@figure("t8-dsub-uses", size=(5.0, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.5, 50.5, -10.2, 10.0)
    for key, (name, solid, y) in SOURCES.items():
        c.polygon([(X0, y - HS), (X1, y - HS), (X1, y + HS), (X0, y + HS)], fill=tint("accent", 0.85),
                  color="ink" if solid else "muted", width=0.7, dash="solid" if solid else "dashed")
        word_label(c, ((X0 + X1) / 2, y), name, size="footnotesize")
    for key, (name, src, y) in USES.items():
        solid = key in SOLID
        c.polygon([(U0, y - HU), (U1, y - HU), (U1, y + HU), (U0, y + HU)], fill="white",
                  color="ink" if solid else "muted", width=0.7, dash="solid" if solid else "dashed")
        word_label(c, ((U0 + U1) / 2, y), name, size="footnotesize")
        sy = SOURCES[src][2]
        c.arrow((X1 + 0.2, sy + 0.25 * (y - sy) / 3), (U0 - 0.3, y), color="ink" if solid else "muted", width=0.7,
                dash="solid" if solid else "dashed")
