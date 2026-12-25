"""G13, Chapter 5, fig:mph-finite. The curves x^2 = t, tx = 1 and tx = 0 over the t-line."""

from mhb.figlib import FULL, figure

T, R, LOW = 2.0, 1.45, -2.15
SAMPLE = (0.6, 1.4)
root = lambda t: t ** 0.5
assert all(abs(root(t) ** 2 - t) < 1e-12 for t in SAMPLE)

ALT = ("Three pictures, each with a curve above a horizontal line, the t-line. Left, a parabola that opens to the right, with two "
       "points over each of two values of t and one point over 0. Middle, the two branches of a hyperbola, with one point over each "
       "of two values of t, and an open circle over 0 on the line below. Right, a horizontal and a vertical line that cross over 0.")


@figure("g13-mph-finite", size=(FULL, 2.3), panels=3, alt=ALT)
def finite(*canvases):
    n = 40
    for k, (c, name) in enumerate(zip(canvases, ("x^2 = t", "tx = 1", "tx = 0"))):
        c.path([(-T, LOW), (T, R)], color=None)
        c.segment((-T, LOW), (T, LOW), color="ink", width=1.0)
        fibres = {t: [root(t), -root(t)] if k == 0 else [1 / t] if k == 1 else [0] for t in SAMPLE}
        fibres[0] = [0] if k == 0 else []
        if k == 0:
            c.curve([(R * R * (j / n) ** 2, R * j / n) for j in range(-n, n + 1)], width=1.2)
            fibres = {t: v for t, v in fibres.items()}
        elif k == 1:
            for s in (1, -1):
                c.curve([(s * T * (1 / (R * T)) ** (j / n), s / (T * (1 / (R * T)) ** (j / n))) for j in range(n + 1)], width=1.2)
            fibres = {t: [1 / t] for t in (0.8, 1.6)}
        else:
            c.curve([(-T, 0), (T, 0)], width=1.2)
            c.curve([(0, -R), (0, R)], width=1.2, color="accent")
        for t, xs in fibres.items():
            top = max(xs, default=-R)
            c.segment((t, LOW), (t, top), color="muted", width=0.5, dash="dashed")
            for x in xs:
                c.point((t, x), color="ink", r=1.8)
            c.point((t, LOW), color="ink", r=1.8)
        if k == 1:
            c.point((0, LOW), color="ink", hollow=True, r=2.4)
        c.label((0, LOW), "t = 0", pos="below", size="footnotesize", gap=5)
        c.label((0, R + 0.4), name, pos="center", size="footnotesize")
