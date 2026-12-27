"""S1, front matter (How to use this book), fig:meet-friends. Lan, Ben and Kim, the three friends of the book.

Method: each child is the kit person() at scale 1.9, three places 3.4 apart; Lan has two buns of hair, Ben a cap and Kim a bow, drawn from the place of the head, so that the three children differ in shape and not only in tint.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

S = 1.9
STEP = 3.4


def head(x: float, y: float) -> tuple[float, float]:
    return x, y + 0.92 * S


ALT = ("Three smiling children. Lan has two buns of hair, Ben wears a cap, and Kim has a bow in her hair.")


@figure("s1-meet-friends", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    kids = [("Lan", "accent!30"), ("Ben", "accent!60"), ("Kim", "accent!15")]
    for k, (name, fill) in enumerate(kids):
        x = k * STEP
        hx, hy = head(x, 0)
        r = 0.25 * S
        if name == "Lan":
            for side in (-1, 1):
                o += f"\\fill[accent!75,draw=ink,{THIN}] {pt(hx + side * r * 1.05, hy + r * 0.45)} circle ({f(r * 0.38)});\n"
        o += person(x, 0, S, fill)
        if name == "Ben":
            o += (f"\\fill[accent!75,draw=ink,{THIN}] {pt(hx - r * 1.02, hy + r * 0.25)} arc (180:0:{f(r * 1.02)}) -- cycle;\n"
                  f"\\fill[accent!75,draw=ink,{THIN}] {pt(hx + r * 0.6, hy + r * 0.25)} rectangle {pt(hx + r * 1.55, hy + r * 0.38)};\n")
        if name == "Kim":
            bx, by = hx + r * 0.55, hy + r * 0.95
            o += (f"\\fill[accent!75,draw=ink,{THIN}] {pt(bx, by)} -- {pt(bx - 0.32, by + 0.17)} -- {pt(bx - 0.32, by - 0.17)} -- cycle;\n"
                  f"\\fill[accent!75,draw=ink,{THIN}] {pt(bx, by)} -- {pt(bx + 0.32, by + 0.17)} -- {pt(bx + 0.32, by - 0.17)} -- cycle;\n"
                  f"\\fill[accent!75,draw=ink,{THIN}] {pt(bx, by)} circle (0.07);\n")
        o += text(x, -0.45, name, "\\Large", sans=True)
    return scaled(o, SCALE)
