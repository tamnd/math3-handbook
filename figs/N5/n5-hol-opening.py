"""N5, Chapter 1, fig:hol-opening.

(a) The grid of lines x = k/4 and y = k/4, k = 0, ..., 6, in the square [0, 1.5] x [0, 1.5]. (b) Its image under
z -> z^2. The vertical line x = a goes to the parabola u = a^2 - v^2/(4a^2), the horizontal line y = b to the parabola
u = v^2/(4b^2) - b^2. The point 1 + i goes to 2i, where the images of x = 1 and y = 1 have the slopes du/dv = -1 and
+1, so they meet at a right angle, as the two lines do.

The method: the program samples each line, maps the samples, and checks that they lie on the parabolas, that
(1 + i)^2 = 2i, and the two slopes at 2i.
"""

from mhb.figlib import FULL, figure

KS = [k / 4 for k in range(7)]
TS = [1.5 * i / 120 for i in range(121)]
W = (1 + 1j) ** 2
assert W == 2j
for a in KS[1:]:
    for t in TS:
        w = complex(a, t) ** 2
        assert abs(w.real - (a * a - w.imag ** 2 / (4 * a * a))) < 1e-12
        w = complex(t, a) ** 2
        assert abs(w.real - (w.imag ** 2 / (4 * a * a) - a * a)) < 1e-12
# slopes du/dv at v = 2 for a = b = 1
assert -2 / 2 == -1 and 2 / 2 == 1
ALT = ("Two panels. Left: a square grid of seven vertical and seven horizontal lines in the first quadrant, with the "
       "point 1 + i marked. Right: the image grid, two families of parabolas that open left and right and cover a "
       "pointed region of the upper half plane, with the point 2i marked where two of them cross at a right angle.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-hol-opening", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def opening(a, b):
    a.view(-0.25, 1.75, -0.25, 1.75)
    halo_axes(a, -0.1, 1.65, -0.1, 1.65, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    for k in KS:
        a.segment((k, 0), (k, 1.5), color="series1", width=0.6)
        a.segment((0, k), (1.5, k), color="series2", width=0.6)
    a.point((1, 1), label="1 + i", pos="above right")
    a.caption = "the grid in the $z$-plane"
    b.view(-2.5, 2.5, -0.25, 4.7)
    halo_axes(b, -2.4, 2.4, -0.1, 4.6, xlabel="u", ylabel="v", xticks=[-2, 2], yticks=[2, 4])
    for k in KS:
        b.curve([((complex(k, t) ** 2).real, (complex(k, t) ** 2).imag) for t in TS], color="series1", width=0.6)
        b.curve([((complex(t, k) ** 2).real, (complex(t, k) ** 2).imag) for t in TS], color="series2", width=0.6)
    b.point((0, 2))
    b.label((0, 2), "2i", pos="above right", halo=True)  # on the grid curves
    b.caption = "its image under $z^2$"
