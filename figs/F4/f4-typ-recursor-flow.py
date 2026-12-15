"""F4, Chapter 2, fig:typ-recursor-flow. The computation of F4.fact 4, down to the case 0 and back up.

The top row holds the calls fact 4, ..., fact 0; each arrow to the right uses the case n + 1 and asks for the value at
n. The bottom row holds the values 1, 1, 2, 6, 24, each computed from the one on its right by a multiplication. The
program computes the values and checks that fact 4 = 24, the output of #eval in the text.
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

N = 4
VAL = [1]
for k in range(N):
    VAL.append((k + 1) * VAL[-1])
assert VAL[N] == 24

ALT = ("Two rows of five boxes. The top row, from left to right: fact 4, fact 3, fact 2, fact 1, fact 0, joined by "
       "arrows to the right, each labelled with the case used: n + 1 for the first four, and an arrow down from "
       "fact 0 to the value 1. The bottom row, from right to left: 1, 1 = 1 * 1, 2 = 2 * 1, 6 = 3 * 2, 24 = 4 * 6, "
       "joined by arrows to the left.")

DX = 1.05


@figure("f4-typ-recursor-flow", size=(FULL, 1.4), alt=ALT)
def flow(c):
    for i in range(N + 1):
        n = N - i
        x = 0.5 + DX * i
        c.rounded_rect(x - 0.42, 0.98, x + 0.42, 1.22, 0.05, color="ink", width=0.6, fill=tint("muted", 0.92))
        c.text((x, 1.1), tt(f"fact {n}"), size="footnotesize")
        last = n == 0
        c.rounded_rect(x - 0.42, 0.18, x + 0.42, 0.42, 0.05, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.text((x, 0.3), tt(str(VAL[n]) if last else f"{n} * {VAL[n - 1]} = {VAL[n]}"), size="scriptsize")
        if not last:
            c.arrow((x + 0.44, 1.1), (x + DX - 0.44, 1.1), width=0.6)
            c.text((x + DX / 2, 1.3), tt("n + 1"), size="scriptsize", color="muted")
            c.arrow((x + DX - 0.44, 0.3), (x + 0.44, 0.3), color="accent", width=0.6)
        else:
            c.arrow((x, 0.96), (x, 0.44), width=0.6)
            c.text((x + 0.08, 0.7), tt("0"), pos="right", size="scriptsize", color="muted")
    c.text((0.08, 0.7), r"\textit{down: ask}", pos="right", size="scriptsize", color="muted")
    c.text((0.08, 0.55), r"\textit{up: multiply}", pos="right", size="scriptsize", color="muted")
