"""F4, Chapter 8, fig:sfq-equiv. An Equiv as two maps with the two round trips.

The example is the Equiv F4.shift : ℤ ≃ ℤ of Section 8.3, drawn on the numbers 0 to 3: toFun adds 1 and invFun
subtracts 1. The field left_inv says that invFun (toFun x) = x for each x, and right_inv says that
toFun (invFun y) = y for each y. A bijection of F1 is one map with a property; an Equiv holds both maps and the two
proofs.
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


XS = [0, 1, 2, 3]
ALT = ("Two columns of integers, x on the left and y on the right. Arrows to the right, in colour, labelled toFun, add "
       "one: 0 to 1, 1 to 2, 2 to 3, 3 to 4. Arrows to the left, dashed, labelled invFun, subtract one. Below, two "
       "boxes: left_inv, invFun of toFun of x equals x, and right_inv, toFun of invFun of y equals y.")


@figure("f4-sfq-equiv", size=(FULL, 2.4), alt=ALT)
def equiv(c):
    xa, xb = 1.0, 3.2
    c.text((xa, 2.3), tt("x : ℤ"), size="scriptsize", color="muted")
    c.text((xb, 2.3), tt("y : ℤ"), size="scriptsize", color="muted")
    for k, x in enumerate(XS):
        y = 2.0 - 0.36 * k
        c.text((xa, y), str(x), size="scriptsize")
        c.text((xb, y), str(x + 1), size="scriptsize")
        c.arrow((xa + 0.25, y + 0.05), (xb - 0.25, y + 0.05), color="accent", width=0.6)
        c.arrow((xb - 0.25, y - 0.07), (xa + 0.25, y - 0.07), color="ink", width=0.5, dash="dashed")
    c.text((2.1, 2.3), tt("toFun x := x + 1"), size="scriptsize", color="accent")
    c.text((2.1, 0.75), tt("invFun y := y - 1"), size="scriptsize")
    box(c, 1.05, 0.2, 2.0, 0.42)
    c.text((1.05, 0.28), tt("left_inv"), size="scriptsize")
    c.text((1.05, 0.1), tt("invFun (toFun x) = x"), size="tiny")
    box(c, 3.25, 0.2, 2.0, 0.42)
    c.text((3.25, 0.28), tt("right_inv"), size="scriptsize")
    c.text((3.25, 0.1), tt("toFun (invFun y) = y"), size="tiny")
    c.text((4.45, 1.5), tt("F4.shift : ℤ ≃ ℤ"), pos="right", size="scriptsize", color="accent")
    c.text((4.45, 1.25), "four fields:", pos="right", size="tiny", color="muted")
    c.text((4.45, 1.07), "two maps, two proofs", pos="right", size="tiny", color="muted")
