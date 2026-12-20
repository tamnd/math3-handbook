"""Shared code for the figures of F7, Chapter 8 (no figure here): types and terms in Lean's notation, as the command
indt of examples/F7/indt prints them, turned into LaTeX without Unicode Greek inside the math, and a layout for
trees.
"""

import re

from f7stlc import text_width

GREEK = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ω": r"\omega", "λ": r"\lambda",
         "ι": r"\iota", "Ω": r"\Omega"}
TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_.']*|\d+|[αβγδωλιΩ]|→|⟶|×|=>|[(){}\[\]:,|+.=]|\s+")
WORD = re.compile(r"[A-Za-z_\d]|[αβγδωλιΩ]")


def _tok(t):
    if t in GREEK:
        return GREEK[t]
    if t == "→":
        return r"\to"
    if t == "⟶":
        return r"\longrightarrow"
    if t == "=>":
        return r"\Rightarrow"
    if t in "{}":
        return "\\" + t
    if t == "|":
        return r"\mid"
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.']*", t) and len(t) > 1:
        return r"\mathrm{" + t.replace("_", r"\_") + "}"
    return t


def tex(s):
    """A Lean type or term in LaTeX: names of more than one letter upright, a thin space for each application."""
    toks = [t for t in TOKEN.findall(s)]
    assert "".join(toks) == s, f"cannot read {s!r}"
    out = []
    for i, t in enumerate(toks):
        if t.isspace():
            a = toks[i - 1] if i else ""
            b = toks[i + 1] if i + 1 < len(toks) else ""
            if (WORD.match(a[-1:]) or a in (")", "]")) and (WORD.match(b[:1]) or b in ("(", "[")):
                out.append(r"\,")
            continue
        out.append(_tok(t))
    s = " ".join(out)
    return s.replace(r"\, ", r"\,")


def split_arrows(s):
    """The parts of s between the arrows at depth 0: "{a} → (x : A) → B" gives ["{a}", "(x : A)", "B"]."""
    parts, depth, cur, i = [], 0, "", 0
    while i < len(s):
        ch = s[i]
        if ch in "({[":
            depth += 1
        elif ch in ")}]":
            depth -= 1
        if depth == 0 and s.startswith(" → ", i):
            parts.append(cur)
            cur, i = "", i + 3
            continue
        cur += ch
        i += 1
    parts.append(cur)
    return parts


def width(s, size="footnotesize"):
    """The width in inches of the math label s."""
    return text_width(f"${s}$", size)


def layout(tree, dx=0.42, dy=0.42):
    """Positions for a tree (label, [children]): leaves one step dx apart from the left, each parent over the middle
    of its children, levels dy apart going down. Returns a list of (label, (x, y), parent index or None)."""
    nodes, nxt = [], [0.0]

    def walk(t, depth, parent):
        k = len(nodes)
        nodes.append([t[0], None, parent])
        xs = [walk(ch, depth + 1, k) for ch in t[1]]
        if xs:
            x = (xs[0] + xs[-1]) / 2
        else:
            x, nxt[0] = nxt[0], nxt[0] + dx
        nodes[k][1] = (x, -depth * dy)
        return x

    walk(tree, 0, None)
    return [tuple(n) for n in nodes]
