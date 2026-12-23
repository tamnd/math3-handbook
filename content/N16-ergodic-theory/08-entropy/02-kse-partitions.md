---
title: The information of a partition
---

Let $(X, \mathcal{B}, \mu)$ be a probability space. In this chapter a partition is a finite or countable family $\xi$ of pairwise disjoint measurable sets with the union $X$. Its sets are the cells of $\xi$, and $\xi(x)$ is the cell with the point $x$. We neglect null sets: two partitions are equal if their cells agree up to null sets, and a set belongs to a σ-algebra if it differs from one of its sets by a null set. A partition $\eta$ refines $\xi$ if each cell of $\xi$ is a union of cells of $\eta$. The **join of partitions** $\xi$ and $\eta$ is the partition $\xi \vee \eta$ into the sets $A \cap B$ with $A \in \xi$ and $B \in \eta$. It is the coarsest partition that refines both. @fig:kse-join shows an example.

::: figure fig:kse-join {fig=n16-kse-join width=0.9 panels=3}
Two partitions $\xi$ and $\eta$ of the unit square, and their join $\xi \vee \eta$. The numbers are the measures of the cells in units of $\frac1{16}$.
:::

How much do we learn if we hear in which cell of $\xi$ a random point lies? The information should be larger for a smaller cell, and for two independent partitions the information should add. The function $-\log \mu(\xi(x))$ does both.

::: definition def:kse-partition-entropy (Entropy of a partition)
Let $\mathcal{A} \subseteq \mathcal{B}$ be a σ-algebra, and write $\mu(A \mid \mathcal{A}) = \mathbb{E}[1_A \mid \mathcal{A}]$. The **information function** of $\xi$ given $\mathcal{A}$ is
$$ I(\xi \mid \mathcal{A})(x) = -\log \mu(A \mid \mathcal{A})(x) \qquad \text{for } x \in A \in \xi . $$
Its integral is the **conditional entropy** $H(\xi \mid \mathcal{A})$ of $\xi$ given $\mathcal{A}$. For $\mathcal{A} = \{\emptyset, X\}$ we write $I(\xi)$ and $H(\xi)$, and $H(\xi)$ is the **entropy of a partition** $\xi$. For the σ-algebra of the unions of cells of $\eta$ we write $H(\xi \mid \eta)$.
:::

Let $\phi(t) = -t \log t$ for $0 < t \le 1$ and $\phi(0) = 0$. This function is continuous, bounded and strictly concave on $[0, 1]$, and it is $0$ only at $0$ and $1$. The set of the $x \in A$ with $\mu(A \mid \mathcal{A})(x) = 0$ is a null set, so the information function is finite almost everywhere. By the rule for taking out what is known (@thm:cexp-properties) and monotone convergence,
$$ H(\xi \mid \mathcal{A}) = \sum_{A \in \xi} \int \phi\big( \mu(A \mid \mathcal{A}) \big) \, d\mu , \qquad H(\xi) = -\sum_{A \in \xi} \mu(A) \log \mu(A) . $$ {#eq:kse-entropy-sum}
The value $\infty$ is possible for a countable partition. For a second partition $\eta$ this gives
$$ H(\xi \mid \eta) = -\sum_{A, B} \mu(A \cap B) \log \frac{\mu(A \cap B)}{\mu(B)} . $$ {#eq:kse-conditional-sum}
For a finite probability vector $p$ we also write $H(p) = \sum_i \phi(p_i)$.

::: example ex:kse-coin (Coins)
The coins of Section 8.1 have $H(\frac12, \frac12) = \log 2 = 0.6931$, $H(\frac13, \frac13, \frac13) = \log 3 = 1.0986$ and $H(0.9, 0.1) = 0.3251$. In bits these are $1$, $1.5850$ and $0.4690$. @fig:kse-entropy-function shows $H(p, 1 - p)$.
:::

::: figure fig:kse-entropy-function {fig=n16-kse-entropy-function width=0.7}
The entropy $H(p, 1 - p)$ in bits, and its tangent at $p = 0.2$. The curve is concave, so it lies below each of its tangents.
:::

## The rules

::: theorem thm:kse-entropy-rules (Rules for entropy)
Let $\xi, \eta$ be partitions, and let $\mathcal{A} \subseteq \mathcal{C}$ be σ-algebras in $\mathcal{B}$.

1. If $\xi$ has $k$ cells, then $0 \le H(\xi) \le \log k$, and $H(\xi) = \log k$ exactly if each cell has the measure $\frac1k$.
2. $I(\xi \vee \eta \mid \mathcal{A}) = I(\xi \mid \mathcal{A}) + I(\eta \mid \sigma(\xi) \vee \mathcal{A})$ almost everywhere, and so
$$ H(\xi \vee \eta \mid \mathcal{A}) = H(\xi \mid \mathcal{A}) + H(\eta \mid \sigma(\xi) \vee \mathcal{A}) . $$ {#eq:kse-chain}
3. If $\eta$ refines $\xi$, then $H(\xi \mid \mathcal{A}) \le H(\eta \mid \mathcal{A})$.
4. $H(\xi \mid \mathcal{C}) \le H(\xi \mid \mathcal{A})$. If $H(\xi \mid \mathcal{A}) < \infty$, equality holds exactly if $\mu(A \mid \mathcal{C}) = \mu(A \mid \mathcal{A})$ almost everywhere for each $A \in \xi$.
5. $H(\xi \mid \mathcal{A}) = 0$ exactly if each cell of $\xi$ belongs to $\mathcal{A}$.
6. If $T$ preserves $\mu$, then $I(T^{-1}\xi \mid T^{-1}\mathcal{A}) = I(\xi \mid \mathcal{A}) \circ T$ and $H(T^{-1}\xi \mid T^{-1}\mathcal{A}) = H(\xi \mid \mathcal{A})$.
7. Let $H(\xi) < \infty$, let $\mathcal{A}_1 \subseteq \mathcal{A}_2 \subseteq \dots$, and let $\mathcal{A}_\infty$ be the σ-algebra that these generate. Then $H(\xi \mid \mathcal{A}_n)$ decreases to $H(\xi \mid \mathcal{A}_\infty)$.
:::

Here $\sigma(\xi)$ is the σ-algebra of the unions of cells of $\xi$, and $\sigma(\xi) \vee \mathcal{A}$ is the σ-algebra that $\sigma(\xi)$ and $\mathcal{A}$ generate.

::: proof
*Part 1.* Since $\phi$ is concave, $\frac1k \sum_A \phi(\mu(A)) \le \phi(\frac1k) = \frac1k \log k$. Since it is strictly concave, equality holds only if all $\mu(A)$ are equal.

*Part 2.* The sets $\bigcup_{A \in \xi} (A \cap D_A)$ with $D_A \in \mathcal{A}$ form a σ-algebra, and this is $\sigma(\xi) \vee \mathcal{A}$. We claim that for $B \in \eta$
$$ \mu(B \mid \sigma(\xi) \vee \mathcal{A}) = \frac{\mu(A \cap B \mid \mathcal{A})}{\mu(A \mid \mathcal{A})} \qquad \text{almost everywhere on } A \in \xi . $$ {#eq:kse-bayes}
Let $g$ be the right side. For $D \in \mathcal{A}$ we take out what is known: $\int_{A \cap D} g \, d\mu = \int_D g \, \mu(A \mid \mathcal{A}) \, d\mu = \int_D \mu(A \cap B \mid \mathcal{A}) \, d\mu = \mu(A \cap B \cap D)$. Add over $A$ to see that $g$ is the conditional probability. The negative logarithm of @eq:kse-bayes is the first claim, and its integral is the second.

*Part 3.* Here $\xi \vee \eta = \eta$, and by part 2 the entropy of $\xi \vee \eta$ is at least that of $\xi$.

*Part 4.* Fix $A \in \xi$. Let $y = \mu(A \mid \mathcal{C})$ and $z = \mu(A \mid \mathcal{A})$, so $z = \mathbb{E}[y \mid \mathcal{A}]$. For $s \ge 0$ and $t > 0$ put $d(s, t) = s \log \frac{s}{t} - s + t$. By calculus $d(s, t) \ge 0$, with equality only for $s = t$. Let $D_m = \{ z > \frac1m \} \in \mathcal{A}$. On $D_m$ the function $\log z$ is bounded and $\mathcal{A}$-measurable, so $\int_{D_m} y \log z \, d\mu = \int_{D_m} z \log z \, d\mu$, and
$$ \int_{D_m} \phi(z) \, d\mu - \int_{D_m} \phi(y) \, d\mu = \int_{D_m} d(y, z) \, d\mu \ge 0 . $$
Let $m \to \infty$. Where $z = 0$ we have $y = 0$ almost everywhere, so the formula holds on $X$. The sum over $A$ gives the inequality. If both sums are finite and equal, then each integral of $d(y, z)$ is $0$, so $y = z$ almost everywhere.

*Part 5.* By @eq:kse-entropy-sum the entropy is $0$ exactly if each $\mu(A \mid \mathcal{A})$ has only the values $0$ and $1$. This holds if $A \in \mathcal{A}$. Conversely let $D = \{ \mu(A \mid \mathcal{A}) = 1 \} \in \mathcal{A}$. Then $\mu(A \cap D) = \int_D \mu(A \mid \mathcal{A}) \, d\mu = \mu(D)$ and $\mu(A) = \int \mu(A \mid \mathcal{A}) \, d\mu = \mu(D)$. So $A$ and $D$ differ by a null set.

*Part 6.* Since $T$ preserves $\mu$, the function $\mu(A \mid \mathcal{A}) \circ T$ has the property that defines $\mu(T^{-1}A \mid T^{-1}\mathcal{A})$.

*Part 7.* The numbers decrease by part 4, and they are at least $H(\xi \mid \mathcal{A}_\infty)$. For each cell $\mu(A \mid \mathcal{A}_n) \to \mu(A \mid \mathcal{A}_\infty)$ almost everywhere, by Lévy's theorem (@thm:mconv-levy-upward). Since $\phi$ is bounded and continuous, $\int \phi(\mu(A \mid \mathcal{A}_n)) \, d\mu$ tends to $\int \phi(\mu(A \mid \mathcal{A}_\infty)) \, d\mu$ for each $A$. By the proof of part 4 each of these integrals is at most $\phi(\mu(A))$, and $\sum_A \phi(\mu(A)) = H(\xi) < \infty$. So the limit and the sum may be exchanged, by dominated convergence for series (@thm:mct-dominated).
:::

Part 4 with the smallest σ-algebra gives $H(\xi \mid \eta) \le H(\xi)$, so
$$ H(\xi \vee \eta) \le H(\xi) + H(\eta) , $$ {#eq:kse-subadditive}
with equality exactly if $\xi$ and $\eta$ are independent, when both entropies are finite. Parts 2, 3 and 4 also give
$$ H(\xi \mid \mathcal{A}) \le H(\eta \mid \mathcal{A}) + H(\xi \mid \eta) . $$ {#eq:kse-triangle}

Is there another formula for information? Shannon asked for a function of a finite probability vector that is continuous and that grows with $k$ for the vector $(\frac1k, \dots, \frac1k)$. The third condition is the rule @eq:kse-chain for a choice in two steps. He proved that only the positive multiples of $H$ satisfy the three conditions [@shannon1948].

::: check chk:kse-partitions
1. Compute $H(\xi)$, $H(\eta)$ and $H(\xi \vee \eta)$ in bits for the partitions of @fig:kse-join. Are the partitions independent?
2. When is $H(\xi \mid \eta) = H(\xi \vee \eta)$?
3. Give a countable partition with infinite entropy. You may use that $\sum \frac{1}{n (\log n)^2}$ converges and $\sum \frac{1}{n \log n}$ diverges.
:::
