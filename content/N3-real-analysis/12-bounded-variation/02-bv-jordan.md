---
title: Jordan's decomposition
---

In @fig:bv-opening the rises minus the falls give $f(3) - f(0)$. If we count the rises up to $x$ in one increasing function and the falls up to $x$ in another, then $f$ is their difference plus $f(0)$. This section makes the idea exact for each function of bounded variation.

## The variation function

::: definition def:bv-variation-function (Variation function)
Let $f \in BV[a, b]$. Its **variation function** is $v(x) = V_a^x(f)$ for $a < x \le b$, with $v(a) = 0$.
:::

::: lean def:bv-variation-function
:::

By @prop:bv-additive, $v(y) - v(x) = V_x^y(f)$ for $a \le x < y \le b$. So $v$ is increasing, and it increases at least as fast as $f$ moves:
$$ |f(y) - f(x)| \le V_x^y(f) = v(y) - v(x) . $$ {#eq:bv-variation-dominates}
For an increasing $f$ the variation function is $f - f(a)$. For $f(x) = |x|$ on $[-1, 1]$ it is $v(x) = x + 1$, since $|x|$ falls by $1$ and then rises by $1$.

## Jordan's theorem

::: theorem thm:bv-jordan (Jordan's decomposition)
A function $f \colon [a, b] \to \mathbb{R}$ has bounded variation exactly when it is the difference of two increasing functions. For $f \in BV[a, b]$ with the variation function $v$, the functions
$$ p = \tfrac12 (v + f - f(a)) , \qquad n = \tfrac12 (v - f + f(a)) $$ {#eq:bv-jordan}
are increasing, vanish at $a$, and satisfy $f = f(a) + p - n$ and $p + n = v$.
:::

::: proof
If $f = g - h$ with $g$ and $h$ increasing, then $V_a^b(f) \le V_a^b(g) + V_a^b(h) = g(b) - g(a) + h(b) - h(a)$, which is finite. Conversely, let $f \in BV[a, b]$ and $x < y$. By @eq:bv-variation-dominates,
$$ 2 \big( p(y) - p(x) \big) = v(y) - v(x) + f(y) - f(x) \ge 0 , $$
and in the same way $2 (n(y) - n(x)) = v(y) - v(x) - (f(y) - f(x)) \ge 0$. So $p$ and $n$ are increasing. The identities follow from @eq:bv-jordan, and $v(a) = 0$ gives $p(a) = n(a) = 0$.
:::

::: lean thm:bv-jordan
:::

The pair $(p, n)$ is the **Jordan decomposition** of $f$. The function $p$ is the positive variation, the total rise of $f$ up to $x$, and $n$ is the negative variation, the total fall. @fig:bv-jordan shows them for the function of the opening. The decomposition is not unique: adding the same increasing function to $p$ and $n$ gives another pair. It is the smallest pair in a sense that @exr:bv-jordan-minimal makes exact.

::: figure fig:bv-jordan {fig=n3-bv-jordan width=0.85}
The function $f(x) = \sin(\pi x) + x/2$ on $[0, 3]$ (solid), its positive variation $p$ (dashed) and its negative variation $n$ (dotted). Where $f$ rises, $p$ rises with it and $n$ stays flat. Where $f$ falls, $n$ rises. At the end $p(3) = 3.79$, $n(3) = 2.29$ and $f(3) = p(3) - n(3) = 1.5$.
:::

Since increasing functions have one-sided limits at each point (@prop:cont-monotone-one-sided), so do functions of bounded variation. Since increasing functions have at most countably many points of discontinuity (@prop:monotone-discontinuities-countable), so do functions of bounded variation. Since increasing functions are Riemann integrable (@thm:monotone-integrable), so are functions of bounded variation. Each of these facts about monotone functions passes to $BV[a, b]$ by the theorem.

## Continuity of the variation function

A continuous function of bounded variation should have a continuous variation function: a function cannot gain variation at a point where it does not jump.

::: proposition prop:bv-variation-continuous (The variation function at a point of continuity)
Let $f \in BV[a, b]$ with the variation function $v$, and let $x \in [a, b]$. Then $v$ is continuous at $x$ exactly when $f$ is continuous at $x$. So a continuous function of bounded variation is the difference of two continuous increasing functions.
:::

::: proof
If $v$ is continuous at $x$, so is $f$, by @eq:bv-variation-dominates. Conversely, let $f$ be continuous at $x < b$, and let $\varepsilon > 0$. We prove that $v(y) - v(x) < 2 \varepsilon$ for $y > x$ near $x$. Choose $\delta > 0$ with $|f(y) - f(x)| < \varepsilon$ for $|y - x| < \delta$, and a partition $P$ of $[x, b]$ with $V(f, P) > V_x^b(f) - \varepsilon$. By @eq:bv-refinement we may add a point to $P$, so that its first point $x_1$ after $x$ satisfies $x_1 < x + \delta$. Then
$$ V_x^b(f) - \varepsilon < V(f, P) = |f(x_1) - f(x)| + V(f, P \cap [x_1, b]) < \varepsilon + V_{x_1}^b(f) . $$
By @prop:bv-additive, $v(x_1) - v(x) = V_x^b(f) - V_{x_1}^b(f) < 2 \varepsilon$. Since $v$ is increasing, $v(y) - v(x) < 2\varepsilon$ for $x < y \le x_1$. So $v$ is continuous from the right at $x$. The proof from the left is the same with the partitions of $[a, x]$. The last claim follows from @eq:bv-jordan, since $p$ and $n$ are then continuous.
:::

::: check chk:bv-jordan
1. Find the variation function and the Jordan decomposition of $f(x) = \cos x$ on $[0, 2\pi]$.
2. Write $f(x) = x^2 - 2x$ on $[0, 3]$ as the difference of two increasing functions in two different ways.
3. Let $f$ be $0$ on $[0, 1)$ and $1$ on $[1, 2]$. Find its variation function, and check @prop:bv-variation-continuous at $x = 1$.
:::
