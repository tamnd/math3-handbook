"""F7, Chapter 12, fig:lkern-quot. The four constants of quotients in Lean and the computation rule of Quot.lift.

CONSTANTS holds the four constants of def:lkern-quot with their kinds as #print shows them in Lean 4.36.0 ("Quotient
primitive"), and AXIOM the axiom Quot.sound ("axiom"). The triangle draws Quot.mk r : A → Quot r, Quot.lift f h :
Quot r → B and f : A → B, and the line at the bottom is the ι-step of eq:lkern-quot-iota. The program checks that
there are four constants and one axiom, and that the ι-step reduces Quot.lift f h applied to Quot.mk r a to f a,
the path of the triangle through Quot r ending where the arrow f ends.
"""

from mhb.figlib import FULL, figure, tint

CONSTANTS = {"Quot": "Quotient primitive", "Quot.mk": "Quotient primitive", "Quot.lift": "Quotient primitive",
             "Quot.ind": "Quotient primitive"}
AXIOM = ("Quot.sound", "axiom")
assert len(CONSTANTS) == 4 and AXIOM[0] not in CONSTANTS
# the triangle: name of the arrow, source, target
ARROWS = [("Quot.mk r", "A", "Quot r"), ("Quot.lift f h", "Quot r", "B"), ("f", "A", "B")]
path = [a for a in ARROWS if a[0] != "f"]
assert path[0][2] == path[1][1] and (path[0][1], path[1][2]) == ARROWS[2][1:]
IOTA_LHS, IOTA_RHS = r"\mathrm{Quot.lift}\,f\,h\,(\mathrm{Quot.mk}\,r\,a)", r"f\,a"

H = 2.0
POS = {"A": (0.35, 1.6), "Quot r": (2.25, 1.6), "B": (2.25, 0.7)}
ALT = ("On the left, a triangle: an arrow Quot.mk r from A to Quot r, an arrow Quot.lift f h from Quot r down to B, and "
       "an arrow f from A to B. Below it, the computation rule: Quot.lift f h applied to Quot.mk r a reduces to f a by "
       "an iota step. On the right, the type of Quot.ind, which proves a property of every element of Quot r from the "
       "property of each Quot.mk r a, and a shaded box with the axiom Quot.sound: r a b implies Quot.mk r a = Quot.mk r "
       "b. The four constants are marked as quotient primitives and Quot.sound as the only axiom.")


@figure("f7-lkern-quot", size=(FULL, H), alt=ALT)
def quot(c):
    c.view(0, FULL, 0, H)
    tex = {"A": "A", "Quot r": r"\mathrm{Quot}\,r", "B": "B"}
    for k, p in POS.items():
        c.label(p, tex[k], pos="center", size="scriptsize", color="ink")
    gaps = {"A": 0.12, "Quot r": 0.3, "B": 0.1}
    for name, a, b in ARROWS:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        ga, gb = (gaps[a], gaps[b]) if dy == 0 else (0.12, 0.1)
        if dx == 0:
            ga, gb = 0.1, 0.1
        p, q = (x0 + ga * dx / n, y0 + ga * dy / n), (x1 - gb * dx / n, y1 - gb * dy / n)
        c.arrow(p, q, width=0.5, color="series1" if name != "f" else "ink")
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        lab = r"\mathrm{Quot.mk}\,r" if name == "Quot.mk r" else r"\mathrm{Quot.lift}\,f\,h" if name != "f" else "f"
        c.label(m, lab, pos="above" if dy == 0 else "right" if dx == 0 else "below left", size="scriptsize",
                color="series1" if name != "f" else "ink")
    c.label((0.1, 0.2), IOTA_LHS + r"\;\to_{\iota}\;" + IOTA_RHS, pos="right", size="scriptsize", color="series2")
    xr = 3.05
    c.text((xr, 1.75), "four quotient primitives", pos="right", size="scriptsize", color="muted")
    c.label((xr, 1.47), r"\mathrm{Quot},\ \mathrm{Quot.mk},\ \mathrm{Quot.lift},\ \mathrm{Quot.ind}", pos="right",
            size="scriptsize", color="series1")
    c.label((xr, 1.12), r"\mathrm{Quot.ind} : (\forall a,\ P\,(\mathrm{Quot.mk}\,r\,a))", pos="right",
            size="scriptsize", color="ink")
    c.label((xr + 0.55, 0.88), r"\to \forall q,\ P\,q", pos="right", size="scriptsize", color="ink")
    c.rounded_rect(xr - 0.05, 0.08, FULL - 0.05, 0.6, 0.05, color="series2", width=0.5, fill=tint("series2", 0.85))
    c.text((xr + 0.05, 0.46), "the axiom, with no computation rule", pos="right", size="scriptsize", color="series2")
    c.label((xr + 0.05, 0.22), r"\mathrm{Quot.sound} : r\,a\,b \to \mathrm{Quot.mk}\,r\,a = \mathrm{Quot.mk}\,r\,b",
            pos="right", size="scriptsize", color="ink")
