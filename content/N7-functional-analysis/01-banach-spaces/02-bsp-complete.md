---
title: Completeness
---

A [[banach-space|Banach space]] is a normed space in which each Cauchy sequence converges (@def:nsp-banach-space). N3 proved that $C(K)$, $\ell^1$, $\ell^2$ and $\ell^\infty$ are Banach spaces (@thm:nsp-ck-banach). It also gave a test that is often easier than Cauchy sequences: a normed space is complete exactly when each absolutely convergent series converges, and then $\lVert \sum x_k \rVert \le \sum \lVert x_k \rVert$ (@thm:nsp-absolute-series).

::: example ex:bsp-geometric-series (A series in $C[0, 1]$)
Let $u_k(x) = (x/2)^k$ for $k \ge 0$. Then $\lVert u_k \rVert_\infty = 2^{-k}$, and $\sum 2^{-k} = 2$, so the series converges absolutely in $C[0, 1]$. Its sum is $f(x) = 2/(2 - x)$. The tail bound of @thm:nsp-absolute-series gives $\lVert f - s_n \rVert_\infty \le \sum_{k > n} 2^{-k} = 2^{-n}$ for the partial sum $s_n = \sum_{k \le n} u_k$. At $x = 1$, $f(1) - s_n(1) = 2^{-n}$, so the bound is exact. @fig:bsp-absolute-series shows $s_0$ to $s_3$.
:::

::: figure fig:bsp-absolute-series {fig=n7-bsp-absolute-series width=0.7}
The partial sums $s_n(x) = \sum_{k = 0}^n (x/2)^k$ for $n = 0, 1, 2, 3$ and their limit $f(x) = 2/(2 - x)$ on $[0, 1]$. The gap $f - s_n$ is largest at $x = 1$, where it is $2^{-n}$.
:::

## The spaces $\ell^p$

::: theorem thm:bsp-ellp-complete (The spaces $\ell^p$ are complete)
For $1 \le p \le \infty$, $\ell^p$ is a Banach space. The subspaces $c_0$ and $c$ are closed in $\ell^\infty$, so they are Banach spaces too.
:::

::: proof
Let $1 \le p < \infty$; N3 proved the case $p = \infty$. Let $x^{(n)} \in \ell^p$ with $\sum_n \lVert x^{(n)} \rVert_p < \infty$. We use @thm:nsp-absolute-series.

1. For each place $k$, $|x^{(n)}_k| \le \lVert x^{(n)} \rVert_p$. So the series $\sum_n x^{(n)}_k$ converges in $\mathbb{R}$. Let $y_k$ be its sum, and let $s^N = \sum_{n \le N} x^{(n)}$.
2. Fix $K$ and $N < L$. Minkowski's inequality in $\mathbb{R}^K$ gives
$$ \Big( \sum_{k \le K} \Big| \sum_{N < n \le L} x^{(n)}_k \Big|^p \Big)^{1/p} \le \sum_{N < n \le L} \lVert x^{(n)} \rVert_p \le t_N , \qquad t_N = \sum_{n > N} \lVert x^{(n)} \rVert_p . $$
3. Let $L \to \infty$, and then $K \to \infty$. This gives $\lVert y - s^N \rVert_p \le t_N$. For $N = 0$ it shows $y \in \ell^p$. Since $t_N \to 0$, the series converges to $y$ in $\ell^p$.

N3 proved that $c_0$ is closed in $\ell^\infty$ (@exr:nsp-c0-closed). For $c$, let $x^{(n)} \in c$ converge to $x$ in $\ell^\infty$. The bound $|x_j - x_k| \le 2 \lVert x - x^{(n)} \rVert_\infty + |x^{(n)}_j - x^{(n)}_k|$ shows that $x$ is a Cauchy sequence of numbers. A closed subspace of a Banach space is complete (@thm:cmpl-closed-subspace).
:::

::: lean thm:bsp-ellp-complete
:::

The space $\ell^p$ is $L^p$ of counting measure on $\mathbb{N}$, so @thm:bsp-ellp-complete is also a case of the Riesz-Fischer theorem (@thm:lsp-riesz-fischer). That theorem makes every $L^p(\mu)$ with $1 \le p \le \infty$ a Banach space, as N3, Chapter 13 promised. The space $c_{00}$ is not closed in $\ell^\infty$: its closure is $c_0$ (@exr:nsp-c0-closed).

## The completion

A normed space that is not complete sits densely in a Banach space, as $\mathbb{Q}$ sits in $\mathbb{R}$.

::: theorem thm:bsp-completion (The completion of a normed space)
Let $X$ be a normed space. There are a Banach space $\widehat{X}$ and a linear map $\iota \colon X \to \widehat{X}$ with $\lVert \iota x \rVert = \lVert x \rVert$ for all $x$ and with $\iota(X)$ dense in $\widehat{X}$. If $(Y, j)$ is a second such pair, there is exactly one linear bijection $\varphi \colon \widehat{X} \to Y$ with $\lVert \varphi z \rVert = \lVert z \rVert$ and $\varphi \circ \iota = j$.
:::

::: lean thm:bsp-completion
:::

The proof starts from the metric completion of @thm:cmpl-completion-exists, whose points are the classes of Cauchy sequences of $X$. Sums and multiples are taken term by term, as $(x_n) + (y_n) = (x_n + y_n)$, and the norm of the class of $(x_n)$ is $\lim \lVert x_n \rVert$. The work is to show that these operations do not depend on the choice in a class, and that the uniqueness map of @thm:cmpl-completion-exists is linear. @exr:bsp-completion-proof asks for the details.

If $X$ is a dense subspace of a Banach space $Y$, then $Y$ with the inclusion is a completion of $X$. For example, the polynomials $P$ with the sup norm on $[0, 1]$ are not complete (@exr:nsp-polynomials-incomplete). By the Weierstrass approximation theorem (@thm:weierstrass-approximation), $P$ is dense in the Banach space $C[0, 1]$, so the completion of $P$ is $C[0, 1]$. In the same way, the completion of $C[0, 1]$ with the norm $\lVert \cdot \rVert_1$ is $L^1[0, 1]$ (@prop:cmpl-l1-incomplete). Indeed, extend $f \in L^1[0, 1]$ by $0$ to $\mathbb{R}$, take a continuous $g$ with compact support close to it in $L^1(\mathbb{R})$ (@thm:lsp-dense), and restrict $g$ to $[0, 1]$.

::: example ex:bsp-c00-completion (The completion of $c_{00}$ in $\ell^1$)
Give the space $c_{00}$ of finite sequences the norm $\lVert \cdot \rVert_1$. Let $x^{(n)} = (1, \frac14, \frac19, \ldots, \frac1{n^2}, 0, 0, \ldots)$. For $m > n$,
$$ \lVert x^{(m)} - x^{(n)} \rVert_1 = \sum_{k = n + 1}^{m} \frac1{k^2} < \sum_{k = n + 1}^{\infty} \frac1{k (k - 1)} = \frac1n , $$
so $(x^{(n)})$ is a Cauchy sequence. In $\ell^1$ it converges to $x = (1/k^2)_k$, with $\lVert x - x^{(n)} \rVert_1 < 1/n$. Each term of $x$ is nonzero, so $x \notin c_{00}$, and the sequence has no limit in $c_{00}$. Each $y \in \ell^1$ is the limit of its truncations, since $\sum_{k > n} |y_k| \to 0$. So $c_{00}$ is dense in the Banach space $\ell^1$, and its completion is $\ell^1$.
:::

::: check chk:bsp-complete
1. Let $u_k(x) = x^k / k!$ on $[0, 1]$. Show that $\sum u_k$ converges absolutely in $C[0, 1]$, and give a bound for $\lVert e^x - s_n \rVert_\infty$.
2. Is $c_{00}$ with the norm $\lVert \cdot \rVert_2$ complete? What is its completion?
3. In the proof of @thm:bsp-ellp-complete, why do we let $L \to \infty$ before $K \to \infty$?
:::
