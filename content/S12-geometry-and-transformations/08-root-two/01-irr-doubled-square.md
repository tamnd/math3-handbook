---
title: The doubled square
---

About 2400 years ago, the Greek writer Plato wrote a dialogue called *Meno*. In it, Socrates draws a square with a side of 2 feet in the sand. Its area is 4 square feet. He asks a young servant: how long is the side of a square with twice this area, 8 square feet? @fig:irr-meno shows the three tries of the dialogue.

::: figure fig:irr-meno {fig=s12-irr-meno width=0.95}
(a) A square with a side of 2 has the area 4. (b) If you double the side, the area is 16, four times as big. (c) The square on the diagonals of four such squares is half of the big square, so its area is 8.
:::

The servant first doubles the side. But a square with a side of 4 has the area 16, four times as big, not twice. Then he tries a side of 3, but $3^2 = 9$, which is too big again. The answer of Socrates is the square in (c). Its sides are the diagonals of the four small squares. Each diagonal cuts a small square into two equal triangles, and the tilted square holds one half of each small square. So its area is $4 \cdot 2 = 8$.

## The diagonal of a unit square

Do the same thing with a square of side 1. @fig:irr-diagonal shows four such squares, and the square on their diagonals.

::: figure fig:irr-diagonal {fig=s12-irr-diagonal width=0.45}
Four squares of side 1 make a square of area 4. The tilted square on the four diagonals holds four half squares, so its area is 2, and its side $d$ is the diagonal of one small square.
:::

::: proposition prop:irr-diagonal (The diagonal of a unit square)
The diagonal of a square with the side 1 has the length $\sqrt{2}$.
:::

::: proof
Let $d$ be the length of the diagonal. The tilted square in @fig:irr-diagonal has the side $d$, so its area is $d^2$. It holds four triangles, and each triangle is half of a square of area 1. So $d^2 = 4 \cdot \frac{1}{2} = 2$. Also $d > 0$, because it is a length. By @thm:sqr-one-root, the only number $d \ge 0$ with $d^2 = 2$ is $\sqrt{2}$. So $d = \sqrt{2}$.
:::

In the same way, a square with the side $s$ has a diagonal of length $\sqrt{2} \cdot s$. The proof is the same, with four triangles of area $\frac{1}{2} s^2$, so $d^2 = 2s^2$ and $d = \sqrt{2s^2} = \sqrt{2} \cdot s$ by @thm:sqr-product.

## How big is the root of 2?

Squeeze $\sqrt{2}$ as in @sec:sqr-between. Since $1^2 = 1 < 2 < 4 = 2^2$, the root lies between 1 and 2. Then
$$
1.4^2 = 1.96 < 2 < 2.25 = 1.5^2, \qquad 1.41^2 = 1.9881 < 2 < 2.0164 = 1.42^2 .
$$
So $1.41 < \sqrt{2} < 1.42$, as the ruler of the floor tile showed. A calculator gives $\sqrt{2} \approx 1.41421356$.

::: example ex:irr-paper (A sheet of paper)
A sheet of A4 paper is 210 mm wide and 297 mm long, and $297 \div 210 \approx 1.414$. So the long side is about $\sqrt{2}$ times the short side. Fold the sheet in half across its long side, as in @fig:irr-paper. The half is an A5 sheet, 148 mm by 210 mm, and $210 \div 148 \approx 1.419$. It has almost the same shape. The A sizes use the ratio $\sqrt{2}$ for this reason. If the long side is $\sqrt{2}$ times the short side, the half has the sides $\frac{\sqrt{2}}{2}$ and $1$ for a short side 1. Its ratio is $1 \div \frac{\sqrt{2}}{2} = \frac{2}{\sqrt{2}} = \sqrt{2}$ again.
:::

::: figure fig:irr-paper {fig=s12-irr-paper width=0.45}
An A4 sheet folded in half gives two A5 sheets, and an A5 sheet folded in half gives two A6 sheets. Each sheet has the same shape: its long side is about $\sqrt{2}$ times its short side.
:::

::: check chk:irr-diagonal
1. How long is the diagonal of a square with the side 5 cm? Give the exact value and a value with one decimal place.
2. A square has the area 8. What is its side? Compare the result with @fig:irr-meno.
3. Squeeze $\sqrt{2}$ between two numbers with three decimal places.
:::
