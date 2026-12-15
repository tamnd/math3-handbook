"""F4, Chapter 1, fig:ide-goal-anatomy. A goal state with its parts named.

The state is the one Lean printed on server3 after the line use a + b of the proof that the sum of two even numbers
is even. The parts are: the case name, the variables with their types, the hypotheses with their names, the turnstile,
and the target. The program sorts the lines into variables and hypotheses by the type after the colon (a type that is
a Prop holds an equation here; a variable has the type N), and checks that the turnstile line comes last.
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


STATE = ["case h", "m n a : ℕ", "ha : m = a + a", "b : ℕ", "hb : n = b + b", "⊢ m + n = a + b + (a + b)"]
KIND = []
for line in STATE:
    if line.startswith("case"):
        KIND.append("case")
    elif line.startswith("⊢"):
        KIND.append("target")
    elif line.endswith(": ℕ"):
        KIND.append("variable")
    else:
        assert "=" in line
        KIND.append("hypothesis")
assert KIND[-1] == "target" and KIND.count("target") == 1

ALT = ("A goal state of six lines in a grey box: case h; m n a : N; ha : m = a + a; b : N; hb : n = b + b; turnstile "
       "m + n = a + b + (a + b). Labels on the right name the parts: the case name, variables with their type, "
       "hypotheses with their names and statements, and the target after the turnstile. A note on the left says that "
       "the lines above the turnstile are what you may use and the line below is what you must prove.")

LH = 0.26


@figure("f4-ide-goal-anatomy", size=(FULL, 1.9), alt=ALT)
def anatomy(c):
    x0, w = 1.3, 2.0
    n = len(STATE)
    c.rounded_rect(x0, -LH * (n - 0.4), x0 + w, LH * 0.6, 0.05, color="ink", width=0.5, fill=tint("muted", 0.93))
    for i, (line, kind) in enumerate(zip(STATE, KIND)):
        y = -LH * i
        c.text((x0 + 0.1, y), tt(line), pos="right", size="footnotesize",
               color="accent" if kind == "target" else "ink")
        note = {"case": "the case name", "variable": "variables and their types",
                "hypothesis": "hypotheses: a name and a statement", "target": "the target: what is left to prove"}[kind]
        c.segment((x0 + w + 0.05, y), (x0 + w + 0.2, y), color="muted", width=0.4)
        c.text((x0 + w + 0.25, y), note, pos="right", size="scriptsize",
               color="accent" if kind == "target" else "muted")
    yl = -LH * (n - 1.5)
    c.segment((x0, yl), (x0 + w, yl), color="muted", width=0.4, dash="dashed")
    c.brace((x0 - 0.08, -LH * (n - 1.7)), (x0 - 0.08, LH * 0.4), color="muted")
    c.text((x0 - 0.3, -LH * (n - 2) / 2 - 0.05), "you may use", pos="left", size="scriptsize", color="muted")
    c.text((x0 - 0.3, -LH * (n - 1)), "you must prove", pos="left", size="scriptsize", color="accent")
