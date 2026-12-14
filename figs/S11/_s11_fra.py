"""Extra helpers for the figures of S11 Chapter 8 (tag fra)."""
from __future__ import annotations


def times_rows(before: list[str], after: list[str], factor: str, dx: float = 1.6, y0: float = 1.4) -> str:
    """Two rows of an equation: the terms before and after both sides are multiplied by `factor`. The rows are
    lists of TeX pieces, terms and signs in turn (as ["\\tfrac{x}{3}", "+", "\\tfrac{x}{4}", "=", "7"]). An arrow
    with the factor goes down from each term (each piece at an even place) to its new form."""
    assert len(before) == len(after)
    out = ""
    for i, (b, a) in enumerate(zip(before, after)):
        x = i * dx
        out += f"\\node[ink] at ({x:.2f},{y0:.2f}) {{$\\displaystyle {b}$}};\n"
        out += f"\\node[ink] at ({x:.2f},0) {{$\\displaystyle {a}$}};\n"
        if i % 2 == 0:
            out += (f"\\draw[accent, line width=0.8pt, -{{Stealth[length=5pt]}}] ({x:.2f},{y0 - 0.38:.2f}) -- "
                    f"({x:.2f},0.32) node[midway, right, ink, font=\\small] {{${factor}$}};\n")
    return out
