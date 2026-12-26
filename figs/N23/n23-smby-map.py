"""N23, Chapter 3, fig:smby-map. The inclusions between the methods of the chapter, with 0 < k < l and 0 < q < r.

An arrow from A to B says that B sums each series that A sums, with the same sum. The program checks two examples that
show why two of the arrows do not turn: 1 - 2 + 3 - ... is (C, 2) but not (C, 1), and the series with the terms (-4)^n is (E, 2) but
not (E, 1).
"""

from mhb.figlib import FULL, figure, tint

s, c1 = [], []
for _n in range(200):
    s.append((s[-1] if s else 0) + (-1) ** _n * (_n + 1))
    c1.append(sum(s) / (_n + 1))
assert abs(c1[-1] - c1[-2]) > 0.4 and abs(sum((200 - i) * v for i, v in enumerate(s)) / (200 * 201 / 2) - 0.25) < 0.01
assert abs((1 - 4) / 2) > 1 and abs((2 - 4) / 3) < 1

ALT = ("Seven boxes with arrows from left to right. The box convergence has one arrow up to the right to (C, k) and one down "
       "to the right to (E, q). In the upper row arrows go from (C, k) to (C, l) and on to Abel. In the lower row arrows go "
       "from (E, q) to (E, r) and on to Borel.")

W, H = 1.5, 0.62


@figure("n23-smby-map", size=(FULL * 0.9, 1.7), alt=ALT)
def chart(c):
    boxes = {"start": ((0.4, 0), "convergence", 2.1), "ck": ((3.6, 1), "$(C, k)$", W), "cl": ((6.2, 1), "$(C, l)$", W),
             "abel": ((8.8, 1), "Abel", W), "eq": ((3.6, -1), "$(E, q)$", W), "er": ((6.2, -1), "$(E, r)$", W),
             "borel": ((8.8, -1), "Borel", W)}
    for key, ((x, y), words, w) in boxes.items():
        col = "ink" if key == "start" else "series1" if y > 0 else "series2"
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.14, color=col, width=0.7, fill=tint(col, 0.9))
        c.text((x, y), words, size="footnotesize")
    for p, q in (("ck", "cl"), ("cl", "abel"), ("eq", "er"), ("er", "borel")):
        (x0, y0), (x1, _) = boxes[p][0], boxes[q][0]
        c.arrow((x0 + W / 2 + 0.08, y0), (x1 - W / 2 - 0.08, y0), color="ink", width=0.9)
    for y in (1, -1):
        c.arrow((1.5, 0.22 * y), (3.6 - W / 2 - 0.08, 0.9 * y), color="ink", width=0.9)
