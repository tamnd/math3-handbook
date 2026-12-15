"""F4, Chapter 8, fig:sfq-subtype. The subtype ↥s of the set s = {x : ℝ | 0 ≤ x}, sitting inside ℝ.

Bottom: the real line, with the set s, the closed half-line from 0, in colour. Top: the type ↥s. Its terms are
pairs ⟨x, h⟩ with h : 0 ≤ x. The coercion Subtype.val forgets the proof and sends ⟨2, h⟩ to 2, so each term of ↥s
lands in s. A negative number such as -1 has no term above it, since there is no proof of 0 ≤ -1.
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


ALT = ("Bottom: the real number line from minus 2 to 4 with the half-line from 0 drawn thick in colour and labelled s. "
       "Top: a shaded band labelled up arrow s with three terms, angle 0 comma h0, angle 1.5 comma h1, angle 3 comma h2. "
       "Dashed arrows labelled Subtype.val go down from each term to 0, 1.5 and 3 on the line. The point minus 1 has "
       "no term above it.")

TERMS = [(0.0, "⟨0, h0⟩"), (1.5, "⟨1.5, h1⟩"), (3.0, "⟨3, h2⟩")]


@figure("f4-sfq-subtype", size=(FULL, 1.9), alt=ALT)
def subtype(c):
    c.segment((-2.3, 0.3), (4.3, 0.3), color="ink", width=0.6, arrow="->")
    c.segment((0, 0.3), (4.25, 0.3), color="accent", width=2.0)
    for v in [-2, -1, 0, 1, 2, 3, 4]:
        c.segment((v, 0.24), (v, 0.36), color="ink", width=0.5)
        c.text((v, 0.08), "$%d$" % v, size="scriptsize")
    c.text((4.45, 0.3), tt("ℝ"), pos="right", size="scriptsize")
    c.text((3.7, 0.55), "$s$", size="footnotesize", color="accent")
    c.rounded_rect(-0.5, 1.15, 4.3, 1.75, 0.08, color="accent", width=0.6, fill=tint("accent", 0.9))
    c.text((-0.6, 1.45), tt("↥s"), pos="left", size="scriptsize", color="accent")
    for v, lab in TERMS:
        c.text((v, 1.45), tt(lab), size="scriptsize")
        c.arrow((v, 1.25), (v, 0.42), color="muted", width=0.5, dash="dashed")
    c.text((1.5 + 0.08, 0.85), tt("Subtype.val"), pos="right", size="tiny", color="muted")
    c.point((-1, 0.3), r=1.6, hollow=True)
    c.text((-1, 0.62), "no term", size="tiny", color="muted")
