"""F4, Chapter 3, fig:tac-intro-apply. The goal before and after intro hp, and before and after apply hqr.

The program keeps a goal as a list of hypotheses and a target, with types as strings "a → b" of letters. intro
moves the left side of an arrow target into the hypotheses. apply h takes h : a → b with b the target, and leaves
the goal a. The program checks that the three states are those that trace_state prints in Section 3.2.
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

hyps = [("hpq", "p → q"), ("hqr", "q → r")]
G0 = (hyps, "p → r")


def intro(goal, name):
    hs, t = goal
    a, b = t.split(" → ", 1)
    return hs + [(name, a)], b


def apply(goal, name):
    hs, t = goal
    a, b = dict(hs)[name].split(" → ", 1)
    assert b == t
    return hs, a


G1 = intro(G0, "hp")
G2 = apply(G1, "hqr")
assert G1[1] == "r" and G2[1] == "q" and ("hp", "p") in G1[0]

ALT = ("Three goal boxes in a row. The first: hpq : p → q, hqr : q → r, ⊢ p → r. An arrow labelled intro hp leads to "
       "the second: the same two hypotheses, hp : p, and ⊢ r; the p of the target has moved into the context. An arrow "
       "labelled apply hqr leads to the third: the same hypotheses and ⊢ q; the end r of hqr matched the target, and "
       "its premise q is the new goal.")


def state(c, x, ytop, w, goal, new=None):
    hs, t = goal
    lines = [f"{n} : {a}" for n, a in hs] + ["⊢ " + t]
    h = 0.08 + 0.19 * len(lines)
    c.rounded_rect(x, ytop - h, x + w, ytop, 0.05, color="ink", width=0.6, fill=tint("muted", 0.92))
    for i, s in enumerate(lines):
        acc = new is not None and i in new
        c.text((x + 0.08, ytop - 0.135 - 0.19 * i), tt(s), pos="right", size="scriptsize",
               color="accent" if acc else "ink")


@figure("f4-tac-intro-apply", size=(FULL, 1.45), alt=ALT)
def intro_apply(c):
    state(c, 0.0, 1.2, 1.15, G0)
    state(c, 2.05, 1.3, 1.15, G1, new={2, 3})
    state(c, 4.1, 1.3, 1.15, G2, new={3})
    for x0, x1, lab, note in [(1.2, 2.0, "intro hp", "p moves into the context"),
                              (3.25, 4.05, "apply hqr", "r matches; q is left")]:
        c.arrow((x0, 0.75), (x1, 0.75), width=0.6)
        c.text(((x0 + x1) / 2, 0.88), tt(lab), size="scriptsize")
        c.text(((x0 + x1) / 2, 0.2), note, size="scriptsize", color="muted")
