"""F4, Chapter 3, fig:tac-rcases-pattern. How the pattern of obtain takes a hypothesis apart.

The program keeps the formula as a tree and the pattern as a tree, and matches them as rcases does: an anonymous
constructor pattern splits an exists or an and, and an alternative pattern splits an or into one goal for each side.
It checks that the result is the two contexts that trace_state prints in Section 3.2.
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

# formula: ("ex", var, body), ("and", a, b), ("or", a, b), ("atom", text)
F = ("ex", "x", ("and", ("atom", "P x"), ("or", ("atom", "Q x"), ("atom", "R x"))))
# pattern: ("tuple", [p...]), ("alt", [p...]), ("name", n)
PAT = ("tuple", [("name", "x"), ("name", "hp"), ("alt", [("name", "hq"), ("name", "hr")])])


def match(f, p):
    """Return the list of contexts (one per goal) that the pattern p makes from a proof of f."""
    if p[0] == "name":
        if f[0] == "ex":
            return [[(p[1], "ℕ")]]
        return [[(p[1], show(f))]]
    if p[0] == "tuple":
        first, rest = p[1][0], p[1][1:]
        if f[0] == "ex":
            left = [[(first[1], "ℕ")]]
            right = match(f[2], ("tuple", rest) if len(rest) > 1 else rest[0])
        else:
            left = match(f[1], first)
            right = match(f[2], ("tuple", rest) if len(rest) > 1 else rest[0])
        return [a + b for a in left for b in right]
    assert p[0] == "alt" and f[0] == "or"
    return match(f[1], p[1][0]) + match(f[2], p[1][1])


def show(f):
    if f[0] == "atom":
        return f[1]
    return show(f[1]) + (" ∧ " if f[0] == "and" else " ∨ ") + show(f[2])


GOALS = match(F, PAT)
assert GOALS == [[("x", "ℕ"), ("hp", "P x"), ("hq", "Q x")], [("x", "ℕ"), ("hp", "P x"), ("hr", "R x")]]

ALT = ("At the top, the hypothesis h : ∃ x, P x ∧ (Q x ∨ R x) is cut into three parts: the witness x, the proof of "
       "P x, and the proof of Q x ∨ R x. Under each part is the piece of the pattern ⟨x, hp, hq | hr⟩ that names it: "
       "x, hp, and hq | hr. The bar splits the last part, so two goals come out at the bottom: case inl with "
       "x : ℕ, hp : P x, hq : Q x, and case inr with x : ℕ, hp : P x, hr : R x.")


@figure("f4-tac-rcases-pattern", size=(FULL, 2.3), alt=ALT)
def rcases_pattern(c):
    c.text((0.35, 2.12), tt("h :"), size="footnotesize")
    parts = [(1.05, 0.72, "∃ x,"), (2.15, 1.0, "P x ∧"), (3.65, 1.5, "(Q x ∨ R x)")]
    pats = ["x", "hp", "hq | hr"]
    for (x, w, s), q in zip(parts, pats):
        box(c, x, 2.12, w, s)
        c.segment((x, 1.98), (x, 1.62), color="muted", width=0.5, dash="dashed")
        box(c, x, 1.48, w, q, accent=(q == "hq | hr"))
    c.text((4.7, 1.48), "pattern " + tt("⟨x, hp, hq | hr⟩"), pos="right", size="scriptsize", color="muted")
    for i, (gx, ctx) in enumerate(zip([1.3, 4.3], GOALS)):
        c.arrow((3.65, 1.33), (gx, 0.98), width=0.6)
        lines = ["case " + ("inl" if i == 0 else "inr")] + [f"{n} : {t}" for n, t in ctx]
        c.rounded_rect(gx - 0.8, 0.0, gx + 0.8, 0.92, 0.05, color="ink", width=0.6, fill=tint("muted", 0.92))
        for j, s in enumerate(lines):
            c.text((gx - 0.68, 0.79 - 0.2 * j), tt(s), pos="right", size="scriptsize",
                   color="accent" if j == 3 else "ink")
