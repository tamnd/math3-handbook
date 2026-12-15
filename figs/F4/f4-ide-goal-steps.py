"""F4, Chapter 1, fig:ide-goal-steps. One proof, with the goal state after each of its five tactic lines.

Each row has a tactic line of the proof that the sum of two even numbers is even, and on its right the part of the
goal state that the line changes: new hypotheses and the new target. The states are those that Lean printed on server3
with trace_state after each line (Lean 4.36.0, Mathlib fc4f59e5). The last line, ring, leaves no goals. The program
checks each target on numbers: with m = a + a and n = b + b, every target in the list is true for a, b below 20.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "⊢": r"\vdash", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "∈": r"\in", "⊆": r"\subseteq", "∩": r"\cap", "∪": r"\cup",
       "∘": r"\circ", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "←": r"\leftarrow", "∣": r"\mid",
       "∑": r"\textstyle\sum", "·": r"\cdot", "λ": r"\lambda", "α": r"\alpha", "β": r"\beta", "√": r"\surd", "✝": r"\dagger", "↦": r"\mapsto", "\x01": r"^{-1}"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s.replace("⁻¹", "\x01"):
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


START = (["m n : ℕ", "hm : Even m", "hn : Even n"], "⊢ Even (m + n)")
STEPS = [
    ("obtain ⟨a, ha⟩ := hm", ["a : ℕ", "ha : m = a + a"], "⊢ Even (m + n)"),
    ("obtain ⟨b, hb⟩ := hn", ["b : ℕ", "hb : n = b + b"], "⊢ Even (m + n)"),
    ("use a + b", [], "⊢ m + n = a + b + (a + b)"),
    ("rw [ha, hb]", [], "⊢ a + a + (b + b) = a + b + (a + b)"),
    ("ring", [], "no goals"),
]
for a in range(20):
    for b in range(20):
        m, n = a + a, b + b
        assert (m + n) % 2 == 0 and m + n == a + b + (a + b) and a + a + (b + b) == a + b + (a + b)

ALT = ("Six rows. The first row, at the start, shows m n : N, hm : Even m, hn : Even n and the goal Even (m + n). Each "
       "next row has a tactic on the left and what changes on the right. obtain a, ha from hm: new a : N and ha : m = "
       "a + a, goal still Even (m + n). obtain b, hb from hn: new b : N and hb : n = b + b. use a + b: goal m + n = "
       "a + b + (a + b). rw [ha, hb]: goal a + a + (b + b) = a + b + (a + b). ring: no goals.")

LH = 0.2
XT, XS = 0.0, 2.1


@figure("f4-ide-goal-steps", size=(FULL, 2.7), alt=ALT)
def steps(c):
    rows = [("(start)", START[0], START[1])] + STEPS
    y = 0.0
    c.text((XT, y + 0.28), r"\textit{line}", pos="right", size="scriptsize", color="muted")
    c.text((XS, y + 0.28), r"\textit{goal state after the line (what changes)}", pos="right", size="scriptsize",
           color="muted")
    for i, (tac, hyps, goal) in enumerate(rows):
        n = len(hyps) + 1
        h = LH * n + 0.08
        c.rounded_rect(XS - 0.05, y - h + LH / 2 + 0.02, FULL, y + LH / 2 + 0.02, 0.04, color="muted", width=0.3,
                       fill=tint("muted", 0.94))
        c.text((XT, y), tt(tac) if i else tac, pos="right", size="scriptsize",
               color="ink" if i else "muted")
        for j, hyp in enumerate(hyps):
            c.text((XS + 0.05, y - LH * j), tt(hyp), pos="right", size="scriptsize")
        done = goal == "no goals"
        c.text((XS + 0.05, y - LH * len(hyps)), goal if done else tt(goal), pos="right", size="scriptsize",
               color="accent")
        c.arrow((XT + 1.72, y), (XS - 0.1, y), color="muted", width=0.4)
        y -= h + 0.1
