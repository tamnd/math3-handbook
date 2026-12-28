"""A15, Chapter 11, fig:cfsg-outline. The division of the first proof into cases."""

from mhb.figlib import figure, tint

SPLIT = [("$|G|$ is odd", "Feit, Thompson 1963"), (r"2-rank at most 2", "Alperin, Brauer, Gorenstein 1970, 1973"),
         ("component type", "Aschbacher 1975, and others")]
E_CASES = [(r"$e(G) \ge 4$", "Gorenstein, Lyons 1983"), ("$e(G) = 3$", "Aschbacher 1981, 1983"),
           (r"$e(G) \le 2$", "Aschbacher, Smith 2004")]

ALT = ("A tree of cases. At the upper left stands a box with the words counterexample G. A vertical line goes down from it. "
       "Three lines go off to the right, one below the other. Each has a condition and ends at a shaded box with names and years. "
       "|G| is odd: Feit, Thompson 1963. 2-rank at most 2: Alperin, Brauer, Gorenstein 1970, 1973. Component type: Aschbacher "
       "1975, and others. The vertical line ends at the box characteristic 2 type. From this box three lines go to the right: "
       "e(G) at least 4: Gorenstein, Lyons 1983. e(G) = 3: Aschbacher 1981, 1983. e(G) at most 2: Aschbacher, Smith 2004.")


@figure("a15-cfsg-outline", size=(5.35, 2.9), alt=ALT)
def outline(c):
    c.view(0, 5.23, 0, 2.78)
    x0, xb = 0.35, 2.72

    def end(y, words):
        c.rounded_rect(xb, y - 0.14, 5.22, y + 0.14, 0.05, width=0.8, fill=tint("accent", 0.86))
        c.text(((xb + 5.22) / 2, y), words, size="footnotesize")

    c.rounded_rect(0.01, 2.49, 1.35, 2.77, 0.05, width=0.8)
    c.text((0.68, 2.63), "counterexample $G$", size="footnotesize")
    c.segment((x0, 2.49), (x0, 0.68), width=0.8)
    for i, (condition, names) in enumerate(SPLIT):
        y = 2.2 - 0.4 * i
        c.arrow((x0, y), (xb - 0.02, y), width=0.8)
        c.text((0.62, y), condition, pos="above right", size="footnotesize", gap=1.5)
        end(y, names)
    c.rounded_rect(0.01, 0.4, 1.35, 0.68, 0.05, width=0.8)
    c.text((0.68, 0.54), "characteristic 2 type", size="footnotesize")
    for i, (condition, names) in enumerate(E_CASES):
        y = 0.94 - 0.4 * i
        c.polyline([(1.35, 0.54), (1.55, 0.54), (1.55, y), (xb - 0.02, y)], width=0.8, arrow="->")
        c.text((1.72, y), condition, pos="above right", size="footnotesize", gap=1.5)
        end(y, names)
