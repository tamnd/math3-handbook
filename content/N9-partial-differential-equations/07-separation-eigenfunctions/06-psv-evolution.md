---
title: Heat and waves on any bounded open set
---

Let $U$ be bounded, open and not empty, with the $\lambda_k$ and $\varphi_k$ of @thm:psv-eigenfunctions. We put $U$ into ice: $u_t = \Delta u$ in $U$ for $t > 0$, with $u = 0$ on $\partial U$ and the start $g \in L^2(U)$. The products are $e^{-\lambda_k t} \varphi_k(x)$, and the series is
$$ u(x, t) = \sum_{k=1}^\infty c_k \, e^{-\lambda_k t} \varphi_k(x) , \qquad c_k = \langle g, \varphi_k \rangle . $$ {#eq:psv-heat-series}
We need a bound for the derivatives of the $\varphi_k$ inside $U$. The step into $U \times \mathbb{R}$ gives it.

::: lemma lem:psv-interior (Interior bound) {lean="none: Mathlib has no interior elliptic regularity for weak eigenfunctions"}
Let $K \subset U$ be compact, $0 < \varepsilon < \mathrm{dist}(K, \partial U)$, and let $\partial^\alpha$ be a derivative in $x$. There is a constant $C$ such that for every finite sum $f = \sum b_k \varphi_k$
$$ \max_K |\partial^\alpha f| \le C \Big( \sum b_k^2 \, e^{2\varepsilon\sqrt{\lambda_k}} \Big)^{1/2} . $$
:::

::: proof
The function $h(x, s) = \sum b_k e^{\sqrt{\lambda_k} s} \varphi_k(x)$ is harmonic in $U \times \mathbb{R}$, and $h(x, 0) = f(x)$. Let $\rho_\varepsilon$ be a radial mollifier on $\mathbb{R}^{n+1}$ that is $0$ outside the ball of radius $\varepsilon$. For $x$ near $K$ we have $f(x) = \int h(y, s) \rho_\varepsilon(x - y, -s) \, dy \, ds$ by @eq:plp-mollified. The derivative $\partial^\alpha$ falls on $\rho_\varepsilon$. By the Cauchy-Schwarz inequality, $|\partial^\alpha f(x)|^2$ is at most a constant times $\int_{-\varepsilon}^{\varepsilon} \int_U h^2 \, dy \, ds$. The inner integral is $\sum b_k^2 e^{2\sqrt{\lambda_k} s} \le \sum b_k^2 e^{2\varepsilon\sqrt{\lambda_k}}$.
:::

::: proposition prop:psv-heat-general (Heat on a bounded open set) {lean="none: needs the Dirichlet eigenfunctions of a bounded open set, which Mathlib does not have"}
Let $g \in L^2(U)$.

1. The series @eq:psv-heat-series and all its derived series converge uniformly on compact subsets of $U \times (0, \infty)$. So $u$ is of class $C^\infty$ there, and $u_t = \Delta u$.
2. For each $t > 0$ the function $u(\cdot, t)$ is in $V(U)$, with $D(u, u) \le \frac{\lVert g \rVert^2}{2et}$. As $t \to 0$, $u(\cdot, t) \to g$ in $L^2(U)$.
3. $\lVert u(\cdot, t) \rVert \le e^{-\lambda_1 t} \lVert g \rVert$ for all $t > 0$.
4. Let $v \in C^2(U \times (0, \infty))$ satisfy $v_t = \Delta v$, $v(\cdot, t) \in V(U)$ for $t > 0$, and $v(\cdot, t) \to g$ in $L^2(U)$ as $t \to 0$. Let $D(v(\cdot, t), v(\cdot, t))$ be bounded on compact subsets of $(0, \infty)$. Then $v = u$.
:::

So the zero boundary values are taken in the sense of $V(U)$, and the start in the sense of $L^2(U)$. For a rough set, or for data with jumps, we cannot ask for more.

::: proof
*Part 1.* A derivative $\partial_t^j \partial^\alpha$ of the terms with $N < k \le M$ is $\partial^\alpha$ of a finite sum with $b_k = c_k (-\lambda_k)^j e^{-\lambda_k t}$. For $t \ge \tau > 0$ the lemma bounds it on $K$ by
$$ C \Big( \sum_{k > N} c_k^2 \, \lambda_k^{2j} e^{-2\lambda_k \tau + 2\varepsilon\sqrt{\lambda_k}} \Big)^{1/2} . $$
The factors after $c_k^2$ are bounded, since $\lambda_k \to \infty$, and $\sum c_k^2 < \infty$. So the bound tends to $0$ as $N \to \infty$, and termwise derivatives are allowed.

*Parts 2 and 3.* We have $\lambda e^{-2\lambda t} \le \frac{1}{2et}$ for all $\lambda > 0$. So $\sum \lambda_k c_k^2 e^{-2\lambda_k t} \le \frac{1}{2et} \sum c_k^2$, and part 3 of @thm:psv-eigenfunctions applies. Next, $\lVert u(\cdot, t) - g \rVert^2 = \sum c_k^2 (1 - e^{-\lambda_k t})^2$. Each term tends to $0$ and is at most $c_k^2$, so the sum tends to $0$. Finally $\sum c_k^2 e^{-2\lambda_k t} \le e^{-2\lambda_1 t} \sum c_k^2$.

*Part 4.* Let $a_k(t) = \langle v(\cdot, t), \varphi_k \rangle$. For a test function $\psi$ on $U$ and $0 < t_1 < t_2$ we may differentiate under the integral, since $\psi$ is $0$ outside a compact set. With @eq:psv-gradient we get
$$ \langle v(\cdot, t_2), \psi \rangle - \langle v(\cdot, t_1), \psi \rangle = \int_{t_1}^{t_2} \int_U v \, \Delta\psi \, dx \, dt = -\int_{t_1}^{t_2} D(v(\cdot, t), \psi) \, dt . $$
Let $\psi$ tend to $\varphi_k$ in $V(U)$. Then $D(v(\cdot, t), \psi)$ tends to $D(v(\cdot, t), \varphi_k) = \lambda_k a_k(t)$, uniformly for $t_1 \le t \le t_2$, because $D(v, v)$ is bounded there. So $a_k(t_2) - a_k(t_1) = -\lambda_k \int_{t_1}^{t_2} a_k \, dt$, and $a_k(t) = a_k(0^+) e^{-\lambda_k t}$. As $t \to 0$ we have $a_k(t) \to \langle g, \varphi_k \rangle = c_k$. So $v$ and $u$ have the same coefficients for each $t$.
:::

## A linear system of infinite dimension

A linear system $c' = Ac$ in $\mathbb{R}^N$ has the solution $e^{tA} c(0)$, and in a basis of eigenvectors it falls apart into $c_k' = -\lambda_k c_k$. The heat equation is the same with infinitely many coordinates. The coordinates of $u(\cdot, t)$ in the basis $\varphi_1, \varphi_2, \dots$ are $c_k(t) = c_k e^{-\lambda_k t}$. So one writes
$$ u(\cdot, t) = e^{t\Delta} g , \qquad e^{t\Delta} \varphi_k = e^{-\lambda_k t} \varphi_k , \qquad e^{(s+t)\Delta} = e^{s\Delta} e^{t\Delta} \quad (s, t \ge 0) . $$ {#eq:psv-semigroup}
One thing is new. The numbers $-\lambda_k$ are not bounded below, so $e^{t\Delta}$ is a bounded operator only for $t \ge 0$. Heat cannot run backward.

For large $t$ the first term wins. If $U$ is connected and $c_1 \ne 0$, then $e^{\lambda_1 t} u(\cdot, t) \to c_1 \varphi_1$ in $L^2(U)$, whatever the start was. So $\lambda_1$ is the rate at which $U$ cools.

Waves work in the same way. Let $c = 1$, $g \in V(U)$ and $h \in L^2(U)$, with the coefficients $a_k$ and $b_k$. The series $u = \sum \big( a_k \cos \sqrt{\lambda_k} t + \frac{b_k}{\sqrt{\lambda_k}} \sin \sqrt{\lambda_k} t \big) \varphi_k$ converges in $V(U)$, and its derived series in $t$ converges in $L^2(U)$, for each $t$. Each coordinate solves $a'' = -\lambda_k a$. The energy
$$ \tfrac12 \lVert u_t \rVert^2 + \tfrac12 D(u, u) = \tfrac12 \sum_{k=1}^\infty ( \lambda_k a_k^2 + b_k^2 ) $$
does not depend on $t$. So a wave does not decay, and $u$ is in general no smoother than its data.

::: check chk:psv-evolution
1. Which term of @eq:psv-heat-series gives the rate of decay if $\langle g, \varphi_1 \rangle = 0$?
2. Is part 3 of @prop:psv-heat-general sharp?
3. Why does the proof of part 1 fail for $t = 0$?
:::
