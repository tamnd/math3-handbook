---
title: Dual spaces
---

A bounded linear functional on $X$ is a bounded linear map from $X$ to $\mathbb{R}$. Linear algebra already has a dual space $W^*$, made of all the linear functionals on a vector space $W$ (@def:dual-space). On a normed space we keep only the bounded ones.

::: definition def:bop-dual (Dual of a normed space)
Let $X$ be a normed space. The **dual of a normed space** $X$ is the space $X^* = B(X, \mathbb{R})$ of the bounded linear functionals on $X$. The **norm of a functional** $f \in X^*$ is its operator norm
$$ \lVert f \rVert = \sup \{ |f(x)| : x \in X, \ \lVert x \rVert \le 1 \} . $$
:::

::: lean def:bop-dual
:::

In finite dimension each linear functional is bounded, so $X^*$ is the dual space of A2 with a norm. In infinite dimension the two spaces differ. On $c_{00}$ with the sup norm, the functional $f(x) = \sum_k k \, x_k$ is linear, since each sum is finite. It is not bounded, since $f(e_k) = k$ while $\lVert e_k \rVert_\infty = 1$. A Hamel basis gives such a functional on each normed space of infinite dimension (@exr:bop-unbounded-functional).

::: proposition prop:bop-dual-complete (The dual is complete)
For each normed space $X$, the dual $X^*$ with the norm of a functional is a Banach space.
:::

::: proof
The space $\mathbb{R}$ is complete, so this is part 1 of @thm:bop-complete with $Y = \mathbb{R}$.
:::

::: lean prop:bop-dual-complete
:::

The space $X$ need not be complete. For example, $c_{00}$ with the sup norm is not complete, but its dual is a Banach space. Below we find that this dual is $\ell^1$.

## The dual of $c_0$

Each $a \in \ell^1$ gives a functional $\varphi_a(x) = \sum_k a_k x_k$ on $c_0$, and N3 proved that each functional on $c_0$ has this form, with $\lVert \varphi_a \rVert = \lVert a \rVert_1$ (@exr:nsp-dual-c0). So $a \mapsto \varphi_a$ is a linear bijection of $\ell^1$ onto $c_0^*$ that keeps norms. Section 3.7 calls such a map an isometric isomorphism. In this sense $c_0^* = \ell^1$.

The norm of $\varphi_a$ is a supremum that need not be attained. The sequence $x$ of the signs of $a_1, \dots, a_n$, followed by zeros, has $\lVert x \rVert_\infty = 1$ and $\varphi_a(x) = \sum_{k \le n} |a_k|$. As $n \to \infty$, these values tend to $\lVert a \rVert_1$. The sequence of the signs of all the $a_k$ would give $\lVert a \rVert_1$ at once, but it is not in $c_0$ when infinitely many $a_k \ne 0$.

::: example ex:bop-dual-c0 (A functional on $c_0$)
Let $a_k = (-1)^{k+1}/k^2$. Then $\lVert \varphi_a \rVert = \sum_k 1/k^2 = \pi^2/6 \approx 1.645$. The sign sequences $x^{(n)} = (1, -1, 1, \dots, \pm 1, 0, 0, \ldots)$ give $\varphi_a(x^{(n)}) = \sum_{k \le n} 1/k^2$, which tends to $\pi^2/6$. @fig:bop-dual-c0 shows $a$ and $x^{(6)}$.
:::

::: figure fig:bop-dual-c0 {fig=n7-bop-dual-c0 width=0.8}
The sequence $a_k = (-1)^{k+1}/k^2$ of $\ell^1$ as bars, and the sign sequence $x^{(6)}$ of $c_0$, which is $\pm 1$ for $k \le 6$ and $0$ after. The sum $\sum a_k x^{(6)}_k = \sum_{k \le 6} 1/k^2 \approx 1.491$ is close to $\lVert a \rVert_1 = \pi^2/6$.
:::

Since $c_{00}$ is dense in $c_0$, each bounded functional on $c_{00}$ has exactly one bounded extension to $c_0$, with the same norm. So $c_{00}^*$ is also $\ell^1$.

## The duals of $\ell^1$ and $\ell^p$

For the other spaces $\ell^p$ the pairing is the same, $\varphi_b(x) = \sum_k b_k x_k$. Each time, the functional is determined by its values $b_k = \varphi(e_k)$, and the work is to find the norm of $b$ from the norm of $\varphi$.

::: theorem thm:bop-dual-ell1 (The dual of $\ell^1$)
The map $b \mapsto \varphi_b$ is a linear bijection of $\ell^\infty$ onto $(\ell^1)^*$, and $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$.
:::

::: proof
For $b \in \ell^\infty$ and $x \in \ell^1$, $|\varphi_b(x)| \le \sum_k |b_k| |x_k| \le \lVert b \rVert_\infty \lVert x \rVert_1$. So $\varphi_b \in (\ell^1)^*$ with $\lVert \varphi_b \rVert \le \lVert b \rVert_\infty$. Also $\varphi_b(e_k) = b_k$ and $\lVert e_k \rVert_1 = 1$, so $\lVert \varphi_b \rVert \ge |b_k|$ for each $k$. So $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$, and the map is one to one.

Let $\varphi \in (\ell^1)^*$, and let $b_k = \varphi(e_k)$. Then $|b_k| \le \lVert \varphi \rVert$, so $b \in \ell^\infty$. The functionals $\varphi$ and $\varphi_b$ agree on each $e_k$, so on $c_{00}$. The space $c_{00}$ is dense in $\ell^1$, since the tails of a summable series tend to $0$. Two bounded functionals that agree on a dense set agree everywhere, so $\varphi = \varphi_b$.
:::

::: lean thm:bop-dual-ell1
:::

::: theorem thm:bop-dual-ellp (The dual of $\ell^p$)
Let $1 < p < \infty$, and let $q$ satisfy $1/p + 1/q = 1$. The map $b \mapsto \varphi_b$ is a linear bijection of $\ell^q$ onto $(\ell^p)^*$, and $\lVert \varphi_b \rVert = \lVert b \rVert_q$.
:::

::: proof
For $b \in \ell^q$ and $x \in \ell^p$, Hölder's inequality for sums (@thm:lsp-holder with counting measure) gives $|\varphi_b(x)| \le \lVert b \rVert_q \lVert x \rVert_p$. So $\varphi_b \in (\ell^p)^*$ and $\lVert \varphi_b \rVert \le \lVert b \rVert_q$.

Let $\varphi \in (\ell^p)^*$, and let $b_k = \varphi(e_k)$. Fix $N$, and let $x_k = \operatorname{sgn}(b_k) |b_k|^{q-1}$ for $k \le N$ and $x_k = 0$ for $k > N$. Then $(q - 1) p = q$, so
$$ \varphi(x) = \sum_{k \le N} |b_k|^q = s_N , \qquad \lVert x \rVert_p = \Big( \sum_{k \le N} |b_k|^{(q-1) p} \Big)^{1/p} = s_N^{1/p} . $$
The bound $\varphi(x) \le \lVert \varphi \rVert \, \lVert x \rVert_p$ gives $s_N \le \lVert \varphi \rVert s_N^{1/p}$. If $s_N > 0$, divide by $s_N^{1/p}$ to get $s_N^{1/q} \le \lVert \varphi \rVert$. Let $N \to \infty$: $b \in \ell^q$ and $\lVert b \rVert_q \le \lVert \varphi \rVert$. As in the proof of @thm:bop-dual-ell1, $\varphi$ and $\varphi_b$ agree on $c_{00}$, which is dense in $\ell^p$ for $p < \infty$. So $\varphi = \varphi_b$.

For $\varphi = \varphi_b$ with any $b \in \ell^q$ this gives $\lVert b \rVert_q \le \lVert \varphi_b \rVert$. With the first paragraph, $\lVert \varphi_b \rVert = \lVert b \rVert_q$, so the map is one to one.
:::

::: lean thm:bop-dual-ellp
:::

The test vector $x$ in the proof is the case of equality in Hölder's inequality. For $p = 2$ it is $b$ itself, and the theorem says that each functional on $\ell^2$ is $x \mapsto \langle x, b \rangle$. This is the Riesz-Fréchet theorem for $\ell^2$ (@thm:hilb-riesz-frechet), and N6 proved it for $L^2(\mu)$ (@prop:lsp-l2-functional).

::: example ex:bop-harmonic-functional (One sequence, three norms)
Let $b_k = 1/k$, and let $\varphi(x) = \sum_k x_k/k$. On $\ell^2$, $\lVert \varphi \rVert = \lVert b \rVert_2 = (\sum_k 1/k^2)^{1/2} = \pi/\sqrt6 \approx 1.283$, attained at $x = b$. On $\ell^1$, $\lVert \varphi \rVert = \lVert b \rVert_\infty = 1$, attained at $e_1$. On $c_0$ the sum does not define a bounded functional, since $b \notin \ell^1$. For $x_k = 1/\log(k + 1)$ in $c_0$ the series diverges.
:::

The space $\ell^\infty$ is not on the list. Its dual contains $\ell^1$ through the same pairing, but it is larger. Chapter 4 builds a functional on $\ell^\infty$ that extends the limit on $c$, and it is not of the form $\varphi_b$. For the spaces $L^p(\mu)$, the dual of $L^p$ is $L^q$ for $1 \le p < \infty$ and a $\sigma$-finite $\mu$. The proof uses the Radon-Nikodym theorem of N6, and Chapter 6 gives it.

::: check chk:bop-dual
1. Find the norm of $x \mapsto x_1 - 2 x_2 + 3 x_3$ on $\ell^1$, on $\ell^2$ and on $c_0$.
2. Let $\varphi(x) = \sum_k 2^{-k} x_k$. Find $\lVert \varphi \rVert$ on $\ell^1$, on $\ell^2$ and on $c_0$. Which of the three norms are attained?
3. In the proof of @thm:bop-dual-ellp, where do we use $p < \infty$?
:::
