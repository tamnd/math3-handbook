"""F4, Chapter 3, fig:tac-opening. A tactic proof on the left, and the proof term it builds on the right, line by line.

The program builds the term as the tactics do: each line of the script fills the newest hole ?m of the term with a
piece that may hold a new hole. It checks that the last term has no hole left, and that it is the body of the term
that #print shows for F4.imp_trans in Section 3.1.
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

SCRIPT = ["intro hp", "apply hqr", "apply hpq", "exact hp"]
PIECE = {"intro hp": "fun hp => ?m", "apply hqr": "hqr ?m", "apply hpq": "(hpq ?m)", "exact hp": "hp"}
TERMS = ["?m"]
for line in SCRIPT:
    TERMS.append(TERMS[-1].replace("?m", PIECE[line], 1))
assert "?m" not in TERMS[-1]
assert TERMS[-1] == "fun hp => hqr (hpq hp)"

ALT = ("Two columns. On the left, the tactic script of the proof of p → r from hpq : p → q and hqr : q → r: by, intro "
       "hp, apply hqr, apply hpq, exact hp. On the right, the proof term after each line: ?m, then fun hp => ?m, "
       "then fun hp => hqr ?m, then fun hp => hqr (hpq ?m), and last fun hp => hqr (hpq hp), with no hole left. An "
       "arrow joins each line of the script to the term it makes.")


@figure("f4-tac-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    c.text((0.35, 2.0), "the tactic script", pos="right", size="scriptsize", color="muted")
    c.text((2.55, 2.0), "the proof term so far", pos="right", size="scriptsize", color="muted")
    ys = [1.65, 1.3, 0.95, 0.6, 0.25]
    c.text((0.35, ys[0]), tt("by"), pos="right", size="footnotesize")
    for i, line in enumerate(SCRIPT):
        c.text((0.55, ys[i + 1]), tt(line), pos="right", size="footnotesize")
    for i, term in enumerate(TERMS):
        last = i == len(TERMS) - 1
        w = 0.24 + 0.064 * len(term)
        c.rounded_rect(2.55, ys[i] - 0.13, 2.55 + w, ys[i] + 0.13, 0.05, color="accent" if last else "ink",
                       width=0.6, fill=tint("accent", 0.88) if last else tint("muted", 0.92))
        c.text((2.67, ys[i]), tt(term), pos="right", size="footnotesize")
        c.arrow((1.75, ys[i]), (2.45, ys[i]), color="muted", width=0.5)
