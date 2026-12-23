---
title: All sparse vectors at once
---

A camera or a scanner has one matrix $A$ for all signals. Then we need a matrix that recovers every sparse vector, also one that is chosen after $A$. A condition for this is that $A$ almost keeps the length of all sparse vectors. The entries need not be Gaussian.

::: theorem thm:aps-isometry (Restricted isometry of random matrices) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $A$ be an $m \times n$ matrix with independent entries of mean $0$ and variance $1$, with $\psi_2$ norms of at most $K$. Let $1 \le s \le n$ and $0 < \delta \le 1$. There are universal constants $c, C > 0$ such that for
$$ m \ge C K^4 \delta^{-2} s \log \frac{en}s $$ {#eq:aps-isometry-m}
the inequalities
$$ (1 - \delta) \lvert x \rvert \le \frac1{\sqrt m} \lvert Ax \rvert \le (1 + \delta) \lvert x \rvert \qquad \text{for all } s\text{-sparse } x \in \mathbb{R}^n $$ {#eq:aps-isometry}
hold with a probability of at least $1 - 2e^{-c \delta^2 m/K^4}$.
:::

::: proof
Let $J$ be a set of $s$ coordinates and $A_J$ the matrix of the columns of $A$ with an index in $J$. The rows of $A_J$ are independent and isotropic in $\mathbb{R}^s$. By the proof of @prop:rvd-product their $\psi_2$ norms are at most $\frac{4}{\sqrt3} K$. So @cor:rmn-isometry for $A_J$ needs
$$ m \ge 144 \Big( \frac{4K}{\sqrt3} \Big)^4 \frac{(\sqrt s + t)^2}{\delta^2} = \frac{4096 K^4 (\sqrt s + t)^2}{\delta^2} . $$
Put $t^2 = \delta^2 m/(16384 K^4)$, and let $C = 32768$ in @eq:aps-isometry-m. Then $t^2 \ge 2s \log(en/s) \ge 2s$. By $(\sqrt s + t)^2 \le 2s + 2t^2 \le 3t^2$ the condition on $m$ holds. So @eq:aps-isometry fails for some $x$ with a support in $J$ with a probability of at most $2e^{-t^2}$.

There are $\binom ns \le (en/s)^s$ sets $J$ (@exr:gcp-sparse), and each $s$-sparse vector has its support in one of them. By the union bound the probability of a failure is at most $2 \exp( s \log(en/s) - t^2 ) \le 2 e^{-t^2/2}$. This is the claim with $c = 1/32768$.
:::

The union bound over the supports costs the exponent $s \log(en/s)$. With no restriction on the support the exponent is of the order $n$, the cost of a net on the whole sphere. In @fig:aps-isometry the extreme values over all supports are farther from $1$ for larger $s$. For the full matrix with $m \le n$ the least one would be $0$ or near $0$.

::: figure fig:aps-isometry {fig=p8-aps-isometry width=0.75}
The largest and the smallest singular value of $\frac1{\sqrt m} A_J$ over all sets $J$ of $s$ columns, against $m$, for one Gaussian matrix with $n = 40$ columns, of which the first $m$ rows are used. Solid: $s = 1$. Dashed: $s = 2$. Dotted: $s = 3$. The horizontal axis starts at $20$, and the dotted horizontal line has the height $1$.
:::

The isometry gives recovery by an argument with blocks of coordinates. No probability is in this step.

::: theorem thm:aps-isometry-recovery (Isometry gives recovery) {lean="none: not in Mathlib"}
Let $A$ satisfy @eq:aps-isometry with $\delta \le \frac16$ for all vectors with at most $3s$ nonzero coordinates. Then every $s$-sparse vector $x \in \mathbb{R}^n$ is the only solution of @eq:aps-program with $b = Ax$.
:::

::: proof
Let $x$ be $s$-sparse. By @prop:aps-kernel we must show that $h \in \ker A \cap D_x$ is $0$. If $n \le 3s$, then $0 = \lvert Ah \rvert \ge \sqrt m (1 - \delta) \lvert h \rvert$. Now let $n > 3s$.

*Blocks.* Let $J$ be a set of $s$ coordinates that contains the support of $x$. For a set $I$ let $h_I$ be the vector with the coordinates of $h$ in $I$ and $0$ elsewhere. By @eq:aps-cone-l1
$$ \sum_{j \notin J} \lvert h_j \rvert \le \sum_{j \in J} \lvert h_j \rvert , \qquad \text{that is,} \quad \lVert h_{J^c} \rVert_1 \le \lVert h_J \rVert_1 . $$ {#eq:aps-null-space}
Sort the coordinates outside $J$ by falling $\lvert h_j \rvert$. Let $J_1$ be the first $2s$ of them, $J_2$ the next $2s$, and so on. The last block can be smaller. Let $I = J \cup J_1$, a set of $3s$ coordinates.

*The rest is small.* For $k \ge 2$ each $\lvert h_j \rvert$ with $j \in J_k$ is at most the mean of the $2s$ numbers of $J_{k-1}$. So $\lvert h_{J_k} \rvert \le \sqrt{2s} \cdot \frac1{2s} \lVert h_{J_{k-1}} \rVert_1$, and by @eq:aps-null-space
$$ \sum_{k \ge 2} \lvert h_{J_k} \rvert \le \frac1{\sqrt{2s}} \lVert h_{J^c} \rVert_1 \le \frac1{\sqrt{2s}} \lVert h_J \rVert_1 \le \frac1{\sqrt2} \lvert h_J \rvert \le \frac1{\sqrt2} \lvert h_I \rvert . $$

*Conclusion.* All these vectors are $3s$-sparse, so
$$ 0 = \frac1{\sqrt m} \lvert Ah \rvert \ge (1 - \delta) \lvert h_I \rvert - (1 + \delta) \sum_{k \ge 2} \lvert h_{J_k} \rvert \ge \Big( 1 - \delta - \frac{1 + \delta}{\sqrt2} \Big) \lvert h_I \rvert . $$
For $\delta \le \frac16$ the last factor is at least $0.008$, so $h_I = 0$. The largest $\lvert h_j \rvert$ outside $J$ are in $J_1$ and vanish, and $h = 0$.
:::

The proof works for each $\delta < 3 - 2\sqrt2 = 0.171\ldots$, and other proofs allow larger numbers. Together, if $3s \le n$ and $m \ge C K^4 s \log(en/s)$, then with a probability of at least $1 - 2e^{-cm/K^4}$ one matrix recovers all $s$-sparse vectors. The order of $m$ is the one of @lem:aps-descent-width for one vector. C6 defines the best $\delta$ of a matrix, the restricted isometry constant, and uses it for given matrices.

::: example ex:aps-uniform-cost (The constants)
For a Gaussian matrix @exr:aps-supports replaces $C$ by a small number. Still, for $n = 1{,}000$, $s = 10$ and $\delta = \frac16$ with $30$ coordinates its condition needs more than $17{,}000$ rows, which is more than $n$. The theorem of the last section needs $176$. The isometry is a statement about the order of $m$, for large $n$ and small $s/n$.
:::

::: check chk:aps-isometry
1. Why must $s$-sparse vectors be recovered with the isometry for more than $s$ coordinates?
2. Where does the proof of @thm:aps-isometry use that the entries of one row are independent?
3. Let $m < 2s \le n$. Can @eq:aps-isometry hold with $\delta < 1$ for all $2s$-sparse vectors?
:::
