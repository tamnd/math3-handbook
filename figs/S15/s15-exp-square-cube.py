"""S15, Chapter 1, fig:exp-square-cube.

(a) A 3 by 3 square of unit squares, 3^2 = 9. (b) A 3 by 3 by 3 cube of unit cubes in an oblique view, 3^3 = 27:
the front face, the top face and the right face are drawn with their grids.
"""
from mhb.figlib import WIDE, figure, style

N = 3
DX, DY = 0.5, 0.38   # the oblique step for one unit of depth
assert N ** 2 == 9 and N ** 3 == 27


def o(x, y, z):
    """The oblique picture of the point (x, y, z): x to the right, y up, z into the page."""
    return (x + DX * z, y + DY * z)


@figure("s15-exp-square-cube", size=(WIDE, 2.0), panels=2, alt="Left: a square cut into 3 rows of 3 small squares. Right: a cube cut into 3 layers of 3 by 3 small cubes.")
def square_cube(a, b):
    a.region([(0, 0), (N, 0), (N, N), (0, N)], color="accent", k=0.8)
    for i in range(N + 1):
        a.segment((i, 0), (i, N), color="accent", width=style.VECTOR)
        a.segment((0, i), (N, i), color="accent", width=style.VECTOR)
    a.label((N / 2, 0), "3", pos="below", size="footnotesize")
    a.label((0, N / 2), "3", pos="left", size="footnotesize")
    a.caption = r"$3^2 = 9$"
    front = [o(0, 0, 0), o(N, 0, 0), o(N, N, 0), o(0, N, 0)]
    top = [o(0, N, 0), o(N, N, 0), o(N, N, N), o(0, N, N)]
    right = [o(N, 0, 0), o(N, 0, N), o(N, N, N), o(N, N, 0)]
    b.region(front, color="accent", k=0.8)
    b.region(top, color="accent", k=0.6)
    b.region(right, color="accent", k=0.7)
    for i in range(N + 1):
        b.segment(o(i, 0, 0), o(i, N, 0), color="accent", width=style.VECTOR)
        b.segment(o(0, i, 0), o(N, i, 0), color="accent", width=style.VECTOR)
        b.segment(o(i, N, 0), o(i, N, N), color="accent", width=style.VECTOR)
        b.segment(o(0, N, i), o(N, N, i), color="accent", width=style.VECTOR)
        b.segment(o(N, 0, i), o(N, N, i), color="accent", width=style.VECTOR)
        b.segment(o(N, i, 0), o(N, i, N), color="accent", width=style.VECTOR)
    b.label(o(N / 2, 0, 0), "3", pos="below", size="footnotesize")
    b.label(o(0, N / 2, 0), "3", pos="left", size="footnotesize")
    b.label(o(N, 0, N / 2), "3", pos="below right", size="footnotesize")
    b.caption = r"$3^3 = 27$"
