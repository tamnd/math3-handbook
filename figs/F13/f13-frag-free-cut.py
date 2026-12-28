"""F13, Chapter 8, fig:frag-free-cut. Two derivations of the same sentence, with a free cut and without it.
"""

from mhb.figlib import FULL, figure, tint

HI = 1.98
ALT = ("Two derivations side by side, each with its end at the bottom. E of t stands for: there is y with P of t and y. Left: the end E of 5 comes from "
       "a cut, marked as free, with two premises, L and not L, E of 5. L comes from E of x by the rule for all. E of x comes from "
       "a cut that stays, with the premises E of 0 and not E of 0, E of x. The last one comes from an induction up to x. Right: the end E of 5 comes "
       "from the cut that stays, with the premises E of 0 and not E of 0, E of 5. The last one comes from an induction up to 5.")


@figure("f13-frag-free-cut", size=(FULL, HI), alt=ALT)
def free_cut(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)

    def seq(x, y, tex, w=0.75, **kw):
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.07, width=0.6, **({"fill": "white", "color": "ink"} | kw))
        c.label((x, y), tex, pos="center", size="footnotesize")

    def link(p, q):
        c.segment((p[0], p[1] - 0.27), (q[0], q[1] + 0.27), width=0.6, color="muted")

    free = {"fill": tint("accent", 0.7), "color": "accent"}
    top, step = H - 0.95, 1.12
    c.text((3.2, H - 0.18), "before", size="small")
    # left, from the top down
    a, b, d, e, f, g = (1.0, top), (3.7, top), (2.2, top - step), (2.2, top - 2 * step), (5.5, top - 2 * step), (3.9, top - 3 * step)
    for p, q in ((a, d), (b, d), (d, e), (e, g), (f, g)):
        link(p, q)
    seq(*a, "E(0)")
    seq(*b, r"\neg E(0), E(x)", 1.15)
    seq(*d, "E(x)")
    seq(*e, "L", **free)
    seq(*f, r"\neg L, E(\bar{5})", 1.0, **free)
    seq(*g, r"E(\bar{5})")
    c.text((b[0] + 1.25, b[1]), "induction", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((d[0] + 0.9, d[1]), "cut that stays", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((g[0] + 0.9, g[1]), "free cut", pos="right", size="footnotesize", color="accent", gap=0)
    # the arrow between
    mid = 7.95
    c.arrow((mid - 0.45, top - 1.5 * step), (mid + 0.45, top - 1.5 * step), width=1.4, color="accent")
    # right
    x = 10.4
    c.text((x, H - 0.18), "after", size="small")
    p, q, r = (9.2, top - 2 * step), (11.6, top - 2 * step), (x, top - 3 * step)
    link(p, r)
    link(q, r)
    seq(*p, "E(0)")
    seq(*q, r"\neg E(0), E(\bar{5})", 1.15)
    seq(*r, r"E(\bar{5})")
    c.text((q[0], q[1] + 0.5), "induction", size="footnotesize", color="muted")
    c.text((r[0] + 0.9, r[1]), "cut that stays", pos="right", size="footnotesize", color="muted", gap=0)
    c.label((x, top - 0.1), r"E(t) = \exists y \, P(t, y)", pos="center", size="footnotesize", color="muted")
    c.label((x, top - 0.6), r"L = \forall x \, E(x)", pos="center", size="footnotesize", color="muted")
