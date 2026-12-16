"""F4, Chapter 9, fig:fla-matrix-map. The matrix of T(x, y, z) = (x + 2y, y + 3z).

Left: the unit vectors e_0, e_1, e_2 of Q^3, which Lean writes Pi.single j 1. Middle: the matrix matrixOf T, whose
column j is T e_j, each column in its own colour. Right: T x is the combination of the columns with the weights
x_0, x_1, x_2, and the example x = (1, 1, 1) gives (3, 4). The method: the program computes the columns from T and
checks the example against the matrix product.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2", "ᵥ": r"_v"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out).replace("$$", "") + "}"


def box(c, x, y, w, h, accent=False, fill=None):
    """A rounded box of width w and height h centred at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=fill if fill else (tint("accent", 0.88) if accent else tint("muted", 0.92)))


def T(v):
    x, y, z = v
    return np.array([x + 2 * y, y + 3 * z])


E = np.eye(3, dtype=int)
COLS = [T(E[j]) for j in range(3)]
M = np.column_stack(COLS)
assert (M == [[1, 2, 0], [0, 1, 3]]).all()
X = np.array([1, 1, 1])
assert (M @ X == T(X)).all() and (T(X) == [3, 4]).all()
COLOR = ["series1", "series2", "series3"]
DX, DY = 0.3, 0.26


def bracket(c, x0, x1, y0, y1):
    for x, s in ((x0, 1), (x1, -1)):
        c.segment((x + s * 0.06, y0), (x, y0), color="ink", width=0.6)
        c.segment((x, y0), (x, y1), color="ink", width=0.6)
        c.segment((x, y1), (x + s * 0.06, y1), color="ink", width=0.6)


def column(c, x, y, entries, color):
    n = len(entries)
    top = y + (n - 1) * DY / 2
    c.rounded_rect(x - 0.11, top - (n - 1) * DY - 0.12, x + 0.11, top + 0.12, 0.04, color=color, width=0.5,
                   fill=tint(color, 0.85))
    for k, e in enumerate(entries):
        c.text((x, top - k * DY), "$%d$" % e, size="small")


ALT = ("Left: three column vectors e0, e1, e2 with entries 1,0,0 and 0,1,0 and 0,0,1, in three colours, labelled "
       "Pi.single j 1. An arrow T leads to the middle: a two by three matrix in brackets with columns (1, 0), (2, 1) "
       "and (0, 3) in the same three colours, labelled matrixOf T, column j is T of e j. Right: T x equals x0 times "
       "(1, 0) plus x1 times (2, 1) plus x2 times (0, 3); for x = (1, 1, 1) this is (3, 4).")


@figure("f4-fla-matrix-map", size=(FULL, 1.9), alt=ALT)
def matrix_map(c):
    c.view(0.0, 5.15, 0.3, 1.75)
    for j in range(3):
        column(c, 0.3 + 0.45 * j, 1.0, E[j], COLOR[j])
        c.text((0.3 + 0.45 * j, 0.42), r"$\mathbf{e}_%d$" % j, size="small", color=COLOR[j])
    c.text((0.75, 1.65), tt("Pi.single j 1"), size="scriptsize")
    c.arrow((1.35, 1.0), (1.95, 1.0), width=0.8)
    c.text((1.65, 1.13), "$T$", size="small")
    x0 = 2.3
    for j in range(3):
        column(c, x0 + DX * j, 1.0, COLS[j], COLOR[j])
    bracket(c, x0 - 0.17, x0 + 2 * DX + 0.17, 0.72, 1.28)
    c.text((x0 + DX, 1.65), tt("matrixOf T"), size="scriptsize")
    c.text((x0 + DX, 0.42), r"column $j$ is $T\mathbf{e}_j$", size="scriptsize")
    xr = 3.35
    terms = " + ".join(r"x_%d\,\textcolor{%s}{(%d, %d)}" % (j, COLOR[j], COLS[j][0], COLS[j][1]) for j in range(3))
    c.text((xr, 1.2), r"$T\mathbf{x} = " + terms + "$", pos="right", size="small")
    c.text((xr, 0.75), r"$\mathbf{x} = (1, 1, 1)$: $T\mathbf{x} = (3, 4)$", pos="right", size="small")
    c.text((xr, 0.42), tt("A0 *ᵥ ![1, 1, 1] = ![3, 4]"), pos="right", size="scriptsize", color="muted")
