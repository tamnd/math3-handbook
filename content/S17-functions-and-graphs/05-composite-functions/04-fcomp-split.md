---
title: "Taking a function apart"
---

So far we built a composite function from two given machines. Often the task goes the other way. We see a formula and recognize a row of simple machines inside it. This view helps to draw graphs, to find ranges, and to solve equations.

## Inner and outer functions

To split a formula, ask: what would a calculator compute last? That operation is the outer function, and the expression it acts on is the inner function.

::: example ex:fcomp-split (Find the machines)
(a) For $F(x) = (2x + 1)^5$, the last step is the fifth power. So $F = g \circ f$ with $f(x) = 2x + 1$ and $g(u) = u^5$.

(b) For $G(x) = \sqrt{x^2 + 9}$, the last step is the root. So $G = g \circ f$ with $f(x) = x^2 + 9$ and $g(u) = \sqrt u$.

(c) For $H(x) = \frac{1}{(x - 3)^2}$ there are three steps: subtract 3, square, and take the reciprocal. So $H = k \circ g \circ f$ with $f(x) = x - 3$, $g(u) = u^2$ and $k(v) = \frac1v$. We can also use two machines: $f(x) = x - 3$ and $q(u) = \frac{1}{u^2}$.
:::

A split is not unique. Part (c) shows two splits of one function. There is also a trivial split $F = F \circ \mathrm{id}$, which does not help. A good split uses machines that we know well.

The combined moves of Chapter 2 have a short description as a split. Let $f$ be a function, and let $a \ne 0$, $b \ne 0$, $h$ and $k$ be numbers.

::: proposition prop:fcomp-combined (Combined moves as one row)
Let $B(x) = b(x - h)$ and $A(u) = au + k$. Then $a f\big(b(x - h)\big) + k = (A \circ f \circ B)(x)$ for every $x$ with $b(x - h)$ in the domain of $f$.
:::

::: proof
By @thm:fcomp-assoc and @def:fcomp-composition, $(A \circ f \circ B)(x) = A\Big(f\big(B(x)\big)\Big) = A\Big(f\big(b(x - h)\big)\Big) = a f\big(b(x - h)\big) + k$. The domain of $A \circ f \circ B$ contains exactly the $x$ with $B(x)$ in the domain of $f$, since $A$ and $B$ take every real input.
:::

So every function in @thm:tr-combined is the original function $f$ with one linear machine before it and one linear machine after it. The machine $B$ before $f$ moves the graph sideways and stretches it horizontally. The machine $A$ after $f$ moves and stretches it vertically.

## Solving equations by substitution

An equation of the form $g(f(x)) = c$ splits into two easier steps. First solve the outer equation $g(u) = c$ for $u$. Then solve the inner equations $f(x) = u$ for each solution $u$.

::: proposition prop:fcomp-solve (Solve outside, then inside)
Let $u_1, u_2, \dots, u_m$ be all the solutions of $g(u) = c$. A number $x$ in the domain of $f$ solves $g(f(x)) = c$ exactly when $f(x) = u_i$ for some $i$.
:::

::: proof
Let $x$ be in the domain of $f$. If $g(f(x)) = c$, then the number $u = f(x)$ solves $g(u) = c$, so $u$ is one of the $u_i$. Conversely, if $f(x) = u_i$, then $g(f(x)) = g(u_i) = c$.
:::

The biquadratic equations of S15, Chapter 8 (@def:qf-biquadratic) are of this kind, with the inner function $x^2$.

::: example ex:fcomp-biquadratic (A biquadratic equation)
Solve $x^4 - 5x^2 + 4 = 0$.

Here the left side is $g(f(x))$ with $f(x) = x^2$ and $g(u) = u^2 - 5u + 4 = (u - 1)(u - 4)$. The outer equation $g(u) = 0$ has the solutions $u = 1$ and $u = 4$. The inner equations $x^2 = 1$ and $x^2 = 4$ give $x = \pm 1$ and $x = \pm 2$. So there are four solutions: $-2$, $-1$, 1 and 2.
:::

The inner function can be any function. When the same expression occurs several times in an equation, it is a good choice for the inner function.

::: example ex:fcomp-substitute (A repeated expression)
Solve $(x^2 - 2x)^2 - 2(x^2 - 2x) - 3 = 0$.

The expression $x^2 - 2x$ occurs twice. Put $f(x) = x^2 - 2x$ and $g(u) = u^2 - 2u - 3 = (u - 3)(u + 1)$. The outer equation gives $u = 3$ or $u = -1$. @fig:fcomp-split shows both steps.

The inner equation $x^2 - 2x = 3$ gives $x^2 - 2x - 3 = 0$, that is, $(x - 3)(x + 1) = 0$. So $x = 3$ or $x = -1$. The inner equation $x^2 - 2x = -1$ gives $(x - 1)^2 = 0$, so $x = 1$. The solutions are $-1$, 1 and 3. If we expand the equation, we get an equation of degree 4. The split avoids it.
:::

::: figure fig:fcomp-split {fig=s17-fcomp-split width=1}
(a) The outer function $g(u) = u^2 - 2u - 3$ has the roots $u = -1$ and $u = 3$. (b) The inner function $f(x) = x^2 - 2x$ meets the line $y = 3$ at $x = -1$ and $x = 3$, and touches the line $y = -1$ at $x = 1$.
:::

::: pitfall pit:fcomp-inner-range (A root of the outer equation can be out of reach)
Solve $x^4 + 3x^2 - 4 = 0$. With $u = x^2$, the outer equation is $u^2 + 3u - 4 = (u + 4)(u - 1) = 0$, so $u = -4$ or $u = 1$. The inner equation $x^2 = -4$ has no real solution, because the range of $x^2$ is $[0, \infty)$. Only $x^2 = 1$ gives solutions, $x = \pm 1$. A root of the outer equation is useful only when it lies in the range of the inner function.
:::

::: check chk:fcomp-split
1. Write $\sqrt{3x - 2}$, $(x^2 + 1)^3$ and $\frac{2}{x + 5}$ as $g \circ f$.
2. Write $-2(x + 1)^2 + 3$ as $A \circ f \circ B$ with $f(x) = x^2$ and linear $A$ and $B$.
3. Solve $x^4 - 10x^2 + 9 = 0$ and $x^4 + x^2 - 2 = 0$.
:::
