"""F13, Chapter 4, fig:gent-omega-rule. One step by the omega-rule, with premises of the heights 2n.
"""

from mhb.figlib import FULL, figure, tint

HEIGHTS = [2 * n for n in range(5)]
UNIT = 0.23

HI = 1.75
ALT = ("One long bar. Below it stands the conclusion Gamma, for all x A(x), with the height omega. Above it stand the premises "
       "Gamma, A(0), then Gamma, A(1), and so on to Gamma, A(4), and dots. Above each premise stands a triangle with its "
       "tip down, the derivation of the premise. The triangles have the heights 0, 2, 4, 6 and 8 and become taller to the "
       "right. The first one is only a short mark.")


@figure("f13-gent-omega-rule", size=(0.95 * FULL, HI), alt=ALT)
def omega_rule(c):
    W, H = (0.95 * FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    d, x0, y = 2.08, 1.15, 1.4
    c.segment((0.4, y - 0.4), (W - 1.35, y - 0.4), width=0.8)
    c.text((W - 1.25, y - 0.4), "ω-rule", pos="right", size="footnotesize", color="accent", gap=0)
    mid = (0.4 + W - 1.35) / 2
    c.label((mid, y - 0.8), r"\Gamma, \ \forall x \, A(x)", pos="center", size="small")
    c.label((mid + 1.4, y - 0.8), r"\text{height } \omega", pos="right", size="footnotesize", color="muted", gap=0)
    for n, h in enumerate(HEIGHTS):
        x = x0 + n * d
        c.label((x, y), r"\Gamma, \ A(%d)" % n, pos="center", size="small")
        base = y + 0.33
        if h:
            w = 0.25 + 0.05 * h
            c.polygon([(x, base), (x - w, base + h * UNIT), (x + w, base + h * UNIT)], fill=tint("accent", 0.65),
                      color="muted", width=0.6)
        else:
            c.segment((x - 0.25, base), (x + 0.25, base), color="muted", width=1.0)
        c.label((x, base + h * UNIT + 0.25), str(h), pos="center", size="footnotesize", color="muted")
    c.label((x0 + 4.65 * d, y), r"\cdots", pos="center", size="small")
    assert HEIGHTS == sorted(HEIGHTS) and base + HEIGHTS[-1] * UNIT + 0.4 < H
