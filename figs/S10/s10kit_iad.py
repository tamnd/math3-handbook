"""Kit for S10 Chapter 3 (adding integers): a row label at the left of a figure, and a chain of moves along one
number line, each move in its own lane so that the arcs do not cross."""

from __future__ import annotations

from fractions import Fraction

from _s10 import move


def tag(c, p, text: str, size: str = "small"):
    """A label in words at the left end of a row, such as (a) or a sum in math (pass $...$)."""
    c.text(p, text, pos="left", size=size)


def chain(c, X, start, changes, y: float = 0.0, lane: float = 0.32, base: float = 0.35):
    """The moves of `changes` one after the other, from `start`, along the line with the scale X. Each move is an
    arc in its own lane, one lane higher than the one before. Gives back the end number, which equals start plus
    the sum of the changes."""
    at = Fraction(start)
    for k, d in enumerate(changes):
        at = move(c, X, at, d, y=y, rise=base + lane * k)
    assert at == Fraction(start) + sum(Fraction(d) for d in changes)
    return at


def ladder(c, X, start, changes, y: float = 0.0, step: float = 0.38, color: str = "accent"):
    """The moves of `changes` one after the other, from `start`, as straight arrows stacked upward: the first move
    lowest, each next one a step higher, joined by dotted lines. A move to the left is dashed. A dotted line drops
    from the end of the last arrow to the line. Gives back the end number."""
    at = Fraction(start)
    h = y
    for k, d in enumerate(changes):
        h0, h = h, y + step * (k + 1)
        c.path([(X(at), h0), (X(at), h)], color="muted", width=0.4, dash="dotted")
        nxt = at + Fraction(d)
        c.path([(X(at), h), (X(nxt), h)], color=color, width=1.0, arrow="->", dash="dashed" if d < 0 else "solid")
        lab = ("+" if d > 0 else "") + str(d)
        c.label(((X(at) + X(nxt)) / 2, h), lab, pos="above", size="footnotesize", color=color, gap=1.2)
        at = nxt
    c.path([(X(at), h), (X(at), y)], color="muted", width=0.4, dash="dotted")
    assert at == Fraction(start) + sum(Fraction(d) for d in changes)
    return at
