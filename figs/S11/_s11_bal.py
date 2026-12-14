"""Helpers for the figures of S11 Chapter 5 (tag bal): a balance drawn as a panel with its lower left at (0, 0)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

HALF, PAN = 1.7, 2.5


def width(half=HALF, pan=PAN) -> float:
    return 2 * half + pan


def scale_panel(a, b, c, d, value=None, cross_left=(0, 0), cross_right=(0, 0), half=HALF, pan=PAN) -> tuple[str, float]:
    """The balance of a x + b = c x + d as a panel; the sides go in the caption, not under the pans."""
    w = width(half, pan)
    return balance_eq(a, b, c, d, "x", value=value, show=False, cross_left=cross_left, cross_right=cross_right,
                      ox=w / 2, half=half, pan=pan), w


def eq(a, b, c, d) -> str:
    return f"${lin(a, b)} = {lin(c, d)}$"
