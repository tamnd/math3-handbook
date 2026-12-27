"""F4, Chapter 2, fig:typ-or-cases. A proof of a ∨ b is one of two boxes, and Or.elim maps each box to c.

The program checks the elimination on all four truth assignments of a and b with c := a ∨ b: whenever a ∨ b holds,
the case that holds gives c.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ"}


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
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"

for a in (False, True):
    for b in (False, True):
        c_ = a or b
        if a or b:
            assert (a and c_) or (b and c_)

ALT = ("On the left, a box h : a ∨ b splits into two boxes: Or.inl ha, with ha : a, and Or.inr hb, with hb : b. From "
       "each box an arrow goes to the right, labelled f : a → c and g : b → c. The two arrows meet at the box c. "
       "Under the box c: Or.elim h f g.")


def box(c, x, y, w, s, accent=False):
    c.rounded_rect(x - w / 2, y - 0.13, x + w / 2, y + 0.13, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size="footnotesize")


@figure("f4-typ-or-cases", size=(FULL, 1.5), alt=ALT)
def or_cases(c):
    box(c, 0.6, 0.75, 1.0, "h : a ∨ b")
    box(c, 2.2, 1.2, 1.3, "Or.inl (ha : a)")
    box(c, 2.2, 0.3, 1.3, "Or.inr (hb : b)")
    c.segment((1.1, 0.8), (1.55, 1.15), color="muted", width=0.5, dash="dashed")
    c.segment((1.1, 0.7), (1.55, 0.35), color="muted", width=0.5, dash="dashed")
    c.text((1.25, 0.75), "or", size="scriptsize", color="muted")
    box(c, 4.6, 0.75, 0.4, "c", accent=True)
    c.arrow((2.85, 1.2), (4.4, 0.82), width=0.6)
    c.arrow((2.85, 0.3), (4.4, 0.68), width=0.6)
    c.text((3.55, 1.22), tt("f : a → c"), size="scriptsize")
    c.text((3.55, 0.28), tt("g : b → c"), size="scriptsize")
    c.text((4.6, 0.38), tt("Or.elim h f g"), size="scriptsize", color="accent")
