---
title: Boundary values
---

## The trace

The boundary $\partial U$ is a null set, so the values of $u \in L^p(U)$ on it mean nothing. For $u \in W^{1,p}(U)$ the gradient controls how fast $u$ changes when we go to the boundary, and this is enough for boundary values in $L^p(\partial U)$.

::: theorem thm:esb-trace (Trace theorem)
Let $U$ be a Lipschitz domain and $1 \le p < \infty$. There is exactly one bounded linear map $T \colon W^{1,p}(U) \to L^p(\partial U)$, the **trace operator**, with $Tu = u|_{\partial U}$ for all $u \in W^{1,p}(U)$ that are continuous on $\bar U$. There is a constant $C$ that depends only on $U$ and $p$ such that for all $u \in W^{1,p}(U)$
$$ \lVert Tu \rVert_{L^p(\partial U)}^p \le C \big( \lVert u \rVert_{L^p(U)}^p + \lVert u \rVert_{L^p(U)}^{p-1} \, \lVert \nabla u \rVert_{L^p(U)} \big) . $$ {#eq:esb-trace-bound}
:::

::: proof
The plan: find a smooth vector field that points out of $U$ at every boundary point, and use the divergence theorem.

*The field.* Take the charts and functions of @eq:esb-partition, let $e^{(i)}$ be the unit vector of the last axis in chart $i$, and set $X = -\sum_{i=1}^N \zeta_i \, e^{(i)}$. On $\partial U \cap B_i$ we have $-e^{(i)} \cdot \nu = (1 + |\nabla \psi_i|^2)^{-1/2}$ by @eq:esb-surface. So with the largest Lipschitz constant $L$ of the $\psi_i$
$$ X \cdot \nu \ge c \sum_{i=1}^N \zeta_i = c \quad \text{on } \partial U , \qquad c = \frac{1}{\sqrt{1 + L^2}} . $$

*The estimate.* Let $\varphi \in C_c^\infty(\mathbb{R}^n)$ and $\delta > 0$. For $F = (\varphi^2 + \delta^2)^{p/2} X$ we have
$$ c \int_{\partial U} |\varphi|^p \, dS \le \int_{\partial U} F \cdot \nu \, dS = \int_U \operatorname{div} F \, dx . $$
Since $|\varphi| \le (\varphi^2 + \delta^2)^{1/2}$, the divergence is at most $(\varphi^2 + \delta^2)^{p/2} |\operatorname{div} X| + p \, (\varphi^2 + \delta^2)^{(p-1)/2} \, |\nabla \varphi| \, |X|$. Let $\delta \to 0$. The result is
$$ \int_{\partial U} |\varphi|^p \, dS \le C \int_U \big( |\varphi|^p + |\varphi|^{p-1} |\nabla \varphi| \big) \, dx , $$
and Hölder's inequality gives @eq:esb-trace-bound for $\varphi$.

*The operator.* By @eq:esb-trace-bound the linear map $\varphi|_U \mapsto \varphi|_{\partial U}$ is bounded for the norm of $W^{1,p}(U)$. By @thm:esb-density-boundary it is defined on a dense subspace, so it has exactly one continuous extension $T$, and the bound holds for all $u$. If $u$ is continuous on $\bar U$, there are $\varphi_j$ that converge to $u$ in $W^{1,p}(U)$ and uniformly on $\bar U$. So $Tu = u|_{\partial U}$.
:::

We call $Tu$ the **boundary trace** of $u$, and often write $u$ for it in integrals over $\partial U$. The bound @eq:esb-trace-bound says more than that $T$ is bounded. If $u_j$ is bounded in $W^{1,p}(U)$ and tends to $0$ in $L^p(U)$, then for $p > 1$ the traces tend to $0$ in $L^p(\partial U)$. Chapter 3 uses this for the Robin problem.

::: corollary cor:esb-green (Integration by parts)
Let $U$ be a Lipschitz domain. Let $u \in W^{1,p}(U)$ and $v \in W^{1,p'}(U)$ with $1 < p < \infty$, or $u \in W^{1,1}(U)$ and $v$ of class $C^1$ on $\bar U$. Then for $i = 1, \dots, n$
$$ \int_U u \, \partial_i v \, dx = -\int_U v \, \partial_i u \, dx + \int_{\partial U} u \, v \, \nu_i \, dS . $$ {#eq:esb-green}
:::

::: proof
For $\varphi, \chi \in C_c^\infty(\mathbb{R}^n)$ this is @eq:esb-divergence with $F = \varphi \chi \, e_i$, also if $\chi$ is only of class $C^1$ on $\bar U$. Approximate $u$, and for $p > 1$ also $v$, by such functions. By Hölder's inequality and @thm:esb-trace all integrals converge.
:::

## Trace zero

::: theorem thm:esb-trace-kernel (The kernel of the trace)
Let $U$ be a Lipschitz domain, $1 \le p < \infty$ and $u \in W^{1,p}(U)$. Then $u \in W_0^{1,p}(U)$ if and only if $Tu = 0$.
:::

::: proof
Test functions have the trace $0$ and $T$ is continuous, so $Tu = 0$ for $u \in W_0^{1,p}(U)$.

Now let $Tu = 0$, and let $\bar u = u$ on $U$ and $\bar u = 0$ outside $U$. For $\varphi \in C_c^\infty(\mathbb{R}^n)$ @cor:esb-green gives $\int_U u \, \partial_i \varphi \, dx = -\int_U \varphi \, \partial_i u \, dx$. So $\bar u \in W^{1,p}(\mathbb{R}^n)$, and its gradient is $\nabla u$ on $U$ and $0$ outside.

Let $w = \zeta_i \bar u$ in the coordinates of chart $i$, and shift it into $U$: $w_t(y) = w(y - t e_n)$ with $t > 0$. The function $w_t$ is $0$ where $y_n < \psi_i(y') + t$. So for small $t$ it is $0$ outside a compact subset of $U \cap B_i$. By @prop:esb-local-approximation $w_t \in W_0^{1,p}(U)$, and $w_t \to w$ in $W^{1,p}(\mathbb{R}^n)$ as $t \to 0$. So $\zeta_i u \in W_0^{1,p}(U)$ for $i \ge 1$. The same holds for $\zeta_0 u$. The sum is $u$.
:::

This keeps the promise in the name of $W_0^{1,p}(U)$. Between the two steps lies an important fact: *a function in $W_0^{1,p}(U)$, extended by $0$, is in $W^{1,p}(\mathbb{R}^n)$*. It holds for every open $U$, because it holds for test functions and passes to limits.

## Which functions are traces

For $n \ge 2$ and $p > 1$ the trace operator is not onto $L^p(\partial U)$. For $p = 2$ and the half-space $\mathbb{R}^n_+ = \{ x_n > 0 \}$, $n \ge 2$, the Fourier transform finds its image. The proof of @thm:esb-trace holds for $\mathbb{R}^n_+$ with $X = -e_n$, since the shift in the proof of @thm:esb-density-boundary needs one chart only and a cutoff function handles large $|x|$. We write $x = (x', t)$ with $t = x_n$.

::: proposition prop:esb-half-trace (Traces on the half-space)
Let $n \ge 2$, and let $H^{1/2}(\mathbb{R}^{n-1})$ be the space of @def:tdis-sobolev.

1. For $u \in H^1(\mathbb{R}^n_+)$ the trace is in $H^{1/2}(\mathbb{R}^{n-1})$, and $\lVert Tu \rVert_{H^{1/2}(\mathbb{R}^{n-1})} \le \lVert u \rVert_{H^1(\mathbb{R}^n_+)}$.
2. Each $g \in H^{1/2}(\mathbb{R}^{n-1})$ is the trace of a function $u \in H^1(\mathbb{R}^n_+)$ with $\lVert u \rVert_{H^1(\mathbb{R}^n_+)} \le 5 \lVert g \rVert_{H^{1/2}(\mathbb{R}^{n-1})}$.
:::

::: proof
*Part 1.* It is enough to prove the bound for $u \in C_c^\infty(\mathbb{R}^n)$. Let $\hat u(\xi, t)$ be the Fourier transform in $x'$ for fixed $t$. Then
$$ |\hat u(\xi, 0)|^2 = -\int_0^\infty \partial_t |\hat u|^2 \, dt \le 2 \int_0^\infty |\hat u| \, |\partial_t \hat u| \, dt . $$
We multiply by $(1 + |\xi|^2)^{1/2}$ and use $2ab \le a^2 + b^2$:
$$ (1 + |\xi|^2)^{1/2} \, |\hat u(\xi, 0)|^2 \le \int_0^\infty \big( (1 + |\xi|^2) \, |\hat u|^2 + |\partial_t \hat u|^2 \big) \, dt . $$
Integrate over $\xi$. By Plancherel's theorem the right side is at most $\lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2$, because $|\xi|^2 |\hat u|^2 \le |2\pi \xi \, \hat u|^2$.

*Part 2.* Let $m(\xi) = (1 + |\xi|^2)^{1/2}$. First let $\hat g$ be bounded with compact support, and let $u(x', t)$ have the transform $\hat u(\xi, t) = \hat g(\xi) \, e^{-t m(\xi)}$. We can differentiate the inverse transform under the integral. So $u$ is smooth for $t \ge 0$ with $u(x', 0) = g(x')$, and by Plancherel's theorem
$$ \lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2 = \int_{\mathbb{R}^{n-1}} \int_0^\infty \big( 1 + 4\pi^2 |\xi|^2 + m^2 \big) \, e^{-2tm} \, |\hat g|^2 \, dt \, d\xi \le \frac{4\pi^2 + 1}{2} \int_{\mathbb{R}^{n-1}} m \, |\hat g|^2 \, d\xi . $$
Here $\int_0^\infty e^{-2tm} \, dt = \frac{1}{2m}$ and $1 + 4\pi^2 |\xi|^2 + m^2 \le (4\pi^2 + 1) m^2$. The constant is less than $25$. For general $g$ cut $\hat g$ off for large $|\xi|$ and for large $|\hat g|$. The functions $u$ of the cut transforms form a Cauchy sequence in $H^1(\mathbb{R}^n_+)$, and the trace of the limit is $g$.
:::

A trace of $H^1$ has half a derivative in $L^2$, and half a derivative is lost at the boundary. For a bounded domain with smooth boundary the charts carry the result over: the traces of $H^1(U)$ are the functions that are in $H^{1/2}$ in each chart. We need this for the disc only, where @sec:esb-computing has a direct proof. For $p \ne 2$ Gagliardo found the traces of $W^{1,p}$, and @exr:esb-gagliardo presents his theorem.

::: check chk:esb-traces
1. Let $U = (0, 1)$. What is $\partial U$, what is $Tu$, and what does @eq:esb-green say?
2. Why is there no trace operator from $L^p(U)$ to $L^p(\partial U)$ that is bounded? Look at functions that are $1$ near $\partial U$ and $0$ elsewhere.
3. Compute both sides of @eq:esb-trace-bound with $p = 1$ for $u = 1$ on the ball $B_r$ of $\mathbb{R}^n$. What does the constant do as $r \to 0$?
:::
