"""F4, Chapter 3, fig:tac-rewrite. What rw [h] does with h : a = b, step by step.

The goal is a list of tokens. The program abstracts each a into the bound name _a to get the motive, applies the
motive to b to get the new goal, and checks both against the term that show_term printed in Section 3.5:
Eq.mpr (id (congrArg (fun _a => _a + 1 = b + 1) h)) (Eq.refl (b + 1)).
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3"}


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

GOAL = "a + 1 = b + 1".split()
motive_body = ["_a" if t == "a" else t for t in GOAL]
MOTIVE = "fun _a => " + " ".join(motive_body)
NEW = " ".join("b" if t == "_a" else t for t in motive_body)
SHOWN = "Eq.mpr (id (congrArg (fun _a => _a + 1 = b + 1) h)) (Eq.refl (b + 1))"
assert MOTIVE in SHOWN and NEW == "b + 1 = b + 1"
assert "Eq.refl (" + NEW.split(" = ")[0] + ")" in SHOWN

ALT = ("Three steps from top to bottom on the left. The goal ⊢ a + 1 = b + 1. "
       "An arrow labelled abstract a leads to the motive fun _a => _a + 1 = b + 1. An arrow labelled apply to b "
       "leads to the new goal ⊢ b + 1 = b + 1, which rfl closes. On the right, the terms: congrArg of the motive "
       "and h proves (a + 1 = b + 1) = (b + 1 = b + 1), and Eq.mpr turns the proof Eq.refl (b + 1) of the new goal "
       "into a proof of the old goal.")


@figure("f4-tac-rewrite", size=(FULL, 1.9), alt=ALT)
def rewrite(c):
    x = 1.25
    box(c, x, 1.7, 1.9, "⊢ " + " ".join(GOAL), h=0.3)
    box(c, x, 0.95, 1.9, MOTIVE, h=0.3)
    box(c, x, 0.2, 1.9, "⊢ " + NEW, h=0.3, accent=True)
    c.arrow((x, 1.53), (x, 1.12), width=0.6)
    c.arrow((x, 0.78), (x, 0.37), width=0.6)
    c.text((x + 0.1, 1.33), "abstract the a", pos="right", size="scriptsize", color="muted")
    c.text((x + 0.1, 0.58), "apply to b", pos="right", size="scriptsize", color="muted")
    c.text((2.45, 0.2), "closed by " + tt("rfl"), pos="right", size="scriptsize", color="muted")
    rx = 3.45
    c.text((rx, 1.55), tt("congrArg (fun _a => …) h"), pos="right", size="scriptsize")
    c.text((rx + 0.25, 1.33), tt(": (a + 1 = b + 1) = (b + 1 = b + 1)"), pos="right", size="scriptsize")
    c.text((rx, 0.95), tt("Eq.mpr (…) (Eq.refl (b + 1))"), pos="right", size="scriptsize")
    c.text((rx + 0.25, 0.73), tt(": a + 1 = b + 1"), pos="right", size="scriptsize", color="accent")
    c.text((rx, 0.35), "the old goal is proved from the new one", pos="right", size="scriptsize", color="muted")
