"""F4, Chapter 5, fig:mlib-dot-notation. How Lean reads h.trans h' and f.ker.

For h.trans h', with h : a < b and h' : b < c, the head of the type of h is LT.lt, so Lean looks up LT.lt.trans and
puts h in as its first explicit argument of type LT.lt. For f.ker, with f : V →ₗ[ℝ] W, which is notation for
LinearMap (RingHom.id ℝ) V W, Lean looks up LinearMap.ker. Both results were checked on server3 (Lean and Mathlib
v4.36.0) by examples that close with rfl in Section 5.4; the program checks that these examples are in the text.
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "05-mathlib-layout", "04-mlib-namespaces.md")
with open(SEC, encoding="utf-8") as f:
    TEXT = f.read()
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


COLS = [
    ["h.trans h'", "h : LT.lt a b", "LT.lt.trans", "LT.lt.trans h h'"],
    ["f.ker", "f : LinearMap (RingHom.id ℝ) V W", "LinearMap.ker", "LinearMap.ker f"],
]
assert "example : h.trans h' = LT.lt.trans h h' := rfl" in TEXT
assert "example : f.ker = LinearMap.ker f := rfl" in TEXT
STEPS = ["what you write", "the head of the type of h or f", "the head and the field name", "what Lean elaborates"]

ALT = ("Two columns of four boxes, joined by arrows down. Left: h.trans h', then h : LT.lt a b, then the name "
       "LT.lt.trans, then LT.lt.trans h h'. Right: f.ker, then f : LinearMap (RingHom.id ℝ) V W, then the name "
       "LinearMap.ker, then LinearMap.ker f. Words on the left say what each row is: what you write, the head of "
       "the type, the head and the field name, what Lean elaborates.")

XS = [2.35, 4.25]
WS = [1.35, 2.0]


@figure("f4-mlib-dot-notation", size=(FULL, 2.2), alt=ALT)
def dot(c):
    for r, step in enumerate(STEPS):
        y = 1.8 - 0.55 * r
        c.text((1.5, y), step, pos="left", size="scriptsize", color="muted")
        for x, w, col in zip(XS, WS, COLS, strict=True):
            box(c, x, y, w, col[r], h=0.26, accent=r in (0, 3), size="scriptsize")
            if r < 3:
                c.arrow((x, y - 0.14), (x, y - 0.41), width=0.5)
