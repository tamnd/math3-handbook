"""F4, Chapter 6, fig:srch-exact-output. The editor and the infoview after exact?.

The goal and the answer are the run on server3 (Lean and Mathlib v4.36.0) of the first example of Section 6.2:
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := by exact? prints Try this: [apply] exact add_le_add_left h c.
The infoview shows the goal at the cursor, and the message of exact? under it.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot"}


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

ALT = ("Two panels. The left panel is the editor with three lines: import Mathlib, and an example with the "
       "hypothesis h : a ≤ b and the goal a + c ≤ b + c, proved by exact?, which is underlined. The right panel is "
       "the infoview: the goal with the hypotheses a b c : ℝ and h : a ≤ b, and under it the message Try this: "
       "[apply] exact add_le_add_left h c, with [apply] as a button.")

EDITOR = ["import Mathlib", "", "example (a b c : ℝ) (h : a ≤ b) :", "    a + c ≤ b + c := by exact?"]
GOAL = ["a b c : ℝ", "h : a ≤ b", "⊢ a + c ≤ b + c"]


@figure("f4-srch-exact-output", size=(FULL * 0.9, 1.55), alt=ALT)
def exact_output(c):
    # editor
    c.rounded_rect(0, 0, 2.1, 1.5, 0.04, color="ink", width=0.6, fill="white")
    c.text((0.08, 1.4), "Search.lean", pos="right", size="tiny", color="muted")
    c.segment((0, 1.3), (2.1, 1.3), color="muted", width=0.4)
    for i, line in enumerate(EDITOR):
        y = 1.15 - i * 0.2
        c.text((0.08, y), str(i + 1), pos="right", size="tiny", color="muted")
        if line:
            c.text((0.25, y), tt(line), pos="right", size="tiny")
    c.segment((1.24, 0.47), (1.49, 0.47), color="accent", width=0.8)
    c.text((1.05, 0.18), "the cursor is on " + tt("exact?"), size="tiny", color="muted")
    # infoview
    x0 = 2.25
    c.rounded_rect(x0, 0, 4.1, 1.5, 0.04, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text((x0 + 0.08, 1.4), "Infoview", pos="right", size="tiny", color="muted")
    c.segment((x0, 1.3), (4.1, 1.3), color="muted", width=0.4)
    c.text((x0 + 0.08, 1.17), "1 goal", pos="right", size="tiny", color="muted")
    for i, line in enumerate(GOAL):
        c.text((x0 + 0.12, 1.0 - i * 0.16), tt(line), pos="right", size="tiny")
    c.text((x0 + 0.08, 0.47), "Messages", pos="right", size="tiny", color="muted")
    c.text((x0 + 0.12, 0.3), tt("Try this:"), pos="right", size="tiny")
    c.rounded_rect(x0 + 0.17, 0.06, x0 + 0.6, 0.2, 0.03, color="accent", width=0.5, fill=tint("accent", 0.85))
    c.text((x0 + 0.385, 0.13), tt("[apply]"), size="tiny", color="accent")
    c.text((x0 + 0.65, 0.13), tt("exact add_le_add_left h c"), pos="right", size="tiny")
