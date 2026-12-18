"""F7, Chapter 1, fig:ulc-capture. Capture in the step (λx.λy.xy)y.

Left, the body λy.xy of the redex, where y is to replace x. Middle, the result of a plain copy of y for x: the free y
falls under λy and is bound by it, so the copy changes what the term says. Right, the capture-avoiding substitution of
the text, which first renames λy to λy' and gives λy'.yy', where y stays free. The program checks the right tree against
f7kit.beta on indices and the Go function SubstNamed (ExampleSubstNamed), and checks that in the middle tree no
variable is free while in the right tree y is.
"""

from f7kit import beta, binders, draw_tree, key, named_at, parse, parse_named, show, to_index

from mhb.figlib import FULL, figure

BODY = parse_named("λy.xy")
NAIVE = parse_named("λy.yy")
GOOD = parse_named("λy'.yy'")
R = parse("(λx.λy.xy)y")
assert show(beta(R[1][1], R[2])) == "λy'.yy'" and key(to_index(GOOD)) == key(beta(R[1][1], R[2]))
FREE = {name: sorted(named_at(t, p)[1] for p, b in binders(t).items() if b is None)
        for name, t in [("body", BODY), ("naive", NAIVE), ("good", GOOD)]}
assert FREE == {"body": ["x"], "naive": [], "good": ["y"]}

H = 1.55
ALT = ("Three small trees. Left, λy over an @ of x and y, labelled λy.xy with x to be replaced by y; x is free. "
       "Middle, labelled plain copy, the tree λy over @ of y and y, where dashed arcs join both occurrences of y to "
       "λy, so the new y is captured. Right, labelled renamed first, the tree λy' over @ of y and y', where only y' "
       "is joined to λy' and y is free.")


@figure("f7-ulc-capture", size=(FULL, H), alt=ALT)
def capture(c):
    c.view(0, FULL, 0, H)
    top = 1.05
    for x0, m, title, sub in [(0.55, BODY, r"\lambda y.xy", r"[x := y]"),
                              (2.45, NAIVE, r"\lambda y.yy", "plain copy: $y$ captured"),
                              (4.35, GOOD, r"\lambda y'.yy'", "renamed first: $y$ free")]:
        draw_tree(c, m, (x0, top), dx=0.36, dy=0.36, bulge=0.14)
        c.label((x0 + 0.18, top + 0.33), title, pos="center", color="ink")
        if sub.startswith("["):
            c.label((x0 + 0.18, 0.1), sub, pos="center", color="series1")
        else:
            c.text((x0 + 0.18, 0.1), sub, pos="center", color="series1", size="small")
