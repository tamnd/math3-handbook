"""F4, Chapter 2, fig:typ-dependent. A dependent function picks one term in a different type over each argument.

Over each n = 0, 1, ..., 5 stands the type Fin (n + 1), drawn as a column of its n + 1 terms 0, ..., n. The function
fun n => (n : Fin (n + 1)) picks the top term of each column, drawn in colour and joined by a line. The program
checks that the value at n is a term of Fin (n + 1), that is, n < n + 1.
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

N = 6
VALUES = [n for n in range(N)]
assert all(0 <= VALUES[n] < n + 1 for n in range(N))

ALT = ("Six columns of dots over the numbers 0 to 5 on a horizontal axis labelled ℕ. Over n stands a column of "
       "n + 1 dots, the type Fin (n + 1), labelled at its top. The top dot of each column, the term n, is in colour, "
       "and a line joins these dots from column to column: the dependent function fun n => (n : Fin (n + 1)).")

DX, DY = 0.75, 0.2


@figure("f4-typ-dependent", size=(FULL, 1.9), alt=ALT)
def dependent(c):
    x0 = 0.6
    c.arrow((x0 - 0.4, 0.0), (x0 + DX * (N - 1) + 0.4, 0.0), color="muted", width=0.5)
    c.text((x0 + DX * (N - 1) + 0.5, 0.0), r"$\mathbb{N}$", pos="right", size="footnotesize")
    tops = []
    for n in range(N):
        x = x0 + DX * n
        c.text((x, -0.13), f"${n}$", size="scriptsize")
        for k in range(n + 1):
            y = 0.2 + DY * k
            c.point((x, y), color="accent" if k == VALUES[n] else "ink")
        c.text((x, 0.2 + DY * n + 0.17), tt(f"Fin {n + 1}"), size="scriptsize", color="muted")
        tops.append((x, 0.2 + DY * VALUES[n]))
    c.path(tops, color="accent", width=0.8)
    c.text((x0 - 0.45, 1.35), tt("fun n => (n : Fin (n + 1))"), pos="right", size="scriptsize", color="accent")
