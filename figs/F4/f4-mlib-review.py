"""F4, Chapter 5, fig:mlib-review. The path of a change from a branch to the master branch of Mathlib.

The steps follow the description of the review process by Baanen and others (2025, arXiv:2508.21593): a pull
request, continuous integration that builds Mathlib and runs the linters and tests, review, the approval of a
maintainer, and the merge by the bot bors, which builds the change again on top of master before it merges it. A
reviewer who is not a maintainer can write "maintainer merge" to call a maintainer. Requests for changes send the
author back to the branch.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3", "ℂ": r"\mathbb{C}", "↑": r"\uparrow", "ₗ": r"_\ell",
       "⇑": r"\Uparrow", "•": r"\bullet", "∣": r"\mid", "⊆": r"\subseteq", "₀": r"_0"}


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


STEPS = [("a branch", "with the change"), ("pull request", "on GitHub"), ("CI", "build, lint, test"),
         ("review", "comments"), ("maintainer", "approves"), ("bors", "builds again"), ("master", "merged")]

ALT = ("Seven boxes in a row joined by arrows: a branch with the change, a pull request on GitHub, CI (build, lint, "
       "test), review, a maintainer approves, bors builds again, and master. A curved arrow goes back from review "
       "to the branch, labelled changes asked.")

BW, GAP = 0.64, 0.12


@figure("f4-mlib-review", size=(FULL, 1.0), alt=ALT)
def review(c):
    xs = [BW / 2 + i * (BW + GAP) for i in range(len(STEPS))]
    for i, (x, (a, b)) in enumerate(zip(xs, STEPS, strict=True)):
        acc = i in (0, len(STEPS) - 1)
        c.rounded_rect(x - BW / 2, 0.0, x + BW / 2, 0.5, 0.05, color="accent" if acc else "ink", width=0.6,
                       fill=tint("accent", 0.88) if acc else tint("muted", 0.92))
        c.text((x, 0.33), a, size="scriptsize")
        c.text((x, 0.15), b, size="tiny", color="muted")
        if i:
            c.arrow((xs[i - 1] + BW / 2 + 0.01, 0.25), (x - BW / 2 - 0.01, 0.25), width=0.5)
    a, b = xs[3] - 0.1, xs[0] + 0.1
    arc = [(a + (b - a) * t / 40, 0.53 + 1.4 * (t / 40) * (1 - t / 40) * 0.6) for t in range(41)]
    c.path(arc, color="muted", width=0.6, arrow="->")
    c.text(((a + b) / 2, 0.83), "changes asked", size="tiny", color="muted")
