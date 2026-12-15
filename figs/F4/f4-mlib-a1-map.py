"""F4, Chapter 5, fig:mlib-a1-map. The chapters of A1 and the folders of Mathlib that hold their content.

The folders and files were found in the Mathlib checkout of math3-lean on server3 (tag v4.36.0, commit fc4f59e5):
LinearAlgebra/Matrix/DotProduct.lean and Analysis/InnerProductSpace/PiL2.lean (Chapter 1),
LinearAlgebra/Matrix/Echelon (2), Data/Matrix and LinearAlgebra/Matrix (3), Algebra/Module/Submodule and
LinearAlgebra/Span (4), LinearAlgebra/Basis, LinearAlgebra/Dimension and LinearAlgebra/FiniteDimensional (5),
Algebra/Module/LinearMap and LinearAlgebra/Matrix/ToLin.lean (6), LinearAlgebra/Matrix/Determinant (7),
LinearAlgebra/Eigenspace (8), LinearAlgebra/Matrix/Stochastic.lean and Analysis/ODE (9),
Analysis/InnerProductSpace (10), Analysis/InnerProductSpace/Projection (11), Analysis/InnerProductSpace/Spectrum.lean
(12) and Analysis/InnerProductSpace/SingularValues.lean (13). Chapter 14 has no folder. The figure joins each
chapter to the folders of these paths, at the depth shown on the right. The program checks that each chapter but
the last has an edge and that each folder has one.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3", "ℂ": r"\mathbb{C}", "↑": r"\uparrow", "ₗ": r"_\ell",
       "⇑": r"\Uparrow", "•": r"\bullet", "∣": r"\mid", "⊆": r"\subseteq", "₀": r"_0"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, s, h=0.26, accent=False, size="footnotesize"):
    """A rounded box of width w and height h centred at (x, y) with Lean text s."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size=size)


CHAPTERS = ["Vectors", "Systems", "Matrices", "Spaces", "Dimension", "Linear maps", "Determinants", "Eigenvalues",
            "Markov, ODEs", "Orthogonality", "Least squares", "Symmetric", "SVD", "PCA"]
FOLDERS = ["Data/Matrix", "LinearAlgebra/Matrix", "Algebra/Module", "LinearAlgebra/Span", "LinearAlgebra/Basis",
           "LinearAlgebra/Dimension", "LinearAlgebra/FiniteDimensional", "LinearAlgebra/Eigenspace", "Analysis/ODE",
           "Analysis/InnerProductSpace"]
EDGES = {1: [1, 9], 2: [1], 3: [0, 1], 4: [2, 3], 5: [4, 5, 6], 6: [2, 1], 7: [1], 8: [7], 9: [1, 8], 10: [9],
         11: [9], 12: [9], 13: [9]}
assert sorted(EDGES) == list(range(1, 14))
assert sorted({f for fs in EDGES.values() for f in fs}) == list(range(len(FOLDERS)))

ALT = ("Two columns joined by lines. On the left the fourteen chapters of A1, on the right ten folders of Mathlib. "
       "LinearAlgebra/Matrix gets lines from Vectors, Systems, Matrices, Linear maps, Determinants and Markov. "
       "Analysis/InnerProductSpace gets lines from Vectors and from Orthogonality to SVD. Dimension goes to "
       "LinearAlgebra/Basis, Dimension and FiniteDimensional. PCA has no line.")

ROW_C, ROW_F = 0.185, 0.259
XC, XF = 1.2, 3.2


@figure("f4-mlib-a1-map", size=(FULL, 2.75), alt=ALT)
def a1map(c):
    yc = {i: 2.6 - (i - 1) * ROW_C for i in range(1, 15)}
    yf = {j: 2.6 - 0.12 - j * ROW_F for j in range(len(FOLDERS))}
    c.text((XC, 2.85), "A1 chapter", pos="left", size="scriptsize", color="muted")
    c.text((XF, 2.85), "Mathlib folder", pos="right", size="scriptsize", color="muted")
    for i, name in enumerate(CHAPTERS, start=1):
        c.text((XC, yc[i]), f"{i} {name}", pos="left", size="scriptsize", color="muted" if i == 14 else "ink")
    for j, f in enumerate(FOLDERS):
        c.text((XF, yf[j]), tt(f), pos="right", size="scriptsize")
    for i, fs in EDGES.items():
        for j in fs:
            acc = j == 9
            c.segment((XC + 0.05, yc[i]), (XF - 0.05, yf[j]), color="accent" if acc else "ink", width=0.45)
    c.text((XC + 0.1, yc[14]), "no folder", pos="right", size="tiny", color="muted")
