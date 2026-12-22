"""G13, Chapter 5, fig:mph-chevalley. The three steps of the proof for the map (x, y) -> (x, xy)."""

from mhb.figlib import FULL, figure, tint

p = 5                                                # a check with the points over a small field
IMAGE = {(x, x * y % p) for x in range(p) for y in range(p)}
PLANE = {(u, v) for u in range(p) for v in range(p)}
assert {q for q in PLANE if q[0]} <= IMAGE and (0, 0) in IMAGE
assert not {(0, v) for v in range(1, p)} & IMAGE

R = 1.3
ROWS = [(r"Z = \mathbb{A}^2_k", r"W = D(u) \subseteq f(X)"), (r"Z = V(u)", r"W \cap f(X) = \varnothing"),
        (r"Z = V(u, v)", r"W = Z \subseteq f(X)")]
ALT = ("Three squares in a row. In the first the whole plane is coloured except the vertical line u = 0, which is dashed: the open "
       "part W lies in the image. In the second only the vertical line is left, drawn in grey with an open circle at the origin: W "
       "does not meet the image. In the third only the origin is left, a filled dot, and it lies in the image.")


@figure("g13-mph-chevalley", size=(FULL, 2.1), panels=3, alt=ALT)
def chevalley(*canvases):
    for k, (c, (z, w)) in enumerate(zip(canvases, ROWS)):
        c.path([(-R, -R), (R, -R), (R, R), (-R, R)], color="light" if k else "muted", width=0.6, closed=True,
               fill=None if k else tint("accent", 0.7), layer=0)
        if k == 0:
            c.segment((0, -R), (0, R), color="white", width=3.0)
            c.segment((0, -R), (0, R), color="muted", width=0.7, dash="dashed")
        if k == 1:
            c.segment((0, -R), (0, R), color="muted", width=1.6)
            c.point((0, 0), color="ink", hollow=True, r=3.0)
        if k == 2:
            c.point((0, 0), color="accent", r=3.0)
        c.label((0, R + 0.32), z, pos="center", size="footnotesize")
        c.label((0, -R - 0.36), w, pos="center", size="footnotesize")
