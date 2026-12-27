"""F13, Chapter 4, fig:gent-names. The name E h of the small example and the names of its parts, with rules and ordinals. The
program computes the ordinals as codes with the clauses for o(h), and checks that they fall on the way up.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def plus1(a):
    return a + ((),)


def osum(a, b):
    """The natural sum: all terms of both codes, in order."""
    return tuple(sorted(a + b, reverse=True))


def power(a):
    return (a,)


COMB, AXIOM = T.OMEGA, ()
STEP = plus1(AXIOM)
E_COMB, E_STEP, E_AXIOM = power(COMB), power(STEP), power(AXIOM)
RIGHT = r"\mathsf{E} \, \mathsf{Id}(X(3))"
# name, last rule, ordinal, centre, level
BOX = {
    "Eh": (r"\mathsf{E} h", "repetition", power(plus1(max(COMB, STEP))), 6.4, 0),
    "R": (r"\mathsf{R}_C \bigl( \mathsf{E} \, \mathsf{Comb}(X), \; \mathsf{E} \, \mathsf{Ex}^3(\mathsf{Id}(X(3))) \bigr)",
          "cut on $X(3)$", osum(E_COMB, E_STEP), 6.4, 1),
    "I": (r"\mathsf{I}_C^3(\mathsf{E} \, \mathsf{Comb}(X))", "repetition", E_COMB, 2.7, 2),
    "R2": (r"\mathsf{R}_C \bigl( \mathsf{E} \, \mathsf{Comb}(X), \; %s \bigr)" % RIGHT, "axiom",
           osum(E_COMB, E_AXIOM), 10.15, 2),
    "T": (r"\mathsf{I}_C^3(\mathsf{E}(\text{tooth } 3))", "exists, number 2", power(T.nat(6)), 2.7, 3),
}
EDGE = [("Eh", "R"), ("R", "I"), ("R", "R2"), ("I", "T")]
assert all(BOX[b][2] < BOX[a][2] for a, b in EDGE)
assert [T.tex(b[2]) for b in BOX.values()] == [
    r"\omega^{\omega + 1}", r"\omega^{\omega} + \omega", r"\omega^{\omega}", r"\omega^{\omega} + 1", r"\omega^{6}"]

HI = 2.82
ALT = ("Five boxes in a tree that grows from the bottom to the top. Bottom: E h, repetition, omega to the omega + 1. Above it: "
       "R C of E Comb(X) and E Ex 3 of Id(X(3)), cut on X(3), omega to the omega + omega. It has two boxes above it. Left: I "
       "C 3 of E Comb(X), repetition, omega to the omega. Right: R C of E Comb(X) and E Id(X(3)), axiom, omega to the omega "
       "and 1 more. Above the left box: I C 3 of E of the tooth number 3, exists with the number 2, omega to the 6.")


@figure("f13-gent-names", size=(FULL, HI), alt=ALT)
def names(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    h, step = 1.1, 1.85
    half = {"Eh": 2.3, "R": 3.2, "I": 2.3, "R2": 2.9, "T": 2.3}

    def y(level):
        return 0.15 + level * step

    for a, b in EDGE:
        (_, _, _, xa, la), (_, _, _, xb, lb) = BOX[a], BOX[b]
        x = xb if abs(xa - xb) < half[a] else xa + (half[a] - 0.5) * (1 if xb > xa else -1)
        c.arrow((x, y(la) + h + 0.03), (xb, y(lb) - 0.03), width=0.8)
    for k, (name, rule, o, x, level) in BOX.items():
        w, b = half[k], y(level)
        c.rounded_rect(x - w, b, x + w, b + h, 0.12, color="muted", width=0.7)
        c.label((x, b + 0.74), name, pos="center", size="small")
        c.text((x - w + 0.2, b + 0.27), rule, pos="right", size="footnotesize", color="muted", gap=0)
        c.label((x + w - 0.2, b + 0.27), T.tex(o), pos="left", size="footnotesize", color="accent", gap=0)
    assert y(3) + h < H
