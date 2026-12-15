"""F4, Chapter 6, fig:srch-unify. The conclusion of add_le_add_left unified with the goal a + c ≤ b + c.

At the pin (Lean and Mathlib v4.36.0), #check @add_le_add_left prints
@add_le_add_left : ∀ {α : Type u_1} {b c : α} [inst : Add α] [inst_1 : LE α] [i : AddRightMono α],
  b ≤ c → ∀ (a : α), b + a ≤ c + a
so its conclusion with unknowns is ?b + ?a ≤ ?c + ?a, and exact? answers exact add_le_add_left h c.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot", "\x01": r"^{-1}"}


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



ALT = ("Two rows of symbols. The top row is the conclusion of add_le_add_left with unknowns: ?b + ?a ≤ ?c + ?a. "
       "The bottom row is the goal: a + c ≤ b + c. Arrows go from each unknown down to the term under it, which "
       "gives ?b := a, ?a := c and ?c := b. Under the rows, the hypothesis ?b ≤ ?c of the lemma becomes the new "
       "goal a ≤ b, and the hypothesis h closes it.")

LEMMA = ["?b", "+", "?a", "≤", "?c", "+", "?a"]
GOAL = ["a", "+", "c", "≤", "b", "+", "c"]


@figure("f4-srch-unify", size=(FULL, 1.75), alt=ALT)
def unify(c):
    x0, dx = 1.25, 0.34
    xs = [x0 + dx * i for i in range(len(LEMMA))]
    y_l, y_g = 1.35, 0.8
    c.text((0.05, y_l), "conclusion of", pos="right", size="tiny", color="muted")
    c.text((0.05, y_l - 0.14), tt("add_le_add_left"), pos="right", size="tiny", color="muted")
    c.text((0.05, y_g), "goal", pos="right", size="tiny", color="muted")
    for y, toks, acc in ((y_l, LEMMA, True), (y_g, GOAL, False)):
        box(c, (xs[0] + xs[-1]) / 2, y, xs[-1] - xs[0] + 0.4, 0.3)
        for x, t in zip(xs, toks, strict=True):
            hole = t.startswith("?")
            word = tt(t)
            c.text((x, y), r"\textcolor{accent}{" + word + "}" if hole and acc else word, size="small")
    for i, t in enumerate(LEMMA):
        if t.startswith("?"):
            c.arrow((xs[i], y_l - 0.16), (xs[i], y_g + 0.16), width=0.5, color="accent")
    # the substitution
    xr = 4.0
    c.text((xr, 1.5), "values of the unknowns", pos="right", size="tiny", color="muted")
    for k, (u, v) in enumerate((("?b", "a"), ("?a", "c"), ("?c", "b"))):
        c.text((xr + 0.1, 1.3 - 0.2 * k), r"\textcolor{accent}{" + tt(u) + "}" + r"\ :=\ " + tt(v), pos="right",
               size="scriptsize")
    # the hypothesis becomes the new goal
    y = 0.25
    parts = [(0.9, "hypothesis " + r"\textcolor{accent}{" + tt("?b") + "}" + tt(" ≤ ") + r"\textcolor{accent}{"
              + tt("?c") + "}"), (2.7, "new goal " + tt("a ≤ b")), (4.45, "closed by " + tt("h"))]
    for k, (x, words) in enumerate(parts):
        box(c, x, y, 1.65, 0.3, accent=(k == 2))
        c.text((x, y), words, size="scriptsize")
        if k:
            c.arrow((parts[k - 1][0] + 0.83, y), (x - 0.83, y), width=0.5)
