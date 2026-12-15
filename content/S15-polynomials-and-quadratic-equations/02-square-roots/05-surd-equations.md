---
title: The equation $x^2 = c$
---

A square tile has an area of 20 cm². Its side $s$ satisfies $s^2 = 20$, so $s = \sqrt{20} = 2\sqrt{5} \approx 4.47$ cm. Now drop the tile and ask a question about numbers only: which numbers $x$ satisfy $x^2 = 20$? The number $2\sqrt{5}$ does, and so does $-2\sqrt{5}$, since $\left(-2\sqrt{5}\right)^2 = 4 \cdot 5 = 20$. Are there any more?

## Two, one or no solutions

::: proposition prop:surd-square-equation (The equation $x^2 = c$)
Let $c$ be a number.

1. If $c > 0$, the equation $x^2 = c$ has exactly two solutions, $x = \sqrt{c}$ and $x = -\sqrt{c}$.
2. If $c = 0$, it has exactly one solution, $x = 0$.
3. If $c < 0$, it has no solution.
:::

::: proof
Case 3. The square of every number is 0 or positive (Chapter 1), so it is never equal to a negative number $c$.

Case 1. First, both numbers are solutions: $\left(\sqrt{c}\right)^2 = c$, and $\left(-\sqrt{c}\right)^2 = \left(\sqrt{c}\right)^2 = c$ by the sign rule for even powers. They are different, because $\sqrt{c} > 0$. Next, let $x$ be any solution. Then $|x| \ge 0$ and $|x|^2 = x^2 = c$. By @lem:surd-unique, $|x| = \sqrt{c}$. So $x = \sqrt{c}$ or $x = -\sqrt{c}$, and there is no other solution.

Case 2. The number 0 is a solution. If $x^2 = 0$, then $|x|^2 = 0$, so $|x| = \sqrt{0} = 0$ by @lem:surd-unique, and $x = 0$.
:::

The two solutions in case 1 differ only in their sign. We write them together as $x = \pm\sqrt{c}$, read "plus or minus root $c$". The sign $\pm$ is a short way to write two numbers, one with $+$ and one with $-$.

@fig:surd-parabola shows the three cases. The solutions of $x^2 = c$ are the first coordinates of the points where the graph of $y = x^2$ meets the level line $y = c$.

::: figure fig:surd-parabola {fig=s15-surd-parabola width=0.8}
The graph of $y = x^2$ and three level lines. The line $y = 5$ meets the graph at the two points with $x = \pm\sqrt{5} \approx \pm 2.24$. The line $y = 0$ touches it at the one point with $x = 0$. The line $y = -2$ does not meet it.
:::

::: example ex:surd-square-equation
Solve the equations.

(a) $x^2 = 49$. Here $c = 49 > 0$, so $x = \pm 7$.

(b) $x^2 = 12$. So $x = \pm\sqrt{12} = \pm 2\sqrt{3}$.

(c) $3x^2 = 15$. Divide both sides by 3: $x^2 = 5$, so $x = \pm\sqrt{5}$.

(d) $x^2 + 9 = 0$. Then $x^2 = -9$, which has no solution.

(e) $4x^2 - 1 = 0$. Then $x^2 = \frac{1}{4}$, so $x = \pm\frac{1}{2}$.
:::

::: pitfall pit:surd-plus-minus (Is $\sqrt{9} = \pm 3$?)
No. The number $\sqrt{9}$ is one number, 3, because a square root is never negative. The equation $x^2 = 9$ has two solutions, $x = 3$ and $x = -3$. The $\pm$ comes from the equation, not from the root. Write $x = \pm\sqrt{9} = \pm 3$, not $\sqrt{9} = \pm 3$.
:::

::: pitfall pit:surd-lose-root (Is $x = \sqrt{c}$ the whole answer?)
No. The equation $x^2 = 16$ has the solution $x = -4$ too. When you take the root of both sides of $x^2 = c$, you get $|x| = \sqrt{c}$, not $x = \sqrt{c}$, by @prop:surd-sqrt-square. Only when we know that $x \ge 0$, as for the side of a square, do we drop the negative solution.
:::

## A square of a shifted number

The same method solves $(x - h)^2 = c$. We treat $x - h$ as one unknown number $u$.

::: example ex:surd-shifted
Solve $(x - 3)^2 = 5$.

Put $u = x - 3$. Then $u^2 = 5$, so $u = \pm\sqrt{5}$ by @prop:surd-square-equation. So $x - 3 = \sqrt{5}$ or $x - 3 = -\sqrt{5}$. Hence $x = 3 + \sqrt{5}$ or $x = 3 - \sqrt{5}$, which we write $x = 3 \pm \sqrt{5}$.

Check for $x = 3 + \sqrt{5}$: $(x - 3)^2 = \left(\sqrt{5}\right)^2 = 5$. The check for $3 - \sqrt{5}$ is the same.

As decimals, $x \approx 5.24$ or $x \approx 0.76$. The two solutions lie at the same distance $\sqrt{5}$ on the two sides of 3 (@fig:surd-shifted).
:::

::: figure fig:surd-shifted {fig=s15-surd-shifted width=0.85}
The solutions $3 - \sqrt{5}$ and $3 + \sqrt{5}$ of $(x - 3)^2 = 5$ on the number line. Both are at the distance $\sqrt{5} \approx 2.24$ from 3, one on each side.
:::

::: example ex:surd-shifted-more
(a) $(x + 2)^2 = 18$. Then $x + 2 = \pm\sqrt{18} = \pm 3\sqrt{2}$, so $x = -2 \pm 3\sqrt{2}$.

(b) $(2x - 1)^2 = 9$. Then $2x - 1 = \pm 3$. So $2x = 4$ or $2x = -2$, and $x = 2$ or $x = -1$.

(c) $(x - 4)^2 + 7 = 0$. Then $(x - 4)^2 = -7$, and there is no solution.

(d) $2(x + 1)^2 = 6$. Then $(x + 1)^2 = 3$, so $x = -1 \pm \sqrt{3}$.
:::

Some equations do not look like $(x - h)^2 = c$ at first. The equation $x^2 - 6x + 9 = 5$ is the equation of @ex:surd-shifted in disguise, because $x^2 - 6x + 9 = (x - 3)^2$. Chapter 7 shows that every equation $x^2 + bx + c = 0$ can be brought to the form $(x - h)^2 = k$ in this way. This is how Chapters 7 and 8 solve every quadratic equation.

## Lengths that are surds

Equations $x^2 = c$ come up in geometry, where the negative solution is dropped.

::: example ex:surd-diagonal
A square has a diagonal of 10 cm. How long is its side? Let the side be $s$ cm with $s > 0$. By the theorem of Pythagoras, $s^2 + s^2 = 10^2$, so $2s^2 = 100$ and $s^2 = 50$. Hence $s = \sqrt{50} = 5\sqrt{2} \approx 7.07$ cm. The solution $-5\sqrt{2}$ of the equation is not a length.
:::

::: example ex:surd-triangle-height
An equilateral triangle has sides of 6 cm. Its height cuts it into two right triangles with the long side 6 and one short side 3. For the height $h > 0$ we get $h^2 + 3^2 = 6^2$, so $h^2 = 27$ and $h = \sqrt{27} = 3\sqrt{3} \approx 5.20$ cm. The area of the triangle is $\frac{1}{2} \cdot 6 \cdot 3\sqrt{3} = 9\sqrt{3} \approx 15.6$ cm².
:::

@fig:surd-line places some of the surds of this chapter on the number line, with their first decimal places.

::: figure fig:surd-line {fig=s15-surd-line width=1}
Surds on the number line: $\sqrt{2} \approx 1.41$, $\sqrt{3} \approx 1.73$, $\sqrt{5} \approx 2.24$, $2\sqrt{2} = \sqrt{8} \approx 2.83$, $\sqrt{10} \approx 3.16$ and $2\sqrt{3} = \sqrt{12} \approx 3.46$. Each lies between two whole numbers, as @prop:surd-increasing shows.
:::

::: check chk:surd-equations
1. Solve $x^2 = 81$, $x^2 = 32$ and $x^2 = -4$.
2. Solve $(x + 5)^2 = 7$ and $(3x - 2)^2 = 16$.
3. A friend writes $\sqrt{25} = \pm 5$. What is wrong?
4. A square has the area 72 cm². Find its side in simplest surd form.
:::
