"""A15, Chapter 11, fig:cfsg-uses. Theorems that stand on the classification."""

from mhb.figlib import figure, tint

LEFT = [("two generators", False), ("solvability on pairs", True), ("prime power index", False), ("4-transitive groups", False),
        ("Schreier's conjecture", False)]
RIGHT = ["Ore's conjecture", "McKay's conjecture", "Brauer's height zero conjecture", "Frobenius's conjecture",
         "isomorphism of graphs", "sizes of bases"]
assert (len(LEFT), len(RIGHT)) == (5, 6)

ALT = ("A shaded box in the middle has the words the classification. Five arrows go from it to boxes at the left: two generators, "
       "solvability on pairs, prime power index, 4-transitive groups, Schreier's conjecture. The box solvability on pairs has a "
       "dashed border. Six arrows go to boxes at the right: Ore's conjecture, McKay's conjecture, Brauer's height zero "
       "conjecture, Frobenius's conjecture, isomorphism of graphs, sizes of bases.")


@figure("a15-cfsg-uses", size=(5.35, 2.3), alt=ALT)
def uses(c):
    c.view(0, 5.23, 0, 2.18)
    cy = 1.09
    c.rounded_rect(1.93, cy - 0.17, 2.98, cy + 0.17, 0.05, width=0.9, fill=tint("accent", 0.82))
    c.text((2.455, cy), "the classification", size="footnotesize")

    def column(names, x0, x1, tip, start):
        n = len(names)
        for i, (name, dashed) in enumerate(names):
            y = cy + 0.37 * ((n - 1) / 2 - i)
            c.rounded_rect(x0, y - 0.125, x1, y + 0.125, 0.05, width=0.8, dash="dashed" if dashed else "solid")
            c.text(((x0 + x1) / 2, y), name, size="footnotesize")
            c.arrow((start, cy + 0.12 * ((n - 1) / 2 - i) / ((n - 1) / 2)), (tip, y), width=0.7)

    column(LEFT, 0.01, 1.42, 1.45, 1.92)
    column([(r, False) for r in RIGHT], 3.47, 5.22, 3.44, 2.99)
