---
title: "The order of the machines"
---

Put on socks, and then shoes. The other order gives a different result. Machines in a row behave in the same way: in general, $g \circ f$ and $f \circ g$ are different functions. In this section we see how much the order matters, and where it does not matter.

## The order matters

In @ex:fcomp-formulas the functions $f(x) = x + 3$ and $g(x) = x^2$ gave $(g \circ f)(x) = (x + 3)^2$ and $(f \circ g)(x) = x^2 + 3$. These are different functions. @fig:fcomp-order shows their graphs. The first graph is the parabola $y = x^2$ moved 3 units to the left. The second is the same parabola moved 3 units up.

::: figure fig:fcomp-order {fig=s17-fcomp-order width=0.7}
The graphs of $y = (x + 3)^2$ (solid) and $y = x^2 + 3$ (dashed). They meet at one point, $(-1, 4)$.
:::

The two functions agree at one input. The equation $(x + 3)^2 = x^2 + 3$ gives $x^2 + 6x + 9 = x^2 + 3$, so $6x = -6$ and $x = -1$. Both values there are 4. Two functions are equal only when they have the same domain and the same value at every input. One common value is not enough.

Sometimes the order does not matter. Two machines that add numbers commute: adding 2 and then 5 gives the same result as adding 5 and then 2. For linear functions we can find exactly when the order does not matter.

::: proposition prop:fcomp-linear-commute (When linear functions commute)
Let $f(x) = ax + b$ and $g(x) = cx + d$. Then $f \circ g = g \circ f$ exactly when $b(c - 1) = d(a - 1)$.
:::

::: proof
For every $x$,
$$ (f \circ g)(x) = a(cx + d) + b = acx + ad + b, \qquad (g \circ f)(x) = c(ax + b) + d = acx + bc + d. $$
Both functions have the domain $\mathbb{R}$, and the coefficients of $x$ are equal. So the functions are equal exactly when $ad + b = bc + d$. This equation is the same as $b - bc = d - ad$, that is, $b(1 - c) = d(1 - a)$. Multiply both sides by $-1$ to get $b(c - 1) = d(a - 1)$.
:::

Three cases follow. Two machines $x + b$ and $x + d$ commute, since $a = c = 1$ makes both sides 0. Two machines $ax$ and $cx$ commute, since $b = d = 0$. The machines $x + 1$ and $2x$ do not commute: here $a = 1$, $b = 1$, $c = 2$ and $d = 0$, so the left side is 1 and the right side is 0. Indeed, $2x + 1 \ne 2(x + 1)$.

::: example ex:fcomp-commute (Find a partner)
Find all numbers $d$ such that $f(x) = 3x - 4$ and $g(x) = 5x + d$ commute.

By @prop:fcomp-linear-commute with $a = 3$, $b = -4$ and $c = 5$, the condition is $-4 \cdot 4 = d \cdot 2$, so $d = -8$. Check: $f(g(x)) = 3(5x - 8) - 4 = 15x - 28$ and $g(f(x)) = 5(3x - 4) - 8 = 15x - 28$.
:::

## Three machines in a row

With three functions $f$, $g$ and $h$ we can compose in two ways. We can first make $g \circ f$ and then put $h$ after it. Or we can first make $h \circ g$ and then put it after $f$. Both ways give the same function.

::: theorem thm:fcomp-assoc (The associative law)
Let $f$, $g$ and $h$ be functions. Then $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: proof
We show that both functions have the same domain and the same values.

A number $x$ is in the domain of $h \circ (g \circ f)$ exactly when $x$ is in the domain of $g \circ f$ and $(g \circ f)(x)$ is in the domain of $h$. By @def:fcomp-composition, this means three things: $x$ is in the domain of $f$, $f(x)$ is in the domain of $g$, and $g(f(x))$ is in the domain of $h$.

A number $x$ is in the domain of $(h \circ g) \circ f$ exactly when $x$ is in the domain of $f$ and $f(x)$ is in the domain of $h \circ g$. The second condition means that $f(x)$ is in the domain of $g$ and $g(f(x))$ is in the domain of $h$. These are the same three things, so the domains are equal.

For each $x$ in this domain,
$$ \big(h \circ (g \circ f)\big)(x) = h\Big(g\big(f(x)\big)\Big) = \big((h \circ g) \circ f\big)(x). $$
So the two functions are equal.
:::

Because of @thm:fcomp-assoc we write $h \circ g \circ f$ without brackets. It means: first $f$, then $g$, then $h$. In the same way, a row of four or more machines needs no brackets.

The function $\mathrm{id}(x) = x$ with the domain $\mathbb{R}$ is the identity function. It gives back each input without a change. For every function $f$, $f \circ \mathrm{id} = f$ and $\mathrm{id} \circ f = f$. The identity has the same role for composition as the number 1 for multiplication. It will be important in Chapter 6.

## Composition and symmetry

In @exr:eo-compose of Chapter 3 you show that $f \circ g$ is even when the inner function $g$ is even, whatever the outer function $f$ is. The reason is short: $(f \circ g)(-x) = f(g(-x)) = f(g(x))$. You also show that the composite of two odd functions is odd. For example, $\sqrt{x^2 + 1}$ is even, since its inner function $x^2 + 1$ is even. The function $(x^3 - x)^3$ is odd, since it is the composite of the odd functions $u^3$ and $x^3 - x$.

::: pitfall pit:fcomp-order (Read from right to left)
In $g \circ f$ the function on the right acts first. A common error reads $g \circ f$ from left to right, as "first $g$, then $f$". To avoid it, write the value: $(g \circ f)(x) = g(f(x))$. The innermost brackets act first.
:::

::: check chk:fcomp-order
1. Let $f(x) = 2x$ and $g(x) = x - 3$. Find formulas for $f \circ g$ and $g \circ f$. For which $x$ do they agree?
2. Do $f(x) = 4x + 3$ and $g(x) = -2x - 3$ commute?
3. Let $f(x) = x + 1$, $g(x) = x^2$ and $h(x) = \frac1x$. Find a formula for $h \circ g \circ f$ and for $f \circ g \circ h$.
:::
