---
title: The Murnaghan-Nakayama rule
---

The hook length formula gives $\chi^\lambda(1)$. The values of $\chi^\lambda$ at the other classes come from a rule that removes one cycle at a time, and one strip of boxes from the diagram for each cycle.

## Border strips

Let $\nu \subseteq \lambda$ be partitions, with the diagram of $\nu$ inside that of $\lambda$. The skew diagram $\lambda/\nu$ is the set of the boxes of $\lambda$ that are not in $\nu$. Two boxes are adjacent if they share an edge.

::: definition def:ytab-border-strip (Border strip)
A skew diagram $\gamma = \lambda/\nu$ is a **border strip** of $\lambda$ if it has these properties. It is not empty, any two of its boxes are joined by a chain of adjacent boxes of $\gamma$, and it contains no $2 \times 2$ square of boxes. Its size $|\gamma|$ is the number of its boxes, and its height $\operatorname{ht}(\gamma)$ is the number of its rows minus $1$.
:::

::: lean def:ytab-border-strip
:::

A border strip is also called a rim hook. It runs along the lower right edge of $\lambda$, and removing it leaves the diagram $\nu$. @fig:ytab-border-strips shows the three border strips of size $3$ of $(4, 3, 2, 1)$.

::: figure fig:ytab-border-strips {fig=a8-ytab-border-strips width=0.95}
The three border strips of size $3$ of $(4, 3, 2, 1)$, shaded. Removing them leaves $(2, 2, 2, 1)$, $(4, 1, 1, 1)$ and $(4, 3)$. Each strip covers two rows, so each has the height $1$.
:::

The strips of size $1$ are the corners, with the height $0$. A diagram $\lambda$ is itself a border strip exactly when it has no $2 \times 2$ square, that is, when $\lambda = (n - k, 1^k)$ is a hook. Its height is then $k$.

## The rule

::: theorem thm:ytab-murnaghan-nakayama (The Murnaghan-Nakayama rule) {lean="none: Mathlib does not have the Murnaghan-Nakayama rule, and its proof is long and left to a later pass"}
Let $\lambda$ be a partition of $n$, and let $\sigma \in S_n$ have the cycles of the lengths $\rho_1, \dots, \rho_l$, in any order. Let $\sigma'$ be a permutation of $n - \rho_1$ numbers with the cycles of the lengths $\rho_2, \dots, \rho_l$. Then
$$ \chi^\lambda(\sigma) = \sum_\gamma (-1)^{\operatorname{ht}(\gamma)}\,\chi^{\lambda \setminus \gamma}(\sigma') , $$ {#eq:ytab-murnaghan-nakayama}
where $\gamma$ runs over the border strips of $\lambda$ of size $\rho_1$, $\lambda \setminus \gamma$ is the diagram that remains, and $\chi^\emptyset = 1$.
:::

We state the rule without proof. @exr:ytab-mn-proof outlines a proof from the formula of Frobenius, and @exr:ytab-n-cycle-mn proves the case of one cycle from the rule. This is the **Murnaghan-Nakayama rule**. For $\rho_1 = 1$, the strips are the corners, and the rule is the branching rule of @thm:ytab-branching at $\sigma \in S_{n - 1}$.

Repeated use of the rule gives a sum over chains of strips, which @fig:ytab-mn draws as a tree. Each path from the root to the empty diagram contributes the product of its signs. Take $\lambda = (3, 3)$ and the cycle type $(2, 2, 2)$. The two strips of size $2$ of $(3, 3)$ leave $(3, 1)$ with the height $0$ and $(2, 2)$ with the height $1$. Then $\chi^{(3, 1)}$ at $(2, 2)$ is $-1$, and $\chi^{(2, 2)}$ at $(2, 2)$ is $1 + 1 = 2$. So
$$ \chi^{(3, 3)}\big((1\ 2)(3\ 4)(5\ 6)\big) = -1 - 2 = -3 , $$
the value in the table of $S_6$ that @alg:symr-gram-schmidt computes in @exr:symr-s6-table.

::: figure fig:ytab-mn {fig=a8-ytab-mn width=0.95}
The tree of the Murnaghan-Nakayama rule for $\chi^{(3, 3)}$ at the cycle type $(2, 2, 2)$. Each edge removes a border strip of size $2$ and carries its sign $(-1)^{\operatorname{ht}}$. The three paths to the empty diagram give $-1$, $-1$ and $-1$, so the value is $-3$.
:::

## The value at an n-cycle

::: proposition prop:ytab-n-cycle (Characters at an $n$-cycle) {lean="none: the proof rests on the Murnaghan-Nakayama rule, which is left to a later pass"}
Let $c \in S_n$ be an $n$-cycle. Then $\chi^\lambda(c) = (-1)^k$ if $\lambda = (n - k, 1^k)$ for some $k$, and $\chi^\lambda(c) = 0$ otherwise.
:::

::: proof
A tabloid of shape $\mu$ is fixed by $c$ only if each row is a union of cycles of $c$, so $\xi^\mu(c) = 1$ if $\mu = (n)$, and $0$ otherwise. By @thm:ytab-young-rule,
$$ \sum_\lambda K_{\lambda\mu}\,\chi^\lambda(c) = \xi^\mu(c) \qquad (\mu \vdash n) . $$
The Kostka matrix is unitriangular, so it is invertible, and these equations determine the $\chi^\lambda(c)$. So it suffices to check that the claimed values solve them. Let $\mu$ have $l$ parts. In a filling of $(n - k, 1^k)$ with content $\mu$ counted by $K$, the $1$s fill the start of the first row. The first column below them holds $k$ distinct numbers of $\{2, \dots, l\}$ in increasing order, and the other numbers fill the first row in increasing order. Each choice of the $k$ numbers gives one filling, so $K_{(n - k, 1^k)\mu} = \binom{l - 1}{k}$. Then
$$ \sum_k (-1)^k\binom{l - 1}{k} = (1 - 1)^{l - 1} , $$
which is $1$ if $l = 1$, that is, $\mu = (n)$, and $0$ otherwise.
:::

For instance, $\chi^{(3, 2)}$ vanishes at a $5$-cycle. The rule says the same, since $(3, 2)$ contains a $2 \times 2$ square and so has no border strip of size $5$.

## Computing the table

For the program, store a partition with $k$ parts as the set of the $k$ numbers $\lambda_i + k - i$. These numbers are distinct, and the diagram is recovered from them. Removing a border strip of size $r$ lowers one of the numbers by $r$ to a place that is not in the set and is at least $0$. Its height is the number of elements of the set strictly between the old and the new place. @exr:ytab-mn-proof asks for a proof of these facts.

::: algorithm alg:ytab-mn (Characters by the Murnaghan-Nakayama rule)
Input: a partition $\lambda$ and a cycle type $\rho$ of the same size. Output: the value of $\chi^\lambda$ at the class $\rho$.

1. If $\rho$ is empty, return $1$ if $\lambda$ is empty and $0$ otherwise. If the value for $\lambda$ and $\rho$ is in the memory, return it.
2. For each number $b$ of the set of $\lambda$ with $b - \rho_1 \ge 0$ not in the set, replace $b$ by $b - \rho_1$, count the height, and add the signed value for the new diagram at $(\rho_2, \dots)$.
3. Store the sum in the memory and return it.
:::

```go file=examples/A8/young/young.go region=mn
r := rho[0]
var chi int64
for i, b := range beta {
    if b-r < 0 || used[b-r] {
        continue
    }
    height := 0
    for _, c := range beta {
        if b-r < c && c < b {
            height++
        }
    }
    nb := append([]int(nil), beta...)
    nb[i] = b - r
    sort.Sort(sort.Reverse(sort.IntSlice(nb)))
    var nu Partition
    for j, c := range nb {
        if p := c - (k - 1 - j); p > 0 {
            nu = append(nu, p)
        }
    }
    term := Char(nu, rho[1:])
    if height%2 == 1 {
        term = -term
    }
    chi += term
}
```

The memory keeps the values for the smaller diagrams, which many branches of the tree share. The test checks that the rule gives the table of @alg:symr-gram-schmidt for all $n \le 7$, which includes the table of $S_6$ of @exr:symr-s6-table. It also checks @prop:ytab-n-cycle for $n \le 9$.

::: check chk:ytab-mn
1. Find the border strips of size $2$ of $(3, 2)$ and their heights.
2. Compute $\chi^{(3, 2)}$ at the cycle type $(2, 2, 1)$ by the rule.
3. Use @prop:ytab-n-cycle to find $\chi^{(2, 1, 1)}$ and $\chi^{(2, 2)}$ at a $4$-cycle.
:::
