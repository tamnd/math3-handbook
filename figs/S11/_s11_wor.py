"""S11, Chapter 9: extra helpers for the figures of S11 Chapter 9 (word problems)."""
from _s11 import VECTOR


def vspan(x: float, y0: float, y1: float, label: str) -> str:
    """A vertical dimension line at x from y0 to y1, with a label (TeX math) on its right: the total of some bars."""
    t = 0.12
    return (f"\\draw[ink, line width={VECTOR}pt] ({x - t:.3f},{y0:.3f}) -- ({x + t:.3f},{y0:.3f}) "
            f"({x - t:.3f},{y1:.3f}) -- ({x + t:.3f},{y1:.3f});\n"
            f"\\draw[ink, line width={VECTOR}pt, {{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] ({x:.3f},{y0:.3f}) -- ({x:.3f},{y1:.3f});\n"
            f"\\node[ink, right] at ({x + 0.1:.3f},{(y0 + y1) / 2:.3f}) {{${label}$}};\n")


def rowlabel(x: float, y: float, words: str, h: float = 0.6) -> str:
    """The name of a bar, at the left of the bar whose lower left corner is (x, y)."""
    return f"\\node[ink, anchor=east] at ({x - 0.15:.3f},{y + h / 2:.3f}) {{{words}}};\n"

