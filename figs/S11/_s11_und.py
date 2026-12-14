"""Helpers for the figures of S11, Chapter 6 (Undo it). Only what _s11.py does not have."""
from _s11 import *


def back_row(x: float, y: float, back: list[str], bstart: str, bend: str, w: float = 1.35, gap: float = 1.0) -> str:
    """The back row of machine() on its own, at height y: the number bstart goes in on the right, the machines
    that undo the steps run from right to left (back[0] is the first undo step, drawn rightmost), and bend comes
    out on the left. It has the same length as a forward row of len(back) machines."""
    out = ""
    larrow = f"ink, line width={VECTOR}pt, {{Stealth[length=5pt]}}-"
    cx = x
    out += f"\\node[ink, anchor=east, font=\\large] at ({cx:.3f},{y:.3f}) {{${bend}$}};\n"
    for s in reversed(back):
        out += f"\\draw[{larrow}] ({cx + 0.05:.3f},{y:.3f}) -- ({cx + gap - 0.2:.3f},{y:.3f});\n"
        cx += gap
        out += machine_box(cx + w / 2, y, s, w, back=True)
        cx += w
    out += f"\\draw[{larrow}] ({cx + 0.25:.3f},{y:.3f}) -- ({cx + gap:.3f},{y:.3f});\n"
    out += f"\\node[ink, anchor=west, font=\\large] at ({cx + gap + 0.02:.3f},{y:.3f}) {{${bstart}$}};\n"
    return out


def belt_label(x: float, y: float, k: int, s: str, w: float = 1.35, gap: float = 1.0, back: bool = False) -> str:
    """A number on the belt after machine k (k = 1 is the first machine) of a row that starts at x. On a back
    row the funnel of the left machine is on this belt, so the number sits higher, clear of it."""
    xm = x + k * (gap + w) + gap / 2
    dx, dy = (0.05, 0.3) if back else (-0.1, 0.05)
    return f"\\node[accent!80!black, above, font=\\large] at ({xm + dx:.3f},{y + dy:.3f}) {{${s}$}};\n"


def three_rows(fwd: list[str], back: list[str], start: str, mid: str, end: str, bmid: str, bend: str,
               work: str, W: float = 1.35, GAP: float = 1.0) -> str:
    """Two machines (a) forward with the number on the belt, (b) back with its number on the belt, and (c) the
    worked line, each captioned by hand under its row."""
    cx = (0.6 + machine_width(len(fwd), W, GAP)) / 2
    out = machine(0.6, 0, fwd, start, end, w=W, gap=GAP)
    out += belt_label(0.6, 0, 1, mid, W, GAP)
    out += text(cx, -1.0, "(a) forward", anchor="north")
    out += back_row(0.6, -2.6, back, end, bend, W, GAP)
    out += belt_label(0.6, -2.6, 1, bmid, W, GAP, back=True)
    out += text(cx, -3.6, "(b) back", anchor="north")
    out += text(cx, -4.6, work, anchor="north")
    out += text(cx, -5.25, "(c) the work", anchor="north")
    return out
