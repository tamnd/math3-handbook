"""A15, Chapter 5, fig:fusn-thompson. The normal series of the smallest counterexample, and the two estimates for |V : C_V(A)|."""

from mhb.figlib import FULL, figure, tint

ALT = ("Left: a diagram of subgroups. A line goes up from 1 to V = Z(Q), to Q, to K and to G. From Q another line goes to P and from P to G. The step from Q to K is marked as a "
       "q-group, the step from K to G as a p-group. Right: two number lines for the index of C_V(A) in V. In the upper one, for odd p, a bar goes from the left up to |A : A and Q| with a filled "
       "end, and a second bar starts there with an empty end and goes to the right. In the lower one, for p = 2, both bars have the filled end 2.")


@figure("a15-fusn-thompson", size=(FULL, 3.1), alt=ALT)
def thompson(c):
    n = {"1": (0, 0), "V": (0, 1.0), "Q": (0, 2.0), "K": (-1.1, 3.4), "P": (1.3, 3.0), "G": (0.2, 4.4)}
    for a, b, t, side in (("1", "V", "", ""), ("V", "Q", "", ""), ("Q", "K", "q", "left"), ("Q", "P", "", ""), ("K", "G", "p", "above left"), ("P", "G", "", "")):
        (x, y), (u, v) = n[a], n[b]
        c.segment((x, y), (u, v), color="accent" if t == "q" else "muted", width=1.8 if t == "q" else 1.0)
        if t:
            c.label(((x + u) / 2 - 0.05, (y + v) / 2), t + r"\text{-group}", pos=side, size="small", color="accent" if t == "q" else "ink")
    for k, (x, y) in n.items():
        c.point((x, y), r=2.4)
        c.label((x, y), {"V": "V = Z(Q)", "Q": "Q = O_p(G)"}.get(k, k), pos={"K": "left", "G": "above", "Q": "below right"}.get(k, "right"), size="small")
    x0, x1, m = 4.0, 10.4, 7.2
    c.label((m, 4.6), "|V : C_V(A)|", pos="center", size="small")
    for y, odd in ((3.1, True), (0.7, False)):
        c.arrow((x0, y), (x1, y), color="muted", width=0.8)
        c.label((x0 - 0.1, y), r"p > 2" if odd else "p = 2", pos="left", size="small")
        c.segment((x0 + 0.1, y + 0.3), (m, y + 0.3), color="ink", width=2.4)
        c.segment((m, y + 0.62), (x1 - 0.2, y + 0.62), color="accent", width=2.4)
        c.segment((m, y - 0.1), (m, y + 0.75), color="muted", width=0.7, dash="dashed")
        c.point((m, y + 0.3), color="ink", r=2.8)
        c.point((m, y + 0.62), color="accent", hollow=odd, r=2.8)
        c.label((m, y - 0.1), r"|A : A \cap Q|" + ("" if odd else " = 2"), pos="below", size="small")
        c.label((x0 + 1.4, y + 0.36), r"|A| \text{ maximal}", pos="above", size="small", color="ink")
        c.text((x1 - 1.6, y + 0.68), "fixed vectors", pos="above", size="small", color="accent")
