---
title: A lower bound for sample spaces
---

The polynomial space of @thm:drnd-polynomial-space has $p^k$ points, about $n^k$ for $n$ variables. Can a $k$-wise independent space be much smaller? Linear algebra gives a limit. The argument is due to Alon, Babai and Itai [@alonbabaiitai1986].

## The bound

::: theorem thm:drnd-sample-lower (Size of a k-wise independent space)
Let $k, n \ge 1$, and let $X_1, \dots, X_n$ be $k$-wise independent random variables on a finite probability space. Suppose that no $X_j$ is constant on the set $\Omega'$ of points of positive probability. Then
$$ \lvert \Omega' \rvert \ge \sum_{i=0}^{\lfloor k/2 \rfloor} \binom{n}{i} . $$ {#eq:drnd-sample-lower}
:::

::: proof
Let $V$ be the vector space of real functions on $\Omega'$, with the inner product $\langle f, g \rangle = \mathbb{E}[fg] = \sum_{\omega \in \Omega'} \mathbb{P}(\{\omega\}) f(\omega) g(\omega)$. Each weight $\mathbb{P}(\{\omega\})$ is positive, so $\langle f, f \rangle > 0$ for $f \ne 0$, and this is an inner product (@def:inner-product). The $\lvert \Omega' \rvert$ functions that are 1 at one point and 0 elsewhere span $V$. By @thm:exchange, a linearly independent family in $V$ has at most $\lvert \Omega' \rvert$ members.

For each $j$, $X_j$ takes two different values on $\Omega'$, both with positive probability. So its variance $\sigma_j^2$ is positive. Let $\mu_j = \mathbb{E} X_j$ and $W_j = (X_j - \mu_j)/\sigma_j$. Then $\mathbb{E} W_j = 0$ and $\mathbb{E} W_j^2 = 1$. For $S \subseteq [n]$ with $\lvert S \rvert \le \lfloor k/2 \rfloor$, let $W_S = \prod_{j \in S} W_j$, with $W_\emptyset = 1$.

Take two such sets $S$ and $T$. Then
$$ W_S W_T = \prod_{j \in S \triangle T} W_j \prod_{j \in S \cap T} W_j^2 , $$
where $S \triangle T$ is the set of indices in exactly one of $S$ and $T$. The variables $X_j$ for $j \in S \cup T$ are at most $k$, so they are independent. Each factor is a function of a different one of them, so the factors are independent (@prop:jd-functions-independent). By @thm:expectation-product-independent, used once for each factor, the mean of the product is the product of the means. Each $W_j$ has mean 0 and each $W_j^2$ has mean 1. So $\langle W_S, W_T \rangle = 1$ if $S = T$ and 0 if not.

Thus the functions $W_S$ form an orthonormal family. By @thm:orthogonal-independent they are linearly independent. There is one for each set of at most $\lfloor k/2 \rfloor$ indices, and the count of these sets is the right side of @eq:drnd-sample-lower.
:::

For fixed $k$ and large $n$, the bound is about $n^{\lfloor k/2 \rfloor} / \lfloor k/2 \rfloor !$. A search over a $k$-wise independent space therefore takes time that grows like a power of $n$ whose exponent grows with $k$. Small sample spaces are useful for small $k$ only. For $k = n$, full independence, the bound is at least $2^{n-1}$, since the binomial coefficients with $i \le n/2$ make up at least half of the sum $2^n$.

## How close are the constructions?

For $k = 2$ the bound is $n + 1$. The space of @prop:drnd-pairwise-bits has $n = 2^b - 1$ bits on $2^b = n + 1$ points, so the bound is exact in this case. For larger $k$ the polynomial space is far from the bound: it has $p^k$ points with $p \ge n$, while the bound is of order $n^{\lfloor k/2 \rfloor}$. Alon, Babai and Itai built $k$-wise independent uniform bits on a number of points of order $n^{\lfloor k/2 \rfloor}$, with codes over the field of two elements [@alonbabaiitai1986]. So the exponent $\lfloor k/2 \rfloor$ is the right one.

::: figure fig:drnd-lower {fig=d4-drnd-lower width=1}
Sizes of 4-wise independent sample spaces for $n$ variables, $5 \le n \le 100$, on a logarithmic scale. The lower bound $1 + n + \binom{n}{2}$ of @thm:drnd-sample-lower, against the size $p^4$ of the polynomial space with the least prime $p \ge n$. At $n = 100$ the bound is $5051$ and the space has $101^4 = 104060401$ points.
:::

@fig:drnd-lower shows the gap for $k = 4$. The bound grows like $n^2$ and the polynomial space like $n^4$. The theorem holds for all random variables, not only for bits. Also it needs no condition on the distributions of the $X_j$ other than that they are not constant.

::: check chk:drnd-lower
1. What does @thm:drnd-sample-lower give for $n = 7$ and $k = 3$? How many points does the space of @prop:drnd-pairwise-bits for $b = 3$ have?
2. Where does the proof use that the $X_j$ are not constant?
3. Why does the proof use products over sets of at most $k/2$ indices, and not $k$?
:::
