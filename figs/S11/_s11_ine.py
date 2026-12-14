"""Helpers for the figures of S11 Chapter 10: a test point above a number line."""
from _s11 import *


def test_point(v, lo, unit_cm, x0, label: str, ok: bool, y: float = 0.0, h: float = 0.7) -> str:
    """A test number v: a small triangle above the line, and above it the check in math with 'true' or 'false'."""
    x = nl_x(v, lo, unit_cm, x0)
    fill = "ink" if ok else "white"
    out = f"\\filldraw[draw=ink, fill={fill}, line width={VECTOR}pt] ({x:.3f},{y + 0.2:.3f}) -- ({x - 0.12:.3f},{y + 0.4:.3f}) -- ({x + 0.12:.3f},{y + 0.4:.3f}) -- cycle;\n"
    out += text(x, y + h, label, size="\\small")
    out += text(x, y + h + 0.42, "true" if ok else "false", size="\\small", color="ink")
    return out
