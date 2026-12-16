"""S20, Chapter 4, fig:gsq-paper (05-gsq-uses.md).

A sheet of A0 (1189 by 841 mm, drawn in metres with the exact sides 2^(1/4) and 2^(-1/4)) cut into A1 to A6.
Each cut halves the remaining sheet across its long side; the first half gets the next name, and the last two
halves are both A6. The asserts check that each piece has long side over short side equal to sqrt 2 and area
2^(-k) square metres.
"""
from mhb.figlib import figure

L, W = 2 ** 0.25, 2 ** -0.25
pieces, cur = [], (0.0, 0.0, L, W)          # (x, y, width, height)
for k in range(1, 7):
    x, y, w, h = cur
    if w >= h:
        first, cur = (x, y, w / 2, h), (x + w / 2, y, w / 2, h)
    else:
        first, cur = (x, y + h / 2, w, h / 2), (x, y, w, h / 2)
    pieces.append((f"A{k}", first))
pieces.append(("A6", cur))
for name, (x, y, w, h) in pieces:
    k = int(name[1])
    assert abs(max(w, h) / min(w, h) - 2 ** 0.5) < 1e-12 and abs(w * h - 2.0 ** -k) < 1e-12
SIZE = {"A1": "normalsize", "A2": "normalsize", "A3": "footnotesize", "A4": "footnotesize", "A5": "scriptsize",
        "A6": "tiny"}


@figure("s20-gsq-paper", size=(3.6, 2.6), alt="A wide rectangle marked A0. Its left half is marked A1. The right half is cut into a top half A2 and a bottom part, which is cut again into A3, A4, A5 and two pieces A6, each half of the piece before.")
def paper(c):
    for i, (name, (x, y, w, h)) in enumerate(pieces):
        c.region([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="accent", k=0.93 - 0.07 * min(i, 6),
                 edge="ink")
        c.text((x + w / 2, y + h / 2), name, size=SIZE[name])
    c.label((L / 2, W), "\\text{A0: } 1189 \\text{ mm} \\times 841 \\text{ mm}", pos="above", size="footnotesize")
