"""N16, Chapter 4, fig:wmx-opening. A disc of the torus after 0, 2, 4 and 8 steps of the cat map and of a translation.

The disc is a polygon. The image of the polygon is cut by the integer grid and its pieces are moved into the unit
square. After 8 steps of the cat map the strips are too thin to draw, so that square has the images of 4000 points of
the disc. The program asserts that the pieces have the area of the disc together, that the image is a thin ellipse,
and that the 4000 points have shares near 1/16 in the 16 equal boxes of the last square.
"""

import math

from mhb.figlib import FULL, figure

CENTER, R, STEPS, N = (0.35, 0.6), 0.2, (0, 2, 4, 8), 4000
MOVE = (math.sqrt(2) - 1, math.sqrt(3) - 1.6)


def power(n):
    a = (1, 0, 0, 1)
    for _ in range(n):
        a = (2 * a[0] + a[2], 2 * a[1] + a[3], a[0] + a[2], a[1] + a[3])
    return a


def disc(k):
    return [(CENTER[0] + R * math.cos(2 * math.pi * i / k), CENTER[1] + R * math.sin(2 * math.pi * i / k))
            for i in range(k)]


def clip(poly, k, c, sign):
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        dp, dq = sign * (p[k] - c), sign * (q[k] - c)
        if dp >= 0:
            out.append(p)
        if dp * dq < 0:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def pieces(poly):
    """The parts of the polygon in the squares of the integer grid, moved into the unit square."""
    out = []
    for i in range(math.floor(min(x for x, _ in poly)), math.floor(max(x for x, _ in poly)) + 1):
        col = clip(clip(poly, 0, i, 1), 0, i + 1, -1)
        if len(col) < 3:
            continue
        for j in range(math.floor(min(y for _, y in col)), math.floor(max(y for _, y in col)) + 1):
            q = clip(clip(col, 1, j, 1), 1, j + 1, -1)
            if len(q) >= 3 and area(q) > 0:
                out.append([(x - i, y - j) for x, y in q])
    return out


def cat_image(n, k):
    a = power(n)
    return [(a[0] * x + a[1] * y, a[2] * x + a[3] * y) for x, y in disc(k)]


FULLAREA = math.pi * R * R
CAT = {n: pieces(cat_image(n, k)) for n, k in ((0, 90), (2, 300), (4, 900))}
SHIFT = {n: pieces([(x + n * MOVE[0], y + n * MOVE[1]) for x, y in disc(90)]) for n in STEPS}
for q in list(CAT.values()) + list(SHIFT.values()):
    assert abs(sum(area(p) for p in q) - FULLAREA) < 2e-3 * FULLAREA * 2
assert len(CAT[4]) > 20 and all(len(q) <= 4 for q in SHIFT.values())

GOLD = (math.sqrt(5) - 1) / 2
A8 = power(8)
assert A8 == (1597, 987, 987, 610)
CLOUD = []
for i in range(N):
    r, t = R * math.sqrt((i + 0.5) / N), 2 * math.pi * i * GOLD
    x, y = CENTER[0] + r * math.cos(t), CENTER[1] + r * math.sin(t)
    CLOUD.append(((A8[0] * x + A8[1] * y) % 1.0, (A8[2] * x + A8[3] * y) % 1.0))
BOX = [0] * 16
for x, y in CLOUD:
    BOX[4 * int(4 * x) + int(4 * y)] += 1
assert min(BOX) > 0.85 * N / 16 and max(BOX) < 1.2 * N / 16, BOX

ALT = ("Two rows of four unit squares, for 0, 2, 4 and 8 steps. In the upper row a disc becomes a few slanted strips, "
       "then many thin parallel strips, and at the end points all over the square. In the lower row the disc keeps "
       "its shape and only changes its place.")


@figure("n16-wmx-opening", size=(FULL * 0.95, 2.9), alt=ALT)
def opening(c):
    s, gap, low = 2.95, 0.22, -3.2
    out = [r"\begin{tikzpicture}"]
    for col, n in enumerate(STEPS):
        for y0, polys in ((0.0, CAT.get(n)), (low, SHIFT[n])):
            x0 = col * (s + gap)
            if polys is None:
                dots = " ".join(f"({x0 + s * x:.3f},{y0 + s * y:.3f})--+(0,0)" for x, y in CLOUD)
                out.append(rf"\draw[draw=accent,line cap=round,line width=0.75pt] {dots};")
            for q in polys or []:
                p = "--".join(f"({x0 + s * x:.3f},{y0 + s * y:.3f})" for x, y in q)
                out.append(rf"\fill[accent] {p}--cycle;")
            out.append(rf"\draw[draw=ink,line width=0.8pt] ({x0:.3f},{y0:.3f}) rectangle ++({s},{s});")
        word = "step" if n == 1 else "steps"
        out.append(rf"\node[anchor=north,inner sep=0pt,text=ink] at ({x0 + s / 2:.3f},{low - 0.12:.3f}) "
                   rf"{{\footnotesize {n} {word}}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)
