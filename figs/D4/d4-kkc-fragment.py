"""D4, Chapter 12, fig:kkc-fragment. A set S of the family, the random set W, the member S'' of the family inside
W and S together with the fewest points outside W, and the minimal fragment T = S'' minus W.

The method: the ground set has 11 points, placed in the plane. The family H has four members: S, S'', a member V
inside the union of W and S with three points outside W, and a member U with a point outside both. The program
computes the fragment as in the function Fragment of the Go package: among the members of H inside the union of W
and S, it takes one with the fewest points outside W. It checks that this member is S'', that T has 2 points, lies
inside S and misses W, and that the members inside the union all contain T, as the counting lemma says.
"""

from mhb.figlib import WIDE, figure

P = {
    "w1": (0.45, 1.45), "w2": (0.45, 0.6), "w3": (1.1, 1.5),
    "a1": (1.4, 0.55), "a2": (2.0, 0.55),
    "ws": (2.75, 1.4),
    "s1": (3.6, 1.35), "s2": (4.5, 1.45),
    "t1": (4.35, 0.55), "t2": (5.25, 0.55),
    "o1": (6.6, 1.0),
}
W = {"w1", "w2", "w3", "a1", "a2", "ws"}
S = {"ws", "s1", "s2", "t1", "t2"}
S2 = {"a1", "a2", "t1", "t2"}
V = {"w3", "s1", "s2", "t1"}
U = {"w1", "s1", "o1"}
H = [S, V, S2, U]


def fragment(h, s, w):
    best = None
    for u in h:
        if u <= w | s and (best is None or len(u - w) < len(best - w)):
            best = u
    return best, best - w


best, T = fragment(H, S, W)
assert best == S2 and T == {"t1", "t2"}
assert T <= S and not T & W
inside = [u for u in H if u <= W | T]
assert inside == [S2] and all(T <= u for u in inside)
assert len(S - W) == 4 and len(V - W) == 3 and not U <= W | S


ALT = ("Eleven dots. A box on the left marks W, a box on the right marks S, and they overlap in one dot. A dashed "
       "box along the bottom marks S'', with two dots in W and two dots in S outside W. These two dots, larger, "
       "are the fragment T. One more dot lies outside both boxes.")


@figure("d4-kkc-fragment", size=(WIDE, 1.7), aspect="auto", alt=ALT)
def frag(c):
    c.rounded_rect(0.1, 0.2, 3.0, 1.85, 0.3, color="muted", width=0.8)
    c.rounded_rect(2.5, 0.25, 5.65, 1.8, 0.3, color="ink", width=0.8)
    c.rounded_rect(1.15, 0.3, 5.5, 0.82, 0.22, color="accent", width=0.8, dash="dashed")
    for k, p in P.items():
        if k in T:
            c.point(p, r=2.6, color="accent")
        else:
            c.point(p, r=1.7, color="ink")
    c.label((0.1, 1.85), "W", pos="above right", size="footnotesize")
    c.label((5.65, 1.8), "S", pos="above left", size="footnotesize")
    c.label((1.15, 0.56), "S''", pos="left", size="footnotesize", color="accent")
    c.brace((5.45, 0.17), (4.15, 0.17), "T", size="footnotesize")
