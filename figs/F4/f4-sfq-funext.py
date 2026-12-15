"""F4, Chapter 8, fig:sfq-funext. Two functions with the same values are one function.

The terms fun x => 0 + x and fun x => x on ℕ are different terms, and they are not equal by computation: the
addition of Lean recurses on its second argument, so 0 + x does not reduce for a variable x. Their tables of values
agree at every number, and the theorem funext, which Lean proves from the axiom Quot.sound, concludes that the two
are equal.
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


XS = [0, 1, 2, 3, 4]
assert all(0 + x == x for x in XS)
ALT = ("Two boxes of code on the left: fun x arrow 0 plus x, and fun x arrow x, with a note: not equal by rfl. Each "
       "has an arrow to the same table of values, x from 0 to 4 and the value equal to x. From the table, an arrow "
       "labelled funext points to one box: one function.")


@figure("f4-sfq-funext", size=(FULL, 1.9), alt=ALT)
def funext(c):
    box(c, 0.9, 1.5, 1.6, 0.36)
    c.text((0.9, 1.5), tt("fun x => 0 + x"), size="scriptsize")
    box(c, 0.9, 0.5, 1.6, 0.36)
    c.text((0.9, 0.5), tt("fun x => x"), size="scriptsize")
    c.text((0.9, 1.0), "not equal by rfl", size="tiny", color="muted")
    x0, y0 = 2.35, 1.35
    c.text((x0 - 0.05, y0), "$x$", pos="right", size="scriptsize")
    c.text((x0 - 0.05, y0 - 0.5), "value", pos="right", size="scriptsize")
    for k, x in enumerate(XS):
        xx = x0 + 0.65 + 0.3 * k
        c.text((xx, y0), "$%d$" % x, size="scriptsize")
        c.text((xx, y0 - 0.5), "$%d$" % (0 + x), size="scriptsize", color="accent")
    c.segment((x0, y0 - 0.25), (x0 + 2.05, y0 - 0.25), color="muted", width=0.4)
    c.arrow((1.72, 1.5), (x0 - 0.1, 1.2), color="muted", width=0.5)
    c.arrow((1.72, 0.5), (x0 - 0.1, 0.95), color="muted", width=0.5)
    c.arrow((x0 + 2.15, 1.1), (x0 + 2.55, 1.1), color="accent", width=0.7)
    c.text((x0 + 2.35, 1.3), tt("funext"), size="tiny", color="accent")
    box(c, x0 + 3.0, 1.1, 0.8, 0.4, accent=True)
    c.text((x0 + 3.0, 1.1), "one function", size="tiny")
