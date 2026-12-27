"""F4, Chapter 3, fig:tac-axioms. Which axioms each theorem uses, as #print axioms reports it.

The lines below are copied from the server3 run of Section 3.7 (Lean v4.36.0, Mathlib v4.36.0). The program
parses them into a matrix of theorems against axioms and draws a filled dot where a theorem uses an axiom.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3"}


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

PRINTED = """'Nat.add_comm' does not depend on any axioms
'F4.and_swap2' does not depend on any axioms
'Nat.Prime.two_le' depends on axioms: [propext]
'F4.funext_use' depends on axioms: [propext, Quot.sound]
'Classical.em' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4.prime_97' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4.prime_big' depends on axioms: [propext, Classical.choice, Quot.sound, F4.prime_big._native.native_decide.ax_1_1]"""

COLS = ["propext", "Quot.sound", "Classical.choice", "native code"]


def parse(line):
    name = line.split("'")[1]
    used = set()
    if "[" in line:
        for a in line[line.index("[") + 1:line.index("]")].split(", "):
            used.add("native code" if "native_decide" in a else a)
    return name, used


ROWS = [parse(s) for s in PRINTED.splitlines()]
assert all(u <= set(COLS) for _, u in ROWS)
assert [len(u) for _, u in ROWS] == [0, 0, 1, 2, 3, 3, 3, 4]

ALT = ("A table with eight theorems as rows and four columns: propext, Quot.sound, Classical.choice, native code. A "
       "small ring marks an axiom that is not used. Nat.add_comm and F4.and_swap2 have only rings. Nat.Prime.two_le "
       "has a dot for propext. F4.funext_use has dots for propext and Quot.sound. Classical.em, irrational_sqrt_two "
       "and F4.prime_97 have dots for the three axioms. F4.prime_big, proved by native_decide, has the three and an "
       "accent dot for native code.")


@figure("f4-tac-axioms", size=(FULL, 2.2), alt=ALT)
def axioms(c):
    x0, dx, y0, dy = 2.75, 1.0, 1.85, 0.22
    for j, a in enumerate(COLS):
        c.text((x0 + dx * j, 2.12), tt(a), size="scriptsize", color="accent" if a == "native code" else "ink")
    for i, (name, used) in enumerate(ROWS):
        y = y0 - dy * i
        c.text((0.1, y), tt(name), pos="right", size="scriptsize")
        for j, a in enumerate(COLS):
            if a in used:
                c.circle((x0 + dx * j, y), 0.05, color="accent" if a == "native code" else "ink", width=0.5,
                         fill="accent" if a == "native code" else "ink")
            else:
                c.circle((x0 + dx * j, y), 0.03, color="muted", width=0.4)
    c.segment((0.05, 2.0), (6.3, 2.0), color="muted", width=0.4)
