"""F4, Chapter 3, fig:tac-pipeline. The path from source text to a checked theorem, with the trusted part shaded.

The stages are kept as a list with a flag for trust. The program checks that the only trusted stage is the
kernel and that every stage before it gives its output to the next, so that each wrong term from the parser,
the elaborator or a tactic must pass the kernel before it reaches the environment.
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

STAGES = [("source", "text", False), ("parser", "syntax", False), ("elaborator", "term", False),
          ("kernel", "checked", True), ("environment", "", False)]
assert [s for s, _, t in STAGES if t] == ["kernel"]
assert [s for s, _, _ in STAGES].index("kernel") == len(STAGES) - 2

ALT = ("Five boxes from left to right: source, parser, elaborator, kernel, environment. The arrows between them "
       "carry text, syntax, a term, and a checked declaration. Under the elaborator a note says that tactics, "
       "unification, instance search and automation run here. The kernel is in a shaded band marked trusted; "
       "everything to its left is marked not trusted, because its output is checked again.")


@figure("f4-tac-pipeline", size=(FULL, 1.5), alt=ALT)
def pipeline(c):
    xs = [0.45, 1.75, 3.1, 4.55, 5.85]
    ws = [0.75, 0.75, 1.0, 0.75, 1.05]
    c.rounded_rect(4.12, 0.22, 4.98, 1.45, 0.06, color="accent", width=0.5, fill=tint("accent", 0.9))
    c.text((4.55, 1.33), "trusted", size="scriptsize", color="accent")
    c.text((1.75, 1.33), "not trusted: its output is checked again", size="scriptsize", color="muted")
    for (s, out, t), x, w in zip(STAGES, xs, ws):
        box(c, x, 0.85, w, s, h=0.34, accent=t, size="scriptsize")
    for (s, out, t), x0, w0, x1, w1 in zip(STAGES, xs, ws, xs[1:], ws[1:]):
        c.arrow((x0 + w0 / 2 + 0.03, 0.85), (x1 - w1 / 2 - 0.03, 0.85), width=0.6)
        c.text(((x0 + w0 / 2 + x1 - w1 / 2) / 2 + (0.03 if t else 0), 1.0 if t else 0.7), out, size="tiny", color="muted")
    c.text((3.1, 0.47), "tactics, unification,", size="tiny", color="muted")
    c.text((3.1, 0.33), "instances, automation", size="tiny", color="muted")
    c.text((4.55, 0.47), "type check", size="tiny", color="accent")
    c.text((4.55, 0.33), "of the term", size="tiny", color="accent")
