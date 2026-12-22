---
title: Embeddings on domains
---

On a domain $U$ the inequality $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^p}$ is false, because $u = 1$ has the gradient $0$. With the full norm of $W^{1,p}(U)$ on the right side it is true, if every $u \in W^{1,p}(U)$ extends to $\mathbb{R}^n$. For a Lipschitz domain this is @thm:esb-extension. For $W_0^{1,p}(U)$ no condition on the boundary is needed: extend by $0$.

## The embedding theorem

Each derivative is worth $\frac1n$ in the scale of $\frac1q$. So $k$ derivatives in $L^p$ should lead to $\frac1q = \frac1p - \frac kn$, as long as this is positive. When it is negative, we expect continuity, and derivatives that are left over.

::: theorem thm:esm-embedding (Embedding theorem)
Let $k \ge 1$ be an integer, $1 \le p < \infty$, and let $U \subset \mathbb{R}^n$ be a Lipschitz domain.

1. If $kp < n$, then $W^{k,p}(U) \subset L^q(U)$ for $1 \le q \le \frac{np}{n - kp}$.
2. If $kp = n$, then $W^{k,p}(U) \subset L^q(U)$ for $1 \le q < \infty$.
3. If $kp > n$, let $m \ge 0$ be the largest integer with $m < k - \frac np$. Then $W^{k,p}(U) \subset C^{m,\gamma}(\bar U)$ with $\gamma = k - \frac np - m$ if $\frac np$ is not an integer, and with every $\gamma \in (0, 1)$ if $\frac np$ is an integer.

In each case the norm of $u$ in the larger space is at most $C \lVert u \rVert_{W^{k,p}(U)}$, where $C$ depends only on $U$, $k$, $p$ and on $q$ or $\gamma$. For $W_0^{k,p}(U)$ the same is true on every bounded open set $U$.
:::

::: proof
The plan: for $k = 1$ extend and use the theorems for $\mathbb{R}^n$. For $k > 1$ use the case $k = 1$ for the derivatives of $u$, and go down one order at a time. "Bounded" below means: by $C \lVert u \rVert_{W^{k,p}(U)}$. Since $|U| < \infty$, a function in $L^q(U)$ is in $L^s(U)$ for all $s < q$, with a bound for the norm.

*The case $k = 1$.* For $p < n$ @thm:esm-sobolev bounds $Eu$ in $L^{p^*}(\mathbb{R}^n)$, and so $u$ in $L^{p^*}(U)$. For $p > n$ @thm:esm-morrey bounds $Eu$ in $C^{0,\gamma}$ with $\gamma = 1 - \frac np$. Here $m = 0$. For $p = n \ge 2$ and $q < \infty$ choose $s < n$ so near to $n$ that $s^* = \frac{ns}{n-s} \ge q$. Then $u \in W^{1,n}(U) \subset W^{1,s}(U) \subset L^{s^*}(U) \subset L^q(U)$. For $p = n = 1$ the bound @eq:esm-lines, which passes to limits in $W^{1,1}(\mathbb{R})$, shows $\sup |Eu| \le \frac12 \lVert (Eu)' \rVert_{L^1}$.

*One step down.* Let $k \ge 2$, $p < n$ and $u \in W^{k,p}(U)$. For $|\alpha| \le k - 1$ the function $\partial^\alpha u$ is in $W^{1,p}(U)$, so it is in $L^{p^*}(U)$. Hence
$$ W^{k,p}(U) \subset W^{k-1,p^*}(U) , \qquad \frac{1}{p^*} = \frac1p - \frac1n , $$ {#eq:esm-step}
with a bound for the norm. After $l$ steps the exponent is $q_l$ with $\frac{1}{q_l} = \frac1p - \frac ln$, and $l$ steps are allowed if $l \le k - 1$ and $lp < n$.

*Part 1.* Here $k - 1$ steps lead to $W^{1,q}(U)$ with $\frac1q = \frac1p - \frac{k-1}{n} > \frac1n$. The case $k = 1$ gives the exponent with the reciprocal $\frac1p - \frac kn$.

*Part 2.* If $kp = n$ and $k \ge 2$, then $k - 1$ steps lead to $W^{1,n}(U)$, which is the case $p = n$ above.

*Part 3, $\frac np$ not an integer.* Let $l$ be the largest integer below $\frac np$. Then $l \le k - 1$ and $lp < n$. After $l$ steps $u \in W^{k-l,q}(U)$ with $\frac1q = \frac1p - \frac ln < \frac1n$, so $q > n$. Here $m = k - 1 - l$. For $|\alpha| \le m$ the derivative $\partial^\alpha u$ is in $W^{1,q}(U)$. By the case $k = 1$ it is in $C^{0,\gamma}(\bar U)$ with $\gamma = 1 - \frac nq = 1 - \frac np + l = k - \frac np - m$.

*Part 3, $\frac np$ an integer.* Now $l = \frac np - 1$ steps lead to $W^{k-l,n}(U)$, and $k - l \ge 2$. By the case $p = n$ all $\partial^\alpha u$ with $|\alpha| \le k - l - 1$ are in $L^s(U)$ for all $s < \infty$. So $u \in W^{k-l-1,s}(U)$. Here $m = k - 1 - \frac np = k - l - 2$. For $|\alpha| \le m$ and $s > n$ we get $\partial^\alpha u \in C^{0,\gamma}(\bar U)$ with $\gamma = 1 - \frac ns$, and $s$ is as large as we want.

*Weak derivatives that are continuous.* In part 3 the weak derivatives $\partial^\alpha u$, $|\alpha| \le m$, are continuous. On each $V \Subset U$ the mollified functions $u * \rho_\varepsilon$ have the derivatives $(\partial^\alpha u) * \rho_\varepsilon$ (@lem:esb-mollify), and these converge uniformly on $V$. So $u \in C^m(U)$, and its classical derivatives are the $\partial^\alpha u$.

*Zero boundary values.* Let $U$ be any bounded open set, let $B$ be a ball that contains $\bar U$, and let $u \in W_0^{k,p}(U)$. Test functions on $U$ are test functions on $B$ with the same norm. So $u$, extended by $0$, is in $W^{k,p}(B)$ with the same norm. The ball is a Lipschitz domain, and the claims for $B$ give those for $U$.
:::

| Case | Space for $k = 1$ | In $\mathbb{R}^3$ | Best possible? |
| --- | --- | --- | --- |
| $kp < n$ | $L^{p^*}$ | $H^1 \subset L^6$, $W^{2,1} \subset L^3$ | yes, by @ex:esm-power-sharp |
| $kp = n$ | $L^q$ for all $q < \infty$ | $W^{1,3} \subset L^q$, $W^{3,1} \subset L^q$ | no, see @sec:esm-limit |
| $kp > n$ | $C^{0, 1 - n/p}$ | $H^2 \subset C^{0,1/2}$, $H^3 \subset C^{1,1/2}$ | yes, by @ex:esm-morrey-sharp |

In the middle row the case $p = 1$, $k = n$ is special. A test function $u$ on $\mathbb{R}^n$ is at $x$ the integral of $\partial_1 \cdots \partial_n u$ over the points $y$ with $y_i < x_i$ for all $i$. So the functions in $W^{n,1}(\mathbb{R}^n)$ are bounded.

One picture holds the whole theorem. Each space $W^{k,p}$ is a point with the coordinates $\frac1p$ and $k$, as in @fig:esm-map. A step @eq:esm-step moves the point down by $1$ and to the left by $\frac1n$, parallel to the line $k = \frac np$. The number $k - \frac np$ stays the same. It is the exponent of $r$ in the norm of the derivatives of order $k$ of $u(rx)$.

::: figure fig:esm-map {fig=n11-esm-map width=0.75}
The spaces $W^{k,p}$ on $\mathbb{R}^3$ as points $(\frac1p, k)$. On the line $k = \frac3p$ lie the limit cases. Below it are the embeddings into $L^q$, above it those into spaces of continuous functions. The arrows are steps with one derivative less: $H^1 \to L^6$, and $H^3 \to W^{2,6}$.
:::

::: example ex:esm-h2-space (Two derivatives in space)
Let $n = 3$, $k = 2$ and $p = 2$. Then $\frac np = \frac32$ is not an integer, $m = 0$ and $\gamma = 2 - \frac32 = \frac12$. So functions in $H^2(U)$ are Hölder continuous with the exponent $\frac12$. The proof goes over $W^{1,6}$, since $2^* = 6 > 3$. The function $|x|^b$ is in $H^2(B_1)$ for $b > \frac12$, and so $\frac12$ cannot be improved. The Fourier transform gives a part of this on $\mathbb{R}^n$: by @thm:tdis-sobolev-embedding functions in $H^k(\mathbb{R}^n)$ are of class $C^m$ for $k > \frac n2 + m$. But it does not work on a domain or for $p \ne 2$.
:::

::: pitfall pit:esm-domain (The boundary matters)
For a cusp the theorem is false. On $\{0 < x < 1, \ 0 < y < x^5\}$ the function $x^{-3/2}$ of @ex:esb-cusp is in $H^1$ but not in $L^4$, although $p = n = 2$. For $W_0^{k,p}(U)$ the shape does not matter, but the word "bounded" does. On an unbounded $U$ the exponents $q < p$ can be lost.
:::

::: check chk:esm-domains
Let $U \subset \mathbb{R}^4$ be a Lipschitz domain. In which $L^q(U)$ is $H^1(U)$ contained, in which is $H^2(U)$, and what does the theorem say about $H^3(U)$?
:::
