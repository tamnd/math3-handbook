---
title: The spaces
---

## Definition and completeness

::: definition def:esb-sobolev-space (Sobolev spaces)
Let $k \ge 0$ be an integer and $1 \le p \le \infty$.

1. The **Sobolev space on an open set** $U$, written $W^{k,p}(U)$, is the set of all $u \in L^p(U)$ that have weak derivatives $\partial^\alpha u \in L^p(U)$ for all $|\alpha| \le k$. Its norm is
$$ \lVert u \rVert_{W^{k,p}(U)} = \Big( \sum_{|\alpha| \le k} \lVert \partial^\alpha u \rVert_{L^p(U)}^p \Big)^{1/p} , $$ {#eq:esb-norm}
and for $p = \infty$ the maximum of the norms $\lVert \partial^\alpha u \rVert_{L^\infty(U)}$. We write $H^k(U) = W^{k,2}(U)$, with the inner product $\sum_{|\alpha| \le k} \int_U \partial^\alpha u \, \partial^\alpha v \, dx$.
2. For $p < \infty$ the **Sobolev space with zero boundary values** $W_0^{k,p}(U)$ is the closure of $C_c^\infty(U)$ in $W^{k,p}(U)$. We write $H_0^k(U) = W_0^{k,2}(U)$.
:::

By part 1 the weak derivative must exist and must be in $L^p$. The elements are classes of functions that agree almost everywhere, and "$u$ is continuous" means that one function of the class is. The name of $W_0^{k,p}$ is a promise. For $k = 1$, @thm:esb-trace-kernel keeps it.

::: theorem thm:esb-complete (Sobolev spaces are complete)
1. For $1 \le p \le \infty$ the space $W^{k,p}(U)$ is a Banach space, and $H^k(U)$ is a Hilbert space.
2. For $1 \le p < \infty$ the space $W^{k,p}(U)$ is separable.
3. For $1 < p < \infty$ the space $W^{k,p}(U)$ is reflexive.

The same holds for the closed subspace $W_0^{k,p}(U)$, $p < \infty$.
:::

::: proof
The plan: list the derivatives of $u$ side by side, so that $W^{k,p}(U)$ becomes a closed subspace of an $L^p$ space.

*The subspace.* Let $N$ be the number of multi-indices $\alpha$ with $|\alpha| \le k$, and let $\tilde U$ be the union of $N$ disjoint copies of $U$, with Lebesgue measure on each. An element of $L^p(\tilde U)$ is a family $(g_\alpha)$ of functions in $L^p(U)$. The map $Ju = (\partial^\alpha u)_{|\alpha| \le k}$ from $W^{k,p}(U)$ to $L^p(\tilde U)$ is linear and keeps the norm.

*Its image is closed.* Let $Ju_j \to (g_\alpha)$ in $L^p(\tilde U)$, so $\partial^\alpha u_j \to g_\alpha$ in $L^p(U)$ for each $\alpha$. For a test function $\varphi$ Hölder's inequality allows the limit in
$$ \int_U u_j \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U \partial^\alpha u_j \, \varphi \, dx , $$
and the result is $\int_U g_0 \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g_\alpha \varphi \, dx$. So $g_\alpha = \partial^\alpha g_0$ for all $|\alpha| \le k$. Hence $g_0 \in W^{k,p}(U)$ and $(g_\alpha) = Jg_0$.

*Conclusions.* $L^p(\tilde U)$ is complete (@thm:lsp-riesz-fischer), and a closed subspace of a complete space is complete. For $p < \infty$ step functions on boxes with rational corners and rational values show that $L^p(\tilde U)$ is separable (@thm:lsp-dense), and each subset of a separable metric space is separable. For $1 < p < \infty$ the space $L^p(\tilde U)$ is reflexive (@prop:refl-ellp), and so are its closed subspaces (@thm:refl-subspace). The norm of $H^k(U)$ comes from the inner product. The same reasons apply to closed subspaces of $W^{k,p}(U)$.
:::

The second step is the reason for the definition. The weak derivative keeps its meaning under limits in $L^p$, and the classical derivative does not. The step uses even less: weak limits of $u_j$ and $\partial^\alpha u_j$ would do. We use this again and again: *a bounded sequence in $H^1(U)$ has a subsequence that converges weakly in $H^1(U)$* (@thm:wtop-reflexive-ball).

::: remark rem:esb-whole-space (The spaces of N8)
For $U = \mathbb{R}^n$ the space $H^k(\mathbb{R}^n)$ of @def:esb-sobolev-space is the space of @def:tdis-sobolev, by @prop:tdis-sobolev-integer. Two norms are in use. By Plancherel's theorem
$$ \lVert u \rVert_{W^{1,2}(\mathbb{R}^n)}^2 = \int_{\mathbb{R}^n} (1 + 4\pi^2 |\xi|^2) \, |\hat u(\xi)|^2 \, d\xi , $$ {#eq:esb-plancherel}
and N8 has the weight $1 + |\xi|^2$. So the norm of N11 lies between the norm of N8 and $2\pi$ times the norm of N8. In this book @eq:esb-norm is the norm.
:::

## Which powers are in the space

Functions with one bad point are the first test of every statement about $W^{1,p}$.

::: proposition prop:esb-powers (Powers of $|x|$)
Let $a \ne 0$ be real and $1 \le p < \infty$. The function $u(x) = |x|^{-a}$ is in $W^{1,p}(B_1)$ if and only if $(a + 1) p < n$. Then $\nabla u = -a |x|^{-a-2} x$.
:::

::: proof
For $x \ne 0$ the gradient is $g(x) = -a |x|^{-a-2} x$, with $|g| = |a| \, |x|^{-(a+1)}$. By @prop:cvar-power-integrable $g \in L^p(B_1)$ exactly for $(a + 1) p < n$, and then $u \in L^p(B_1)$ too.

*Necessity.* Let $u \in W^{1,p}(B_1)$. With test functions that are $0$ near $0$ we see that $\nabla u = g$ almost everywhere. So $g \in L^p(B_1)$.

*Sufficiency.* Let $(a + 1) p < n$, so $a + 1 < n$. For a test function $\varphi$ and $0 < \varepsilon < 1$ the divergence theorem outside $B_\varepsilon$ gives
$$ \int_{|x| > \varepsilon} u \, \partial_i \varphi \, dx = -\int_{|x| > \varepsilon} g_i \varphi \, dx - \int_{|x| = \varepsilon} u \varphi \, \frac{x_i}{|x|} \, dS . $$
The last integral is at most $n \omega_n \varepsilon^{n-1} \cdot \varepsilon^{-a} \max |\varphi|$, and $n - 1 - a > 0$. For $\varepsilon \to 0$ we get @eq:esb-weak-derivative.
:::

@fig:esb-powers shows the region of the pairs $(a, p)$ for $n = 3$.

::: figure fig:esb-powers {fig=n11-esb-powers width=0.7}
The pairs $(a, p)$ for which $|x|^{-a}$ is in $W^{1,p}(B_1)$ for $n = 3$, shaded: $(a + 1) p < 3$. The dashed curve is $ap = 3$, the limit for $L^p(B_1)$. Between the curves the function is in $L^p$, and its gradient is not. The points for $a = 0.4$ and $a = 0.6$ with $p = 2$ lie on different sides.
:::

::: example ex:esb-energy (Finite energy with an infinite value)
For $n = 3$ and $p = 2$ the condition is $a < \frac12$. For $0 < a < \frac12$ the function $|x|^{-a}$ is infinite at $0$, and
$$ \int_{B_1} |\nabla u|^2 \, dx = 4\pi \int_0^1 a^2 r^{-2a-2} \, r^2 \, dr = \frac{4\pi a^2}{1 - 2a} . $$ {#eq:esb-power-energy}
For $a = 0.4$ this is $10.05$. For $a = \frac12$ the integral is infinite.
:::

With small copies of such a function around the points $q_1, q_2, \dots$ of a dense set we get worse: $\sum_j 2^{-j} |x - q_j|^{-a}$ is in $H^1(B_1)$ and is unbounded on every open subset. In the plane no power $a > 0$ has finite energy, but a slower growth is possible.

::: example ex:esb-loglog (The plane)
Let $n = 2$ and $u(x) = \log \log \frac{e}{|x|}$ on $B_1$. This tends to $\infty$ at $0$, and $u = 0$ for $|x| = 1$. With $s = \log \frac er$ we get $u_r = -\frac{1}{r s}$ and
$$ \int_{B_1} |\nabla u|^2 \, dx = 2\pi \int_0^1 \frac{r \, dr}{r^2 \log^2 \frac er} = 2\pi \int_1^\infty \frac{ds}{s^2} = 2\pi . $$
The function grows so slowly that $\varepsilon u(\varepsilon) \to 0$, and the argument for $\varepsilon \to 0$ in @prop:esb-powers works again. So $u \in H^1(B_1)$. @fig:esb-loglog shows $u$ and its energy in small discs.
:::

::: figure fig:esb-loglog {fig=n11-esb-loglog width=0.95}
(a) The function $\log\log \frac er$ for $0 < r \le 1$. It is unbounded, but at $r = 10^{-6}$ it is only $2.7$. (b) Its energy inside the disc of radius $r$, which is $\frac{2\pi}{\log(e/r)}$. It tends to $0$ slowly as $r \to 0$.
:::

::: check chk:esb-spaces
1. For which $p$ is $|x|$ in $W^{1,p}(B_1)$? Is it in $W^{2,1}(B_1)$ for $n = 3$?
2. For which $a > 0$ is $|x|^{-a}$ in $W^{2,1}(B_1)$ for $n = 3$? Assume that the second derivatives behave as the first do.
3. Let $u_j \to u$ in $L^2(U)$ with $\lVert \nabla u_j \rVert_{L^2(U)} \le 1$ for all $j$. Show that $u \in H^1(U)$.
:::
