"""A14, Chapter 4, fig:prd-dual-space. Left: the chain C = omega + 1. Right: its dual space X(C), larger filters
higher, so up 1 is at the top and the points up k fall to up omega at the bottom; the clopen up-set hat 2 = {up 1,
up 2} is boxed. Checked: up k contains up (k + 1), so the order goes down as k grows; hat 2 is the set of the prime
filters that contain 2, which are up 1 and up 2; the points n of C sit at 2.4n/(n + 1), and the points up k at 2.4/k,
so they tend to 0, where up omega sits."""

from mhb.figlib import figure, tint

YC = [2.4 * n / (n + 1) for n in range(14)]
YX = [2.4 / k for k in range(1, 15)]
assert all(a > b for a, b in zip(YX, YX[1:])) and YX[-1] > 0

ALT = ("Left: the chain 0, 1, 2, 3 and more, drawn upwards with closer and closer dots, and omega at the top. Right: "
       "dots up 1 at the top, then up 2, up 3 and more below, closer and closer together, falling to up omega at "
       "the bottom. A colored box holds up 1 and up 2 and is labelled hat 2.")


@figure("a14-prd-dual-space", size=(4.2, 2.2), panels=2, cols=2, alt=ALT)
def dual_space(c1, c2):
    c1.segment((0, 0), (0, 2.4), color="muted", width=0.4)
    for n, y in enumerate(YC):
        c1.point((0, y), str(n) if n < 4 else None, pos="right", r=1.3, size="scriptsize")
    c1.point((0, 2.4), r"\omega", pos="right", r=1.7, size="scriptsize")
    c2.rounded_rect(-0.3, YX[1] - 0.2, 0.3, YX[0] + 0.2, 0.1, color="accent", width=0.5, fill=tint("accent", 0.85))
    c2.label((-0.3, (YX[0] + YX[1]) / 2), r"\widehat{2}", pos="left", size="scriptsize", color="accent")
    c2.segment((0, 0), (0, 2.4), color="muted", width=0.4)
    for k, y in enumerate(YX, start=1):
        c2.point((0, y), r"\mathord{\uparrow} %d" % k if k < 4 else None, pos="right", r=1.3, size="scriptsize")
    c2.point((0, 0), r"\mathord{\uparrow} \omega", pos="right", r=1.7, color="accent", size="scriptsize")
