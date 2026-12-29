"""F10, Chapter 1, fig:pshf-representables. The representable presheaves of three small categories.

(a) The chain 0 < 1 < 2. Row c shows y(c): at the stage k it has one element, the arrow k → c, when k ≤ c, and none
otherwise. So the rows form a triangle. (b) Graphs. y(V) is one vertex, and y(E) is one edge with its two ends: the
arrows s and t from V to E are its vertices, and 1_E is its edge. (c) The group Z/3 with one object. y(*) is Z/3
itself, and the generator g acts on the right by x ↦ x + 1, a cycle of three elements. The program computes each
of these from the definition y(c)(b) = Hom(b, c).
"""

import math

from mhb.figlib import FULL, figure

from _pshf import draw_graph

# (a) the chain
N = 3
chain = {(c, k): 1 if k <= c else 0 for c in range(N) for k in range(N)}
assert sum(chain.values()) == 6 and all(chain[(c, k)] == (k <= c) for c in range(N) for k in range(N))

# (b) graphs: Hom(V, V) = {1}, Hom(E, V) = {}, Hom(V, E) = {s, t}, Hom(E, E) = {1}
HOM = {("V", "V"): ["1_V"], ("E", "V"): [], ("V", "E"): ["s", "t"], ("E", "E"): ["1_E"]}
yV = (len(HOM[("V", "V")]), len(HOM[("E", "V")]))
yE = (len(HOM[("V", "E")]), len(HOM[("E", "E")]))
assert yV == (1, 0) and yE == (2, 1)
# the edge 1_E of y(E) has source 1_E s = s and target 1_E t = t
edge = ("s", "t")

# (c) Z/3 acting on itself on the right by addition
orbit = [(x, (x + 1) % 3) for x in range(3)]
assert sorted(b for _, b in orbit) == [0, 1, 2]

ALT = ("Three panels. Left: a grid with rows y(0), y(1), y(2) and columns for the stages 0, 1, 2; dots fill a "
       "triangle, one dot in row 0, two in row 1, three in row 2, with arrows of restriction from right to left. "
       "Middle: y(V), a single dot, and y(E), two dots s and t with an edge from s to t. Right: three dots 0, 1, 2 on "
       "a circle with arrows for the action of g.")


@figure("f10-pshf-representables", size=(FULL, 1.8), panels=3, alt=ALT, share=False)
def representables(a, b, c):
    for cc in range(N):
        a.text((-0.55, -0.55 * cc), f"$\\mathsf{{y}}({cc})$", pos="left", size="footnotesize")
        for k in range(N):
            if chain[(cc, k)]:
                a.point((0.6 * k, -0.55 * cc), color="accent", r=2.0)
                if k > 0:
                    a.arrow((0.6 * k - 0.1, -0.55 * cc), (0.6 * (k - 1) + 0.1, -0.55 * cc), color="muted")
    for k in range(N):
        a.text((0.6 * k, 0.4), f"${k}$", pos="center", size="footnotesize")
    a.caption = r"the chain $0 < 1 < 2$"
    b.point((0.0, 0.0), color="accent", r=2.0)
    b.text((0.0, -0.45), r"$\mathsf{y}(V)$", pos="center", size="footnotesize")
    draw_graph(b, [(0.8, 0.0), (1.8, 0.0)], [(0, 1)], color="accent", labels=["s", "t"], elabels=[r"1_E"],
               lpos=["below", "below"])
    b.text((1.3, -0.45), r"$\mathsf{y}(E)$", pos="center", size="footnotesize")
    b.caption = "graphs"
    pts = [(0.55 * math.cos(math.pi / 2 + 2 * math.pi * x / 3), 0.55 * math.sin(math.pi / 2 + 2 * math.pi * x / 3))
           for x in range(3)]
    draw_graph(c, pts, orbit, color="accent", labels=["0", "1", "2"], bends=[-0.25] * 3,
               elabels=["g", "g", "g"], lpos=["above", "left", "right"])
    c.caption = r"the group $\mathbb{Z}/3$"
