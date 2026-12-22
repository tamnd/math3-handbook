---
title: Direct sums and products
---

## External direct sums

::: definition def:modh-direct-sum (Direct sum of modules)
Let $M_1, \dots, M_k$ be $R$-modules. Their **direct sum of modules** $M_1 \oplus \dots \oplus M_k$ is the set of the tuples $(m_1, \dots, m_k)$ with $m_i \in M_i$, with the sum and the product by scalars entry by entry.
:::

::: lean def:modh-direct-sum
:::

The axioms hold entry by entry. The module $R^n$ is the direct sum of $n$ copies of $R$. For two modules the maps
$$ \iota_1(m) = (m, 0), \quad \iota_2(n) = (0, n), \quad p_1(m, n) = m, \quad p_2(m, n) = n $$
are homomorphisms, with $p_1 \iota_1 = \mathrm{id}$, $p_2 \iota_2 = \mathrm{id}$ and $\iota_1 p_1 + \iota_2 p_2 = \mathrm{id}$.

For an infinite family $(M_i)_{i \in I}$ there are two constructions. The *direct product* $\prod_i M_i$ is the set of all families $(m_i)_{i \in I}$. The direct sum $\bigoplus_i M_i$ is the submodule of the families with only finitely many $m_i \neq 0$. For a finite family the two are the same. The module of polynomials $R[x]$ is the direct sum of countably many copies of $R$, one for each power of $x$. The module of power series $R[[x]]$ is the direct product.

## Internal direct sums

Often a module is a direct sum of two of its own submodules. The test is the one of A2 for subspaces.

::: proposition prop:modh-internal (Internal direct sums)
Let $N$ and $K$ be submodules of $M$ with $N + K = M$ and $N \cap K = 0$. Then $\alpha: N \oplus K \to M$, $\alpha(n, k) = n + k$, is an isomorphism. Each $m \in M$ is $n + k$ for exactly one pair $n \in N$, $k \in K$.
:::

::: proof
The map $\alpha$ is a homomorphism, and it is onto since $N + K = M$. If $\alpha(n, k) = 0$, then $n = -k$ lies in $N \cap K = 0$, so $n = k = 0$. So $\alpha$ is injective (@prop:modh-kernel-image). The last sentence restates that $\alpha$ is a bijection.
:::

::: lean prop:modh-internal
:::

When $N + K = M$ and $N \cap K = 0$ we write $M = N \oplus K$, and call it an internal direct sum. Then $K$ is a *complement* of $N$, and $N$ is a *direct summand* of $M$.

::: example ex:modh-z6 (The integers modulo 6)
In $\mathbb{Z}/6$ let $N = \{0, 3\}$ and $K = \{0, 2, 4\}$. They are submodules, $N \cap K = 0$, and $N + K$ has $2 \cdot 3 = 6$ elements, so $N + K = \mathbb{Z}/6$. So $\mathbb{Z}/6 = N \oplus K \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$. @fig:modh-direct-sum lays the six elements out in a grid. This is the Chinese remainder theorem of Chapter 7 in the language of modules.
:::

::: figure fig:modh-direct-sum {fig=a4-modh-direct-sum width=0.55}
The elements of $\mathbb{Z}/6$ in a grid with two rows and three columns. Each element $x$ sits in the row of its part in $N = \{0, 3\}$ and in the column of its part in $K = \{0, 2, 4\}$, so that $x$ is the sum of the row label and the column label.
:::

## Direct summands

Over a field every subspace has a complement (A2, Chapter 4). Over a ring this fails.

::: example ex:modh-not-summand (Submodules with no complement)
1. The submodule $2\mathbb{Z}$ of $\mathbb{Z}$ has no complement. A complement $K$ would be a nonzero subgroup, since $2\mathbb{Z} \neq \mathbb{Z}$, so $K = k\mathbb{Z}$ with $k \neq 0$. Then $2k \in 2\mathbb{Z} \cap K$, and $2k \neq 0$.
2. The submodule $\{0, 2\}$ of $\mathbb{Z}/4$ has no complement. The only submodules of $\mathbb{Z}/4$ are $0$, $\{0, 2\}$ and $\mathbb{Z}/4$, and none of them meets $\{0, 2\}$ in $0$ and sums with it to $\mathbb{Z}/4$.
:::

The next proposition tells a direct summand by a map back onto it.

::: proposition prop:modh-summand (Summands and projections)
A submodule $N$ of $M$ is a direct summand of $M$ exactly when there is a homomorphism $p: M \to N$ with $p(n) = n$ for all $n \in N$. Then $M = N \oplus \ker p$.
:::

::: proof
If $M = N \oplus K$, write $m = n + k$ and put $p(m) = n$. This is well defined by @prop:modh-internal, it is a homomorphism, and $p(n) = n$ for $n \in N$. Conversely, let $p$ be given, and put $K = \ker p$. Each $m$ is $p(m) + (m - p(m))$, with $p(m) \in N$ and $p(m - p(m)) = p(m) - p(m) = 0$. So $N + K = M$. If $n \in N \cap K$, then $n = p(n) = 0$. So $M = N \oplus K$.
:::

::: lean prop:modh-summand
:::

A direct sum is also fixed by its maps in and out. A homomorphism $M \oplus N \to P$ is a pair of homomorphisms $M \to P$ and $N \to P$, and a homomorphism $P \to M \oplus N$ is a pair $P \to M$ and $P \to N$. In symbols,
$$ \begin{gathered} \operatorname{Hom}_R(M \oplus N, P) \cong \operatorname{Hom}_R(M, P) \oplus \operatorname{Hom}_R(N, P), \\ \operatorname{Hom}_R(P, M \oplus N) \cong \operatorname{Hom}_R(P, M) \oplus \operatorname{Hom}_R(P, N) . \end{gathered} $$
The first map is $\varphi \mapsto (\varphi\iota_1, \varphi\iota_2)$ and the second is $\psi \mapsto (p_1\psi, p_2\psi)$.

::: check chk:modh-direct-sums
1. Write $\mathbb{Z}/10$ as an internal direct sum of two nonzero submodules.
2. Is $\{(a, a) : a \in \mathbb{Z}\}$ a direct summand of $\mathbb{Z}^2$? Give a complement or show that none exists.
3. Is $\mathbb{Z}/4 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$?
:::
