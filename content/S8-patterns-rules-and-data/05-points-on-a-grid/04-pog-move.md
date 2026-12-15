---
title: Sliding points and shapes
---

Kim's point is at $(2, 1)$. She slides it 3 squares to the right and 2 squares up. It lands on $(5, 3)$. The first coordinate went up by 3, and the second coordinate went up by 2.

::: proposition prop:pog-slide (Slide a point)
When you slide a point $a$ squares to the right and $b$ squares up, add $a$ to its first coordinate and $b$ to its second coordinate. To slide it to the left or down, take away in place of adding.
:::

::: proof (Why it works)
Each square to the right is one more across, so the first coordinate goes up by 1 for each square: by $a$ in all. A slide to the right does not change the height. In the same way, the slide up adds $b$ to the second coordinate and does not change the first coordinate.
:::

To slide a shape, slide each of its corners in the same way, and join the new corners in the same order. @fig:pog-move shows a triangle that slides 4 squares to the right and 1 square up.

::: figure fig:pog-move {fig=s8-pog-move width=0.9}
The triangle with corners $(1, 1)$, $(3, 1)$ and $(1, 4)$ slides 4 to the right and 1 up. Its new corners are $(5, 2)$, $(7, 2)$ and $(5, 5)$. Each corner moves along the same arrow.
:::

::: example ex:pog-slide-triangle (Slide a triangle)
In @fig:pog-move, the corner $(1, 1)$ goes to $(1 + 4, 1 + 1) = (5, 2)$. The corner $(3, 1)$ goes to $(7, 2)$, and the corner $(1, 4)$ goes to $(5, 5)$. The new triangle has the same size and shape as the old one: a slide does not stretch or turn a shape.
:::

::: example ex:pog-slide-back (Slide to the left and down)
Slide the point $(6, 5)$ 2 squares to the left and 3 squares down. Take away: $(6 - 2, 5 - 3) = (4, 2)$.
:::

::: pitfall pit:pog-both-first (Both numbers on the first coordinate)
To slide $(2, 1)$ 3 to the right and 2 up, Ben adds both numbers to the first coordinate and gets $(7, 1)$. The slide up changes the second coordinate. The right answer is $(5, 3)$.
:::

::: check chk:pog-move
1. Slide $(3, 4)$ 5 squares to the right and 1 square up.
2. Slide $(8, 6)$ 3 squares to the left and 6 squares down. Where does it land?
3. A slide takes $(1, 2)$ to $(4, 7)$. Where does the same slide take $(2, 2)$?
:::
