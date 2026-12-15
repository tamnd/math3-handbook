"""F1, Chapter 12, opening figure. What a reader checks, what Lean checks, and what only the author checks.

Three boxes in a row: the idea in your head, the statement that you write, and the proof. The proof is checked
against the statement twice: by a reader, step by step and with some trust, and by Lean, every step and with no
trust. The step from the idea to the statement is drawn dashed: no reader of the proof and no program checks it.
The method: a plain diagram, with the positions chosen so that no two boxes overlap (checked below).
"""

from mhb.figlib import FULL, figure, tint

ALT = ("Three boxes in a row, from left to right: 'what you mean', 'the statement' and 'the proof'. A dashed arrow "
       "marked 'you write it' goes from 'what you mean' to 'the statement', with the words 'only you check this' "
       "below it. A solid arrow marked 'proves' goes from 'the proof' to 'the statement'. Under the proof are two "
       "shaded boxes, 'a reader: each step, with some trust' and 'Lean: each step, with no trust', each with an "
       "arrow up to the proof.")

H = 0.46
BOXES = {"mean": (0.65, 0.0, 1.3), "stmt": (2.85, 0.0, 1.4), "proof": (4.75, 0.0, 1.1)}
CHECKERS = {"reader": (3.4, -1.25, 1.95), "lean": (5.45, -1.25, 1.75)}


def overlap(a, b):
    (xa, ya, wa), (xb, yb, wb) = a, b
    return abs(xa - xb) < (wa + wb) / 2 and abs(ya - yb) < H


_all = list(BOXES.values()) + list(CHECKERS.values())
assert not any(overlap(a, b) for i, a in enumerate(_all) for b in _all[i + 1:])


def box(c, x, y, w, text, shaded=False, color="ink"):
    fill = tint("muted", 0.82) if shaded else "white"
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.08, color=color, width=0.6, fill=fill)
    c.text((x, y), text, size="footnotesize", color=color)


@figure("f1-two-checks", size=(FULL, 2.2), alt=ALT)
def two_checks(c):
    mx, my, mw = BOXES["mean"]
    sx, sy, sw = BOXES["stmt"]
    px, py, pw = BOXES["proof"]
    box(c, mx, my, mw, "what you mean", color="accent")
    box(c, sx, sy, sw, "the statement")
    box(c, px, py, pw, "the proof")
    c.arrow((mx + mw / 2, my), (sx - sw / 2, sy), color="accent", width=0.7, dash="dashed")
    c.text(((mx + sx) / 2, my + 0.06), "you write it", pos="above", size="scriptsize", color="accent")
    c.text(((mx + sx) / 2, my - 0.40), "only you check this", pos="center", size="scriptsize", color="accent")
    c.arrow((px - pw / 2, py), (sx + sw / 2, sy), color="ink", width=0.7)
    c.text(((sx + px) / 2 + 0.05, sy + 0.12), "proves", pos="above", size="scriptsize", color="muted")
    labels = {"reader": r"a reader checks, with some trust", "lean": r"Lean checks, with no trust"}
    for key, (x, y, w) in CHECKERS.items():
        box(c, x, y, w, labels[key], shaded=True)
        c.arrow((x, y + H / 2), (px + (x - px) * 0.25, py - H / 2), color="muted", width=0.6)
