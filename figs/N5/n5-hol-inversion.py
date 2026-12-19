"""N5, Chapter 1, fig:hol-inversion.

(a) The lines x = a and y = b for a, b = +-1/2, +-1, +-2, and the two axes. (b) Their images under z -> 1/z. The
line x = a goes to the circle with center 1/(2a) and radius 1/(2|a|), without the point 0; the line y = b goes to the
circle with center -i/(2b) and radius 1/(2|b|). All these circles pass through 0, which is the image of the point at
infinity. The line x = 1/2 goes to the circle |w - 1| = 1, and the line x = 2 to the circle |w - 1/4| = 1/4. The axes
go to the axes.

The method: the program maps samples of each line and checks that the images lie on the stated circles.
"""

from mhb.figlib import FULL, figure

VALS = (0.5, 1, 2, -0.5, -1, -2)
TS = [t / 10 for t in range(-500, 501)]
for a in VALS:
    for t in TS:
        assert abs(abs(1 / complex(a, t) - 1 / (2 * a)) - 1 / (2 * abs(a))) < 1e-12
        assert abs(abs(1 / complex(t, a) + 1j / (2 * a)) - 1 / (2 * abs(a))) < 1e-12
ALT = ("Two panels. Left: a grid of six vertical and six horizontal lines and the two axes. Right: the images, "
       "circles that all touch one another at 0, with centers on the real axis for the vertical lines and on the "
       "imaginary axis for the horizontal lines.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-hol-inversion", size=(FULL * 0.85, 2.2), panels=2, share=False, alt=ALT)
def inversion(a, b):
    a.view(-2.5, 2.5, -2.5, 2.5)
    halo_axes(a, -2.4, 2.4, -2.4, 2.4, xlabel="x", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2])
    for v in VALS:
        a.segment((v, -2.4), (v, 2.4), color="series1", width=0.6)
        a.segment((-2.4, v), (2.4, v), color="series2", width=0.6)
    a.caption = "lines in the $z$-plane"
    b.view(-1.25, 1.25, -1.25, 1.25)
    halo_axes(b, -1.15, 1.15, -1.15, 1.15, xlabel="u", ylabel="v", xticks=[-1, 1], yticks=[-1, 1])
    for v in VALS:
        b.circle((1 / (2 * v), 0), 1 / (2 * abs(v)), color="series1", width=0.6)
        b.circle((0, -1 / (2 * v)), 1 / (2 * abs(v)), color="series2", width=0.6)
    b.caption = "their images under $1/z$"
