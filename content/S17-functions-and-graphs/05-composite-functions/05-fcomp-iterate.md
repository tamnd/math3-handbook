---
title: "Iterates and fixed points"
---

A machine can stand in a row with copies of itself. Then the output of each copy goes into the next copy. A calculator shows this: type a number and press the square root button again and again. In this section we study such rows.

## Iterates

::: definition def:fcomp-iterate (Iterates)
Let $f$ be a function. Put $f^1 = f$, and for each $n \ge 1$ put $f^{n + 1} = f \circ f^n$. The function $f^n$ is the $n$-th iterate of $f$. We also put $f^0 = \mathrm{id}$.
:::

So $f^2 = f \circ f$ and $f^3 = f \circ f \circ f$, and $f^n(x)$ is the result of $n$ runs of the machine $f$ on the input $x$. The **iterates** of $f$ at a starting value $x_0$ form a list $x_0, x_1, x_2, \dots$ with $x_{n + 1} = f(x_n)$. Then $x_n = f^n(x_0)$.

::: example ex:fcomp-iterates (Iterates of a linear function)
Let $f(x) = 2x + 1$. Then $f^2(x) = 2(2x + 1) + 1 = 4x + 3$ and $f^3(x) = 2(4x + 3) + 1 = 8x + 7$. From $x_0 = 0$ the iterates are $0, 1, 3, 7, 15, \dots$ Each of them is one less than a power of 2: $f^n(0) = 2^n - 1$.
:::

::: pitfall pit:fcomp-iterate-power (The iterate is not the power)
In this book $f^2(x)$ means $f(f(x))$. It does not mean $\big(f(x)\big)^2$. For $f(x) = 2x + 1$, $f^2(x) = 4x + 3$, but $\big(f(x)\big)^2 = 4x^2 + 4x + 1$. At $x = 1$ the first is 7 and the second is 9. Some books use $f^2$ for the square of $f$ in special cases. We always write the square with brackets.
:::

## Fixed points

::: definition def:fcomp-fixed (Fixed point)
A number $p$ in the domain of $f$ is a fixed point of $f$ when $f(p) = p$.
:::

The **fixed points** of $f$ are the inputs that the machine does not change. If $p$ is a fixed point, then $f^2(p) = f(f(p)) = f(p) = p$, and in the same way $f^n(p) = p$ for every $n$. So the iterates from a fixed point stay there.

::: proposition prop:fcomp-fixed-graph (Fixed points on the graph)
A number $p$ is a fixed point of $f$ exactly when the point $(p, p)$ lies on the graph of $f$. So the fixed points of $f$ are the first coordinates of the points where the graph of $f$ meets the line $y = x$.
:::

::: proof
The point $(p, p)$ lies on the graph of $f$ exactly when $p$ is in the domain of $f$ and $f(p) = p$. The points of the line $y = x$ are exactly the points $(p, p)$.
:::

To find fixed points by algebra, solve the equation $f(x) = x$. For $f(x) = x^2$ it gives $x^2 - x = 0$, so the fixed points are 0 and 1. For $f(x) = x + 1$ there is no fixed point: the line $y = x + 1$ is parallel to $y = x$.

## Iterates of a linear function

For linear functions we can write every iterate in one formula. The fixed point is the centre of the formula.

::: theorem thm:fcomp-linear-iterate (Iterates of a linear function)
Let $f(x) = ax + b$ with $a \ne 1$, and let $p = \frac{b}{1 - a}$. Then $p$ is the only fixed point of $f$, and for every $x$ and every $n \ge 1$,
$$ f^n(x) - p = a^n (x - p). $$
:::

::: proof
The equation $ax + b = x$ is the same as $(1 - a)x = b$. Since $a \ne 1$, it has exactly one solution, $x = \frac{b}{1 - a} = p$. So $p$ is the only fixed point, and $ap + b = p$.

Now subtract $p = ap + b$ from $f(x) = ax + b$. This gives $f(x) - p = a(x - p)$ for every $x$, which is the formula for $n = 1$. Assume the formula holds for some $n \ge 1$. Apply the case $n = 1$ to the number $f^n(x)$:
$$ f^{n + 1}(x) - p = f\big(f^n(x)\big) - p = a\big(f^n(x) - p\big) = a \cdot a^n (x - p) = a^{n + 1}(x - p). $$
So the formula holds for $n + 1$. By induction it holds for every $n \ge 1$.
:::

The theorem says that each run of $f$ multiplies the distance to $p$ by $|a|$. For $|a| < 1$ the distance shrinks, and the iterates come closer and closer to $p$. For $|a| > 1$ the distance grows, and the iterates move away from $p$, unless they start at $p$. For $a < 0$ the sign of $x_n - p$ changes at each step, so the iterates jump from one side of $p$ to the other. @ex:fcomp-iterates has $a = 2$ and $p = -1$, and indeed $f^n(0) + 1 = 2^n$.

::: example ex:fcomp-tank (A water tank)
A tank contains 100 litres of water. Each day half of the water is used, and then 10 litres are added. How much water is in the tank after $n$ days?

The amount $w$ in litres changes by the machine $f(w) = \frac w2 + 10$. Here $a = \frac12$ and $b = 10$, so $p = \frac{10}{1/2} = 20$. By @thm:fcomp-linear-iterate, $f^n(100) - 20 = \frac{80}{2^n}$, so after $n$ days the tank contains $20 + \frac{80}{2^n}$ litres. The amounts are 60, 40, 30, 25, 22.5, and so on. In the long run the tank holds about 20 litres. A tank with 20 litres stays at 20: it uses 10 litres and gets 10 litres back.
:::

## Cobweb diagrams

A cobweb diagram shows the iterates on the graph. Draw the graph of $f$ and the line $y = x$. Start at the point $(x_0, x_0)$ on the line. Go vertically to the graph of $f$; this gives the point $(x_0, x_1)$, since $x_1 = f(x_0)$. Go horizontally to the line $y = x$; this gives $(x_1, x_1)$. Repeat: vertically to the graph, horizontally to the line. @fig:fcomp-cobweb shows two such paths.

::: figure fig:fcomp-cobweb {fig=s17-fcomp-cobweb width=0.7}
The cobweb diagram of $f(x) = \frac x2 + 1$, with the line $y = x$ (dotted). From $x_0 = 6$ the iterates are $6, 4, 3, 2.5, \dots$, and from $x_0 = -2$ they are $-2, 0, 1, 1.5, \dots$ Both paths approach the fixed point $(2, 2)$.
:::

There the function is $f(x) = \frac x2 + 1$, with the fixed point $p = 2$. The steps of the path become shorter and shorter, since each step multiplies the distance to 2 by $\frac12$. @fig:fcomp-away shows two other cases. In panel (a), $f(x) = 2x - 2$ has the fixed point 2, and the path from 2.5 moves away. In panel (b), $f(x) = -\frac x2 + 3$ has the fixed point 2, and the path from 4 jumps from side to side and approaches 2 in a square spiral.

::: figure fig:fcomp-away {fig=s17-fcomp-away width=1}
(a) $f(x) = 2x - 2$: from $x_0 = 2.5$ the iterates $2.5, 3, 4, 6$ move away from the fixed point 2. (b) $f(x) = -\frac x2 + 3$: from $x_0 = 4$ the iterates $4, 1, 2.5, 1.75, 2.125, \dots$ alternate around the fixed point 2 and approach it.
:::

## A machine that finds a root

Iterates can compute numbers. Take $f(x) = \frac12\left(x + \frac2x\right)$ for $x > 0$. A fixed point satisfies $x = \frac12\left(x + \frac2x\right)$, so $2x = x + \frac2x$, $x = \frac2x$ and $x^2 = 2$. The only positive fixed point is $\sqrt 2$. From $x_0 = 1$ the iterates are
$$ 1, \quad 1.5, \quad 1.41666\dots, \quad 1.4142156\dots, \quad 1.41421356\dots $$
and the last of these agrees with $\sqrt 2 = 1.41421356\dots$ to all the digits shown. Here $f$ is not linear, but the iterates approach the fixed point fast. In @exr:fcomp-heron you explain why.

::: check chk:fcomp-iterate
1. Let $f(x) = 3 - x$. Find $f^2(x)$ and $f^{100}(5)$.
2. Find the fixed points of $f(x) = x^2 - 6$ and of $f(x) = \frac x4 + 3$.
3. Let $f(x) = \frac x3 + 2$. Find the fixed point $p$ and a formula for $f^n(0)$.
:::
