---
title: Partitions and classes
---

A partition of $n$ is a list $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_k)$ of positive integers with $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k$ and $\lambda_1 + \dots + \lambda_k = n$. The $\lambda_i$ are the parts of $\lambda$. We write repeated parts with an exponent, so $(2, 1^3) = (2, 1, 1, 1)$, and we put $\lambda_i = 0$ for $i > k$. The cycle type of a permutation is a partition of $n$ (A3, @def:alt-cycle-type). By A3, @thm:alt-conjugacy, two permutations are conjugate exactly when they have the same cycle type. So the classes of $S_n$ match the partitions of $n$.

## The number of characters

::: proposition prop:symr-class-count (Counting the characters of $S_n$) {lean="none: the proof needs that the number of irreducible characters is the number of classes, which Mathlib does not have, and is left to a later pass"}
The number of irreducible characters of $S_n$ is the number $p(n)$ of partitions of $n$.
:::

::: proof
By @cor:chor-sum-squares, the number of irreducible characters is the number of classes. By A3, @thm:alt-conjugacy, the classes match the partitions of $n$.
:::

For $n = 1, \dots, 10$, the numbers $p(n)$ are $1, 2, 3, 5, 7, 11, 15, 22, 30$ and $42$. For example, the $7$ partitions of $5$ are $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1, 1)$, $(2, 2, 1)$, $(2, 1^3)$ and $(1^5)$. They grow fast: $p(20) = 627$ and $p(30) = 5604$ (@fig:symr-partitions). A list of names in the order of discovery is of no use at this size.

::: figure fig:symr-partitions {fig=a8-symr-partitions width=0.95}
The number $p(n)$ of partitions of $n$ for $n = 1, \dots, 30$, on a logarithmic scale. The points rise from $p(1) = 1$ to $p(30) = 5604$. Each point is the number of classes of $S_n$, and so the number of its irreducible characters.
:::

## Centralizers

Let $\lambda$ have $m_k$ parts equal to $k$, for $k = 1, \dots, n$. Put
$$ z_\lambda = \prod_{k \ge 1} k^{m_k}\, m_k! . $$
For example, $z_{(2, 2, 1)} = 2^2 \cdot 2! \cdot 1^1 \cdot 1! = 8$.

::: proposition prop:symr-centralizer-order (The order of a centralizer)
Let $\sigma \in S_n$ have the cycle type $\lambda$. Then $|C_{S_n}(\sigma)| = z_\lambda$, and the class of $\sigma$ has $n!/z_\lambda$ elements.
:::

::: proof
For $\tau \in S_n$, the permutation $\tau\sigma\tau^{-1}$ has the cycle $(\tau a_1\ \tau a_2\ \dots\ \tau a_k)$ for each cycle $(a_1\ a_2\ \dots\ a_k)$ of $\sigma$. So $\tau$ commutes with $\sigma$ exactly when $\tau$ maps each cycle of $\sigma$, with its cyclic order, onto a cycle of $\sigma$ of the same length. To give such a $\tau$, choose for each $k$ a permutation of the $m_k$ cycles of length $k$, and for each of these cycles the image of its first entry in the target cycle. These choices are free, and they fix $\tau$. So there are $\prod_k m_k!\, k^{m_k}$ of them. The size of the class follows from the orbit-stabilizer theorem (A3, @thm:act-orbit-stabilizer).
:::

::: lean prop:symr-centralizer-order
:::

This agrees with A3, @prop:alt-class-size. The classes of $S_n$ fill the group, so
$$ \sum_{\lambda} \frac{1}{z_\lambda} = 1 , $$
with the sum over the partitions of $n$. For class functions $\varphi$ and $\psi$ on $S_n$, write $\varphi(\lambda)$ for the value at a permutation of cycle type $\lambda$. The inner product of Chapter 3 is then
$$ \langle \varphi, \psi \rangle = \sum_{\lambda} \frac{\varphi(\lambda)\overline{\psi(\lambda)}}{z_\lambda} . $$

::: algorithm alg:symr-classes (Classes of $S_n$)
Input: an integer $n \ge 1$. Output: the partitions of $n$, with $z_\lambda$ and the class size $n!/z_\lambda$.

1. List the partitions of $n$ in decreasing lexicographic order: choose the first part $k$ from $n$ down to $1$, and follow it by the partitions of $n - k$ with all parts at most $k$.
2. For each partition $\lambda$, multiply $k \cdot 1, k \cdot 2, \dots, k \cdot m_k$ for each part size $k$. This gives $z_\lambda$.
3. Return each $\lambda$ with $z_\lambda$ and $n!/z_\lambda$.
:::

```go file=examples/A8/symmetric/symmetric.go region=classes
fact := new(big.Int).MulRange(1, int64(n))
var out []Class
for _, rho := range Partitions(n) {
    z := Centralizer(rho)
    out = append(out, Class{rho, z, new(big.Int).Quo(fact, z)})
}
```

For $n = 5$ the class sizes are $24, 30, 20, 20, 15, 10$ and $1$, in the order of the list above read from $(5)$ to $(1^5)$. Their sum is $120$.

## Young diagrams

::: definition def:symr-young-diagram (Young diagram)
Let $\lambda$ be a partition of $n$ with $k$ parts. The **Young diagram** of $\lambda$ is the set of the boxes $(i, j)$ with $1 \le i \le k$ and $1 \le j \le \lambda_i$. We draw it with $\lambda_i$ boxes in row $i$, the rows from top to bottom, and all rows starting in the same column.
:::

::: lean def:symr-young-diagram
:::

Column $j$ of the diagram has $\lambda'_j = |\{i : \lambda_i \ge j\}|$ boxes. These column lengths form the conjugate partition $\lambda'$ of $n$, and the diagram of $\lambda'$ is the reflection of the diagram of $\lambda$ in its diagonal. For example, $(3, 1, 1)' = (3, 1, 1)$ and $(3, 2)' = (2, 2, 1)$. Since reflecting twice gives back the diagram, $\lambda'' = \lambda$. We often identify a partition with its diagram.

The rest of the chapter attaches an irreducible character $\chi^\lambda$ to each partition $\lambda$. Here is the result for $S_3$ and $S_4$, which @sec:symr-characters proves. For $S_3$, $\chi^{(3)} = 1$, $\chi^{(1^3)} = \operatorname{sgn}$, and $\chi^{(2, 1)}$ is the character $2, 0, -1$ of degree $2$. For $S_4$, with the names of @sec:ctab-opening,
$$ \chi^{(4)} = 1, \quad \chi^{(3, 1)} = \chi_3, \quad \chi^{(2, 2)} = \chi_2, \quad \chi^{(2, 1, 1)} = \chi_3', \quad \chi^{(1^4)} = \operatorname{sgn} . $$
The degrees $1, 3, 2, 3, 1$ of these characters are the numbers of ways to fill the diagram with $1, 2, 3, 4$ so that the rows and the columns increase. This is no accident, and Chapter 9 proves it.

::: check chk:symr-opening
1. List the $11$ partitions of $6$ and give a permutation of each cycle type.
2. Compute $z_{(3, 1^3)}$, and the size of the class of $(1\ 2\ 3)$ in $S_6$.
3. Find the conjugate of $(4, 2, 1)$.
:::
