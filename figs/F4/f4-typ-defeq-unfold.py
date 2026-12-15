"""F4, Chapter 2, fig:typ-defeq-unfold. The term 2 + 2 computed to 4 by the two rules of addition.

Addition on ℕ recurses on the second argument: m + 0 = m and m + succ n = succ (m + n). The program runs the rules on
the term, as strings, and records each step; it checks that the last term is succ (succ 2), the numeral 4.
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


def steps(m, n):
    """The terms from m + n to the end, with the rule used for each step; the numeral n is succ (n - 1)."""
    out, wraps, k = [(f"{m} + {n}", None)], 0, n
    while k > 0:
        k, wraps = k - 1, wraps + 1
        out.append(("succ (" * wraps + f"{m} + {k}" + ")" * wraps, "m + succ n = succ (m + n)"))
    out.append(("succ (" * wraps + f"{m}" + ")" * wraps, "m + 0 = m"))
    return out


STEPS = steps(2, 2)
assert STEPS[-1][0] == "succ (succ (2))" and 2 + 2 == 4
STEPS[-1] = ("succ (succ 2)", STEPS[-1][1])
STEPS.append(("4", "numerals"))

ALT = ("A column of five terms joined by arrows going down. 2 + 2; then succ (2 + 1), by the rule m + succ n = "
       "succ (m + n); then succ (succ (2 + 0)), by the same rule; then succ (succ 2), by the rule m + 0 = m; then 4, "
       "the numeral for succ (succ 2).")


@figure("f4-typ-defeq-unfold", size=(FULL, 1.9), alt=ALT)
def unfold(c):
    x = 1.2
    for i, (t, rule) in enumerate(STEPS):
        y = 1.8 - 0.42 * i
        end = i in (0, len(STEPS) - 1)
        w = 0.15 + 0.075 * len(t)
        c.rounded_rect(x - w / 2, y - 0.12, x + w / 2, y + 0.12, 0.05, color="accent" if end else "ink", width=0.6,
                       fill=tint("accent", 0.88) if end else tint("muted", 0.92))
        c.text((x, y), tt(t), size="footnotesize")
        if rule:
            c.arrow((x, y + 0.29), (x, y + 0.13), width=0.6)
            c.text((x + 1.3, y + 0.21), tt(rule) if rule != "numerals" else "the numeral 4 is succ (succ 2)",
                   pos="right", size="scriptsize", color="muted")
