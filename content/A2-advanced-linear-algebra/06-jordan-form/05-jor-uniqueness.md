---
title: Uniqueness and similarity
---

A Jordan basis has many choices, but the blocks do not. The ranks of the powers of $T - \lambda$ count them. For each $\lambda$ in $F$ and $k \geq 0$, write
$$ r_k(\lambda) = \operatorname{rank} (T - \lambda)^k, \qquad r_0(\lambda) = n. $$
These numbers depend on $T$ only, not on a basis.

::: theorem thm:jor-uniqueness (Uniqueness of the Jordan form)
Let $J$ be a Jordan form of $T$, let $\lambda$ be in $F$ and let $k \geq 1$. The number of blocks of $J$ with eigenvalue $\lambda$ and size at least $k$ is
$$ r_{k-1}(\lambda) - r_k(\lambda), $$
and the number with size exactly $k$ is $r_{k-1}(\lambda) - 2 r_k(\lambda) + r_{k+1}(\lambda)$. So two Jordan forms of $T$ have the same blocks, and differ only in their order.
:::

::: proof
The matrix $(J - \lambda I)^k$ is block diagonal, with the blocks $J_{k_j}(\mu_j - \lambda)^k$. Its rank is the sum of their ranks. If $\mu_j \neq \lambda$, the block is invertible, and its rank is $k_j$ for each $k$. If $\mu_j = \lambda$, the block is $N_{k_j}^k$, which sends $e_i$ to $e_{i-k}$ for $i > k$ and to $0$ for $i \leq k$. So its rank is $\max(k_j - k, 0)$. In the difference $r_{k-1}(\lambda) - r_k(\lambda)$, the invertible blocks cancel. A block with $\mu_j = \lambda$ adds $\max(k_j - k + 1, 0) - \max(k_j - k, 0)$, which is $1$ if $k_j \geq k$ and $0$ if not. This proves the first formula. The second is the first for $k$ minus the first for $k + 1$.
:::

::: lean thm:jor-uniqueness
:::

For a nilpotent $N$ the theorem says again what @prop:jor-dot-rows says: row $k$ of the dot diagram has $r_{k-1} - r_k$ dots. The rank sequence $r_0(\lambda), r_1(\lambda), \dots$ decreases, and it stops at $n - a_\lambda$, where $a_\lambda$ is the algebraic multiplicity of $\lambda$. Its differences decrease too, since the number of blocks of size at least $k$ decreases with $k$.

::: example ex:jor-uniqueness (The opening matrices)
For $N_1$ and $N_2$ of the chapter opening, the ranks of the powers are $4, 2, 0$ and $4, 1, 0$. For $N_1$ the dot diagram has rows of $2$ and $2$ dots, so $N_1 = J_2(0) \oplus J_2(0)$. For $N_2$ it has rows of $3$ and $1$ dots, so $N_2 = J_2(0) \oplus J_1(0) \oplus J_1(0)$. The two matrices have different Jordan forms.
:::

Since similar matrices have the same ranks, they have the same Jordan forms. The converse holds as well, because a matrix is similar to each of its Jordan forms. This answers the similarity question of the opening.

::: theorem thm:jor-similarity (The similarity test) {lean="none: the proof needs the Jordan form of both matrices and a bridge from ranks of matrices to ranks of operators, and it is long"}
Let $A$ and $B$ be $n \times n$ matrices over $F$ whose characteristic polynomials split over $F$. The following are equivalent.

1. $A$ and $B$ are similar.
2. $A$ and $B$ have the same Jordan form, up to the order of the blocks.
3. $\chi_A = \chi_B$, and $\operatorname{rank} (A - \lambda I)^k = \operatorname{rank} (B - \lambda I)^k$ for each root $\lambda$ of $\chi_A$ and each $k$ from $1$ to $n$.
:::

::: proof
If $B = P^{-1} A P$, then $(B - \lambda I)^k = P^{-1} (A - \lambda I)^k P$, so the ranks agree, and so do the characteristic polynomials. This gives 1 ⇒ 3. Given 3, @thm:jor-uniqueness reads the same blocks from the same ranks, and the roots of $\chi_A$ are the only eigenvalues. This gives 3 ⇒ 2. Given 2, $A$ and $B$ are both similar to one Jordan matrix $J$, so they are similar to each other. This gives 2 ⇒ 1.
:::

The test needs no basis at all. It needs the eigenvalues and some ranks, and over $\mathbb{Q}$ both can be computed exactly. The ranks for $k > a_\lambda$ add nothing, since the sequence has stopped by then.

::: algorithm alg:jor-structure (Jordan structure from ranks)
1. for each eigenvalue $\lambda$
2. | compute $r_0 = n$, $r_1 = \operatorname{rank}(A - \lambda I)$, $r_2, \dots$ until two in a row are equal
3. | for $k = 1, 2, \dots$, there are $r_{k-1} - r_k$ blocks $J_\cdot(\lambda)$ of size at least $k$
4. | so there are $(r_{k-1} - r_k) - (r_k - r_{k+1})$ blocks of size exactly $k$
5. if the sizes for all $\lambda$ add up to less than $n$, then $\chi_A$ does not split over the field, and stop
6. return the blocks
:::

The package `examples/A2/jordan` runs it over $\mathbb{Q}$, with exact ranks from `examples/A2/minpoly`. The central step is the count of block sizes from the rank sequence.

```go file=examples/A2/jordan/jordan.go region=structure
// atLeast[k] = r_{k-1} - r_k is the number of blocks of size at least k (k >= 1).
atLeast := make([]int, len(r)+1)
for k := 1; k < len(r); k++ {
    atLeast[k] = r[k-1] - r[k]
}
var sizes []int
for k := len(r) - 1; k >= 1; k-- {
    for range atLeast[k] - atLeast[k+1] { // blocks of size exactly k
        sizes = append(sizes, k)
    }
}
```

::: example ex:jor-rank-data (A Jordan form from ranks)
A $7 \times 7$ matrix $A$ has $\chi_A = (x - 1)^5 (x + 3)^2$. For $\lambda = 1$, the ranks of $(A - I)^k$ are $7, 4, 3, 2, 2$. For $\lambda = -3$, the ranks of $(A + 3I)^k$ are $7, 6, 5, 5$. For $\lambda = 1$, the differences $3, 1, 1$ say: three blocks of size at least $1$, one of size at least $2$, one of size at least $3$. So the blocks are $J_3(1)$, $J_1(1)$ and $J_1(1)$, with $3 + 1 + 1 = 5$. For $\lambda = -3$ the differences $1, 1$ give one block $J_2(-3)$. So
$$ A \sim J_3(1) \oplus J_1(1) \oplus J_1(1) \oplus J_2(-3), \qquad m_A = (x - 1)^3 (x + 3)^2. $$
:::

For nilpotent matrices, the theorem counts the similarity classes. A nilpotent $n \times n$ matrix has the one eigenvalue $0$, and its blocks have sizes $k_1 \geq k_2 \geq \dots$ with sum $n$: a [partition]{.idx} of $n$. Each partition occurs, as the sizes of a Jordan matrix, and different partitions give matrices that are not similar.

::: corollary cor:jor-nilpotent-classes (Nilpotent classes and partitions) {lean="none: Mathlib has the partitions of n, but not their link with the similarity classes of nilpotent matrices"}
The similarity classes of nilpotent $n \times n$ matrices over a field $F$ correspond one to one to the partitions of $n$. Their number is $p(n)$, the number of partitions of $n$, and it does not depend on $F$.
:::

For $n = 4$ there are $p(4) = 5$ classes, the five matrices of @fig:jor-opening. For $n = 1, \dots, 7$ the numbers are $1, 2, 3, 5, 7, 11, 15$. The dot diagram makes a second correspondence visible: the columns give the block sizes, and the rows give the numbers $r_{k-1} - r_k$. Each partition of $n$ is the list of row lengths of exactly one diagram, so the rank data of a nilpotent matrix are another way to name its class.

::: pitfall pit:jor-charmin (Characteristic and minimal polynomials are not enough)
For $n \leq 3$, the polynomials $\chi_A$ and $m_A$ decide the Jordan form, so they decide similarity. From $n = 4$ they do not: $N_1$ and $N_2$ of the opening share both. The reason is that $\chi_A$ gives the sum of the block sizes for each $\lambda$, and $m_A$ gives the largest. For $n \leq 3$ these two numbers fix the partition. For $4 = 2 + 2 = 2 + 1 + 1$ they do not.
:::

::: check chk:jor-uniqueness
Are $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ and $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ similar? Use the ranks of $A - I$.
:::
