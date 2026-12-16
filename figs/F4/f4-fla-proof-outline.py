"""F4, Chapter 9, fig:fla-proof-outline. The proof of rank_nullity of Section 9.6 as a tree.

The root is the goal, closed by omega from the two counts hdim and hCdim. The count hdim rests on the complement C
with hC from Submodule.exists_isCompl; the count hCdim rests on hspan (the images span) and hinj (the images are
independent). Each node names the lemmas of Mathlib that its step uses. The colours give the three parts of the
proof of A1: the extension, the span, the independence; the counts are in grey. The method: the program keeps the
tree as a dictionary of children and checks that each node but the root has exactly one parent.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2", "⊔": r"\sqcup", "⊓": r"\sqcap"}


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

# name: (x, y, width, title, lemmas, colour)
NODES = {
    "goal": (2.65, 2.15, 3.9, "finrank K V = finrank K (ker T) + finrank K (range T)", "omega", "muted"),
    "hdim": (1.1, 1.3, 2.1, "hdim", "Submodule.finrank_add_eq_of_isCompl", "series1"),
    "hCdim": (3.95, 1.3, 2.4, "hCdim", "LinearMap.finrank_range_of_inj", "muted"),
    "hC": (1.0, 0.4, 1.9, "C, hC : IsCompl (ker T) C", "Submodule.exists_isCompl", "series1"),
    "hspan": (2.98, 0.4, 1.75, "hspan", "LinearMap.map_le_range, mem_sup", "series2"),
    "hinj": (4.6, 0.4, 1.25, "hinj", "LinearMap.ker_eq_bot'", "series3"),
}
CHILDREN = {"goal": ["hdim", "hCdim"], "hdim": ["hC"], "hCdim": ["hspan", "hinj"]}
parents = [k for ks in CHILDREN.values() for k in ks]
assert sorted(parents) == sorted(n for n in NODES if n != "goal")
H = 0.46

ALT = ("A tree of six boxes. At the top the goal, finrank V equals finrank of the kernel plus finrank of the range, "
       "closed by omega. Below it two boxes: hdim, by Submodule.finrank_add_eq_of_isCompl, and hCdim, by "
       "LinearMap.finrank_range_of_inj. Below hdim: the complement C with hC, by Submodule.exists_isCompl. Below "
       "hCdim: hspan, by LinearMap.map_le_range and mem_sup, and hinj, by LinearMap.ker_eq_bot'.")


@figure("f4-fla-proof-outline", size=(FULL, 2.45), alt=ALT)
def proof_outline(c):
    for p, ks in CHILDREN.items():
        px, py = NODES[p][0], NODES[p][1]
        for k in ks:
            kx, ky = NODES[k][0], NODES[k][1]
            c.arrow((px + 0.35 * (kx - px) / max(abs(kx - px), 1), py - H / 2), (kx, ky + H / 2), color="muted",
                    width=0.5)
    for n, (x, y, w, title, lemmas, col) in NODES.items():
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.05, color=col, width=0.7, fill=tint(col, 0.88))
        c.text((x, y + 0.09), tt(title), size="scriptsize")
        c.text((x, y - 0.11), tt(lemmas), size="tiny", color="muted" if col == "muted" else col)
