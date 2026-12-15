"""F4, Chapter 3, fig:tac-state-machine. A tactic maps a state to a state: constructor splits one goal into two.

The program runs the proof of p ∧ q from hp : p and hq : q on a list of goals. Each goal is a pair (case, target),
and the hypotheses are the same in each goal. constructor replaces the first goal p ∧ q by the goals left and right;
exact h closes the first goal when h proves its target. The program checks that the list ends empty.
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

HYPS = {"hp": "p", "hq": "q"}
STATES = [[("", "p ∧ q")]]
for tac in ["constructor", "exact hp", "exact hq"]:
    goals = list(STATES[-1])
    case, target = goals[0]
    if tac == "constructor":
        a, b = target.split(" ∧ ")
        goals[0:1] = [("left", a), ("right", b)]
    else:
        assert HYPS[tac.split()[1]] == target
        goals = goals[1:]
    STATES.append(goals)
assert STATES[-1] == [] and len(STATES[1]) == 2

ALT = ("Four states from left to right, joined by arrows labelled with tactics. The first state has the hypotheses "
       "p q : Prop, hp : p, hq : q and the goal ⊢ p ∧ q. The arrow constructor leads to a state with two goals, case "
       "left ⊢ p and case right ⊢ q, each with the same hypotheses. The arrow exact hp leads to a state with the one "
       "goal ⊢ q, and the arrow exact hq leads to the state no goals.")


def state(c, x, ytop, w, lines, accent=False):
    """A goal box with its top at ytop; returns the y of its bottom."""
    h = 0.08 + 0.19 * len(lines)
    c.rounded_rect(x, ytop - h, x + w, ytop, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    for i, s in enumerate(lines):
        c.text((x + 0.08, ytop - 0.135 - 0.19 * i), tt(s), pos="right", size="scriptsize")
    return ytop - h


@figure("f4-tac-state-machine", size=(FULL, 1.5), alt=ALT)
def machine(c):
    hyps = ["p q : Prop", "hp : p", "hq : q"]
    state(c, 0.0, 1.25, 1.05, hyps + ["⊢ " + STATES[0][0][1]])
    bot = state(c, 1.65, 1.45, 0.95, ["case " + STATES[1][0][0], "⊢ " + STATES[1][0][1]])
    state(c, 1.65, bot - 0.12, 0.95, ["case " + STATES[1][1][0], "⊢ " + STATES[1][1][1]])
    c.text((2.12, 0.27), "same hypotheses in each", size="scriptsize", color="muted")
    state(c, 3.2, 1.0, 0.75, ["⊢ " + STATES[2][0][1]])
    state(c, 4.45, 0.995, 0.85, ["no goals"], accent=True)
    for (x0, x1, y, lab) in [(1.1, 1.6, 0.85, "constructor"), (2.65, 3.15, 0.85, "exact hp"),
                             (4.0, 4.4, 0.85, "exact hq")]:
        c.arrow((x0, y), (x1, y), width=0.6)
        c.text(((x0 + x1) / 2, y + 0.13), tt(lab), size="scriptsize")
