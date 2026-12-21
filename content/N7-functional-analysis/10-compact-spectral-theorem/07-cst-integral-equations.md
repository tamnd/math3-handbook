---
title: Integral equations and Weyl's law
---

Chapter 9 solved $f - \lambda T f = g$ for compact $T$ by the Fredholm alternative, with no formula for $f$. For a self-adjoint $T$ the eigenfunctions give the formula.

## The Hilbert-Schmidt theorem

::: theorem thm:cst-hilbert-schmidt-solution (The Hilbert-Schmidt theorem)
Let $k$ be continuous on $[a, b]^2$ with $k(y, x) = \overline{k(x, y)}$, let $T = T_k$ on $L^2[a, b]$, and let $\mu_n$ and $e_n$ be as in @thm:cst-spectral, with $e_n$ continuous.

1. For each $f \in L^2[a, b]$ the series $T f = \sum_n \mu_n \langle e_n, f \rangle e_n$ converges absolutely and uniformly on $[a, b]$.
2. Let $\lambda \in \mathbb{C}$ with $\lambda \mu_n \ne 1$ for all $n$. Then for each $g \in L^2[a, b]$ the equation $f - \lambda T f = g$ has exactly one solution,
$$ f = g + \lambda \sum_n \frac{\mu_n}{1 - \lambda \mu_n} \, \langle e_n, g \rangle \, e_n . $$ {#eq:cst-solution}
3. If $\lambda \mu_n = 1$ for some $n$, then the equation has a solution exactly when $\langle e_n, g \rangle = 0$ for each such $n$. The solutions are then given by @eq:cst-solution with the terms of these $n$ replaced by arbitrary multiples of $e_n$.
:::

::: proof
For part 1 let $M = \max |k|$, fix $x$, and let $k_x(y) = \overline{k(x, y)}$. Then $\langle e_n, k_x \rangle = \overline{T e_n(x)} = \mu_n \overline{e_n(x)}$, and Bessel's inequality gives $\sum_n \mu_n^2 |e_n(x)|^2 \le \lVert k_x \rVert^2 \le M^2 (b - a)$. By the Cauchy-Schwarz inequality,
$$ \sum_{n > N} |\mu_n \langle e_n, f \rangle e_n(x)| \le M \sqrt{b - a} \, \Big( \sum_{n > N} |\langle e_n, f \rangle|^2 \Big)^{1/2} , $$
which tends to $0$ uniformly in $x$. The uniform limit is continuous, and it equals $T f$ in $L^2$ by @eq:cst-expansion. Both are continuous, so they agree at each point.

For parts 2 and 3, write $g = \sum_n \langle e_n, g \rangle e_n + g_0$ with $g_0 \in \ker T$, by part 3 of @thm:cst-spectral, and the same for $f$. Since $T e_n = \mu_n e_n$ and $T f_0 = 0$, the equation $f - \lambda T f = g$ holds exactly when $f_0 = g_0$ and
$$ (1 - \lambda \mu_n) \langle e_n, f \rangle = \langle e_n, g \rangle \quad \text{for each } n . $$
If no factor $1 - \lambda \mu_n$ is $0$, this fixes each $\langle e_n, f \rangle$. The numbers $1/(1 - \lambda \mu_n)$ tend to $1$, so they are bounded, and the series for $f$ converges. Then $1/(1 - \lambda \mu_n) = 1 + \lambda \mu_n / (1 - \lambda \mu_n)$ gives @eq:cst-solution. If $1 - \lambda \mu_n = 0$, the equation for this $n$ needs $\langle e_n, g \rangle = 0$, and it leaves $\langle e_n, f \rangle$ free.
:::

This is the **Hilbert-Schmidt theorem**. It is the Fredholm alternative of Chapter 9 (@thm:fred-alternative) with the eigenvalues in view. If $1/\lambda$ is an eigenvalue, then $g$ must be orthogonal to its eigenspace, as in @prop:fred-solvability. By part 1, $f - g = \lambda T f$ is continuous.

For $K$ and $g(x) = x$ the solution has a closed form. If $f - \lambda K f = x$, then $f = x + \lambda K f$ is continuous, so $-f'' = \lambda f$ with $f(0) = 0$ and $f(1) = 1$. So $f = \sin(\sqrt\lambda \, x)/\sin\sqrt\lambda$ when $\sin\sqrt\lambda \ne 0$. On the other side, $\langle e_n, x \rangle = \sqrt2 (-1)^{n+1}/(n \pi)$, and @eq:cst-solution gives
$$ \frac{\sin(\sqrt\lambda \, x)}{\sin\sqrt\lambda} = x + \sum_{n=1}^{\infty} \frac{2 \lambda (-1)^{n+1} \sin(n \pi x)}{n \pi (n^2 \pi^2 - \lambda)} . $$
For $\lambda = 1$ and $x = \frac12$ the left side is $0.569747$, and the partial sum with $7$ terms is $0.569689$. At $\lambda = n^2 \pi^2$ the coefficient $\langle e_n, x \rangle$ is not $0$, so there is no solution, and indeed $\sin\sqrt\lambda = 0$ there.

## Weyl's law for the string

Let $N(t)$ be the number of $\lambda \le t$ for which $-u'' = \lambda u$, $u(0) = u(1) = 0$ has a solution $u \ne 0$. By @prop:cst-string, $N(t)$ is the number of eigenvalues $\mu_n$ of $K$ with $\mu_n \ge 1/t$.

::: proposition prop:cst-weyl-string (Weyl's law for the string)
For $t \ge 0$, $N(t) = \lfloor \sqrt{t} / \pi \rfloor$. In particular $N(t) / \sqrt{t} \to 1/\pi$ as $t \to \infty$.
:::

::: proof
The eigenvalues are $n^2 \pi^2$ for $n \ge 1$, and $n^2 \pi^2 \le t$ exactly when $n \le \sqrt{t}/\pi$. Then $\sqrt t/\pi - 1 < N(t) \le \sqrt t/\pi$.
:::

@fig:cst-weyl shows the counting function as a staircase under the line $\sqrt t/\pi$. For a string of length $L$, $N(t) \sim L \sqrt t / \pi$, so the eigenvalues hear the length.

::: figure fig:cst-weyl {fig=n7-cst-weyl width=0.75}
The counting function $N(t)$ of the eigenvalues of the string for $0 \le t \le 400$ (staircase), with a step at each $n^2 \pi^2$, against the curve $\sqrt{t}/\pi$ (dashed). The staircase stays less than $1$ below the curve.
:::

Weyl proved the same law for a membrane. Let $\Omega$ be a bounded domain in the plane with area $|\Omega|$, and let $N(t)$ count the eigenvalues $\lambda \le t$ of $-\Delta u = \lambda u$ with $u = 0$ on the boundary. Then
$$ N(t) \sim \frac{|\Omega|}{4 \pi} \, t \quad \text{as } t \to \infty . $$ {#eq:cst-weyl}
We state it without proof (@weyl1912). The inverse of $-\Delta$ is again a compact self-adjoint integral operator, and Weyl compared $\Omega$ with unions of small squares by the min-max principle of Section 10.3. @exr:cst-weyl-square checks the law on a square.

::: check chk:cst-integral-equations
1. For which $\lambda$ does $f - \lambda K f = \sin(2 \pi x)$ have a solution? Find it.
2. Find $N(100)$ for the string.
3. In @eq:cst-solution, what happens to the solution as $\lambda$ tends to $\pi^2$, for $g(x) = x$?
:::
