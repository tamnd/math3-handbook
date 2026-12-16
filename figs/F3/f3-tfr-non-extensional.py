"""F3, Chapter 4, fig:tfr-non-extensional. A well-founded relation that is not extensional: the points a and b have
the same predecessors, none, and c has both as predecessors. The collapse sends a and b to the empty set and c to
{empty set}, so it is not injective, and R is not isomorphic to membership on any set.

The program computes the collapse pi(x) = {pi(y) : y R x} with frozensets and checks that pi(a) = pi(b), and that c
has two predecessors but pi(c) has one element.
"""

from mhb.figlib import FULL, figure, tint

PRED = {"a": [], "b": [], "c": ["a", "b"]}
PI = {}
for x in "abc":
    PI[x] = frozenset(PI[y] for y in PRED[x])
assert PI["a"] == PI["b"] == frozenset()
assert len(PRED["c"]) == 2 and len(PI["c"]) == 1

P = {"a": (0.0, 0.0), "b": (1.0, 0.0), "c": (0.5, 1.0)}
E, S = (3.3, 0.0), (3.3, 1.0)

ALT = ("Left: points a and b on the bottom, with arrows from each of them to a point c above. Right: the empty set "
       "on the bottom and the set {empty set} above it, with one arrow. Dashed arrows in the accent colour send a and "
       "b both to the empty set, and c to the set {empty set}.")


@figure("f3-tfr-non-extensional", size=(FULL * 0.62, 1.55), alt=ALT)
def non_extensional(c):
    c.arrow((0.06, 0.1), (0.44, 0.9), width=0.6)
    c.arrow((0.94, 0.1), (0.56, 0.9), width=0.6)
    for x, p in P.items():
        c.point(p, x, pos="left" if x != "b" else "below")
    c.arrow((E[0], 0.12), (S[0], 0.88), width=0.6)
    c.point(E, r"\emptyset", pos="right")
    c.point(S, r"\{\emptyset\}", pos="right")
    c.path([(1.12, 0.0), (E[0] - 0.12, 0.0)], color="accent", width=0.6, dash="dashed", arrow="->")
    c.path([(0.05, -0.12), (1.6, -0.55), (E[0] - 0.1, -0.1)], smooth=True, color="accent", width=0.6,
           dash="dashed", arrow="->")
    c.path([(0.62, 1.0), (S[0] - 0.12, 1.0)], color="accent", width=0.6, dash="dashed", arrow="->")
    c.text((2.15, 1.25), "collapse", color="accent", size="small")
