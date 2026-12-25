"""N10, Chapter 12, fig:apm-twist. The twist condition: a vertical segment and its images, on the lift.

(a) K = 0: the map (theta, r) -> (theta + r, r) keeps each line r = c and moves it by c, so the segment V from
(1, 0.4) to (1, 2.4) goes to a slanted segment TV and then to T^2 V, slanting twice as much. (b) K = 0.97: the lines
r = c are no longer kept, but TV is still a graph over theta: along V the angle theta' of the image grows with r,
since its derivative is the entry 1 of the Jacobian. The program checks, on 400 points of V, that theta' is
increasing along V in both panels, and that theta'' along T^2 V is increasing too (for these segments).
"""

import numpy as np

from apmkit import standard_lift

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks

RS = np.linspace(0.4, 2.4, 400)
X0 = 1.0


def images(K):
    th, r = np.full_like(RS, X0), RS.copy()
    out = [(th.copy(), r.copy())]
    for _ in range(2):
        th, r = standard_lift(K, th, r)
        out.append((th.copy(), r.copy()))
    return out


IMG = [images(0.0), images(0.97)]
for imgs in IMG:
    for th, _ in imgs[1:]:
        assert np.all(np.diff(th) > 0)

ALT = ("Two panels of the (theta, r) plane. (a) Grey horizontal lines; a vertical ink segment V at theta = 1 and two "
       "accent segments TV and T^2V that lean to the right, the second more. (b) The same segment V and its images, "
       "the first still a straight segment and the second bent, both still rising from left to right, so that each "
       "crosses each vertical line once.")


def draw(c, imgs, lines):
    c.view(-0.1, 7.6, -0.2, 3.75)
    c.axes(0, 7.3, 0, 3.4, xticks=[1, 3, 5, 7], yticks=[1, 2, 3], xlabel=r"\theta", ylabel="r", zero="", over=0.15)
    if lines:
        for y in (0.4, 0.9, 1.4, 1.9, 2.4):
            c.path([(0, y), (7.3, y)], color="light", width=style.CTRL)
    names = ["V", "TV", "T^2V"]
    for k, (th, r) in enumerate(imgs):
        keep = th < 7.3
        c.path(list(zip(th[keep], r[keep])), color="accent" if k else "ink", width=style.CURVE)
        j = np.nonzero(keep)[0][-1]
        c.label((th[j], r[j]), names[k], pos="above", size="footnotesize")
    halo_ticks(c)


@figure("n10-apm-twist", size=(FULL, 1.85), panels=2, share=False, alt=ALT)
def twist(a, b):
    draw(a, IMG[0], True)
    a.caption = "$K = 0$"
    draw(b, IMG[1], False)
    b.caption = "$K = 0.97$"
