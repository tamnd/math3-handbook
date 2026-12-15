"""F4, Chapter 2, fig:typ-function-arrow. Currying: a function of two arguments takes one and returns a function.

The function Nat.add of type ℕ → ℕ → ℕ takes 3 and returns the function Nat.add 3 of type ℕ → ℕ, which takes 4 and
returns 7. The program computes the result with a curried Python function and checks that it is 7.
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


def add(m):
    return lambda n: m + n


RESULT = add(3)(4)
assert RESULT == 7

ALT = ("A flow from left to right. The number 3 goes into a box Nat.add of type ℕ → ℕ → ℕ. Out comes a box "
       "Nat.add 3 of type ℕ → ℕ. The number 4 goes into that box, and out comes 7, of type ℕ. Below, the line "
       "Nat.add 3 4 = (Nat.add 3) 4 = 7.")


def box(c, x, y, w, name, typ, accent=False):
    c.rounded_rect(x, y - 0.22, x + w, y + 0.22, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x + w / 2, y + 0.08), tt(name), size="footnotesize")
    c.text((x + w / 2, y - 0.1), tt(typ), size="scriptsize", color="muted")


@figure("f4-typ-function-arrow", size=(FULL, 1.3), alt=ALT)
def function_arrow(c):
    y = 0.75
    c.text((0.15, y), tt("3"), size="footnotesize")
    c.arrow((0.3, y), (0.6, y), width=0.6)
    box(c, 0.65, y, 1.25, "Nat.add", "ℕ → ℕ → ℕ")
    c.arrow((1.95, y), (2.3, y), width=0.6)
    box(c, 2.35, y, 1.1, "Nat.add 3", "ℕ → ℕ", accent=True)
    c.text((2.9, y + 0.45), tt("4"), size="footnotesize")
    c.arrow((2.9, y + 0.37), (2.9, y + 0.25), width=0.6)
    c.arrow((3.5, y), (3.85, y), width=0.6)
    box(c, 3.9, y, 0.6, str(RESULT), "ℕ")
    c.text((2.65, 0.15), tt("Nat.add 3 4 = (Nat.add 3) 4 = 7"), size="scriptsize")
