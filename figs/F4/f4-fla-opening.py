"""F4, Chapter 9, fig:fla-opening. The statements of A1, Chapter 6 that the chapter formalizes, as a directed graph.

Each node is a statement of A1; an arrow goes from a statement to each statement that its proof uses, so the arrows
point down. The colour of a node gives the section of Chapter 9 that proves it; the two grey nodes are results of A1,
Chapter 5 that the chapter takes from Mathlib. The program checks that each arrow goes to a lower row, so the graph
has no cycles and the rows give an order for the file.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2"}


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

ROW = [0.25, 0.75, 1.25, 1.75, 2.25, 2.75, 3.25]
SEC = {"9.2": "series1", "9.3": "series2", "9.4": "series3", "9.5": "series4", "9.6": "series4", "9.7": "series5",
       "Ex.": "series5", "A1, 5": "muted"}
# name: (row, x, words, section)
NODES = {
    "lin": (0, 1.9, "linear map", "9.2"),
    "comp": (1, 0.45, "composition", "9.2"),
    "rules": (1, 1.9, "rules for linear maps", "9.2"),
    "kerim": (1, 3.3, "kernel, image", "9.3"),
    "mat": (2, 1.2, "matrix of a map", "9.4"),
    "inj": (2, 2.6, "injective, kernel 0", "9.3"),
    "sub": (2, 3.85, "both are subspaces", "9.3"),
    "dim": (2, 4.85, "dimension", "A1, 5"),
    "cmat": (3, 0.75, "matrix of a composition", "9.4"),
    "rn": (3, 3.3, "rank, nullity", "9.5"),
    "ext": (3, 4.6, "basis theorems", "A1, 5"),
    "rnt": (4, 3.3, "rank-nullity theorem", "9.6"),
    "ijs": (5, 2.4, "injective is surjective", "9.7"),
    "bnd": (5, 4.5, "dimension bounds", "Ex."),
    "iso": (6, 2.9, "isomorphic iff equal dimension", "9.7"),
}
USES = [("rules", "lin"), ("comp", "lin"), ("kerim", "lin"), ("sub", "kerim"), ("sub", "rules"), ("inj", "kerim"),
        ("inj", "rules"), ("mat", "rules"), ("cmat", "mat"), ("cmat", "comp"), ("rn", "sub"), ("rn", "dim"),
        ("rnt", "rn"), ("rnt", "ext"), ("bnd", "rnt"), ("ijs", "rnt"), ("ijs", "inj"), ("iso", "ijs"),
        ("iso", "ext")]
for a, b in USES:
    assert NODES[a][0] > NODES[b][0], (a, b)
H = 0.3
CW = 0.052


def width(words):
    """The box width; the box of "linear map" is wider so that the longer vi words fit."""
    return CW * len(words) + 0.2 + (0.4 if words == "linear map" else 0)


def edge_point(n, other):
    """The point where the segment from the centre of n towards other leaves the box of n."""
    r, x, words, _ = NODES[n]
    y = ROW[r]
    ox, oy = other
    dx, dy = ox - x, oy - y
    w = width(words) / 2
    t = min(w / abs(dx) if dx else 1e9, (H / 2) / abs(dy) if dy else 1e9)
    return (x + t * dx, y + t * dy)


ALT = ("A directed graph of fifteen boxes in seven rows. At the bottom: linear map, then composition, the rules for "
       "linear maps, and kernel and image. In the middle: matrix of a map, injective iff kernel is zero, both are "
       "subspaces, and dimension, then matrix of a composition, rank and nullity, and the basis theorems. Above: the "
       "rank-nullity theorem, then injective is surjective and dimension bounds, and at the top isomorphic iff equal "
       "dimension. Arrows point from each statement down to the statements its proof uses. Boxes are coloured by "
       "section, grey for A1, Chapter 5.")


@figure("f4-fla-opening", size=(FULL, 3.45), alt=ALT)
def opening(c):
    for a, b in USES:
        pa = (NODES[a][1], ROW[NODES[a][0]])
        pb = (NODES[b][1], ROW[NODES[b][0]])
        c.arrow(edge_point(a, pb), edge_point(b, pa), color="muted", width=0.5)
    for n, (r, x, words, sec) in NODES.items():
        col = SEC[sec]
        w = width(words)
        c.rounded_rect(x - w / 2, ROW[r] - H / 2, x + w / 2, ROW[r] + H / 2, 0.05, color=col, width=0.7,
                       fill=tint(col, 0.85))
        c.text((x, ROW[r]), words, size="scriptsize")
        c.text((x - w / 2 + 0.02, ROW[r] + H / 2 + 0.08), sec, pos="right", size="tiny", color=col, halo=True)
