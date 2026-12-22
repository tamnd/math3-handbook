---
title: Sparse vectors and best approximation
---

A tone needs one term in the Fourier basis and all terms in the basis of the samples. For a click it is the other way around. In both cases the signal has a basis in which most of its coefficients are $0$.

::: definition def:sprs-sparse (Sparse vector, best approximation)
Let $x \in \mathbb{K}^N$. Its support is $\operatorname{supp} x = \{ j : x_j \ne 0 \}$, and $\lVert x \rVert_0$ is the number of elements of the support. The vector $x$ is a **sparse vector** with at most $k$ nonzero entries, or **k-sparse**, if $\lVert x \rVert_0 \le k$. A **best k-term approximation** of $x$ is a $k$-sparse vector $z$ with the smallest error $\lVert x - z \rVert$. This error is
$$ \sigma_k(x) = \min \{ \lVert x - z \rVert : \lVert z \rVert_0 \le k \} . $$ {#eq:sprs-sigma}
For the error in the 1-norm we write $\sigma_k(x)_1 = \min \{ \lVert x - z \rVert_1 : \lVert z \rVert_0 \le k \}$.
:::

The number $\lVert x \rVert_0$ is not a norm, although it is written like one: $\lVert 2x \rVert_0 = \lVert x \rVert_0$. It does satisfy $\lVert x + z \rVert_0 \le \lVert x \rVert_0 + \lVert z \rVert_0$, and we use this often.

To find a best approximation, choose the set $S$ of its support first. The best $z$ with support in $S$ has $z_j = x_j$ for $j \in S$, and the squared error is $\sum_{j \notin S} |x_j|^2$. So we keep the $k$ entries of largest size and set the others to $0$. When two entries have the same size, there can be more than one best approximation. The same set is best for the 1-norm.

Let $f = \sum_j x_j g_j$ with an orthonormal basis $g_1, \dots, g_N$. By Parseval's identity (@thm:hilb-parseval) the error of a sum with $k$ terms is the error of its coefficients. So $\sigma_k(x)$ also says how well $k$ terms of the basis approximate the signal $f$. The index set depends on $f$. This is different from a filter, which keeps the same frequencies for each signal.

## A bound from the 1-norm

The error is small when the entries decay. The sum of the sizes measures this decay.

::: theorem thm:sprs-stechkin (Stechkin's bound)
Let $x \in \mathbb{K}^N$ and $1 \le k \le N$. Then
$$ \sigma_k(x) \le \frac{\lVert x \rVert_1}{2 \sqrt k} . $$ {#eq:sprs-stechkin}
:::

::: proof
Order the sizes of the entries: $c_1 \ge c_2 \ge \dots \ge c_N \ge 0$. Let $\alpha = \sum_{j \le k} c_j$ and $\beta = \sum_{j > k} c_j$, so $\alpha + \beta = \lVert x \rVert_1$. For $j > k$ the number $c_j$ is at most each of $c_1, \dots, c_k$, and so at most their mean $\frac\alpha k$. Therefore
$$ \sigma_k(x)^2 = \sum_{j > k} c_j^2 \le \frac\alpha k \sum_{j > k} c_j = \frac{\alpha\beta}{k} \le \frac{(\alpha + \beta)^2}{4k} . $$
The last step is $4\alpha\beta \le (\alpha + \beta)^2$, which holds because $(\alpha - \beta)^2 \ge 0$.
:::

The constant $\frac12$ cannot be made smaller, by @exr:sprs-equality. Note what the bound does not contain: the length $N$. A long vector with a small 1-norm is close to a vector with few entries.

::: example ex:sprs-harmonic (The entries 1/j)
Let $x_j = \frac1j$ for $j = 1, \dots, 1000$, and $k = 10$. The best approximation keeps $1, \frac12, \dots, \frac1{10}$. Its error is $\big( \sum_{j=11}^{1000} j^{-2} \big)^{1/2} = 0.30687$. The 1-norm is $7.48547$, so the bound is $\frac{7.48547}{2\sqrt{10}} = 1.18356$. For $k = 100$ the error is $0.09461$ and the bound $0.37427$. Both fall about like $k^{-1/2}$ (@fig:sprs-stechkin).
:::

::: figure fig:sprs-stechkin {fig=c6-sprs-stechkin width=0.62}
The error of the best approximation of $(1, \frac12, \dots, \frac1{1000})$ with $k$ terms, and the bound of @thm:sprs-stechkin. Both axes are logarithmic. The dots mark $k = 10$.
:::

If we know the rate of decay, we get the rate of the error. Let the sizes in falling order satisfy $c_j \le C j^{-s}$ with $s > \frac12$. Comparing the sum with an integral gives
$$ \sigma_k(x)^2 \le C^2 \sum_{j > k} j^{-2s} \le C^2 \int_k^\infty t^{-2s} \, dt = \frac{C^2}{2s - 1} \, k^{1 - 2s} . $$ {#eq:sprs-decay}
So $\sigma_k(x) \le C (2s - 1)^{-1/2} k^{1/2 - s}$. This holds for infinite sequences too. The next section finds such rates for functions with jumps.

::: check chk:sprs-opening
1. What are $\lVert x \rVert_0$ and $\sigma_1(x)$ for $x = (0, 3, 0, -4)$?
2. Why does $\sigma_k(x)$ not change when we permute the entries of $x$?
3. Let $\lVert x \rVert_1 = 6$. How many terms are enough for an error of at most $0.5$, by @thm:sprs-stechkin?
:::
