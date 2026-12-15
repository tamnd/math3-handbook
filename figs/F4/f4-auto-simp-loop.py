"""F4, Chapter 7, fig:auto-simp-loop. Two simp lemmas that rewrite back and forth.

F4.f_eq rewrites F4.f n to F4.g n, and F4.g_eq rewrites F4.g n to F4.f n, as in Section 7.1. Each lemma alone
gives a normal form; together they make a cycle, and simp stops when it reaches its limit of recursion.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-}", "¹": r"1"}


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


ALT = ("Two boxes, F4.f n on the left and F4.g n on the right. An arrow labelled F4.f_eq goes from the left box to "
       "the right box along the top, and an arrow labelled F4.g_eq goes back along the bottom. Below, the words: "
       "no normal form; simp stops at its limit of recursion.")


@figure("f4-auto-simp-loop", size=(FULL * 0.7, 1.5), alt=ALT)
def loop(c):
    xl, xr, y = 0.7, 3.0, 0.85
    box(c, xl, y, 0.9, 0.36)
    box(c, xr, y, 0.9, 0.36)
    c.text((xl, y), tt("F4.f n"), size="small")
    c.text((xr, y), tt("F4.g n"), size="small")
    c.path([(xl + 0.2, y + 0.18), (xl + 0.6, y + 0.45), (xr - 0.6, y + 0.45), (xr - 0.2, y + 0.18)],
           color="accent", width=0.6, arrow="->")
    c.text(((xl + xr) / 2, y + 0.55), tt("F4.f_eq"), size="scriptsize", color="accent")
    c.path([(xr - 0.2, y - 0.18), (xr - 0.6, y - 0.45), (xl + 0.6, y - 0.45), (xl + 0.2, y - 0.18)],
           color="accent", width=0.6, arrow="->")
    c.text(((xl + xr) / 2, y - 0.35), tt("F4.g_eq"), size="scriptsize", color="accent")
    c.text(((xl + xr) / 2, 0.1), "no normal form: " + tt("simp") + " stops at its limit of recursion",
           size="scriptsize", color="muted")
