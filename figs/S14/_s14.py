"""Helpers for the figures of S14 Linear Functions.

Each helper draws on a Canvas of mhb.figlib and computes every position from the numbers of the mathematics. A
helper asserts the fact that its picture shows: a point of a line satisfies the equation of the line, a slope
triangle has the rise and the run of its two points, two lines meet at the solution of their system. So a picture
can never disagree with the text that uses it.

Shapes carry the meaning, so that a figure reads in grey: the main line is solid and thick, a second line is dashed,
a slope triangle has a light tint, and a region of a linear inequality has a light tint with a dashed edge when the
edge is not part of the region.
"""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import FILL, tint

LINE = 1.1           # the width of a graph line, in points


# ---------------------------------------------------------------------------------------------------- numbers
def nf(v) -> str:
    """A number as the text prints it in math: -3, 2.5, \\tfrac{1}{3}. Numbers of 10,000 and more get 10{,}000."""
    if isinstance(v, str):
        return v
    q = Fraction(v).limit_denominator(10000) if isinstance(v, float) else Fraction(v)
    sign = "-" if q < 0 else ""
    q = abs(q)
    if q.denominator == 1:
        n = q.numerator
        return sign + (f"{n:,}".replace(",", "{,}") if n >= 10000 else str(n))
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return sign + f"{float(q):.6f}".rstrip("0").rstrip(".")
    return f"{sign}\\tfrac{{{q.numerator}}}{{{q.denominator}}}"


# ---------------------------------------------------------------------------------------------------- plane
def plane(c, x0, x1, y0, y1, ux: float = 0.5, uy: float | None = None, xstep=1, ystep=1, xevery=1, yevery=1,
          names=("x", "y"), grid: bool = True, size: str = "scriptsize", numbers: bool = True, origin: bool = True,
          at=(0.0, 0.0)):
    """A coordinate plane for x from x0 to x1 and y from y0 to y1, with a canvas length ux for one unit of x and
    uy for one unit of y. A light grid line at each multiple of xstep and ystep, and a number at every xevery-th
    and yevery-th grid line. The axes cross at (0, 0) when 0 is in the window, and at the lower left corner
    otherwise. at moves the whole plane on the canvas. names are the words or letters at the ends of the axes (math when one letter). Gives back the
    function that turns a point (x, y) into its place on the canvas."""
    uy = ux if uy is None else uy
    P = lambda p: (at[0] + float(p[0]) * ux, at[1] + float(p[1]) * uy)
    xs, ys = Fraction(xstep), Fraction(ystep)
    gx = [x0 + k * xs for k in range(int((Fraction(x1) - x0) / xs) + 1)]
    gy = [y0 + k * ys for k in range(int((Fraction(y1) - y0) / ys) + 1)]
    if grid:
        for k in gx:
            c.path([P((k, y0)), P((k, y1))], color="light", width=0.4)
        for k in gy:
            c.path([P((x0, k)), P((x1, k))], color="light", width=0.4)
    ax = 0 if x0 <= 0 <= x1 else x0
    ay = 0 if y0 <= 0 <= y1 else y0
    ex, ey = 0.6 / ux, 0.6 / uy
    c.path([P((x0 - (0.4 / ux if x0 < 0 else 0), ay)), P((x1 + ex, ay))], color="ink", width=0.7, arrow="->")
    c.path([P((ax, y0 - (0.4 / uy if y0 < 0 else 0))), P((ax, y1 + ey))], color="ink", width=0.7, arrow="->")
    for name, p, pos in ((names[0], (x1 + ex, ay), "below"), (names[1], (ax, y1 + ey), "left")):
        if len(name) == 1:
            c.label(P(p), name, pos=pos, size="small", gap=2)
        else:
            c.text(P(p), name, pos="right" if pos == "below" else "above", size="footnotesize")
    if numbers:
        for i, k in enumerate(gx):
            if k != ax and (k - x0) / xs % xevery == 0:
                c.label(P((k, ay)), nf(k), pos="below", size=size, gap=2)
        for i, k in enumerate(gy):
            if k != ay and (k - y0) / ys % yevery == 0:
                c.label(P((ax, k)), nf(k), pos="left", size=size, gap=2)
        if origin:
            c.label(P((ax, ay)), nf(0) if (ax, ay) == (0, 0) else "", pos="below left", size=size, gap=1.5)
    return P


def clip(m, b, x0, x1, y0, y1):
    """The two ends of the part of the line y = m x + b inside the box, or None when the line misses the box."""
    m, b = Fraction(m), Fraction(b)
    pts = []
    for x in (x0, x1):
        y = m * x + b
        if y0 <= y <= y1:
            pts.append((Fraction(x), y))
    if m != 0:
        for y in (y0, y1):
            x = (y - b) / m
            if x0 <= x <= x1:
                pts.append((x, Fraction(y)))
    pts = sorted(set(pts))
    if len(pts) < 2:
        return None
    return pts[0], pts[-1]


def line(c, P, m, b, box, color: str = "accent", width: float = LINE, dash: str = "solid", arrow: str = "<->",
         label: str | None = None, at=None, pos: str = "right", size: str = "small"):
    """The line y = m x + b inside box = (x0, x1, y0, y1), with arrows at both ends. label (math) sits at the
    point of the line with the first coordinate at (or at the upper end when at is None). Gives back the ends."""
    ends = clip(m, b, *box)
    assert ends is not None, "the line misses the box"
    c.path([P(ends[0]), P(ends[1])], color=color, width=width, dash=dash, arrow=arrow)
    if label:
        q = ends[1] if at is None else (Fraction(at), Fraction(m) * Fraction(at) + Fraction(b))
        c.label(P(q), label, pos=pos, size=size, color="ink", gap=2.5)
    return ends


def vline(c, P, k, box, color: str = "accent", width: float = LINE, dash: str = "solid", label: str | None = None,
          pos: str = "right"):
    """The vertical line x = k inside the box."""
    x0, x1, y0, y1 = box
    c.path([P((k, y0)), P((k, y1))], color=color, width=width, dash=dash, arrow="<->")
    if label:
        c.label(P((k, y1)), label, pos=pos, size="small", gap=2.5)


def on_line(p, m, b) -> bool:
    return Fraction(p[1]) == Fraction(m) * Fraction(p[0]) + Fraction(b)


def dot(c, P, p, label: str | None = None, pos: str = "above left", color: str = "accent", hollow: bool = False,
        r: float = 2.4, size: str = "small", check=None):
    """A dot at the point p, with an optional label (math). check = (m, b) asserts that p is on y = m x + b."""
    if check is not None:
        assert on_line(p, *check), f"{p} is not on y = {check[0]} x + {check[1]}"
    c.point(P(p), color=color, r=r, hollow=hollow)
    if label:
        c.label(P(p), label, pos=pos, size=size, gap=r + 2.0)


def slope_triangle(c, P, p, q, run: str | None = None, rise: str | None = None, color: str = "ink",
                   fill: float = 0.85, below: bool = True, size: str = "small"):
    """The slope triangle from p to q: across from p to the corner, then up or down to q. The legs carry the run
    q.x - p.x and the rise q.y - p.y (by default as numbers). below=False goes up first, then across. Gives back
    the slope rise / run."""
    (x1, y1), (x2, y2) = p, q
    corner = (x2, y1) if below else (x1, y2)
    c.polygon([P(p), P(corner), P(q)], fill=tint("accent", fill), color=None, layer=FILL)
    c.path([P(p), P(corner), P(q)], color=color, width=0.7, dash="dashed")
    r_, s_ = Fraction(x2) - Fraction(x1), Fraction(y2) - Fraction(y1)
    run = nf(r_) if run is None else run
    rise = nf(s_) if rise is None else rise
    if below:
        hx, hy = ((Fraction(x1) + Fraction(x2)) / 2, y1)
        vx, vy = (x2, (Fraction(y1) + Fraction(y2)) / 2)
        hpos = "below" if s_ > 0 else "above"
        vpos = "right" if r_ > 0 else "left"
    else:
        hx, hy = ((Fraction(x1) + Fraction(x2)) / 2, y2)
        vx, vy = (x1, (Fraction(y1) + Fraction(y2)) / 2)
        hpos = "above" if s_ > 0 else "below"
        vpos = "left" if r_ > 0 else "right"
    if run:
        c.label(P((hx, hy)), run, pos=hpos, size=size, gap=2)
    if rise:
        c.label(P((vx, vy)), rise, pos=vpos, size=size, gap=2)
    return s_ / r_ if r_ != 0 else None


def half_plane(c, P, m, b, box, above: bool = True, k: float = 0.82, edge: bool = True, strict: bool = False,
               label: str | None = None, at=None, color: str = "accent"):
    """The points of the box above (or below) the line y = m x + b, as a tinted region. The edge is solid when it
    belongs to the region and dashed when it does not (strict). Gives back the ends of the edge."""
    x0, x1, y0, y1 = box
    m, b = Fraction(m), Fraction(b)
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    f = lambda p: Fraction(p[1]) - (m * Fraction(p[0]) + b)
    pts = []
    for i in range(4):
        u, v = corners[i], corners[(i + 1) % 4]
        fu, fv = f(u), f(v)
        if (fu >= 0) == above or fu == 0:
            pts.append(u)
        if (fu > 0 and fv < 0) or (fu < 0 and fv > 0):
            t = fu / (fu - fv)
            pts.append((Fraction(u[0]) + t * (Fraction(v[0]) - Fraction(u[0])),
                        Fraction(u[1]) + t * (Fraction(v[1]) - Fraction(u[1]))))
    c.polygon([P(p) for p in pts], fill=tint(color, k), color=None, layer=FILL)
    ends = None
    if edge:
        ends = line(c, P, m, b, box, color="ink", dash="dashed" if strict else "solid", label=label, at=at)
    return ends


def meet(m1, b1, m2, b2):
    """The point where y = m1 x + b1 meets y = m2 x + b2 (the slopes must differ)."""
    m1, b1, m2, b2 = map(Fraction, (m1, b1, m2, b2))
    assert m1 != m2
    x = (b2 - b1) / (m1 - m2)
    return (x, m1 * x + b1)


# ---------------------------------------------------------------------------------------------------- tables
def table(c, rows, at=(0.0, 0.0), cw: float = 0.8, rh: float = 0.55, first: float | None = None,
          size: str = "small", head: bool = True):
    """A table of values with the top left corner at `at`: rows is a list of rows, each a list of cells (math).
    The first column has the width `first` (default cw) and a light tint when head is True. Gives back the
    function that turns (row, column) into the centre of that cell."""
    x0, y0 = at
    first = cw if first is None else first
    n = len(rows[0])
    xs = [x0] + [x0 + first + k * cw for k in range(n)]
    w = xs[-1] - x0
    if head:
        c.polygon([(x0, y0), (x0 + first, y0), (x0 + first, y0 - rh * len(rows)), (x0, y0 - rh * len(rows))],
                  fill=tint("accent", 0.88), color=None, layer=FILL)
    for i in range(len(rows) + 1):
        c.path([(x0, y0 - i * rh), (x0 + w, y0 - i * rh)], color="ink", width=0.6)
    for x in xs:
        c.path([(x, y0), (x, y0 - rh * len(rows))], color="ink", width=0.6)
    centre = lambda i, j: ((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * rh)
    for i, row in enumerate(rows):
        assert len(row) == n
        for j, cell in enumerate(row):
            if cell != "":
                c.label(centre(i, j), cell, pos="center", size=size)
    return centre


def hop(c, p, q, text: str, up: bool = True, h: float = 0.28, color: str = "accent", size: str = "footnotesize"):
    """A small curved arrow from p to q (above when up, else below) with its label, for the steps of a table."""
    s = 1 if up else -1
    pts = [(p[0] + (q[0] - p[0]) * t, p[1] + s * 4 * h * t * (1 - t)) for t in [k / 20 for k in range(21)]]
    c.path(pts, color=color, width=0.7, arrow="->")
    c.label(((p[0] + q[0]) / 2, p[1] + s * h), text, pos="above" if up else "below", size=size, color=color, gap=1)
