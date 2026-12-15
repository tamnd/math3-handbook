"""F4, Chapter 6, fig:srch-opening. The order of the searches of Chapter 6, as a staircase.

Each step is a section of the chapter: a guess of the name (6.1), the tactics exact?, apply? and rw? (6.2), a
search by pattern with Loogle or #find (6.3), a search in words (6.4), and a proof of your own (6.5). Each step
costs more than the one before it, and a failure leads one step down. A success at any step leads to the same
end: check the statement with #check and use the name.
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

STEPS = [("a guess", "#check, the hover", "6.1", "seconds"),
         ("exact?", "apply?, rw?", "6.2", "up to a minute"),
         ("a pattern", "Loogle, #find", "6.3", "a web page"),
         ("words", "LeanSearch, docs", "6.4", "a web page"),
         ("prove it", "state it, name it", "6.5", "your own work")]

ALT = ("Five boxes in a staircase going down from left to right: a guess of the name, exact?, a pattern, words, and prove "
       "it, each with its section number and its cost, from seconds to your own work. An arrow leads from each box "
       "to the next, for a search that finds nothing. A line at the top, reached from each of the first four boxes, says found: "
       "check the statement, then use the name.")

W, H, DX, DY = 1.04, 0.5, 1.16, 0.3


@figure("f4-srch-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    top = 2.05
    for i, (a, b, sec, cost) in enumerate(STEPS):
        x, y = 0.5 + i * DX, 1.3 - i * DY
        box(c, x, y, W, H, accent=(i == len(STEPS) - 1))
        c.text((x, y + 0.12), a if i != 1 else tt(a), size="scriptsize")
        c.text((x, y - 0.06), b if i not in (0, 1, 2) else
               {0: tt("#check") + ", the hover", 1: tt("apply?") + ", " + tt("rw?"),
                2: "Loogle, " + tt("#find")}[i], size="tiny", color="muted")
        c.text((x, y - 0.18), "Section " + sec, size="tiny", color="muted")
        c.text((x, y - H / 2 - 0.08), cost, size="tiny", color="muted")
        if i < len(STEPS) - 1:
            c.arrow((x + W / 2 + 0.01, y - 0.05), (x + DX - W / 2 - 0.01, y - DY - 0.05), width=0.5)
            c.arrow((x, y + H / 2 + 0.01), (x, top - 0.01), color="accent", width=0.5)
    c.segment((0.5 - W / 2, top), (0.5 + 4 * DX + W / 2, top), color="accent", width=0.6)
    c.text((0.5 + 2 * DX, top + 0.13), "found: check the statement, then use the name", size="scriptsize",
           color="accent")
    c.text((0.5 + 0.9 * DX, 1.3 - 3.4 * DY), "not found: one step down", size="scriptsize", color="muted")
