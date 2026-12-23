---
title: Matrices of low rank
---

The same method recovers a matrix from few numbers. Let $X$ be an $n_1 \times n_2$ matrix of rank $r$. For the matrices we use $\langle X, Y \rangle = \operatorname{tr}(X^{\mathsf T} Y)$ and the length $\lVert X \rVert_F$, so they are the vectors of $\mathbb{R}^{n_1 n_2}$. The measurements are $b_i = \langle A_i, X \rangle$ with $m$ independent matrices $A_i$ of independent $N(0, 1)$ entries. A matrix of rank $r$ has few nonzero singular values, so in place of $\lVert \cdot \rVert_1$ we take their sum. This is the nuclear norm
$$ \lVert X \rVert_* = \sum_k \sigma_k(X) = \max_{\lVert Y \rVert \le 1} \langle X, Y \rangle . $$ {#eq:aps-nuclear}

The maximum follows from the singular value decomposition $X = U \operatorname{diag}(\sigma_k) V^{\mathsf T}$. Here $U$ and $V$ have $r$ orthonormal columns, and $\langle X, Y \rangle = \sum_k \sigma_k \langle u_k, Y v_k \rangle \le \lVert Y \rVert \sum_k \sigma_k$, with equality for $Y = UV^{\mathsf T}$. So the nuclear norm is a norm. The matrices of rank $r$ depend on about $r(n_1 + n_2 - r)$ parameters. Three times this number is enough for the squared width.

::: proposition prop:aps-low-rank (Width for matrices of low rank) {lean="none: not in Mathlib"}
Let $X$ be an $n_1 \times n_2$ matrix of rank $r \ge 1$, and let $T$ be the set of the matrices $H$ with $\lVert H \rVert_F = 1$ in the closure of the descent cone of $\lVert \cdot \rVert_*$ at $X$. Then
$$ w(T)^2 \le 3 r ( n_1 + n_2 - r ) . $$ {#eq:aps-low-rank}
So for $t \ge 0$ and $m \ge \big( \sqrt{3r(n_1 + n_2 - r)} + t \big)^2 + 1$ the matrix $X$ is the only solution of the least nuclear norm with a probability of at least $1 - e^{-t^2/2}$.
:::

The descent cone is not closed, for example at $X = \operatorname{diag}(1, 0)$, but the closure is what @thm:aps-escape-recovery needs. This theorem gives the second part. For $r = 0$ the descent cone is $\{0\}$, and $X = 0$ is recovered by every $A$. The proof of @eq:aps-low-rank is @exr:aps-low-rank. As for sparse vectors, one looks for a matrix $Z$ near $G$ with $\langle Z, H \rangle \le 0$ for all $H \in T$. The multiples $\tau (UV^{\mathsf T} + W)$ with $\tau \ge 0$, $\lVert W \rVert \le 1$, $U^{\mathsf T} W = 0$ and $WV = 0$ have this property.

::: example ex:aps-rank-one (A table of rank one)
Let $n_1 = n_2 = 100$ and $r = 1$. The table has $10{,}000$ entries. The bound is $3 \cdot 199 = 597$, and for $t = 3$ the number $m = 754$ is enough with a probability of more than $0.988$. In @sec:mci-uses the data are single entries of a table. That problem needs a condition on $X$, since most entries say nothing about a table with one large entry. Gaussian measurements treat all matrices of one rank alike.
:::

The escape theorem says how many measurements are enough. For Gaussian matrices nearly as many are necessary. The right number has a square inside the mean.

::: definition def:aps-statistical-dimension (Statistical dimension) {lean="none: not in Mathlib"}
Let $D \subseteq \mathbb{R}^n$ be a closed convex cone, and let $\Pi_D y$ be the point of $D$ nearest to $y$. The **statistical dimension** of $D$ is $\operatorname{sd}(D) = \mathbb{E} \lvert \Pi_D g \rvert^2$.
:::

For a linear subspace this is the dimension. If $T$ is the set of the unit vectors in $D$ and $T \ne \emptyset$, then $w(T)^2 \le \operatorname{sd}(D) \le w(T)^2 + 1$ [@amelunxen2014]. The proof of @eq:aps-width-tau bounds the statistical dimension too, because $\lvert \Pi_D g \rvert \le \lvert g - z \rvert$ for each $z$ with $\langle z, h \rangle \le 0$ on $D$. For sparse vectors the least bound over $\tau$ is at most $2\sqrt{n/s}$ too large, by the same paper.

::: theorem thm:aps-sharp (The sharp change) {lean="none: not in Mathlib"}
Let $f$ be a norm on $\mathbb{R}^n$, $x \in \mathbb{R}^n$, and let $A$ be an $m \times n$ matrix with independent $N(0, 1)$ entries. Let $\operatorname{sd}$ be the statistical dimension of the closure of $D_x$. For $0 < q < 1$ put $u = \sqrt{8 \log(4/q)} \, \sqrt n$.

1. If $m \le \operatorname{sd} - u$, then $x$ is recovered with a probability of at most $q$.
2. If $m \ge \operatorname{sd} + u$, then $x$ is recovered with a probability of at least $1 - q$.
:::

We state this theorem of Amelunxen, Lotz, McCoy and Tropp without a proof [@amelunxen2014]. It uses the geometry of cones and not only the width. The change from failure to success takes place in an interval of a length of at most the order $\sqrt n$. In @fig:aps-low-rank it is seen for two ranks.

::: figure fig:aps-low-rank {fig=p8-aps-low-rank width=0.8}
The share of $40$ random $12 \times 12$ matrices that are recovered from $m$ Gaussian measurements by the least nuclear norm, for the rank $1$ (solid) and the rank $2$ (dashed). The vertical segments are at $r(24 - r)$, the numbers of parameters $23$ and $44$. The bounds @eq:aps-low-rank are $69$ and $132$. The horizontal axis starts at $10$, and a run has at most $1{,}000$ steps. A matrix counts as recovered if the last point has a distance of at most $0.001 \lVert X \rVert_F$ from $X$. After three shares of $1$ in a row the share $1$ is drawn without a run.
:::

::: check chk:aps-low-rank
1. Compute $\lVert X \rVert_*$, $\lVert X \rVert_F$ and $\lVert X \rVert$ for $X = I_n$.
2. What is the statistical dimension of a half-line in $\mathbb{R}^n$?
3. Is @eq:aps-low-rank useful for $n_1 = n_2 = r$?
:::
