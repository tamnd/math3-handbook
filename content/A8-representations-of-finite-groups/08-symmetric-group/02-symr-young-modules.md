---
title: Young subgroups and permutation modules
---

The group $S_n$ has a permutation representation for each way to cut $\{1, \dots, n\}$ into blocks of given sizes. These representations are easy to write down, and their characters are easy to compute. This section builds them.

## Young subgroups

Let $\lambda = (\lambda_1, \dots, \lambda_k)$ be a partition of $n$. Cut $\{1, \dots, n\}$ into the blocks of consecutive numbers
$$ R_1 = \{1, \dots, \lambda_1\}, \quad R_2 = \{\lambda_1 + 1, \dots, \lambda_1 + \lambda_2\}, \quad \dots, \quad R_k . $$

::: definition def:symr-young-subgroup (Young subgroup)
The **Young subgroup** $S_\lambda$ is the subgroup of the permutations $\sigma \in S_n$ with $\sigma(R_i) = R_i$ for $i = 1, \dots, k$.
:::

::: lean def:symr-young-subgroup
:::

A permutation in $S_\lambda$ is a list of permutations of the blocks, one for each block. So $S_\lambda \cong S_{\lambda_1} \times \dots \times S_{\lambda_k}$, and $|S_\lambda| = \lambda_1! \cdots \lambda_k!$. For example, $S_{(n)} = S_n$, $S_{(1^n)} = 1$, and $S_{(2, 2)} = \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$. If $B_1, \dots, B_k$ are any blocks that cut $\{1, \dots, n\}$ with $|B_i| = \lambda_i$, choose $s \in S_n$ with $s(R_i) = B_i$. Then the stabilizer of all the $B_i$ is $sS_\lambda s^{-1}$. So the order of the blocks and the choice of their entries change $S_\lambda$ only by a conjugate.

## Tabloids

A filling of the diagram of $\lambda$ puts the numbers $1, \dots, n$ into its boxes, one number in each box. The group $S_n$ acts on fillings: $\sigma t$ replaces each entry $a$ of $t$ by $\sigma(a)$.

::: definition def:symr-tabloid (Tabloid)
Two fillings of $\lambda$ are row equivalent if each row of one holds the same set of numbers as the same row of the other. A **tabloid** of shape $\lambda$ is a class of row equivalent fillings. We write $\{t\}$ for the tabloid of a filling $t$.
:::

::: lean def:symr-tabloid
:::

So a tabloid is a list $(T_1, \dots, T_k)$ of disjoint sets with $|T_i| = \lambda_i$ that cover $\{1, \dots, n\}$: the rows of a filling, with no order inside a row. We draw it as the filling with lines between the rows only. The rule $\sigma\{t\} = \{\sigma t\}$ is well defined, since $\sigma$ maps equal rows to equal rows. The number of tabloids of shape $\lambda$ is the multinomial coefficient
$$ \frac{n!}{\lambda_1!\, \lambda_2! \cdots \lambda_k!} , $$
since the $n!$ fillings fall into classes of $\lambda_1! \cdots \lambda_k!$ fillings each. @fig:symr-tabloids shows the $6$ tabloids of shape $(2, 2)$.

::: figure fig:symr-tabloids {fig=a8-symr-tabloids width=0.95}
The six tabloids of shape $(2, 2)$. Each is a choice of the two numbers of the top row, and the other two numbers form the bottom row. The tabloid $\{1, 2\}$ over $\{3, 4\}$ is fixed by $S_{(2, 2)}$, and its orbit under $S_4$ is all six.
:::

## The permutation modules

::: definition def:symr-permutation-module (Young permutation module)
The **Young permutation module** $M^\lambda$ is the permutation representation of $S_n$ on the tabloids of shape $\lambda$, over $\mathbb{C}$ (@def:rgal-permutation). Its character is written $\xi^\lambda$.
:::

::: lean def:symr-permutation-module
:::

The action on tabloids is transitive, since $S_n$ is transitive on fillings. The tabloid $\{t_0\}$ with the rows $R_1, \dots, R_k$ has the stabilizer $S_\lambda$. By @prop:indr-induced-perm,
$$ M^\lambda \cong \operatorname{Ind}_{S_\lambda}^{S_n} 1, \qquad \xi^\lambda = \operatorname{Ind}_{S_\lambda}^{S_n} 1, \qquad \dim M^\lambda = \frac{n!}{\lambda_1! \cdots \lambda_k!} . $$
By @def:indr-permutation-character, $\xi^\lambda(\sigma)$ is the number of tabloids that $\sigma$ fixes. A tabloid $(T_1, \dots, T_k)$ is fixed exactly when $\sigma(T_i) = T_i$ for all $i$, that is, when each $T_i$ is a union of cycles of $\sigma$. So $\xi^\lambda(\sigma)$ is the number of ways to put the cycles of $\sigma$ into $k$ rows, such that the cycles in row $i$ have total length $\lambda_i$.

Three cases are familiar. A tabloid of shape $(n)$ has one row, so $M^{(n)}$ is the trivial representation. A tabloid of shape $(n - 1, 1)$ is determined by the entry of its second row, so $M^{(n - 1, 1)}$ is the permutation representation $\mathbb{C}^n$, and $\xi^{(n - 1, 1)}$ is the number of fixed points. A tabloid of shape $(1^n)$ is a filling, so $M^{(1^n)}$ is the regular representation.

Take $\lambda = (2, 2)$ and the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 2\ 3\ 4)$ of $S_4$. The cycles of $(1\ 2)$ are $\{1, 2\}$, $\{3\}$ and $\{4\}$. They fit into two rows of length $2$ in $2$ ways, with $\{1, 2\}$ on top or below. The element $(1\ 2)(3\ 4)$ also gives $2$, and the cycle types $(3, 1)$ and $(4)$ give $0$. So
$$ \xi^{(2, 2)} = 6, 2, 2, 0, 0 . $$
With the table of @sec:ctab-opening, $\langle \xi^{(2, 2)}, 1 \rangle = (6 + 12 + 6)/24 = 1$, $\langle \xi^{(2, 2)}, \chi_3 \rangle = (18 + 12 - 6)/24 = 1$, $\langle \xi^{(2, 2)}, \chi_2 \rangle = (12 + 12)/24 = 1$, and the other two products are $0$. So $\xi^{(2, 2)} = 1 + \chi_3 + \chi_2$, and the degrees add up to $6$.

::: algorithm alg:symr-young-character (Character of a Young permutation module)
Input: partitions $\mu$ and $\rho$ of $n$. Output: $\xi^\mu$ at a permutation of cycle type $\rho$.

1. Give row $r$ the room $\mu_r$.
2. Put the cycles of lengths $\rho_1, \rho_2, \dots$ one at a time into a row with enough room, in all possible ways, and lower the room of that row.
3. Count the ways in which every cycle finds a row.
:::

```go file=examples/A8/symmetric/symmetric.go region=young-character
room := append([]int(nil), mu...)
var count func(i int) int64
count = func(i int) int64 {
    if i == len(rho) {
        return 1
    }
    var s int64
    for r := range room {
        if room[r] >= rho[i] {
            room[r] -= rho[i]
            s += count(i + 1)
            room[r] += rho[i]
        }
    }
    return s
}
return count(0)
```

The total room is $n$, the sum of the cycle lengths, so every row is full at the end. The test of the package compares the count with the tabloids that a permutation fixes, for all $\mu$ and $\rho$ with $n \le 6$.

::: check chk:symr-young-modules
1. Compute $\dim M^{(3, 2)}$ and $\xi^{(3, 2)}$ at $(1\ 2)$.
2. Show that $\xi^{(n - 1, 1)} = 1 + \chi$ for an irreducible character $\chi$ when $n \ge 2$.
3. Why is $\xi^\lambda(\sigma) = 0$ when $\sigma$ has a cycle longer than $\lambda_1$?
:::
