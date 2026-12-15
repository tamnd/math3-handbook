"""S13, Chapter 10, fig:fair-level. The four equal parts of the spinner win 6, 2, 0 and 0. A dashed line marks the
price. The parts of the bars above the line are what the player gains over the price, and the gaps below the line
are what the player loses. (a) At the price 3 the losses are larger. (b) At the price 2 they balance."""

from mhb.figlib import FILL, FULL, figure, tint
from _s13 import plane

WINS = [6, 2, 0, 0]


def panel(c, price, at, name):
    P = plane(c, 0, 4, 0, 6, ux=0.42, uy=0.22, xstep=1, ystep=1, xevery=1, yevery=2, names=(" ", "win"),
              grid=False, numbers=False, at=at)
    for k in range(0, 7, 2):
        c.label(P((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    gain = sum(w - price for w in WINS if w > price)
    loss = sum(price - w for w in WINS if w < price)
    for i, w in enumerate(WINS):
        x0, x1 = i + 0.12, i + 0.88
        top = max(w, price)
        if w > 0:
            c.polygon([P((x0, 0)), P((x1, 0)), P((x1, min(w, price))), P((x0, min(w, price)))],
                      fill=tint("accent", 0.85), color="ink", width=0.6)
        if w > price:
            c.polygon([P((x0, price)), P((x1, price)), P((x1, w)), P((x0, w))], fill=tint("accent", 0.45),
                      color="ink", width=0.6)
            c.label(P((i + 0.5, (w + price) / 2)), f"+{w - price}", pos="center", size="scriptsize")
        if w < price:
            c.polygon([P((x0, w)), P((x1, w)), P((x1, price)), P((x0, price))], fill=None, color="ink",
                      width=0.6, dash="dashed")
            c.label(P((i + 0.5, (w + price) / 2)), f"-{price - w}", pos="center", size="scriptsize")
        c.label(P((i + 0.5, 0)), str(w), pos="below", size="scriptsize", gap=2)
        assert top >= price
    c.path([P((0, price)), P((4, price))], color="ink", width=0.9, layer=FILL)
    c.label(P((4, price)), rf"\text{{price }} {price}", pos="right", size="scriptsize", gap=2)
    c.text(P((2, -1.3)), name.format(gain=gain, loss=loss), pos="below", size="footnotesize")
    return gain, loss


@figure("s13-fair-level", size=(FULL, 2.1), alt="Two bar pictures of the four equal parts of the spinner, with wins 6, 2, 0 and 0, and a horizontal line at the price. (a) The line is at 3. The bar 6 rises 3 above it, marked plus 3. Below the line there are gaps of 1, 3 and 3, marked minus 1, minus 3 and minus 3. (b) The line is at 2. The bar 6 rises 4 above it, marked plus 4. The bar 2 meets the line. Below it there are gaps of 2 and 2, marked minus 2 twice.")
def level(c):
    assert panel(c, 3, (0.3, 0.0), "(a) price 3: gains {gain}, losses {loss}") == (3, 7)
    assert panel(c, 2, (3.0, 0.0), "(b) price 2: gains {gain}, losses {loss}") == (4, 4)
