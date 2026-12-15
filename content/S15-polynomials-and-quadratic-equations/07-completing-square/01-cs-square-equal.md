---
title: Equations of the form $(x + h)^2 = k$
---

The equation of the opening became $(x + 5)^2 = 64$. In this form, a square is equal to a number. We solve such equations first, because every quadratic equation can be brought to this form, as the next sections show.

## A square equal to a number

Chapter 2 solved the equation $x^2 = c$. We recall the result (@prop:surd-square-equation). If $c > 0$, there are exactly two solutions, $\sqrt{c}$ and $-\sqrt{c}$. If $c = 0$, the only solution is 0. If $c < 0$, there is no solution, because a square is never negative.

The same reasoning works when the square is the square of $x + h$ and not of $x$. We give the bracket a new name, solve for the new letter, and go back.

::: proposition prop:cs-shifted-square (The equation $(x + h)^2 = k$)
Let $h$ and $k$ be numbers.

1. If $k > 0$, the equation $(x + h)^2 = k$ has exactly two solutions, $x = -h + \sqrt{k}$ and $x = -h - \sqrt{k}$.
2. If $k = 0$, it has exactly one solution, $x = -h$.
3. If $k < 0$, it has no solution.
:::

::: proof
Put $u = x + h$. A number $x$ is a solution of $(x + h)^2 = k$ exactly when the number $u = x + h$ is a solution of $u^2 = k$. Each $u$ comes from exactly one $x$, namely $x = u - h$.

If $k > 0$, the solutions of $u^2 = k$ are $u = \sqrt{k}$ and $u = -\sqrt{k}$ by @prop:surd-square-equation. So the solutions for $x$ are $x = \sqrt{k} - h$ and $x = -\sqrt{k} - h$. They are different, because $\sqrt{k} > 0$.

If $k = 0$, the only solution of $u^2 = 0$ is $u = 0$. So the only solution for $x$ is $x = -h$.

If $k < 0$, the equation $u^2 = k$ has no solution. So $(x + h)^2 = k$ has no solution either.
:::

We write the two solutions of the first case together as $x = -h \pm \sqrt{k}$. The sign $\pm$ is read "plus or minus", and it stands for two numbers.

::: example ex:cs-shifted
(a) $(x - 2)^2 = 9$. Here $x - 2 = 3$ or $x - 2 = -3$. So $x = 5$ or $x = -1$. Check: $(5 - 2)^2 = 9$ and $(-1 - 2)^2 = 9$.

(b) $(x + 1)^2 = 7$. Here $x + 1 = \pm\sqrt{7}$, so $x = -1 \pm \sqrt{7}$. As decimals, $x \approx 1.65$ or $x \approx -3.65$.

(c) $(2x - 3)^2 = 5$. Here $2x - 3 = \pm\sqrt{5}$, so $2x = 3 \pm \sqrt{5}$ and $x = \frac{3 \pm \sqrt{5}}{2}$.

(d) $(x + 4)^2 = 0$. The only solution is $x = -4$.

(e) $(x + 4)^2 = -1$. There is no solution: the left side is never negative.
:::

In (c) the bracket is $2x - 3$ and not $x + h$. The proof works with any bracket of the form $px + q$ with $p \ne 0$: first solve for the bracket, then solve two linear equations.

## The picture: a parabola and a line

We can see the three cases. Draw the graph of $y = (x - 2)^2$. It has the shape of a cup, with the lowest point at $(2, 0)$. A solution of $(x - 2)^2 = k$ is a number $x$ at which the graph has the height $k$. So we draw the horizontal line $y = k$ and look for the points where it meets the graph (@fig:cs-shifted).

::: figure fig:cs-shifted {fig=s15-cs-shifted width=0.8}
The graph of $y = (x - 2)^2$ and three horizontal lines. The line $y = 9$ meets it at $x = -1$ and $x = 5$. The line $y = 0$ meets it only at $x = 2$. The line $y = -1$ does not meet it.
:::

The line $y = 9$ meets the graph at two points, $x = -1$ and $x = 5$. They lie at the same distance 3 on the two sides of 2. The line $y = 0$ touches the graph at one point, $x = 2$. The line $y = -1$ lies below the whole graph, and there is no solution. Chapter 9 studies such graphs, which are called parabolas.

## A second method: the difference of two squares

When $k > 0$, the equation $(x + h)^2 = k$ also has a solution by factoring. Write $k = \left(\sqrt{k}\right)^2$ and move it to the left side:
$$ (x + h)^2 - \left(\sqrt{k}\right)^2 = 0. $$
The left side is a [[difference-of-squares|difference of two squares]], so it factors:
$$ \left(x + h - \sqrt{k}\right)\left(x + h + \sqrt{k}\right) = 0. $$
By the [[zero-product-property|zero-product property]] of Chapter 6, one of the factors is 0. This gives the same two solutions $x = -h \pm \sqrt{k}$.

For example, $(x - 2)^2 = 9$ becomes $(x - 2)^2 - 3^2 = 0$, so $(x - 5)(x + 1) = 0$, and $x = 5$ or $x = -1$. The two methods agree, as they must.

::: pitfall pit:cs-one-root
A common error is to take the square root of each side and to lose a solution. From $(x - 2)^2 = 9$ some students write $x - 2 = 3$ and stop with $x = 5$. But $x = -1$ is a solution too. The square root of $(x - 2)^2$ is $|x - 2|$, not $x - 2$ (@prop:surd-sqrt-square). So the correct step is $|x - 2| = 3$, which means $x - 2 = 3$ or $x - 2 = -3$.
:::

## Equations that are almost of this form

Some equations need one or two steps before they have the form $(x + h)^2 = k$. Move the numbers to the right side, and divide by the factor in front of the bracket.

::: example ex:cs-almost
(a) $3(x + 2)^2 = 12$. Divide both sides by 3: $(x + 2)^2 = 4$. So $x + 2 = \pm 2$, and $x = 0$ or $x = -4$.

(b) $2(x - 1)^2 - 7 = 0$. Add 7 and divide by 2: $(x - 1)^2 = \frac{7}{2}$. So $x = 1 \pm \sqrt{\frac{7}{2}} = 1 \pm \frac{\sqrt{14}}{2}$.

(c) $5 - (x + 3)^2 = 9$. Then $(x + 3)^2 = 5 - 9 = -4$. A square is never negative, so there is no solution.

(d) $(x - 1)^2 = (2x + 1)^2$. This is not of our form, but the rule of Chapter 6 helps: $A^2 = B^2$ exactly when $A = B$ or $A = -B$. So $x - 1 = 2x + 1$, which gives $x = -2$, or $x - 1 = -2x - 1$, which gives $x = 0$.
:::

In (b) we wrote $\sqrt{\frac{7}{2}}$ in the simplest form of Chapter 2: $\sqrt{\frac{7}{2}} = \frac{\sqrt{7}}{\sqrt{2}} = \frac{\sqrt{14}}{2}$.

## How far from the centre

The solutions $-h + \sqrt{k}$ and $-h - \sqrt{k}$ have a simple meaning on the number line. Their mean is
$$ \frac{\left(-h + \sqrt{k}\right) + \left(-h - \sqrt{k}\right)}{2} = -h. $$
So the two solutions lie on the two sides of $-h$, both at the distance $\sqrt{k}$. The equation $(x + h)^2 = k$ asks: which numbers have the squared distance $k$ from the point $-h$? Indeed $(x + h)^2 = (x - (-h))^2$ is the square of the distance from $x$ to $-h$.

This view explains the three cases. If $k > 0$, there are two points at the distance $\sqrt{k}$, one on each side. If $k = 0$, the only point at the distance 0 is $-h$ itself. If $k < 0$, no distance has a negative square.

::: check chk:cs-square-equal
1. Solve $(x + 3)^2 = 16$ and $(x - 5)^2 = 2$.
2. Solve $4(x - 1)^2 = 9$.
3. How many solutions has each equation? (a) $(x - 7)^2 = 0$ (b) $(x + 1)^2 + 3 = 0$ (c) $(x + 1)^2 - 3 = 0$
4. A student solves $(x + 6)^2 = 25$ and writes $x = -1$. What is missing?
:::
