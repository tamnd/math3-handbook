"""F9, Chapter 2, fig:cstr-recognition. A transitive set M with the sentence sigma, and the stage that it must be."""

from mhb.figlib import FULL, figure, tint

TOP, AT = 2.6, 1.45


def m(h):                                      # half the width of the drawn M
    return 0.12 + 0.62 * h - 0.05 * h * h


def el(h):                                     # half the width of L at the height h
    return 0.12 + 0.36 * h


X = (0.28, 1.05)
HS = [TOP * k / 40 for k in range(41)]
assert all(el(h) <= m(h) for h in HS) and abs(X[0]) < el(X[1]) and X[1] < AT < TOP

ALT = ("Left, a rounded cone with the label M and a height delta. Inside it a stage L_alpha is shaded, with a dot x in it, "
       "and alpha is marked on the axis below delta. Right, a cone of the same height with the label L_delta, with the "
       "same shaded stage and dot. Between them two arrows: to the left with L_delta is a subset of M, to the right with "
       "M is a subset of L_delta.")


@figure("f9-cstr-recognition", size=(FULL * 0.95, 1.95), alt=ALT)
def recognition(c):
    left, right = 1.9, 7.9
    for x0, f, color in ((left, m, "ink"), (right, el, "accent")):
        low = [(x0 - el(h), h) for h in reversed(HS) if h <= AT] + [(x0 + el(h), h) for h in HS if h <= AT]
        c.polygon([(x0 - el(AT), AT), *low, (x0 + el(AT), AT)], color=None, width=0, fill=tint("accent", 0.85))
        c.polyline([(x0 - f(h), h) for h in reversed(HS)] + [(x0 + f(h), h) for h in HS], color=color, width=1.0)
        c.segment((x0 - f(TOP), TOP), (x0 + f(TOP), TOP), color=color, width=1.0)
        c.segment((x0 - el(AT), AT), (x0 + el(AT), AT), color="accent", width=1.0)
        c.label((x0, AT), r"L_\alpha", pos="above", size="footnotesize", color="accent", gap=3)
        c.point((x0 + X[0], X[1]), r=2.0)
        c.label((x0 + X[0], X[1]), "x", pos="left", size="footnotesize", gap=4)
    for h, s in ((TOP, r"\delta"), (AT, r"\alpha")):
        c.segment((0.1, h), (left - (m(h) if h == TOP else el(h)), h), color="muted", width=0.6, dash="dashed")
        c.label((0.1, h), s, pos="left", size="footnotesize")
    c.label((left, TOP), r"M \models \sigma", pos="above", size="footnotesize", gap=4)
    c.label((right, TOP), r"L_\delta", pos="above", size="footnotesize", color="accent", gap=4)
    c.arrow((6.3, 1.85), (4.0, 1.85), color="accent", width=0.9)
    c.label((5.15, 1.85), r"L_\delta \subseteq M", pos="above", size="footnotesize", gap=4)
    c.arrow((4.0, 0.95), (6.3, 0.95), color="ink", width=0.9)
    c.label((5.15, 0.95), r"M \subseteq L_\delta", pos="above", size="footnotesize", gap=4)
