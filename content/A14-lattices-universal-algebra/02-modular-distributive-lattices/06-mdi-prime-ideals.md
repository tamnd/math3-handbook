---
title: Prime ideals
---

In a ring, a prime ideal contains $a$ or $b$ when it contains $ab$. In a lattice the meet takes the part of the product. Prime ideals of a distributive lattice exist in plenty, and they will show in @sec:mdi-representation that each distributive lattice is a lattice of sets.

## Prime ideals and prime filters

::: definition def:mdi-prime (Prime ideals and prime filters) {lean="none: Mathlib has Order.Ideal.IsPrime and Order.PFilter.IsPrime at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a lattice. A **prime ideal of a lattice** $L$ is a proper ideal $P$ of $L$ such that $a \wedge b \in P$ gives $a \in P$ or $b \in P$. A **prime filter** of $L$ is a proper filter $F$ of $L$ such that $a \vee b \in F$ gives $a \in F$ or $b \in F$.
:::

::: lemma lem:mdi-prime-complement (Complements of prime ideals) {lean="none: Mathlib defines Order.Ideal.IsPrime by the field compl_filter, which says that the complement is a filter, at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a lattice. A subset $P$ of $L$ is a prime ideal exactly when its complement $L \setminus P$ is a prime filter.
:::

::: proof
We prove one direction; the other is dual. Let $P$ be a prime ideal, and put $F = L \setminus P$. Then $F$ is nonempty and proper, since $P$ is proper and nonempty. If $a \in F$ and $a \le b$, then $b \notin P$, since $P$ is a down-set; so $F$ is an up-set. If $a, b \in F$, then $a \wedge b \notin P$, since $P$ is prime; so $F$ is closed under meets. If $a \vee b \in F$, then $a$ and $b$ are not both in $P$, since $P$ is closed under joins; so $F$ is prime.
:::

Stone proves the lemma for distributive lattices [@stone1938, Theorem 4]. The same proof works in each lattice.

::: example ex:mdi-sixty-prime (A prime filter of the divisors of 60)
In the divisors of $60$, ordered by divisibility, the join is the least common multiple and the meet is the greatest common divisor. Let $F$ be the set of the divisors that are multiples of $4$, so $F = \mathord{\uparrow} 4 = \{4, 12, 20, 60\}$. It is a proper filter. It is prime: the power of $2$ in $\operatorname{lcm}(a, b)$ is the larger of the powers in $a$ and $b$, so $4 \mid \operatorname{lcm}(a, b)$ gives $4 \mid a$ or $4 \mid b$. Its complement is the prime ideal $\mathord{\downarrow} 30$ of the divisors of $30$. @fig:mdi-prime-filter shows both.
:::

::: figure fig:mdi-prime-filter {fig=a14-mdi-prime-filter width=0.7}
The twelve divisors of $60$, ordered by divisibility. The four marked divisors form the prime filter of the multiples of $4$. The other eight form the prime ideal of the divisors of $30$.
:::

## The prime ideal theorem

The following result is the **prime ideal theorem for distributive lattices**. Its proof uses Zorn's lemma (@thm:cho-zorn). This lemma says that a partially ordered set in which each chain has an upper bound has a maximal element.

::: theorem thm:mdi-prime-ideal (Prime ideal theorem for distributive lattices) {lean="none: Mathlib has DistribLattice.prime_ideal_of_disjoint_filter_ideal at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a distributive lattice, let $I$ be an ideal and let $F$ be a filter of $L$ with $I \cap F = \varnothing$. Then there is a prime ideal $P$ of $L$ with $I \subseteq P$ and $P \cap F = \varnothing$.
:::

::: proof
Let $\mathcal{J}$ be the set of the ideals $J$ of $L$ with $I \subseteq J$ and $J \cap F = \varnothing$, ordered by inclusion. It contains $I$. Let $\mathcal{C}$ be a nonempty chain in $\mathcal{J}$. Its union is a nonempty down-set. It is closed under joins, since two of its elements lie in one member of $\mathcal{C}$. It contains $I$ and misses $F$. So it is an upper bound of $\mathcal{C}$ in $\mathcal{J}$, and $I$ bounds the empty chain. By Zorn's lemma $\mathcal{J}$ has a maximal element $P$. It is proper, since $F$ is nonempty.

Suppose that $a \wedge b \in P$ but $a \notin P$ and $b \notin P$. The ideal $P \vee \mathord{\downarrow} a$ of @eq:ltc-ideal-join is the set of the $x$ with $x \le p \vee a$ for some $p \in P$. It contains $P$ and $a$, so it is not in $\mathcal{J}$, and it meets $F$. So $f \le p_1 \vee a$ for some $f \in F$ and $p_1 \in P$. In the same way $f' \le p_2 \vee b$ with $f' \in F$ and $p_2 \in P$. Put $p = p_1 \vee p_2 \in P$. By the second distributive law of @prop:mdi-distributive-dual,
$$ f \wedge f' \le (p \vee a) \wedge (p \vee b) = p \vee (a \wedge b) . $$
The right side lies in $P$, so $f \wedge f' \in P$. But $f \wedge f' \in F$, which contradicts $P \cap F = \varnothing$. So $P$ is prime.
:::

Stone proves the theorem by a transfinite induction, and he writes that this proof is due to Birkhoff in its main lines [@stone1938, Theorem 6]. His footnote cites Theorem 21.1 of Birkhoff's paper of 1933 [@birkhoff1933]. The proof above uses Zorn's lemma in place of the induction.

Two cases are used below. First, let $a \not\le b$. Then $\mathord{\downarrow} b$ and $\mathord{\uparrow} a$ are disjoint, so a prime ideal contains $b$ and misses $a$. By @lem:mdi-prime-complement its complement is a prime filter that contains $a$ and not $b$. Second, a distributive lattice with at least two elements has a prime ideal. The theorem fails without distributivity: $M_3$ has no prime ideal at all (@exr:mdi-prime-m3).

::: example ex:mdi-n5-prime (The prime ideals of the pentagon)
In a finite lattice each ideal is principal (@sec:ltc-maps-ideals). So the proper ideals of $N_5$ are $\mathord{\downarrow} 0$, $\mathord{\downarrow} a$, $\mathord{\downarrow} b$ and $\mathord{\downarrow} c$. The first two are not prime: they contain $b \wedge c = 0$, but they contain neither $b$ nor $c$. The complement of $\mathord{\downarrow} b = \{0, a, b\}$ is $\{c, 1\}$, and the complement of $\mathord{\downarrow} c = \{0, c\}$ is $\{a, b, 1\}$. Each of these two complements is an up-set and closed under meets. A join lies in it only when one of its two terms does, so it is a prime filter. By @lem:mdi-prime-complement the prime ideals of $N_5$ are $\mathord{\downarrow} b$ and $\mathord{\downarrow} c$.

These two do not separate $a$ from $b$. We have $b \not\le a$, but no prime ideal contains $a$ and misses $b$: the ideal $\mathord{\downarrow} b$ contains both, and $\mathord{\downarrow} c$ contains neither. So @thm:mdi-prime-ideal fails in $N_5$ for the ideal $\mathord{\downarrow} a = \{0, a\}$ and the filter $\mathord{\uparrow} b = \{b, 1\}$, which are disjoint. Each prime filter of $N_5$ contains both $a$ and $b$ or neither of them. So the map $\sigma$ of @sec:mdi-representation does not tell $a$ from $b$.
:::

::: check chk:mdi-prime-ideals

1. Find all prime filters of the chain $0 < 1 < 2$.
2. In the divisors of $60$, is the filter $\mathord{\uparrow} 6$ prime?
:::
