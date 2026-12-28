"""F13, Chapter 11, fig:pdic-bad-sequence. The smaller bad sequence of the proof, with n = 2.
"""

from mhb.figlib import FULL, figure

N = [4, 2, 3, 5, 6]   # n(l) for l = 0, ..., 4: the part p_l belongs to q_{n(l)}
J = min(range(len(N)), key=lambda l: N[l])
n = N[J]
assert (J, n) == (1, 2) and all(N[l] >= n for l in range(len(N)))
PATH = [("q", i) for i in range(n)] + [("p", l) for l in range(J, len(N))]
assert PATH[n] == ("p", J)
TOP = max(N)

HI = 2.2
ALT = ("Two rows. The upper row has the points q 0 to q 6 and dots. The lower row has five points and dots: the first is p 0, the next ones are p j, p j plus 1, p j plus 2 and p j plus 3. A dashed line joins each lower point with "
       "the member of the upper row that it is a part of: p 0 with q 4, p j with q 2, p j plus 1 with q 3, p j plus 2 with q 5, p j plus 3 with q 6. A thick colored path goes from q 0 to q 1, then down to p j, and on to the right along the lower row. "
       "The points q 2 to q 6 and p 0 are not on the path.")


@figure("f13-pdic-bad-sequence", size=(FULL, HI), alt=ALT)
def bad_sequence(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    hi, lo = h - 1.0, 1.0
    x0, dx = 1.0, 1.75
    px = {0: x0 + dx * 0.9}   # places of the lower row
    for l in range(J, len(N)):
        px[l] = x0 + dx * (n + 0.25 + (l - J) * 1.05)

    def at(k):
        kind, i = k
        return (x0 + dx * i, hi) if kind == "q" else (px[i], lo)

    for l, m in enumerate(N):
        c.segment(at(("q", m)), at(("p", l)), color="muted", width=0.7, dash="dashed")
    for a, b in zip(PATH, PATH[1:]):
        c.segment(at(a), at(b), color="accent", width=2.0)
    end = at(PATH[-1])
    c.arrow(end, (end[0] + 1.0, lo), color="accent", width=2.0)
    for i in range(TOP + 1):
        on = ("q", i) in PATH
        c.point(at(("q", i)), color="accent" if on else "ink", r=2.6 if on else 2.0)
        c.label((x0 + dx * i, hi + 0.42), f"q_{i}", pos="center", size="small", color="accent" if on else "ink")
    c.label((x0 + dx * TOP + 0.75, hi), r"\cdots", pos="center", size="small", color="muted")
    for l in range(len(N)):
        on = ("p", l) in PATH
        name = f"p_{l}" if l < J else "p_j" if l == J else f"p_{{j+{l - J}}}"
        c.point((px[l], lo), color="accent" if on else "ink", r=2.6 if on else 2.0)
        c.label((px[l], lo - 0.45), name, pos="center", size="small", color="accent" if on else "ink")
    c.label((px[0] + 1.0, lo), r"\cdots", pos="center", size="small", color="muted")
