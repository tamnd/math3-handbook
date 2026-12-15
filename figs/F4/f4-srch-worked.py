"""F4, Chapter 6, fig:srch-worked. The steps of the worked search of Section 6.6 on a line.

Each result is a run on server3 (Lean and Mathlib v4.36.0) or a query of the Loogle service of 2026-12-15:
#check Real.log_one_add_lt_self reports Unknown constant; exact? on Real.log (1 + x) < x reports that it could
not close the goal; the Loogle query ⊢ Real.log (1 + _) < _ matches none of 27 declarations; after the goal is
written as Real.log (1 + x) < 1 + x - 1 with the hypotheses 0 < 1 + x and 1 + x ≠ 1 in the context, exact? finds
Real.log_lt_sub_one_of_pos; linarith finishes the proof.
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

STEPS = [("1. guess the name", [tt("Real.log_one_add_lt_self")], "Unknown constant", False),
         ("2. " + tt("exact?"), ["on the goal as stated"], "could not close the goal", False),
         ("3. Loogle", [tt("⊢ Real.log (1 + _) < _")], "0 of 27 match", False),
         ("4. change the goal", [r"$y = 1 + x$, then " + tt("exact?")], tt("Real.log_lt_sub_one_of_pos"), True),
         ("5. finish", [tt("have") + ", " + tt("linarith")], "the proof compiles", True)]

ALT = ("A horizontal line with five points. Above them: 1, guess the name Real.log_one_add_lt_self; 2, exact? on the "
       "goal as stated; 3, Loogle with the pattern ⊢ Real.log (1 + _) < _; 4, change the goal with y = 1 + x, then "
       "exact?; 5, finish with have and linarith. Below them the results: Unknown constant; could not close the "
       "goal; 0 of 27 match; Real.log_lt_sub_one_of_pos; the proof compiles. The first three points are hollow "
       "and grey, the last two are filled and coloured.")

DX = 1.17


@figure("f4-srch-worked", size=(FULL, 1.1), alt=ALT)
def worked(c):
    c.segment((0.0, 0.5), (4 * DX + 0.7, 0.5), color="muted", width=0.6)
    for i, (head, what, result, ok) in enumerate(STEPS):
        x = 0.35 + i * DX
        col = "accent" if ok else "muted"
        c.point((x, 0.5), color=col, hollow=not ok, r=2.6)
        c.text((x, 0.95), head, size="scriptsize")
        for k, w in enumerate(what):
            c.text((x, 0.75 - 0.15 * k), w, size="tiny", color="muted")
        c.text((x, 0.27), result, size="tiny", color=col)
        c.text((x, 0.1), ["nothing", "nothing", "nothing", "found", "done"][i], size="tiny", color=col)
