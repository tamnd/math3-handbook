---
title: Difference quotients
---

## Shifted copies

Let $e_k$ be the unit vector of the axis $k$, and let $h \ne 0$ be a real number. The *difference quotient* of a function $u$ in the direction $k$ with the step $h$ is
$$ D_k^h u(x) = \frac{u(x + h e_k) - u(x)}{h} . $$ {#eq:edq-quotient}
It is defined where both points are in the domain of $u$. The function $u$ needs no derivative. We write $u^h(x) = u(x + h e_k)$ for the shifted function.

::: lemma lem:edq-rules (Rules for difference quotients)
1. $D_k^h (uv) = u^h \, D_k^h v + v \, D_k^h u$.
2. If $u$ has the weak derivative $\partial_i u$, then $\partial_i (D_k^h u) = D_k^h (\partial_i u)$ where the quotients are defined.
3. Let $1 \le p \le \infty$, $u \in L^p(U)$ and $v \in L^{p'}(U)$, let $v = 0$ outside a compact set $K \subset U$, and let $0 < |h| < \operatorname{dist}(K, \partial U)$. Extend $v$ by $0$. Then
$$ \int_U u \, D_k^h v \, dx = -\int_U v \, D_k^{-h} u \, dx . $$ {#eq:edq-parts}
:::

::: proof
*Part 1.* We have $u^h v^h - uv = u^h (v^h - v) + v (u^h - u)$. Divide by $h$.

*Part 2.* A shift of the function shifts its weak derivative.

*Part 3.* Substitute $x \to x - h e_k$ in the integral of $u(x) \, v(x + h e_k)$. Then
$$ \int \frac{u(x) \, v(x + h e_k) - u(x) \, v(x)}{h} \, dx = \int v(x) \, \frac{u(x - h e_k) - u(x)}{h} \, dx = -\int v \, D_k^{-h} u \, dx . $$
In the first integral both $v$ and $v^h$ are $0$ unless $x$ or $x + h e_k$ is in $K$, and both points are then in $U$.
:::

Rule 3 is integration by parts for difference quotients. Rule 1 differs from the product rule only by a shift.

## A test for a weak derivative

::: proposition prop:edq-quotients (Difference quotients and weak derivatives)
1. Let $1 \le p < \infty$ and $u \in W^{1,p}(U)$. Let $V \subset U$ be open and $h \ne 0$, such that for each $x \in V$ the segment from $x$ to $x + h e_k$ is in $U$. Then
$$ \lVert D_k^h u \rVert_{L^p(V)} \le \lVert \partial_k u \rVert_{L^p(U)} . $$ {#eq:edq-easy}
2. Let $1 < p < \infty$ and $u \in L^p(U)$. Suppose that there is a constant $K$ such that for each open $V \Subset U$ and all small $|h| > 0$ we have $\lVert D_k^h u \rVert_{L^p(V)} \le K$. Then $u$ has a weak derivative $\partial_k u \in L^p(U)$, and $\lVert \partial_k u \rVert_{L^p(U)} \le K$.
:::

::: proof
*Part 1.* Both sides are continuous in $u \in W^{1,p}(U)$ for fixed $h$. So by the Meyers-Serrin theorem (@thm:esb-meyers-serrin) we may assume $u \in C^\infty(U)$. For $x \in V$
$$ D_k^h u(x) = \int_0^1 \partial_k u(x + t h e_k) \, dt , \qquad |D_k^h u(x)|^p \le \int_0^1 |\partial_k u(x + t h e_k)|^p \, dt $$
by Hölder's inequality. Integrate over $V$ and exchange the integrals. For each $t$ the integral over $V$ is at most $\lVert \partial_k u \rVert_{L^p(U)}^p$.

*Part 2.* Let $\varphi \in C_c^\infty(U)$, and let $V \Subset U$ be open and contain the support of $\varphi$. As $h \to 0$, the functions $D_k^{-h} \varphi$ converge to $\partial_k \varphi$ uniformly, and they vanish outside one compact subset of $U$. So by @eq:edq-parts
$$ \Big| \int_U u \, \partial_k \varphi \, dx \Big| = \lim_{h \to 0} \Big| \int_U u \, D_k^{-h} \varphi \, dx \Big| = \lim_{h \to 0} \Big| \int_V \varphi \, D_k^h u \, dx \Big| \le K \lVert \varphi \rVert_{L^{p'}(U)} . $$
Since $p' < \infty$, the functions $\varphi$ are dense in $L^{p'}(U)$. So $\varphi \mapsto -\int_U u \, \partial_k \varphi \, dx$ extends to a bounded linear functional on $L^{p'}(U)$ with a norm of at most $K$. By @thm:refl-lp-dual it is $\varphi \mapsto \int_U g \varphi \, dx$ with $g \in L^p(U)$ and $\lVert g \rVert_{L^p(U)} \le K$. This says $g = \partial_k u$.
:::

The proof of regularity with this proposition is the **difference quotient method**: test the equation with difference quotients of the solution, get a bound without $h$, and use part 2.

::: example ex:edq-step (A corner and a step)
On $U = (-1, 1)$ let $u(x) = |x|$ and $s(x) = 1$ for $x > 0$, $s(x) = 0$ for $x < 0$. For small $h > 0$ the quotient $D^h u$ goes from $-1$ to $1$ on the interval $(-h, 0)$, so it is bounded by $1$. It converges to the weak derivative $\operatorname{sign} x$ in each $L^p$, $p < \infty$. The quotient $D^h s$ is $\frac1h$ on $(-h, 0)$ and $0$ elsewhere (@fig:edq-quotient). So
$$ \lVert D^h s \rVert_{L^p} = h^{1/p - 1} . $$
For $p > 1$ this is not bounded, and indeed $s \notin W^{1,p}$. For $p = 1$ it is equal to $1$ for all $h$. But $s$ has no weak derivative in $L^1$. So part 2 is false for $p = 1$. In the proof, bounded functionals on $L^\infty$ need not be functions in $L^1$.
:::

::: figure fig:edq-quotient {fig=n11-edq-quotient width=0.95}
Difference quotients with the steps $h = 0.4$, $0.2$ and $0.1$. (a) For $|x|$ they stay between $-1$ and $1$ and converge to the sign. (b) For a step they are rectangles of the height $\frac1h$ and the width $h$. The area is always $1$.
:::

For $p = \infty$ part 2 is true: a function whose difference quotients are bounded in all directions is equal almost everywhere to a Lipschitz function on each ball in $U$, and @prop:esb-lipschitz applies.

::: pitfall pit:edq-one-sequence (A bound that depends on the set)
In part 2 the constant $K$ must not depend on $V$. If the bound depends on $V$, we get $\partial_k u \in L^p(V)$ for each $V \Subset U$, and nothing about the behavior near $\partial U$. The function $\log x$ on $(0, 1)$ is an example with $p = 2$: its difference quotients are bounded on each interval $(\delta, 1 - \delta)$.
:::

::: check chk:edq-quotients
1. Compute $D^h u$ for $u(x) = x^2$ on $\mathbb{R}$, and its limit.
2. In part 1 let $U$ be the half-space $\{ x_n > 0 \}$ and $k < n$. Which sets $V$ are allowed?
3. Where does the proof of part 2 use $p > 1$?
4. Let $u \in L^2(\mathbb{R}^n)$ and $\lVert D_k^{h} u \rVert \le 5$ for $h = 1, \frac12, \frac14, \dots$ only. Is $\partial_k u \in L^2$?
:::
