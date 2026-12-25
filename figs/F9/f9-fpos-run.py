"""F9, Chapter 4, fig:fpos-run. A decreasing sequence of conditions and the five dense sets that it enters."""

from mhb.figlib import FULL, figure, tint

RUN = ["", "...0", "...0.1", "1100.1", "1100.1", "110001"]
EVEN = "1010101010"
SETS = [lambda p: len(p) > 3 and p[3] != ".", lambda p: "1" in p[5:], lambda p: "110" in p,
        lambda p: any(a not in (".", b) for a, b in zip(p, EVEN)), lambda p: p.count("0") == p.count("1")]
IN = [[n for n, p in enumerate(RUN) if d(p)] for d in SETS]
assert IN == [[1, 2, 3, 4, 5], [2, 3, 4, 5], [3, 4, 5], [2, 3, 4, 5], [0, 2, 5]]
assert all(n + 1 in m for n, m in enumerate(IN))
assert all(all(a in (".", b) for a, b in zip(p, q)) for p, q in zip(RUN, RUN[1:]))

W = 2.0
ALT = ("Six conditions in a row: empty, dot dot dot 0, dot dot dot 0 dot 1, 1100 dot 1 twice, and 110001. Below them are "
       "five rows for the dense sets. The bar of D1 covers p1 to p5, D2 covers p2 to p5, D3 covers p3 to p5, D4 covers p2 "
       "to p5. The row of D5 has three separate bars at p0, p2 and p5. A ring marks p1 in D1, p2 in D2, and so on.")


def blocks(m):
    out = []
    for n in m:
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out


@figure("f9-fpos-run", size=(FULL * 0.95, 2.2), alt=ALT)
def run(c):
    for n, p in enumerate(RUN):
        c.label((W * n, 1.55), f"p_{n}", pos="center", size="footnotesize")
        s = "\\emptyset" if not p else p.replace(".", "{\\cdot}")
        c.label((W * n, 0.85), s, pos="center", size="footnotesize")
        if n:
            c.label((W * (n - 0.5), 1.55), "\\ge", pos="center", size="footnotesize", color="muted")
    for k, m in enumerate(IN):
        y = -0.75 * k
        c.label((-1.0, y), f"D_{k + 1}", pos="left", size="footnotesize", gap=2)
        for a, b in blocks(m):
            c.rounded_rect(W * a - 0.6, y - 0.27, W * b + 0.6, y + 0.27, 0.12, color="accent", width=0.7,
                           fill=tint("accent", 0.85))
        for n in range(len(RUN)):
            c.point((W * n, y), r=1.7, color="accent" if n in m else "muted", hollow=n not in m)
        c.circle((W * (k + 1), y), 0.2, color="accent", width=1.0)
