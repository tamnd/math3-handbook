"""S18, Chapter 2, fig:rtx-paper (05-rtx-rational.md).

A sheet of A0, 2^(1/4) m by 2^(-1/4) m (area 1 m^2), cut into A1, A2, A3, A4 and A5. Each cut halves the long side;
every piece has the ratio of long side to short side equal to the square root of 2.
"""
from mhb.figlib import FULL, figure, tint

W0, H0 = 2 ** 0.25, 2 ** -0.25
assert abs(W0 * H0 - 1) < 1e-12 and abs(W0 / H0 - 2 ** 0.5) < 1e-12
assert round(W0 * 1000) == 1189 and round(H0 * 1000) == 841

PIECES = []
x, y, w, h = 0.0, 0.0, W0, H0
for k in range(1, 6):
    if w > h:
        PIECES.append((f"A{k}", x, y, w / 2, h))
        x, w = x + w / 2, w / 2
    else:
        PIECES.append((f"A{k}", x, y + h / 2, w, h / 2))
        h = h / 2
PIECES.append(("A5", x, y, w, h))
for name, px, py, pw, ph in PIECES:
    k = int(name[1])
    assert abs(max(pw, ph) / min(pw, ph) - 2 ** 0.5) < 1e-12 and abs(pw * ph - 2.0 ** -k) < 1e-12
assert sum(pw * ph for _, _, _, pw, ph in PIECES) - 1 < 1e-12
SHADE = {"A1": 0.85, "A2": 0.75, "A3": 0.65, "A4": 0.55, "A5": 0.45}
SIZE = {"A1": "", "A2": "", "A3": "", "A4": "footnotesize", "A5": "scriptsize"}


@figure("s18-rtx-paper", size=(FULL, 2.6), aspect="equal", alt="A rectangle for a sheet of A0 paper, 1189 by 841 millimetres. It is cut in half into A1 on the left; the right half is cut into A2 and a smaller piece, and so on, giving A3, A4 and two pieces of A5.")
def paper(c):
    for name, px, py, pw, ph in PIECES:
        c.polygon([(px, py), (px + pw, py), (px + pw, py + ph), (px, py + ph)], fill=tint("accent", SHADE[name]), color="ink")
        c.label((px + pw / 2, py + ph / 2), name, pos="center", math=False, size=SIZE[name])
    c.label((W0 / 2, 0), r"2^{1/4}\ \mathrm{m} \approx 1189\ \mathrm{mm}", pos="below")
    c.label((0, H0 / 2), r"2^{-1/4}\ \mathrm{m} \approx 841\ \mathrm{mm}", pos="left")
