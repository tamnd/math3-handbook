"""F4, Chapter 7, fig:auto-simp-rewrite. The rewrites of simp on the goal (a + 0) * 1 + 0 * b = a.

The order follows the text: simp works from the inside out. The lemmas add_zero, mul_one and zero_mul are the ones
that simp? prints for this goal (checked on server3 at the pin of the book, Lean and Mathlib v4.36.0); the last
step uses eq_self, the simp lemma of the Lean core that turns a = a into True. In each line the part that the next
lemma rewrites is in colour.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-}", "¹": r"1"}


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


# (expression split as before, rewritten part, after; lemma that rewrites it)
STEPS = [(("(", "a + 0", ") * 1 + 0 * b = a"), "add_zero"),
         (("", "a * 1", " + 0 * b = a"), "mul_one"),
         (("a + ", "0 * b", " = a"), "zero_mul"),
         (("", "a + 0", " = a"), "add_zero"),
         (("", "a = a", ""), "eq_self"),
         (("", "True", ""), None)]

ALT = ("Six lines from top to bottom: (a + 0) * 1 + 0 * b = a, then a * 1 + 0 * b = a, then a + 0 * b = a, then "
       "a + 0 = a, then a = a, then True. Between each two lines is an arrow labelled with the lemma used: add_zero, "
       "mul_one, zero_mul, add_zero and eq_self. In each line the part that the next lemma rewrites is in colour.")


@figure("f4-auto-simp-rewrite", size=(FULL * 0.6, 2.4), alt=ALT)
def rewrite(c):
    x0, dy = 0.6, 0.42
    for i, ((pre, part, post), lemma) in enumerate(STEPS):
        y = 2.2 - i * dy
        body = tt(pre) if pre else ""
        body += (r"\textcolor{accent}{" + tt(part) + "}") if lemma else tt(part)
        body += tt(post) if post else ""
        c.text((x0, y), body, pos="right", size="small")
        if lemma:
            c.arrow((x0 + 0.15, y - 0.09), (x0 + 0.15, y - dy + 0.1), width=0.5)
            c.text((x0 + 0.25, y - dy / 2), tt(lemma), pos="right", size="scriptsize", color="accent")
    c.text((x0 - 0.15, 2.2), "goal", pos="left", size="scriptsize", color="muted")
    c.text((x0 - 0.15, 2.2 - 5 * dy), "closed", pos="left", size="scriptsize", color="muted")
