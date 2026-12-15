"""F4, Chapter 1, fig:ide-error-kinds. Four kinds of error, each message beside the line that causes it.

(a) A type mismatch: h proves 0 < x, but the goal is 0 ≤ x. (b) An unknown identifier: add_com in place of add_comm.
(c) A failed rewrite: rw [h2] looks for b in the target a = 3 and finds none. (d) Unsolved goals: constructor makes two
goals, and one exact closes only the first. The messages are those that Lean printed on server3 (Lean 4.36.0, Mathlib
fc4f59e5), without the file name and the position, and cut to their first lines. The program checks that each
message names the kind of its panel.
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


PANELS = [
    ("type mismatch", ["example (x : ℝ) (h : 0 < x) :", "    0 ≤ x := h"], (1, "h"),
     ["Type mismatch", "  h", "has type", "  0 < x", "but is expected to have type", "  0 ≤ x"]),
    ("unknown identifier", ["example (a b : ℕ) :", "    a + b = b + a := add_com a b"], (1, "add_com"),
     ["Unknown identifier `add_com`"]),
    ("failed tactic", ["example (a b : ℕ) (h : a = b)", "    (h2 : b = 3) : a = 3 := by", "  rw [h2]"], (2, "h2"),
     ["Tactic `rewrite` failed: Did not", "find an occurrence of the pattern", "  b", "in the target expression",
      "  a = 3"]),
    ("unsolved goals", ["example (p q : Prop) (hp : p)", "    (hq : q) : p ∧ q := by", "  constructor",
                        "  exact hp"], (1, "by"),
     ["unsolved goals", "case right", "p q : Prop", "hp : p", "hq : q", "⊢ q"]),
]
for kind, _, _, msg in PANELS:
    assert kind.split()[0].lower() in " ".join(msg).lower() or kind == "failed tactic" and "failed" in msg[0]

ALT = ("Four rows, each with a few lines of Lean on the left, the word at fault underlined, and "
       "the message on the right. (a) Type mismatch: h has type 0 < x but is expected to have type 0 at most x. (b) "
       "Unknown identifier add_com. (c) Tactic rewrite failed: did not find an occurrence of the pattern b in the "
       "target expression a = 3. (d) Unsolved goals: case right, with p q : Prop, hp : p, hq : q and the goal q.")

LH = 0.14
XM = 2.55       # the left side of the messages
W, H = FULL, 3.5


@figure("f4-ide-error-kinds", size=(W, H), alt=ALT)
def errors(c):
    c.view(-0.05, W - 0.05, -H + 0.2, 0.2)
    y = 0.0
    for k, (kind, code, (row, token), msg) in enumerate(PANELS):
        c.text((-0.02, y), "(" + "abcd"[k] + ")", pos="right", size="scriptsize", color="muted")
        assert token in code[row]
        for i, line in enumerate(code):
            if i == row:
                k = line.rindex(token)
                body = tt(line[:k]) + r"\textcolor{accent}{\underline{" + tt(token) + "}}" + tt(line[k + len(token):])
            else:
                body = tt(line)
            c.text((0.22, y - LH * i), body, pos="right", size="scriptsize")
        h = LH * len(msg)
        c.rounded_rect(XM - 0.06, y - h + 0.05, W - 0.08, y + 0.1, 0.04, color="accent", width=0.4,
                       fill=tint("accent", 0.93))
        for j, line in enumerate(msg):
            c.text((XM, y - LH * j), tt(line), pos="right", size="scriptsize", color="accent" if j == 0 else "ink")
        y -= max(h, LH * len(code)) + 0.16
