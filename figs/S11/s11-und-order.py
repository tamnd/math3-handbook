"""S11, Chapter 6, fig:und-order. Undo 3x + 5 = 20 in two orders. (a) Subtract 5 first, then divide by 3: x = 5,
and the check 3 * 5 + 5 gives 20. (b) Divide by 3 first, then subtract 5: x = 5/3, and the check 3 * 5/3 + 5
gives 10, not 20. Both answers and both checks are computed here with exact fractions and asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

A, B, R = 3, 5, 20
W = 4.4


def fr(q):
    return f"\\tfrac{{{q.numerator}}}{{{q.denominator}}}" if q.denominator != 1 else f"{q.numerator}"


def column(lines, ok):
    out = f"\\filldraw[draw=ink, fill={'accent!15' if ok else 'white'}, line width={CONSTR}pt, rounded corners=3pt] (0,0) rectangle ({W},2.6);\n"
    for i, s in enumerate(lines):
        out += text(W / 2, 2.15 - i * 0.75, f"${s}$")
    return out


def tikz() -> str:
    good = Fraction(R - B, A)
    third = Fraction(R, A)
    bad = third - B
    cg, cb = A * good + B, A * bad + B
    assert good == 5 and bad == Fraction(5, 3) and cg == R and cb == 10
    a = column([f"{R} - {B} = {R - B}", f"{R - B} \\div {A} = {fr(good)}", f"{A} \\cdot {fr(good)} + {B} = {fr(cg)}"], True)
    b = column([f"{R} \\div {A} = {fr(third)}", f"{fr(third)} - {B} = {fr(bad)}", f"{A} \\cdot {fr(bad)} + {B} = {fr(cb)} \\neq {R}"], False)
    return panels([(a, W, "subtract first"), (b, W, "divide first")], gap=0.8, ycap=-0.15)
