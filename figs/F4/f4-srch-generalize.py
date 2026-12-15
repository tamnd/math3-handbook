"""F4, Chapter 6, fig:srch-generalize. A special fact and the general lemma that gives it.

The lemma is the one of Section 6.5, compiled on server3 (Lean and Mathlib v4.36.0): F4.sq_sub_self_add_one_pos
{α : Type*} [CommRing α] [LinearOrder α] [IsStrictOrderedRing α] (x : α) : 0 < x ^ 2 - x + 1, proved by
nlinarith [sq_nonneg (x - 1), sq_nonneg x]. The three uses for ℤ, ℚ and ℝ are examples of the same section. The
ring ℤ/3ℤ has no such order, and there x = 2 gives 4 - 2 + 1 = 3 = 0.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot"}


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
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, h, accent=False, fill=None):
    """A rounded box of width w and height h centred at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=fill if fill else (tint("accent", 0.88) if accent else tint("muted", 0.92)))

ALT = ("A box at the top holds the general lemma: for each type alpha with the classes CommRing, LinearOrder and "
       "IsStrictOrderedRing, 0 < x ^ 2 - x + 1. Three arrows go down to the integers, the rationals and the reals, "
       "each with the same fact for its type. The box for the reals is coloured: it is the fact that the proof "
       "needed. On the right, a box for the integers modulo 3 is crossed out, since it has no such order and the "
       "fact fails there at x = 2.")


@figure("f4-srch-generalize", size=(FULL * 0.9, 1.5), alt=ALT)
def generalize(c):
    box(c, 2.05, 1.25, 4.4, 0.62)
    lines = ["theorem F4.sq_sub_self_add_one_pos {α : Type*}", "[CommRing α] [LinearOrder α] [IsStrictOrderedRing α]",
             "(x : α) : 0 < x ^ 2 - x + 1"]
    for k, line in enumerate(lines):
        c.text((2.0, 1.43 - k * 0.18), tt(line), size="scriptsize")
    types = [("ℤ", "n"), ("ℚ", "q"), ("ℝ", "x")]
    for i, (t, v) in enumerate(types):
        x = 0.7 + i * 1.3
        acc = t == "ℝ"
        box(c, x, 0.25, 1.22, 0.34, accent=acc)
        c.text((x, 0.25), tt(f"0 < {v} ^ 2 - {v} + 1"), size="scriptsize")
        c.text((x, 0.0), "the fact we needed" if acc else "at no cost", size="tiny",
               color="accent" if acc else "muted")
        c.arrow((x, 0.94), (x, 0.43), width=0.5)
        c.text((x + 0.05, 0.68), tt(f"α := {t}"), pos="right", size="tiny", color="muted")
    x = 4.55
    c.rounded_rect(x - 0.4, 0.08, x + 0.4, 0.42, 0.05, color="muted", width=0.6, fill="white", dash="dashed")
    c.text((x, 0.31), r"$\mathbb{Z}/3\mathbb{Z}$", size="scriptsize", color="muted")
    c.text((x, 0.16), "no such order", size="tiny", color="muted")
    c.segment((x - 0.4, 0.08), (x + 0.4, 0.42), color="muted", width=0.5)
    c.text((x, -0.02), r"$x = 2$: $3 = 0$", size="tiny", color="muted")
