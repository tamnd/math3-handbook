---
title: Semisimple modules
---

## Three forms of one property

A vector space is the direct sum of the lines of a basis. Each subspace has a complement, and each space is a sum of lines. Over any ring, the modules with these properties are the semisimple ones.

::: definition def:ssm-semisimple-module (Semisimple module)
A left $R$-module $M$ is a **semisimple module** when it is a sum of simple submodules: there is a family $(S_i)_{i \in I}$ of simple submodules with $M = \sum_{i \in I} S_i$.
:::

::: lean def:ssm-semisimple-module
:::

The family can be empty, so $M = 0$ is semisimple. The sum need not be direct. The group $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ is the sum of its three subgroups of order $2$, and the sum of any two of them is already direct and equal to the whole group.

The proof of the main theorem rests on one lemma. A sum $N + \sum_{j \in J} S_j$ is direct when each element has one expression as $n + \sum_j s_j$, with finitely many $s_j \neq 0$. Equivalently, $0 = n + \sum_j s_j$ only for $n = 0$ and all $s_j = 0$.

::: lemma lem:ssm-complement (A complement from the summands) {lean="none: this library has a complement, but not one that is a sum of members of the family"}
Let $M = \sum_{i \in I} S_i$ with simple submodules $S_i$, and let $N$ be a submodule of $M$. Then there is a subset $J \subseteq I$ with
$$ M = N \oplus \bigoplus_{j \in J} S_j . $$ {#eq:ssm-complement}
:::

::: proof
Let $P$ be the set of subsets $J \subseteq I$ for which the sum $N + \sum_{j \in J} S_j$ is direct, ordered by inclusion. It contains $\varnothing$. Let $\mathcal{C}$ be a chain in $P$ and $U$ its union. A relation $0 = n + s_{j_1} + \dots + s_{j_r}$ with $j_1, \dots, j_r \in U$ involves finitely many indices. They all lie in one member of the chain, where the sum is direct, so all terms are $0$. So $U \in P$, and it is an upper bound of $\mathcal{C}$. By Zorn's lemma (@thm:fld-zorn), $P$ has a maximal element $J$.

Let $Q = N \oplus \bigoplus_{j \in J} S_j$. For $i \in I$, $S_i \cap Q$ is a submodule of the simple module $S_i$, so it is $0$ or $S_i$. If it is $0$, then $i \notin J$, and the sum of $N$, the $S_j$ with $j \in J$, and $S_i$ is direct. Indeed, from $0 = q + s_i$ with $q \in Q$ we get $s_i = -q \in Q \cap S_i = 0$, so $q = 0$, and then all terms are $0$ because the sum $Q$ is direct. Then $J \cup \{i\} \in P$, which contradicts the choice of $J$. So $S_i \subseteq Q$ for each $i$, and $Q = M$.
:::

@fig:ssm-complement shows the proof in the plane $k^2$, a semisimple module over the field $k$ with the lines as its simple submodules.

::: figure fig:ssm-complement {fig=a6-ssm-complement width=0.95}
The proof of @lem:ssm-complement in $M = k^2 = S_1 + S_2 + S_3$, with $N$ a line. Left: $N$ and the three lines $S_i$. Middle: $N \cap S_1 = 0$, so $S_1$ joins and $N \oplus S_1$ is the whole plane. Right: $S_2$ and $S_3$ already lie in $N \oplus S_1$, so $J = \{1\}$ is maximal and $S_1$ is a complement of $N$.
:::

::: theorem thm:ssm-equivalent (Three forms of semisimplicity)
For a left $R$-module $M$ the following are equivalent.

1. $M$ is a sum of simple submodules.
2. $M$ is a direct sum of simple submodules.
3. Each submodule $N$ of $M$ has a complement: a submodule $N'$ with $M = N \oplus N'$.
:::

::: proof
1 implies 2. Use @lem:ssm-complement with $N = 0$.

2 implies 1. A direct sum is a sum.

1 implies 3. By @lem:ssm-complement, $N' = \bigoplus_{j \in J} S_j$ is a complement.

3 implies 1. First, 3 passes to each submodule $L$ of $M$. Let $K \subseteq L$ be a submodule, and $M = K \oplus C$. Each $x \in L$ is $x = a + c$ with $a \in K$, $c \in C$, and $c = x - a \in L$. So $L = K \oplus (L \cap C)$.

Second, if $L \neq 0$ satisfies 3, then $L$ has a simple submodule. Let $x \in L$ be nonzero. By @cor:ssm-simple-quotient, $Rx$ has a submodule $K$ with $Rx/K$ simple. By the first step, $Rx = K \oplus K'$, and $K' \cong Rx/K$ is a simple submodule of $L$.

Now let $N$ be the sum of all simple submodules of $M$, and $M = N \oplus N'$. If $N' \neq 0$, it has a simple submodule by the second step. This submodule lies in $N$ and in $N'$, which meet in $0$. This is impossible, so $N' = 0$ and $M = N$.
:::

::: lean thm:ssm-equivalent
:::

For a vector space $V$ over a division ring $D$, the lines $Dv$ are simple and $V$ is their sum. So the theorem gives a basis of $V$, one nonzero vector in each line of a direct sum. With $N$ the span of an independent family, @lem:ssm-complement extends the family to a basis. This is the argument of @thm:fld-basis-exists, now over a division ring.

## Examples and stability

The group $\mathbb{Z}/6 = \mathbb{Z}/2 \oplus \mathbb{Z}/3$ is semisimple. The group $\mathbb{Z}/4$ is not: its only simple submodule is $2\mathbb{Z}/4$ (@fig:ssm-simple), so the sum of its simple submodules is not all of $\mathbb{Z}/4$. In the third form, the submodule $2\mathbb{Z}/4$ has no complement. The group $\mathbb{Z}$ is not semisimple, since it has no simple submodule at all (@pit:ssm-no-simple-quotient).

::: example ex:ssm-infinite-sum (A sum and a product over all primes)
Let $M = \bigoplus_p \mathbb{Z}/p$, over all primes $p$, and $P = \prod_p \mathbb{Z}/p$. The sum $M$ is semisimple by definition, and it is not finitely generated. The product $P$ contains $M$ as the sequences with finitely many nonzero terms. The element $u = (1, 1, 1, \dots)$ of $P$ has infinite order, since $nu$ is not $0$ in the place of a prime $p > n$. So $\mathbb{Z}u \cong \mathbb{Z}$ lies in $P$. A submodule of a semisimple module is semisimple (@prop:ssm-sub-quotient below), and $\mathbb{Z}$ is not, so $P$ is not semisimple. Here the simple submodules of $P$ are the $\mathbb{Z}/p$ in their places, and their sum is $M$, not $P$.
:::

::: proposition prop:ssm-sub-quotient (Submodules, quotients and sums)
Submodules, quotients and direct sums of semisimple modules are semisimple.
:::

::: proof
Let $M = \sum_i S_i$ be semisimple and $f : M \to M'$ an onto homomorphism. Then $M' = \sum_i f(S_i)$. The kernel of $f$ on $S_i$ is $0$ or $S_i$, so $f(S_i)$ is simple or $0$. So $M'$ is a sum of simple submodules. This covers the quotients. A submodule $N$ has a complement $N'$ by @thm:ssm-equivalent, and $N \cong M/N'$ is a quotient. A direct sum of sums of simple submodules is a sum of simple submodules.
:::

::: lean prop:ssm-sub-quotient
:::

::: check chk:ssm-semisimple
1. Is $\mathbb{Z}/30$ semisimple? Is $\mathbb{Z}/12$?
2. Find two different complements of $\mathbb{Z}/2 \oplus 0$ in $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
3. Is $\mathbb{Q}$ a semisimple $\mathbb{Z}$-module?
:::
