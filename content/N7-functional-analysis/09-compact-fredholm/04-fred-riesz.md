---
title: The Riesz theory
---

N3 proved Riesz's lemma: in each normed space $V$ with a closed subspace $W \ne V$ there are unit vectors at a distance at least $\theta$ from $W$, for each $0 < \theta < 1$ (@thm:nsp-riesz-lemma). Riesz used it in 1918 to study $z - T$ for a compact operator $T$ and a scalar $z \ne 0$. Since $z - T = z (I - T/z)$, and $T/z$ is compact, it is enough to treat $I - T$. In this section $X$ is a Banach space and $T \in B(X)$ is compact.

## The kernel and the range

::: theorem thm:fred-riesz (Riesz's theorem on compact perturbations of the identity)
Let $X$ be a Banach space, let $T \in B(X)$ be compact, and let $z \in \mathbb{K}$ with $z \ne 0$.

1. The kernel of $z - T$ has finite dimension.
2. The range of $z - T$ is closed.
3. For each $k \ge 1$, $(z - T)^k = z^k (I - T_k)$ with a compact operator $T_k$. So parts 1 and 2 also hold for $(z - T)^k$.
:::

::: proof
Take $z = 1$, and put $N = \ker(I - T)$.

1. On $N$ we have $T x = x$. So the closed unit ball of $N$ is equal to its image under $T$, and it is compact. By @cor:nsp-compact-ball, $N$ has finite dimension.
2. By @prop:hahn-finite-complemented, $X = N \oplus W$ for a closed subspace $W$. We claim that there is a $c > 0$ with $\lVert (I - T) w \rVert \ge c \lVert w \rVert$ for $w \in W$. If not, there are $w_n \in W$ with $\lVert w_n \rVert = 1$ and $(I - T) w_n \to 0$. A subsequence has $T w_{n_k} \to y$. Then $w_{n_k} = (I - T) w_{n_k} + T w_{n_k} \to y$. So $y \in W$, since $W$ is closed, and $\lVert y \rVert = 1$. Also $(I - T) y = \lim (I - T) w_{n_k} = 0$, so $y \in N \cap W = \{ 0 \}$, a contradiction. The range of $I - T$ is $(I - T)(W)$, since $I - T$ is $0$ on $N$. It is closed by @thm:bop-closed-range, applied to $I - T$ on the Banach space $W$.
3. By the binomial formula, $(I - T)^k = I - T_k$ with $T_k = - \sum_{j=1}^{k} \binom{k}{j} (-T)^j$. Each power $T^j$ is compact by @prop:fred-ideal, and so is $T_k$.
:::

::: lean thm:fred-riesz
:::

The theorem fails for $z = 0$. The operator $T$ itself can have a range that is not closed. For example, the range of $D$ on $\ell^2$ contains each finite sequence, so it is dense. It does not contain $(1, \frac12, \frac13, \ldots)$, since the only sequence that $D$ maps to it is $(1, 1, 1, \ldots) \notin \ell^2$.

## The chains of kernels and ranges

Put $N_k = \ker (I - T)^k$ and $R_k = \operatorname{ran} (I - T)^k$, with $N_0 = \{ 0 \}$ and $R_0 = X$. Then
$$ N_0 \subseteq N_1 \subseteq N_2 \subseteq \cdots , \qquad R_0 \supseteq R_1 \supseteq R_2 \supseteq \cdots . $$
For a matrix both chains stop, since the dimensions are bounded. For the right shift on $\ell^2$, $\operatorname{ran} S^k$ is the set of the $x$ with $x_1 = \dots = x_k = 0$, and the chain of ranges never stops. Compactness excludes this for $I - T$.

::: example ex:fred-chains-example (Chains that stop after three steps)
On $\ell^2$ let
$$ T x = \Big( x_1 + x_2, \ x_2 + x_3, \ x_3, \ \frac{x_4}{4}, \ \frac{x_5}{5}, \ \ldots \Big) . $$
$T$ is the sum of an operator of rank $3$ and a diagonal operator with entries that tend to $0$, so $T$ is compact. Then $(I - T) x = (-x_2, -x_3, 0, \frac34 x_4, \frac45 x_5, \ldots)$. On the first three coordinates, $I - T$ maps $e_3 \mapsto -e_2 \mapsto e_1 \mapsto 0$. On the other coordinates it is diagonal with the entries $1 - 1/n \ge \frac34$, and so invertible there. So $\dim N_k = k$ for $k \le 3$ and $\dim N_k = 3$ for $k \ge 3$. The range $R_k$ consists of the $x$ with $x_j = 0$ for $3 - k < j \le 3$, and it has codimension $\min(k, 3)$. @fig:fred-chains shows the two chains.
:::

::: figure fig:fred-chains {fig=n7-fred-chains width=0.95}
The chains of @ex:fred-chains-example. Left: $\dim N_k$ against $k$. Right: the codimension of $R_k$ against $k$. Both grow by $1$ at each step up to $k = 3$, and then stay constant.
:::

::: proposition prop:fred-chains (The chains stop)
Let $X$ be a Banach space and let $T \in B(X)$ be compact. There are integers $p, q \ge 0$ with $N_k = N_p$ for each $k \ge p$ and $R_k = R_q$ for each $k \ge q$.
:::

::: proof
If $N_k = N_{k+1}$ for some $k$, then $N_{k+1} = N_{k+2}$. Indeed, for $x \in N_{k+2}$ the vector $(I - T) x$ lies in $N_{k+1} = N_k$, so $x \in N_{k+1}$. So it is enough to show that $N_k = N_{k+1}$ for some $k$. Suppose not. Each $N_k$ is closed, and $N_k \ne N_{k+1}$. By @thm:nsp-riesz-lemma there are $x_k \in N_{k+1}$ with $\lVert x_k \rVert = 1$ and a distance at least $\frac12$ from $N_k$. For $j < k$,
$$ T x_k - T x_j = x_k - \big( (I - T) x_k + x_j - (I - T) x_j \big) . $$
The vector in parentheses lies in $N_k$: $(I - T) x_k \in N_k$, $x_j \in N_{j+1} \subseteq N_k$ and $(I - T) x_j \in N_j \subseteq N_k$. So $\lVert T x_k - T x_j \rVert \ge \frac12$, and $(T x_k)$ has no convergent subsequence. This contradicts the compactness of $T$.

For the ranges, $R_k = R_{k+1}$ gives $R_{k+1} = (I - T) R_k = (I - T) R_{k+1} = R_{k+2}$. Each $R_k$ is closed by @thm:fred-riesz. If $R_k \ne R_{k+1}$ for each $k$, take $x_k \in R_k$ with $\lVert x_k \rVert = 1$ and a distance at least $\frac12$ from $R_{k+1}$. For $j > k$ the same identity holds, and now the vector in parentheses lies in $R_{k+1}$. Again $\lVert T x_k - T x_j \rVert \ge \frac12$, a contradiction.
:::

::: lean prop:fred-chains
:::

The notes of N3 Chapter 7 announced the compact operators of Riesz. @thm:fred-riesz and @prop:fred-chains are the core of the **Riesz-Schauder theory**, and Section 9.5 adds Schauder's part, the adjoint. @exr:fred-riesz1918 shows that the two chains stop at the same index $p$, and that $X = N_p \oplus R_p$.

::: check chk:fred-riesz
1. Let $T = \frac12 I$ on an infinite-dimensional Banach space, and let $z = \frac12$. Find the kernel of $z - T$. Why does this not contradict @thm:fred-riesz?
2. In @ex:fred-chains-example, find a vector of $N_2$ that is not in $N_1$.
3. Let $T$ be compact with $T^2 = 0$. Find the operator $T_2$ of @thm:fred-riesz.
:::
