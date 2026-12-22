"""A1, Chapter 3, fig:blocked-speed. Measured speed of three loops for the product of two n by n matrices.

The loops are MulEntries (the entry (i, j) as a sum over k, which reads B by columns), Mul (by rows, the loop of
alg:matrix-product) and MulTiled (tiles of size 64) of examples/A1/mat. The data are the times of
`go test -run XXX -bench Mul -benchtime 3x -count 3 ./A1/mat` on server3 (8 cores of an AMD EPYC, L2 4 MiB,
L3 8 MiB, a shared machine with load near 37), on 2026-12-15, in nanoseconds per product. The method: each point is
the best of the three runs, as 2 n^3 operations over the time, in billions per second; the program checks the claims
of the caption on these numbers.
"""

import math

from mhb.figlib import WIDE, figure, style

NS = [128, 256, 512, 1024]
TIMES = {                         # nanoseconds per product, three runs each
    "entries": [[19071506, 6921036, 6513473], [117686102, 125459491, 108347887],
                [1100103517, 1031095985, 1203590510], [21147386925, 21833564613, 18605076882]],
    "rows": [[4936129, 11232498, 88177370], [56331383, 70160535, 52132944],
             [548112643, 522855579, 555116919], [4758676483, 4258311885, 4425134194]],
    "tiled": [[11368254, 4881825, 6052920], [94003763, 62625402, 45831870],
              [434000095, 500132045, 607226131], [3924323135, 4283516799, 3816831035]],
}
SPEED = {k: [2 * n ** 3 / min(t) for n, t in zip(NS, ts, strict=True)] for k, ts in TIMES.items()}   # per ns
e, r, t = SPEED["entries"], SPEED["rows"], SPEED["tiled"]
assert all(a < b for a, b in zip(e, r, strict=True))                     # entries is the slowest
assert 4.0 < r[-1] / e[-1] < 5.0 and 4.5 < t[-1] / e[-1] < 5.5         # about one fifth at n = 1024
assert max(b / a for a, b in zip(e, r, strict=True)) < 4.5               # rows faster by up to about four times
assert all(c > b for b, c in zip(r[1:], t[1:], strict=True))             # tiled fastest from n = 256 on

STYLE = {"rows": ("accent", "solid", "by rows", -0.04), "tiled": ("ink", "solid", "tiled, $t = 64$", 0.04),
         "entries": ("muted", "dashed", "by entries", 0.0)}      # colour, dash, name, shift of the name


ALT = ("Three lines over n = 128, 256, 512 and 1024, on a scale from 0 to 1. Tiled, t = 64: from 0.86 down to 0.56. "
       "By rows: from 0.85 down to 0.5. By entries, dashed and lowest: 0.64, 0.31, 0.26 and 0.11.")


@figure("a1-blocked-speed", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def blocked_speed(c):
    xs = [math.log2(n) for n in NS]
    c.axes(6.8, 10.3, 0, 1.0, xlabel="n", ylabel="", xticks=xs, xticklabels=[str(n) for n in NS],
           yticks=[0, 0.25, 0.5, 0.75, 1.0], yticklabels=["0", "0.25", "0.5", "0.75", "1"], grid=True,
           origin=(6.8, 0), zero="")
    c.text((6.8, 1.12), "billions of operations per second", pos="right", size="footnotesize")
    for k, (color, dash, words, up) in STYLE.items():
        pts = list(zip(xs, SPEED[k], strict=True))
        width = style.CURVE if color == "accent" else style.VECTOR
        c.polyline(pts, color=color, width=width, dash=dash)
        for p in pts:
            c.point(p, color=color, r=1.8)
        c.text((xs[-1] + 0.08, SPEED[k][-1] + up), words, pos="right", color=color, size="footnotesize")
