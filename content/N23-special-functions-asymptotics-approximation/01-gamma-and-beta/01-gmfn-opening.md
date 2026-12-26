---
title: One more function with the rule f(x + 1) = x f(x)
---

Let $G(x) = \Gamma(x) \, (1 + 0.1 \sin 2\pi x)$ for $x > 0$. This is the dashed function of @fig:gmfn-impostor. The factor $p(x) = 1 + 0.1 \sin 2\pi x$ has the period 1, and $p(1) = 1$. So
$$ G(1) = 1 , \qquad G(x + 1) = x \Gamma(x) \, p(x) = x G(x) \quad \text{for all } x > 0 . $$ {#eq:gmfn-impostor}
It follows that $G(n + 1) = n!$ for each integer $n \ge 0$. The function $G$ is positive, it has derivatives of all orders, and it is not $\Gamma$: at $x = \frac14$ the factor is $1.1$.

The rule and the value at 1 do not determine a function on $(0, \infty)$. In fact they leave a large freedom.

::: example ex:gmfn-all-solutions (All solutions of the rule)
Let $f$ be any function on $(0, \infty)$ with $f(x + 1) = x f(x)$. Put $p = f / \Gamma$. Then $p(x + 1) = \frac{x f(x)}{x \Gamma(x)} = p(x)$, so $p$ has the period 1. Conversely, if $p$ has the period 1, then $f = p \Gamma$ satisfies the rule. So the solutions are exactly the functions $p \Gamma$ with a function $p$ of period 1. We may choose the values of $f$ on $(0, 1]$ as we like, and the rule gives all the others.
:::

So we need one more property, and it must be easy to check for the functions that occur in practice. The factor $p$ must be constant. This chapter gives two properties that force it.

- *A property on the real axis.* The factor $p$ repeats its waves with the same height in each interval $[n, n + 1]$. The function $\ln f = \ln \Gamma + \ln p$ has these waves too. The graph of $\ln \Gamma$ becomes almost straight on an interval of length 1 when $x$ is large. So the waves of $\ln p$ must show there as places where the graph bends downward. If $\ln f$ is convex, there are no such places, and $p$ is constant.
- *A property in the complex plane.* A holomorphic function $p$ with the period 1 that is not constant grows fast in at least one of the two directions $\operatorname{Im} z \to \pm\infty$. For example, $|\sin 2\pi(x + iy)|$ grows like $\frac12 e^{2\pi |y|}$. The function $|\Gamma(x + iy)|$ goes to 0 like $e^{-\pi |y|/2}$ times a power of $|y|$, and this is not enough to hold the product down. If $f$ is bounded in the strip $1 \le \operatorname{Re} z < 2$, then $p$ is constant.

The first idea leads to the theorem of Bohr and Mollerup, and the second one to the theorem of Wielandt. @sec:gmfn-bohr-mollerup proves both. The proofs do not use the pictures above, but they follow them.

::: check chk:gmfn-opening
1. Check @eq:gmfn-impostor at $x = \frac14$: compute $G(\frac14) / \Gamma(\frac14)$ and $G(\frac54) / \Gamma(\frac54)$.
2. Find a continuous function $f$ on $(0, \infty)$ with $f(1) = 1$ and $f(x + 1) = x f(x)$ for all $x > 0$, and with $f(\frac12) = 0$.
3. Let $f(x + 1) = x f(x)$ for all $x > 0$, and let $f / \Gamma$ have a limit as $x \to \infty$. Show that $f = c \, \Gamma$ with a constant $c$.
:::
