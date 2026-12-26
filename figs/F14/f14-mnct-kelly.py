"""F14, Chapter 1, fig:mnct-kelly. The pentagon for X, I, A, B in the proof of Kelly's theorem.

The five outer corners are the five ways to bracket X I A B. The two inner objects are (XA)B and X(AB). Each arrow
from a corner to an inner object removes the unit. The program gives each arrow as a rule on bracketed words: a move of
brackets or the removal of I. It checks that each arrow has the stated source and target, and that the five faces and
the outer pentagon are closed by the arrows of the figure.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram

P = {"P1": ((("X", "I"), "A"), "B"), "P2": (("X", ("I", "A")), "B"), "P3": ("X", (("I", "A"), "B")),
     "P4": ("X", ("I", ("A", "B"))), "P5": (("X", "I"), ("A", "B")), "Q": (("X", "A"), "B"), "R": ("X", ("A", "B"))}


def al(t):
    (x, y), z = t
    return (x, (y, z))


def rho(t):
    assert t[1] == "I"
    return t[0]


def lam(t):
    assert t[0] == "I"
    return t[1]


ident = lambda t: t
on = lambda f, g: lambda t: (f(t[0]), g(t[1]))       # f ⊗ g
ARROWS = {("P1", "P2"): on(al, ident), ("P2", "P3"): al, ("P3", "P4"): on(ident, al), ("P1", "P5"): al,
          ("P5", "P4"): al, ("P1", "Q"): on(on(rho, ident), ident), ("P2", "Q"): on(on(ident, lam), ident),
          ("P5", "R"): on(rho, ident), ("P4", "R"): on(ident, lam), ("P3", "R"): on(ident, on(lam, ident)),
          ("Q", "R"): al}
for (s, t), f in ARROWS.items():
    assert f(P[s]) == P[t], (s, t)
FACES = {"triangle": ["P1 P2 Q", "P1 Q"], "nat": ["P2 P3 R", "P2 Q R"], "nat 2": ["P1 P5 R", "P1 Q R"],
         "triangle 2": ["P5 P4 R", "P5 R"], "?": ["P3 P4 R", "P3 R"], "outer": ["P1 P2 P3 P4", "P1 P5 P4"]}
used = set()
for name, routes in FACES.items():
    ends = set()
    for r in routes:
        k = r.split()
        steps = list(zip(k, k[1:]))
        assert all(s in ARROWS for s in steps)
        used |= set(steps)
        ends.add((k[0], k[-1]))
    assert len(ends) == 1                              # the two routes of a face have the same ends
assert used == set(ARROWS)

ALT = ("A pentagon with the corners ((XI)A)B on top, (XI)(AB) on the right, X(I(AB)) below right, X((IA)B) below left "
       "and (X(IA))B on the left. Inside are (XA)B and X(AB), with arrows that remove I from the corners. Of the five "
       "faces, two are marked triangle, two are marked nat, and the last one, at the bottom, has a question mark.")


def tex(t):
    return t if isinstance(t, str) else "".join(tex(s) if isinstance(s, str) else f"({tex(s)})" for s in t)


@figure("f14-mnct-kelly", size=(FULL, 3.1), alt=ALT)
def kelly(a):
    d = Diagram(a, size="small", label_size="scriptsize")
    at = {"P1": (4.3, 5.0), "P2": (0.0, 3.3), "P3": (1.2, 0.0), "P4": (7.4, 0.0), "P5": (8.6, 3.3),
          "Q": (3.2, 3.0), "R": (5.2, 1.75)}
    for k, p in at.items():
        d.obj(k, p, tex(P[k]), color="accent" if k in "QR" else "ink")
    d.arr("P1", "P2", r"\alpha_{X,I,A} \otimes 1", side="right", offset=0.1)
    d.arr("P2", "P3", r"\alpha_{X,IA,B}", side="right")
    d.arr("P3", "P4", r"1 \otimes \alpha_{I,A,B}", side="right")
    d.arr("P1", "P5", r"\alpha_{XI,A,B}", offset=0.05)
    d.arr("P5", "P4", r"\alpha_{X,I,AB}")
    d.arr("P1", "Q", r"(\rho_X \otimes 1) \otimes 1", side="left", color="muted")
    d.arr("P2", "Q", r"(1 \otimes \lambda_A) \otimes 1", side="right", color="muted")
    d.arr("Q", "R", r"\alpha_{X,A,B}", side="left")
    d.arr("P5", "R", r"\rho_X \otimes 1", side="right", color="muted")
    d.arr("P4", "R", r"1 \otimes \lambda_{AB}", side="right", color="muted")
    d.arr("P3", "R", r"1 \otimes (\lambda_A \otimes 1)", side="left", color="muted")
    for p, w in (((2.35, 3.62), "triangle"), ((2.1, 1.9), "nat"), ((5.7, 3.35), "nat"), ((7.1, 1.75), "triangle")):
        a.text(p, w, size="footnotesize", color="accent")
    a.text((4.6, 0.65), "?", size="normalsize", color="accent")
