"""F4, Chapter 4, fig:cls-instance-chain. The derivation of Module ℝ (Fin 3 → ℝ) in the toy table of rules.

The tree is parsed from the output of the Go program examples/F4/instances, copied into Section 4.4 after a run
on server3. The program re-implements the search of instances.go in Python on the rule table, read from
instances_test.go, and checks that it gives the same tree, and that the search for AddCommMonoid ℕ tries
10 rules, as the Go program prints.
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

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "04-cls-search.md")
GO = os.path.join(ROOT, "examples", "F4", "instances", "instances_test.go")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
start = text.index("```text\nModule ℝ (Fin 3 → ℝ)  by Pi.module") + 8
LINES = text[start:text.index("```", start)].rstrip("\n").splitlines()
TREE = []
for ln in LINES:
    m = re.match(r"( *)(.+?)  (by (\S+)|\(found before\))$", ln)
    TREE.append((len(m.group(1)) // 2, m.group(2), m.group(4)))

# The rule table of the Go program, as (name, head, needs) with the variables r, m and I.
with open(GO, encoding="utf-8") as f:
    go = f.read()
assert '{"Pi.module", C("Module", r, Arrow(V("I"), m)),' in go
CONST = {"real": "ℝ", "rat": "ℚ", "ints": "ℤ", "nat": "ℕ"}


def term(s):
    s = s.strip()
    m = re.fullmatch(r'C\("(\w+)", (\w+)\)', s)
    if m:
        return (m.group(1), CONST.get(m.group(2), "?" + m.group(2)))
    m = re.fullmatch(r'C\("(\w+)", (\w+), (\w+)\)', s)
    if m:
        return (m.group(1), CONST.get(m.group(2), "?" + m.group(2)), CONST.get(m.group(3), "?" + m.group(3)))
    assert s == 'C("Module", r, Arrow(V("I"), m))', s
    return ("Module", "?r", ("→", "?I", "?m"))


RULES = []
for m in re.finditer(r'\{"([\w.]+)", (C\(.*?\)\)?),\s+(nil|\[\]\*Term\{(.*?)\})\}', go, re.S):
    needs = [] if m.group(3) == "nil" else [term(x) for x in re.findall(r'C\([^()]*\)', m.group(4))]
    RULES.append((m.group(1), term(m.group(2)), needs))
assert len(RULES) == 13 and RULES[-1][0] == "Pi.module" and len(RULES[-1][2]) == 3


def show(t):
    if isinstance(t, str):
        return t
    if t[0] == "→":
        return "(" + show(t[1]) + " → " + show(t[2]) + ")"
    return " ".join([t[0]] + [show(a) for a in t[1:]])


def match(p, g, s):
    if isinstance(p, str) and p.startswith("?"):
        if p in s:
            return s[p] == g
        s[p] = g
        return True
    if isinstance(p, str) or isinstance(g, str):
        return p == g
    return len(p) == len(g) and p[0] == g[0] and all(match(a, b, s) for a, b in zip(p[1:], g[1:]))


def subst(t, s):
    if isinstance(t, str):
        return s.get(t, t)
    return tuple(subst(a, s) for a in t)


def search(goal, depth, st):
    if show(goal) in st["solved"]:
        return [(depth, show(goal), None)]
    if depth > 12:
        return None
    for name, head, needs in RULES:
        sub = {}
        if not match(head, goal, sub):
            continue
        st["tried"] += 1
        out = [(depth, show(goal), name)]
        for n in needs:
            kid = search(subst(n, sub), depth + 1, st)
            if kid is None:
                break
            out += kid
        else:
            st["solved"].add(show(goal))
            return out
    return None


st = {"solved": set(), "tried": 0}
assert search(("Module", "ℝ", ("→", "Fin 3", "ℝ")), 0, st) == TREE, TREE
st = {"solved": set(), "tried": 0}
assert search(("AddCommMonoid", "ℕ"), 0, st) is not None and st["tried"] == 10
assert "rules tried: 10" in text
AGAIN = [g for d, g, r in TREE if r is None]
assert AGAIN == ["Ring ℝ", "Semiring ℝ"]

ALT = ("A tree of goals, each a box with the rule that solved it. The root Module ℝ (Fin 3 → ℝ) by Pi.module has "
       "three children: Semiring ℝ by Ring.toSemiring, with the chain Ring ℝ by CommRing.toRing, CommRing ℝ by "
       "Field.toCommRing and Field ℝ by Real.instField below it; AddCommMonoid ℝ by AddCommGroup.toAddCommMonoid, "
       "with AddCommGroup ℝ by Ring.toAddCommGroup and then Ring ℝ, found before; and Module ℝ ℝ by "
       "Semiring.toModule, with Semiring ℝ, found before. The two goals found before are drawn in light boxes.")


@figure("f4-cls-instance-chain", size=(FULL, 3.0), alt=ALT)
def chain(c):
    dx, dy, h = 0.62, 0.33, 0.24
    pos = []
    for i, (d, g, r) in enumerate(TREE):
        x, y = 0.1 + dx * d, 2.9 - dy * i
        w = 0.14 + 0.065 * len(g)
        pos.append((x, y, w))
        if r is None:
            c.rounded_rect(x, y - h / 2, x + w, y + h / 2, 0.04, color="muted", width=0.5, dash="dashed",
                           fill=tint("muted", 0.97))
            c.text((x + w / 2, y), tt(g), size="scriptsize", color="muted")
            c.text((x + w + 0.08, y), "found before", pos="right", size="tiny", color="muted")
        else:
            c.rounded_rect(x, y - h / 2, x + w, y + h / 2, 0.04, color="accent" if i == 0 else "ink", width=0.6,
                           fill=tint("accent", 0.88) if i == 0 else tint("muted", 0.92))
            c.text((x + w / 2, y), tt(g), size="scriptsize")
            c.text((x + w + 0.08, y), tt("by " + r), pos="right", size="tiny", color="muted")
    for i, (d, g, r) in enumerate(TREE):
        if d == 0:
            continue
        p = max(j for j in range(i) if TREE[j][0] == d - 1)
        px, py, _ = pos[p]
        x, y, _ = pos[i]
        c.path([(px + 0.15, py - h / 2), (px + 0.15, y), (x - 0.02, y)], width=0.5, arrow="->")
