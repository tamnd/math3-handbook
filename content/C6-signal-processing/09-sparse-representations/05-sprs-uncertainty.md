---
title: Uncertainty for two bases
---

The spikes and the sinusoids are two orthonormal bases of $\mathbb{C}^m$. The Donoho-Stark inequality (@thm:uncp-donoho-stark) says that no nonzero vector is sparse in both. The proof uses one fact about the two bases: each product of a spike and a sinusoid is small. So it works for any two bases with a small coherence.

Let $u_1, \dots, u_m$ and $v_1, \dots, v_m$ be orthonormal bases of $\mathbb{K}^m$, and let $(U \ V)$ be the dictionary of all $2m$ vectors. Its coherence is $\mu = \max_{i,j} |\langle u_i, v_j \rangle|$. Since $\sum_j |\langle u_i, v_j \rangle|^2 = \lVert u_i \rVert^2 = 1$, one of the $m$ terms is at least $\frac1m$. So
$$ \frac{1}{\sqrt m} \le \mu \le 1 . $$ {#eq:sprs-two-bases-mu}

::: theorem thm:sprs-uncertainty (Uncertainty for two bases) {lean="none: the uncertainty principle for two bases needs a Cauchy-Schwarz bound on the coefficients in both bases with the coherence, which has no short proof from Mathlib"}
Let $y \in \mathbb{K}^m$, $y \ne 0$, have $p$ nonzero coefficients in the basis $(u_i)$ and $q$ nonzero coefficients in the basis $(v_j)$. Then
$$ p \, q \ge \frac{1}{\mu^2} \quad \text{and} \quad p + q \ge \frac2\mu . $$ {#eq:sprs-uncertainty}
Consequently $\operatorname{spark}(U \ V) \ge \frac2\mu$, and a representation with fewer than $\frac1\mu$ nonzero entries is the only sparsest one.
:::

::: proof
Let $\alpha_i = \langle u_i, y \rangle$ and $\beta_j = \langle v_j, y \rangle$, so $y = \sum_j \beta_j v_j$. For each $i$, the Cauchy-Schwarz inequality on the $q$ nonzero terms gives
$$ |\alpha_i| = \Big| \sum_j \beta_j \langle u_i, v_j \rangle \Big| \le \mu \sum_j |\beta_j| \le \mu \sqrt q \, \Big( \sum_j |\beta_j|^2 \Big)^{1/2} = \mu \sqrt q \, \lVert y \rVert . $$ {#eq:sprs-uncertainty-step}
We add the squares over the $p$ indices with $\alpha_i \ne 0$. The result is $\lVert y \rVert^2 \le p \, \mu^2 q \, \lVert y \rVert^2$, so $pq \ge \mu^{-2}$. The bound for $p + q$ follows from it (@exr:sprs-sum).

Now let $(\alpha, \beta) \ne 0$ be in the null space of $(U \ V)$, so $U\alpha = -V\beta$. Call this vector $y$. If $y = 0$, then $\alpha = 0$ and $\beta = 0$, because the columns of $U$ and of $V$ are independent. So $y \ne 0$, and $\lVert \alpha \rVert_0 + \lVert \beta \rVert_0 \ge \frac2\mu$ by @eq:sprs-uncertainty. This is the bound for the spark, and part 1 of @thm:sprs-uniqueness gives the last claim.
:::

For a general dictionary @thm:sprs-uniqueness gives uniqueness below $\frac12(1 + \frac1\mu)$. For two bases the limit is about twice as large: with the spikes and cosines in $\mathbb{R}^{64}$, $\frac1\mu = 5.66$ allows $5$ nonzero entries instead of $3$.

::: example ex:sprs-comb (A comb is sparse twice)
Take the spikes and the sinusoids $w_k(n) = \frac{1}{\sqrt m} e^{2\pi i kn/m}$ in $\mathbb{C}^m$. All products $\langle e_n, w_k \rangle$ have the size $\frac{1}{\sqrt m}$, so $\mu = \frac{1}{\sqrt m}$, the smallest value that @eq:sprs-two-bases-mu allows. Then @eq:sprs-uncertainty says $pq \ge m$, which is the Donoho-Stark inequality again.

Let $m = 64$, and let $y$ be the comb with $y(n) = \frac{1}{\sqrt 8}$ at the $8$ multiples of $8$ and $0$ elsewhere. Its coefficients are
$$ \langle w_k, y \rangle = \frac{1}{8 \sqrt8} \sum_{l=0}^{7} e^{-2\pi i kl/8} , $$
which is $\frac{1}{\sqrt8}$ if $8$ divides $k$, and $0$ otherwise. So the comb has the same coefficients in both bases (@fig:sprs-comb). Here $p = q = 8$, $pq = 64$ and $p + q = 16 = \frac2\mu$. Both bounds are attained.

The comb also has two different representations with $8 = \frac1\mu$ nonzero entries, one by spikes and one by sinusoids. So the condition "fewer than $\frac1\mu$" cannot be weakened to "at most $\frac1\mu$".
:::

::: figure fig:sprs-comb {fig=c6-sprs-comb width=0.95}
The comb with $8$ teeth in $\mathbb{C}^{64}$ (left) and its coefficients in the basis of sinusoids (right).
:::

The combs come from the subgroups of $\mathbb{Z}/m\mathbb{Z}$, and for a prime $m$ there are none except the trivial ones (@prop:uncp-subgroups).

::: check chk:sprs-uncertainty
1. What does @thm:sprs-uncertainty say when the two bases share a vector?
2. A vector of $\mathbb{C}^{100}$ is the sum of $4$ sinusoids. How many of its samples are at least nonzero?
3. Which step of the proof uses that $(v_j)$ is orthonormal?
:::
