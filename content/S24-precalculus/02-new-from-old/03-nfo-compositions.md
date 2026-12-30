---
title: "Compositions"
---

The fourth way to combine two functions is to feed the output of one into the other. S17 called this a [[function-composition|composition]] and wrote $(f \circ g)(x) = f(g(x))$. This section uses compositions to build and to read the graphs of new functions.

## Chains of machines

Think of a function as a machine that takes a number and returns a number. The composition $f \circ g$ joins two machines in a row: the input $x$ goes into $g$, and the output $g(x)$ goes into $f$. @fig:nfo-machines shows the chain for the bell curve $y = e^{-x^2}$, with three machines.

::: figure fig:nfo-machines {fig=s24-nfo-machines width=0.95}
Left: the input $x = 1.5$ goes through three machines, "square", "change the sign" and "$e$ to the power", and comes out as $e^{-2.25} \approx 0.105$. Right: the graph of $y = e^{-x^2}$, with the point $(1.5, 0.105)$ marked.
:::

The chain explains the shape of the bell. The first machine gives $x^2$, which is 0 at $x = 0$ and grows on both sides. The second turns this into $-x^2$, which is 0 at the centre and falls on both sides. The third applies $e^u$, which is 1 at $u = 0$, increases, and stays positive. So $e^{-x^2}$ is 1 at $x = 0$, falls on both sides, and stays above the axis. Since $x^2$ is even, the bell is symmetric. Far out, $-x^2$ is a large negative number and $e^{-x^2}$ is close to 0.

The last step of this argument is a general rule.

::: proposition prop:nfo-monotone (Compositions of increasing functions)
Let $g$ be increasing on an interval $I$, and let $f$ be increasing on an interval that contains all values $g(x)$ for $x$ in $I$. Then $f \circ g$ is increasing on $I$. If instead one of $f$ and $g$ is increasing and the other is decreasing, then $f \circ g$ is decreasing on $I$. If both $f$ and $g$ are decreasing, then $f \circ g$ is increasing on $I$.
:::

::: proof
Let $x_1 < x_2$ in $I$. If $g$ is increasing, then $g(x_1) < g(x_2)$, and if $f$ is increasing too, then $f(g(x_1)) < f(g(x_2))$. If $g$ is increasing and $f$ is decreasing, the second inequality turns around, and $f(g(x_1)) > f(g(x_2))$. The case where $g$ decreases and $f$ increases is the same with the first inequality turned around. If both are decreasing, then $g(x_1) > g(x_2)$, and $f$ turns this inequality around, so $f(g(x_1)) < f(g(x_2))$.
:::

For $e^{-x^2}$: on $x \le 0$ the inner function $-x^2$ increases, and $e^u$ increases, so the bell rises. On $x \ge 0$ the inner function decreases, so the bell falls. The rule works like the rule of signs again: increasing is $+$ and decreasing is $-$.

## Taking a formula apart

To read a formula, find its chain: which operation does a calculator do first, which next, and which last? The last operation is the outside function.

::: example ex:nfo-decompose (Four chains)
1. $\sin (x^2)$: square, then sine. The outside function is $\sin$, and the inside is $x^2$.
2. $\sqrt{1 - x^2}$: square, subtract from 1, then square root. Its graph is the upper half of the unit circle, because $y = \sqrt{1 - x^2}$ means $x^2 + y^2 = 1$ with $y \ge 0$.
3. $\ln (\ln x)$: logarithm, then logarithm again.
4. The logistic function $\frac{1}{1 + e^{-x}}$: change the sign, $e$ to the power, add 1, then take the reciprocal. As $x$ increases, $-x$ decreases, $e^{-x}$ decreases, $1 + e^{-x}$ decreases, and the reciprocal increases. Two decreasing steps cancel, as in @prop:nfo-monotone, and the logistic function is increasing.
:::

A chain can also be cut in different places. The function $\sin^2 (3x) = (\sin 3x)^2$ is $f(g(x))$ with $g(x) = \sin 3x$ and $f(u) = u^2$, or $F(G(x))$ with $G(x) = 3x$ and $F(u) = \sin^2 u$. Both are correct. The best cut is the one that makes the next step easy.

## Order matters

In general $f(g(x)) \neq g(f(x))$. With $f(x) = x^2$ and $g(x) = \sin x$, the two orders give $\sin^2 x$ and $\sin (x^2)$. @fig:nfo-order compares them.

::: figure fig:nfo-order {fig=s24-nfo-order width=0.95}
Left: $y = \sin^2 x$ squares the wave, so it stays between 0 and 1 and has period $\pi$. Right: $y = \sin (x^2)$ keeps the size of the wave but speeds it up: its zeros $\sqrt{k\pi}$ come closer together as $x$ grows.
:::

The first, $\sin^2 x$, takes the values of the sine and squares them. Each value lies between 0 and 1, and the negative arches turn up, so the period halves to $\pi$. In fact $\sin^2 x = \frac{1 - \cos 2x}{2}$ by the double angle formulas of S19. The second, $\sin (x^2)$, takes the sine of a number that grows faster and faster. Its zeros are at $x^2 = k\pi$, that is, at $x = \sqrt{k\pi}$, and the gaps $\sqrt{(k + 1)\pi} - \sqrt{k\pi}$ shrink. So the waves crowd together. It is not periodic at all.

## The domain of a composition

The chain also tells us where a composition is defined. The input must be acceptable to the first machine, and its output must be acceptable to the second.

::: definition def:nfo-composite-domain (Domain of a composition)
The domain of $f \circ g$ is the set of numbers $x$ in the domain of $g$ for which $g(x)$ is in the domain of $f$.
:::

::: example ex:nfo-composite-domains (Domains of chains)
1. $\sqrt{1 - x^2}$ needs $1 - x^2 \ge 0$, so $-1 \le x \le 1$.
2. $\ln (\ln x)$ needs $x > 0$ for the inner logarithm and $\ln x > 0$ for the outer one, so $x > 1$.
3. $\sqrt{\sin x}$ needs $\sin x \ge 0$. This holds on the intervals $[0, \pi]$, $[2\pi, 3\pi]$, and so on, and on $[-2\pi, -\pi]$ and so on: on every interval $[2k\pi, (2k + 1)\pi]$ with $k$ an integer.
4. $e^{\sqrt{x}}$ needs $x \ge 0$. The outer function $e^u$ accepts every $u$.
:::

::: pitfall pit:nfo-composite-domain (Check the inner function first)
The formula $f(g(x))$ may make sense at a number where $g$ is not defined. With $g(x) = \sqrt{x}$ and $f(u) = u^2$, the formula $(\sqrt{x})^2$ simplifies to $x$. But the composition is defined only for $x \ge 0$, while $x$ itself is defined everywhere. The domain belongs to the chain, not to the simplified formula.
:::

::: check chk:nfo-compositions
1. Write $\sqrt{\cos x}$ and $e^{\sin x}$ as chains. Which is defined for every $x$?
2. For $f(x) = 2x + 1$ and $g(x) = x^2$, find $f(g(x))$ and $g(f(x))$. Are they equal at any $x$?
3. Is $e^{-x^2}$ increasing or decreasing on $x \ge 0$? Use @prop:nfo-monotone.
4. Find the domain of $\ln (1 - e^x)$.
:::
