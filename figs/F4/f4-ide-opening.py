"""F4, Chapter 1, fig:ide-opening. An editor window with a Lean proof on the left and the infoview on the right.

The cursor sits at the end of line 7, after the tactic use a + b. The infoview shows the goal state at that point, as
Lean printed it on server3 (Lean 4.36.0, Mathlib fc4f59e5): the case name h, the variables, the two hypotheses ha and
hb, and the goal m + n = a + b + (a + b). The program checks the goal on numbers: with m = a + a and n = b + b, the
two sides agree for all a, b below 20.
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


CODE = ["import Mathlib", "",
        "example (m n : ℕ) (hm : Even m)",
        "    (hn : Even n) : Even (m + n) := by",
        "  obtain ⟨a, ha⟩ := hm",
        "  obtain ⟨b, hb⟩ := hn",
        "  use a + b",
        "  rw [ha, hb]",
        "  ring"]
CURSOR = 6        # the line "use a + b", counted from 0
STATE = ["case h", "m n a : ℕ", "ha : m = a + a", "b : ℕ", "hb : n = b + b", "⊢ m + n = a + b + (a + b)"]
for a in range(20):
    for b in range(20):
        m, n = a + a, b + b
        assert m + n == a + b + (a + b)

ALT = ("A window in two panes. The left pane has nine numbered lines of Lean: import Mathlib, then a proof that the sum "
       "of two even numbers is even, with the tactics obtain, obtain, use a + b, rw and ring. Line 7, use a + b, is "
       "shaded and has a cursor at its end. An arrow goes from that line to the right pane, the infoview. It shows "
       "Tactic state, 1 goal, case h, the variables m n a and b, the hypotheses ha : m = a + a and hb : n = b + b, "
       "and the goal m + n = a + b + (a + b).")

LH = 0.2          # line height
X1, X2 = 3.0, 3.15


@figure("f4-ide-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    top = 0.0
    bot = -LH * (len(CODE) + 1.2)
    c.rounded_rect(0, bot, FULL, top + 0.3, 0.06, color="ink", width=0.6, fill="white")
    c.segment((0, top + 0.05), (FULL, top + 0.05), color="muted", width=0.4)
    c.text((0.1, top + 0.17), "Even.lean", pos="right", size="scriptsize", color="muted")
    c.text((X2 + 0.1, top + 0.17), "Lean Infoview", pos="right", size="scriptsize", color="muted")
    c.segment((X1 + 0.07, top + 0.3), (X1 + 0.07, bot), color="muted", width=0.4)
    y0 = top - 0.18
    yc = y0 - LH * CURSOR
    c.rounded_rect(0.02, yc - LH / 2, X1 - 0.02, yc + LH / 2, 0.02, color=tint("accent", 0.85), width=0.1,
                   fill=tint("accent", 0.9))
    for i, line in enumerate(CODE):
        y = y0 - LH * i
        c.text((0.28, y), str(i + 1), pos="left", size="scriptsize", color="muted")
        if line:
            c.text((0.35, y), tt(line), pos="right", size="scriptsize")
    xe = 0.35 + 0.066 * len(CODE[CURSOR])
    c.segment((xe + 0.02, yc - 0.08), (xe + 0.02, yc + 0.08), color="accent", width=1.0)
    c.text((X2 + 0.1, y0), r"\textbf{Tactic state}", pos="right", size="scriptsize")
    c.text((X2 + 0.1, y0 - LH), "1 goal", pos="right", size="scriptsize", color="muted")
    for j, line in enumerate(STATE):
        y = y0 - LH * (j + 2)
        goal = line.startswith("⊢")
        c.text((X2 + 0.1, y), tt(line), pos="right", size="scriptsize", color="accent" if goal else "ink")
    c.arrow((xe + 0.15, yc), (X2 + 0.05, y0 - LH * 2), color="accent", width=0.7)
