"""F4, Chapter 7, fig:auto-opening. The main tactics of Chapter 7, sorted by the goals that they prove.

The top row holds the tactics that aim at a fixed class of statements: numbers and linear arithmetic over the
integers (7.2), equations in commutative rings and groups (7.3), linear inequalities over ordered fields (7.4) and
propositional logic (7.5). Section 7.6 says how far each of them decides its class. The bottom row holds the
tactics that search: rewriting (7.1), fractions (7.3), other inequalities (7.4), and logic with sets and functions
(7.5). A search can fail on a true statement.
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


TOP = [("numbers", ["norm_num, decide", "omega"], "7.2"),
       ("rings and groups", ["ring, abel, group", "linear_combination"], "7.3"),
       ("linear inequalities", ["linarith"], "7.4"),
       ("propositional logic", ["tauto"], "7.5")]
BOTTOM = [("rewriting", ["simp, simp only", "simp?"], "7.1"),
          ("fractions", ["field_simp"], "7.3"),
          ("other inequalities", ["nlinarith, positivity", "gcongr, bound"], "7.4"),
          ("logic, sets, continuity", ["aesop, grind", "fun_prop"], "7.5")]

ALT = ("Two rows of four boxes. The top row, headed decide a fixed class, has numbers with norm_num, decide and omega "
       "in Section 7.2; rings and groups with ring, abel, group and linear_combination in 7.3; linear inequalities "
       "with linarith in 7.4; and propositional logic with tauto in 7.5. The bottom row, headed search, has "
       "rewriting with simp in 7.1; fractions with field_simp in 7.3; other inequalities with nlinarith, positivity, "
       "gcongr and bound in 7.4; and logic, sets and continuity with aesop, grind and fun_prop in 7.5.")

W, H, DX = 1.2, 0.66, 1.3


def row(c, items, y, accent):
    for i, (kind, tacs, sec) in enumerate(items):
        x = 0.7 + i * DX
        box(c, x, y, W, H, accent=accent)
        c.text((x, y + 0.2), kind, size="scriptsize")
        for k, t in enumerate(tacs):
            c.text((x, y + 0.03 - 0.14 * k), ", ".join(tt(s) for s in t.split(", ")), size="tiny")
        c.text((x, y - 0.25), "Section " + sec, size="tiny", color="muted")


@figure("f4-auto-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.text((0.1, 2.2), "decide a fixed class", pos="right", size="footnotesize", color="accent")
    row(c, TOP, 1.75, True)
    c.text((0.1, 1.07), "search", pos="right", size="footnotesize")
    row(c, BOTTOM, 0.62, False)
