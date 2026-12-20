"""Shared code for the figures of F7, Chapter 9 (no figure here): terms in the notation that the command cic of
examples/F7/cic prints, and Coq or Lean code, turned into LaTeX without Unicode Greek inside the math.
"""

import re

from f7indt import width

GREEK = {"α": r"\alpha", "β": r"\beta", "δ": r"\delta", "ι": r"\iota", "η": r"\eta", "λ": r"\lambda", "Π": r"\Pi",
         "φ": r"\varphi", "ψ": r"\psi"}
SYM = {"→": r"\to", "≡": r"\equiv", "≢": r"\not\equiv", "⊢": r"\vdash", "=>": r"\Rightarrow", ":=": ":=", "|": r"\mid",
       "_": r"\_", "{": r"\{", "}": r"\}"}
TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9_']*(?:\.[A-Za-z0-9_']+)*|\d+|[αβδιηλΠφψ]|→|≡|≢|⊢|=>|:=|[(){}\[\]:,|+.=_']|\s+")
WORD = re.compile(r"[A-Za-z\d')\]}]")


def _tok(t):
    if t in GREEK:
        return GREEK[t]
    if t in SYM:
        return SYM[t]
    if t == "ih":
        return r"\mathit{ih}"
    if re.fullmatch(r"[A-Za-z][A-Za-z0-9_.']*", t) and len(t) > 1:
        return r"\mathrm{" + t.replace("_", r"\_") + "}"
    return t


def ktex(s):
    """A term, type or line of code in LaTeX: names of more than one letter upright, a thin space for each
    application and after the dot of a binder, and a wider one between two upright names, whose letters would
    touch."""
    toks = TOKEN.findall(s)
    assert "".join(toks) == s, f"cannot read {s!r}"
    out = []
    for i, t in enumerate(toks):
        if t.isspace():
            a = toks[i - 1] if i else ""
            b = toks[i + 1] if i + 1 < len(toks) else ""
            if (WORD.match(a[-1:]) or a in GREEK or a == ".") and (WORD.match(b[:1]) or b in GREEK or b in "(_"):
                out.append(r"\;" if _tok(a).startswith(r"\mathrm") and _tok(b).startswith(r"\mathrm") else r"\,")
            continue
        out.append(_tok(t))
    return " ".join(out).replace(r"\, ", r"\,").replace(r"\; ", r"\;")


def fits(s, w, size="footnotesize"):
    """Whether the math label s fits in w inches, with a margin."""
    return 1.1 * width(s, size) <= w
