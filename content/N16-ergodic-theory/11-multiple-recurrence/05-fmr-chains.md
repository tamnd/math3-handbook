---
title: Chains of factors
---

From here to @sec:fmr-dichotomy the system $(X, \mathcal{B}, \mu, T)$ is standard, invertible and ergodic. Each σ-algebra $\mathcal{Y} \subseteq \mathcal{B}$ contains all null sets of $\mathcal{B}$. As in @sec:edc-factors it is invariant if $T^{-1}\mathcal{Y} = \mathcal{Y}$ modulo null sets. We also read $TC$ for a set $C$ modulo null sets. If a result needs less, we say so.

::: definition def:fmr-sz (SZ σ-algebra)
An invariant σ-algebra $\mathcal{Y} \subseteq \mathcal{B}$ is an *SZ σ-algebra* if @eq:fmr-positive holds for each $A \in \mathcal{Y}$ with $\mu(A) > 0$ and each $k \ge 1$.
:::

The letters stand for Szemerédi. The property has a form for functions: *$\mathcal{Y}$ is SZ exactly if for each bounded $\mathcal{Y}$-measurable $f \ge 0$ with $\int f \, d\mu > 0$ and each $k \ge 1$*
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \int f \cdot U^n f \cdot U^{2n} f \cdots U^{(k-1)n} f \, d\mu > 0 . $$ {#eq:fmr-sz-functions}
For $f = 1_A$ this is @eq:fmr-positive. Conversely let $\mathcal{Y}$ be SZ, and let $f$ be as described. For some $c > 0$ the set $A = \{ f > c \}$ has positive measure. Then $f \ge c 1_A$, so the integral in @eq:fmr-sz-functions is at least $c^k \mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A)$.

The σ-algebra of the sets of measure $0$ or $1$ is SZ, since all the sets $T^{-jn}A$ then have measure $1$. This is step 1 of the plan. Our aim is that $\mathcal{B}$ is SZ.

::: example ex:fmr-odometer (A chain in the odometer)
Let $T$ add $1$ on the 2-adic integers $x = \sum_i x_i 2^i$ with digits $x_i \in \{0, 1\}$ (@def:uqe-odometer). Let $\mathcal{Y}_m$ be the σ-algebra of the first $m$ digits, with the null sets. The first $m$ digits run through a cycle of $2^m$ steps. So for $A \in \mathcal{Y}_m$ and each multiple $n$ of $2^m$ the measure in @eq:fmr-positive is $\mu(A)$. The lower limit is at least $2^{-m} \mu(A)$, and $\mathcal{Y}_m$ is SZ. This bound tends to $0$ as $m \to \infty$. Still the next lemma shows that $\mathcal{B}$ is SZ, since the union of the $\mathcal{Y}_m$ generates $\mathcal{B}$.
:::

::: lemma lem:fmr-chain (Chains of SZ σ-algebras)
Take a nonempty family of SZ σ-algebras such that of any two members one contains the other. The σ-algebra $\mathcal{Y}$ that the union of the family generates is invariant and SZ. The space need not be standard for this, and $T$ need not be ergodic.
:::

::: proof
*Invariance.* Let $\mathcal{U}$ be the union. For $C \in \mathcal{U}$ the sets $T^{-1}C$ and $TC$ are in $\mathcal{U}$. The sets $C$ with $T^{-1}C \in \mathcal{Y}$ and $TC \in \mathcal{Y}$ form a σ-algebra that contains $\mathcal{U}$, so it contains $\mathcal{Y}$. Hence $T^{-1}\mathcal{Y} = \mathcal{Y}$.

*One member is enough for one set.* Let $A \in \mathcal{Y}$ with $\mu(A) > 0$, and let $k \ge 1$. Any two sets of $\mathcal{U}$ lie in one member of the family, so $\mathcal{U}$ contains their intersection. By @lem:wmx-pi-dense the linear combinations of the functions $1_C$ with $C \in \mathcal{U}$ are dense in $L^2(X, \mathcal{Y}, \mu)$. Take such a combination $g$ with $\lVert 1_A - g \rVert^2 < \frac{\mu(A)}{8k^2}$. It uses finitely many sets, so it is measurable for one member $\mathcal{Y}'$. The function $f = \mathbb{E}[1_A \mid \mathcal{Y}']$ is the point of $L^2(X, \mathcal{Y}', \mu)$ nearest to $1_A$. So
$$ \lVert 1_A - f \rVert^2 \le \lVert 1_A - g \rVert^2 < \frac{\mu(A)}{8 k^2} . $$ {#eq:fmr-chain-near}

*A set of the member.* Let $B = \{ f > 1 - \frac{1}{2k} \}$. This set is in $\mathcal{Y}'$. On $A \setminus B$ we have $\lvert 1_A - f \rvert \ge \frac{1}{2k}$. So $\mu(A \setminus B) \le 4k^2 \lVert 1_A - f \rVert^2 \le \frac12 \mu(A)$, and $\mu(B) \ge \frac12 \mu(A) > 0$.

*Returns.* Let $n \ge 0$ and $W = B \cap T^{-n}B \cap \dots \cap T^{-(k-1)n}B$, a set of $\mathcal{Y}'$. By @prop:edc-equivariance $\mathbb{E}[1_{T^{-jn}A} \mid \mathcal{Y}'] = f \circ T^{jn}$. On $W$ this is more than $1 - \frac{1}{2k}$ for each $j < k$. Hence $\mu(W \setminus T^{-jn}A) = \int_W (1 - f \circ T^{jn}) \, d\mu \le \frac{1}{2k} \mu(W)$. The $k$ sets $W \setminus T^{-jn}A$ together have at most half of the measure of $W$. So
$$ \mu\big( A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A \big) \ge \tfrac12 \, \mu\big( B \cap T^{-n}B \cap \dots \cap T^{-(k-1)n}B \big) . $$ {#eq:fmr-chain-half}
The σ-algebra $\mathcal{Y}'$ is SZ, so the lower limit of the means of the right side is positive.
:::

The family may be uncountable. The member $\mathcal{Y}'$ depends on $A$ and on $k$, and we get no common lower bound for all $A$. This is why the definition asks only for a positive lower limit.

::: check chk:fmr-chains
1. Suppose that $A$ itself is in $\mathcal{Y}'$. What are $f$ and $B$, and what does @eq:fmr-chain-half say?
2. In @ex:fmr-odometer let $A$ be the set of the $x$ with $x_0 = 1$. Compute the limit in @eq:fmr-positive for each $k \ge 2$.
3. Where does the proof fail for $k = 3$ if we take $B = \{ f > \frac12 \}$?
:::
