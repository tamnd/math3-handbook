"""A1, Chapter 1, fig:r4-data-vector.

One day of sales in a shop is a vector in R^4: four counts, one per item, drawn as a column and as bars.

The method: the column is the table row in the order apples, bread, cheese, milk; the bars have heights
proportional to the entries.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, column  # noqa: E402

ITEMS = ["apples", "bread", "cheese", "milk"]
MONDAY = [4, 1, 2, 3]


def tikz() -> str:
    out = []
    # the table row
    for k, name in enumerate(ITEMS):
        x = 1.3 * k
        out.append(f"\\node[ink, font=\\small] at ({x},1.0) {{{name}}};")
        out.append(f"\\node[ink] at ({x},0.35) {{${MONDAY[k]}$}};")
    out.append("\\draw[muted] (-0.65,0.7) -- (4.55,0.7);")
    out.append("\\node[ink, font=\\small, anchor=east] at (-0.75,0.35) {Monday};")
    out.append(f"\\draw[accent, {VEC}] (5.0,0.65) -- (6.1,0.65);")
    out.append(column(MONDAY, (7.3, 0.65), "\\mathbf{q}"))
    out.append(f"\\draw[accent, {VEC}] (8.5,0.65) -- (9.6,0.65);")
    # bars
    x0 = 10.2
    out.append(f"\\draw[muted] ({x0 - 0.2},-0.8) -- ({x0 + 3.4},-0.8);")
    for k, c in enumerate(MONDAY):
        x = x0 + 0.85 * k
        h = 0.45 * c
        out.append(f"\\fill[accent!70] ({x},-0.8) rectangle ({x + 0.55},{-0.8 + h});")
        out.append(f"\\node[ink, font=\\scriptsize] at ({x + 0.275},{-0.8 + h + 0.2}) {{${c}$}};")
        out.append(f"\\node[ink, font=\\scriptsize, rotate=45, anchor=north east] at ({x + 0.4},-0.85) {{{ITEMS[k]}}};")
    return "\n".join(out)
