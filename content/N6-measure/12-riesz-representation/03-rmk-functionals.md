---
title: Positive linear functionals
---

The map $f \mapsto f(0)$ on $C_c(\mathbb{R})$ is linear, and it takes nonnegative values on nonnegative functions.

::: definition def:rmk-positive-functional (Positive linear functional)
A **positive linear functional** on $C_c(X)$ is a linear map $\Lambda : C_c(X) \to \mathbb{R}$ with $\Lambda f \ge 0$ for every $f \ge 0$.
:::

A positive functional is monotone: if $f \le g$, then $\Lambda g - \Lambda f = \Lambda(g - f) \ge 0$. Since $-|f| \le f \le |f|$, it gives $|\Lambda f| \le \Lambda |f|$.

::: example ex:rmk-functionals (Positive functionals)
1. The evaluation $\Lambda f = f(x)$ at a point $x \in X$.
2. The integral $\Lambda f = \int_{\mathbb{R}^n} f \, dm_n$.
3. The sum $\Lambda f = \sum_{k \in \mathbb{Z}} f(k)$ on $C_c(\mathbb{R})$. Only finitely many terms are not $0$, since the support of $f$ is bounded.
4. The integral $\Lambda f = \int f \, d\mu$ for a Borel measure $\mu$ that is finite on compact sets. A function $f \in C_c(X)$ is Borel measurable and $|f| \le M \mathbf{1}_{\operatorname{supp} f}$ with $M = \max |f|$, so $f$ is integrable.
:::

The fourth example covers the others: the first three are the integrals against $\delta_x$, $m_n$ and counting measure on $\mathbb{Z}$. The theorem of the next section says that every positive functional is an integral of this kind.

A positive functional is bounded on the functions with support in a fixed compact set $K$. Let $\lVert f \rVert_X$ be the [[uniform-norm|uniform norm]] of $f$, the supremum of $|f|$ over $X$. By @thm:rmk-urysohn-lch, with $U = X$, there is a $\varphi$ with $K \prec \varphi$. If $\operatorname{supp} f \subseteq K$, then $-\lVert f \rVert_X \varphi \le f \le \lVert f \rVert_X \varphi$, so
$$ |\Lambda f| \le \Lambda \varphi \, \lVert f \rVert_X . $$ {#eq:rmk-bound}
So if $f_k \to f$ uniformly and all supports lie in $K$, then $\Lambda f_k \to \Lambda f$.

For $X = [a, b]$ we know the answer from N3. There $C_c([a, b])$ is all of $C[a, b]$, and @prop:bv-riesz-positive writes a positive functional as $\Lambda f = \int_a^b f \, d\alpha$ with an increasing function $\alpha$. The value $\alpha(t)$ is the limit of $\Lambda h_{t, n}$, for ramps $h_{t, n}$ that are $1$ on $[a, t]$ and $0$ after $t + 1/n$. These ramps decrease to the indicator of $[a, t]$. So if $\Lambda f = \int f \, d\mu$ for a finite measure $\mu$, then $\alpha(t) = \mu([a, t])$ for $a < t < b$, by the dominated convergence theorem (@thm:mct-dominated). @fig:rmk-stieltjes shows this for a functional with a point mass.

::: figure fig:rmk-stieltjes {fig=n6-rmk-stieltjes width=0.95}
The functional $\Lambda f = \int_0^1 2x f(x) \, dx + \frac12 f(\frac12)$ on $C[0, 1]$. The curves are $t \mapsto \Lambda h_{t, n}$ for $n = 4$ and $n = 16$, and the thick curve is $\alpha(t) = \mu([0, t])$, which is $t^2$ for $t < \frac12$ and $t^2 + \frac12$ for $\frac12 \le t < 1$, with $\alpha(1) = \Lambda 1 = \frac32$. The jump of $\alpha$ at $\frac12$ is the point mass.
:::

A general space $X$ has no order, so there is no function $\alpha$. We test $\Lambda$ on functions near the indicators of open sets and of compact sets instead.

::: check chk:rmk-functionals
1. Is $\Lambda f = f(0) - f(1)$ a positive functional on $C_c(\mathbb{R})$?
2. For the functional of @fig:rmk-stieltjes, compute $\Lambda 1$ and $\Lambda g$ for $g(x) = x$.
3. Let $\Lambda f = \sum_{k \in \mathbb{Z}} f(k)$ and $K = [0, 2]$. Find a $\varphi$ with $K \prec \varphi$ and the bound @eq:rmk-bound for it.
:::
