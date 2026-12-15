"""F4, Chapter 5, fig:mlib-imports-slice. The imports of Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean, two
levels down.

The edges are in data/mlib-lemmas-slice.csv, written by TestMathlib of examples/F4/mathlibstats on server3 from the
checkout of the pin (tag v4.36.0, commit fc4f59e5) with Below(files, root, 2). The program checks that the slice has
4 files at the first level and 12 at the second, and that each file of the second level has one parent in the
slice, so that the drawing is a tree. The same run counted 1394 files of Mathlib that the file needs, itself
included, by following the imports to the end.
"""

import csv
from pathlib import Path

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


def load():
    with open(Path(__file__).parent / "data" / "mlib-lemmas-slice.csv", newline="", encoding="utf-8") as f:
        return [(r["from"].removeprefix("Mathlib."), r["to"].removeprefix("Mathlib.")) for r in csv.DictReader(f)]


EDGES = load()
ROOT = "LinearAlgebra.FiniteDimensional.Lemmas"
L1 = [b for a, b in EDGES if a == ROOT]
L2 = [b for a, b in EDGES if a in L1]
assert len(L1) == 4 and len(L2) == 12 and len(set(L2)) == 12 and not set(L2) & set(L1 + [ROOT])
PARENT = {b: a for a, b in EDGES if a in L1}

H, ROW = 0.17, 0.215
X0, W0 = 0.6, 1.15
X1, W1 = 2.45, 1.65
X2, W2 = 4.475, 1.5


def short(n):
    """The name without the prefix LinearAlgebra., which the caption states once."""
    return n.removeprefix("LinearAlgebra.")


assert max(len(short(n)) for n in L1) * 0.044 < W1 and max(len(short(n)) for n in L2) * 0.044 < W2
Y2 = {n: (len(L2) - 1 - i) * ROW for i, n in enumerate(L2)}
Y1 = {p: sum(Y2[n] for n in L2 if PARENT[n] == p) / sum(PARENT[n] == p for n in L2) for p in L1}
Y0 = sum(Y1.values()) / len(Y1)

ALT = ("Three columns of boxes linked by arrows from left to right; names in the folder LinearAlgebra are shown "
       "without that prefix. On the left, FiniteDimensional.Lemmas. In the middle, the four files it imports: Dimension.DivisionRing, Dimension.FreeAndStrongRankCondition,"
       " FiniteDimensional.Basic and Tactic.IntervalCases. On the right, the twelve files that these import, such "
       "as Dimension.RankNullity, Matrix.ToLin and Tactic.NormNum. Below: 1394 files in all.")


def node(c, x, y, w, s, accent=False):
    box(c, x, y, w, s, h=H, accent=accent, size="tiny")


@figure("f4-mlib-imports-slice", size=(FULL, 2.75), alt=ALT)
def slice_(c):
    node(c, X0, Y0, W0, short(ROOT), accent=True)
    for p in L1:
        node(c, X1, Y1[p], W1, short(p))
        c.arrow((X0 + W0 / 2, Y0), (X1 - W1 / 2 - 0.01, Y1[p]), width=0.5)
    for n in L2:
        node(c, X2, Y2[n], W2, short(n))
        p = PARENT[n]
        c.arrow((X1 + W1 / 2, Y1[p]), (X2 - W2 / 2 - 0.01, Y2[n]), width=0.5)
    c.text((X0, Y0 - 0.25), "the file", size="scriptsize", color="muted")
    c.text((X1, -0.3), "its imports", size="scriptsize", color="muted")
    c.text((X2, -0.3), "their imports", size="scriptsize", color="muted")
    c.text((X0, -0.3), "1394 files in all", size="scriptsize", color="accent")
