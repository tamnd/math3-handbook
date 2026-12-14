"""S1, Chapter 6, fig:fact-family. The number bond of 7 with parts 3 and 4, and the four facts that it gives.

Method: the four sentences are made from the whole and the two parts, and each one is checked by computing both sides.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

W, A, B = 7, 3, 4


def tikz() -> str:
    assert A + B == W
    facts = [(f"{A} + {B} = {W}", A + B == W), (f"{B} + {A} = {W}", B + A == W),
             (f"{W} - {A} = {B}", W - A == B), (f"{W} - {B} = {A}", W - B == A)]
    assert all(ok for _, ok in facts)
    o = bond(1.4, 1.5, str(W), str(A), str(B), r=0.55, dx=1.3, dy=1.7)
    for k, (s, _) in enumerate(facts):
        o += text(4.6, 2.0 - k * 0.95, f"${s}$", "\\LARGE", anchor="west")
    return scaled(o, SCALE)
