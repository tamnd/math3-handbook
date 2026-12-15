"""F4, Chapter 4, fig:cls-diamond. Two paths of projections from Ring ℤ to AddCommMonoid ℤ.

The names and types of the six projections were checked with #check on server3 (Lean and Mathlib v4.36.0):
Ring.toAddCommGroup, AddCommGroup.toAddCommMonoid, Ring.toSemiring, Semiring.toNonAssocSemiring,
NonAssocSemiring.toNonUnitalNonAssocSemiring and NonUnitalNonAssocSemiring.toAddCommMonoid. The program checks
that each edge goes from the class in the name to the class it returns, that the two paths meet only at their
ends, and that the rfl example of Section 4.4 names the last projection of each path.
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

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "04-cls-search.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
LEFT = ["Ring", "AddCommGroup", "AddCommMonoid"]
RIGHT = ["Ring", "Semiring", "NonAssocSemiring", "NonUnitalNonAssocSemiring", "AddCommMonoid"]
PROJ = ["Ring.toAddCommGroup", "AddCommGroup.toAddCommMonoid", "Ring.toSemiring", "Semiring.toNonAssocSemiring",
        "NonAssocSemiring.toNonUnitalNonAssocSemiring", "NonUnitalNonAssocSemiring.toAddCommMonoid"]
EDGES = list(zip(LEFT, LEFT[1:])) + list(zip(RIGHT, RIGHT[1:]))
assert [f"{a}.to{b}" for a, b in EDGES] == PROJ
assert LEFT[0] == RIGHT[0] and LEFT[-1] == RIGHT[-1] and not set(LEFT[1:-1]) & set(RIGHT[1:-1])
assert ("example : @AddCommGroup.toAddCommMonoid ℤ _ = @NonUnitalNonAssocSemiring.toAddCommMonoid ℤ _ := rfl"
        in text)

POS = {"Ring": (2.0, 2.45), "AddCommGroup": (0.75, 1.35), "Semiring": (3.25, 1.95),
       "NonAssocSemiring": (3.25, 1.35), "NonUnitalNonAssocSemiring": (3.25, 0.75), "AddCommMonoid": (2.0, 0.15)}

ALT = ("A diamond of classes on ℤ. At the top Ring ℤ, at the bottom AddCommMonoid ℤ. The left path goes through "
       "AddCommGroup ℤ by the projections toAddCommGroup and toAddCommMonoid. The right path goes through "
       "Semiring ℤ, NonAssocSemiring ℤ and NonUnitalNonAssocSemiring ℤ. Below the bottom box: the two values "
       "are equal by rfl.")


def wd(n):
    return 0.2 + 0.065 * (len(n) + 2)


@figure("f4-cls-diamond", size=(FULL, 2.75), alt=ALT)
def diamond(c):
    h = 0.26
    for n, (x, y) in POS.items():
        box(c, x, y, wd(n), n + " ℤ", h=h, accent=n in ("Ring", "AddCommMonoid"), size="scriptsize")
    for a, b in EDGES:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        if x0 == x1:
            p, q = (x0, y0 - h / 2 - 0.02), (x1, y1 + h / 2 + 0.03)
        elif a == "Ring":
            p, q = (x0 + (0.35 if x1 > x0 else -0.35), y0 - h / 2 - 0.02), (x1, y1 + h / 2 + 0.03)
        else:
            p, q = (x0, y0 - h / 2 - 0.02), (x1 + (0.3 if x0 > x1 else -0.3), y1 + h / 2 + 0.03)
        c.arrow(p, q, width=0.6)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        if x0 == x1:
            c.text((mx + 0.08, my), tt("to" + b), pos="right", size="tiny", color="muted")
        elif a == "NonUnitalNonAssocSemiring":
            c.text((mx + 0.12, my - 0.1), tt("to" + b), pos="right", size="tiny", color="muted")
        else:
            side = 1 if (x1 > x0) == (a == "Ring") else -1
            c.text((mx + 0.1 * side, my + 0.06), tt("to" + b), pos="right" if side > 0 else "left", size="tiny",
                   color="muted")
    c.text((2.0, -0.15), "the two values are equal by " + tt("rfl"), size="tiny", color="muted")
