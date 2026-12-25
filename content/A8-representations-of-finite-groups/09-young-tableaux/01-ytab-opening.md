---
title: Fillings of a diagram
---

Chapter 8 named the irreducible characters of $S_n$ but built no module for them. The trivial character, the sign and the standard character $\pi - 1$ come from modules that we know. For $\chi^{(2, 2)}$, @exr:symr-column-sums found a module inside $M^{(2, 2)}$ from signed sums over the columns of a filling. This chapter does the same for every partition. The first step is to name the fillings and the groups that they carry.

## Tableaux

Let $\lambda$ be a partition of $n$, identified with its Young diagram (@def:symr-young-diagram).

::: definition def:ytab-tableau (Young tableau)
A **Young tableau** of shape $\lambda$ is a filling of the diagram of $\lambda$ with the numbers $1, \dots, n$, one number in each box. We write $t(i, j)$ for the number in the box $(i, j)$.
:::

::: lean def:ytab-tableau
:::

So a Young tableau is a bijection from the boxes to $\{1, \dots, n\}$, and there are $n!$ of them for each shape. These are the fillings of @def:symr-tabloid. The group $S_n$ acts on them: $\sigma t$ is the tableau with $(\sigma t)(i, j) = \sigma(t(i, j))$. This action is free and transitive, so for two tableaux $t$ and $s$ of the same shape there is exactly one $\sigma$ with $s = \sigma t$.

::: definition def:ytab-standard (Standard Young tableau)
A Young tableau is a **standard Young tableau** if its numbers increase from left to right along each row and from top to bottom along each column.
:::

::: lean def:ytab-standard
:::

In a standard tableau the number $1$ sits in the box $(1, 1)$, and the number $n$ sits in a box that ends both its row and its column. The standard tableaux of shape $\lambda$ are the fillings that @sec:symr-lattice matched with the paths to $\lambda$ in Young's lattice. So their number is $f^\lambda$. For $(3, 2)$ the five standard tableaux of @fig:ytab-opening have the rows
$$ 123|45, \quad 124|35, \quad 125|34, \quad 134|25, \quad 135|24 , $$
where a bar separates the rows. For $(n)$ and $(1^n)$ there is one standard tableau, and for $(n - 1, 1)$ there are $n - 1$, one for each choice of the number $k \ge 2$ in the second row.

## Row and column groups

A tableau $t$ cuts $\{1, \dots, n\}$ in two ways: into the sets of numbers of its rows and into the sets of numbers of its columns.

::: definition def:ytab-row-column-groups (Row group and column group)
Let $t$ be a Young tableau. The row group $R_t$ is the group of the permutations $\sigma \in S_n$ that map the set of numbers of each row of $t$ onto itself. The column group $C_t$ is the group of the permutations that map the set of numbers of each column of $t$ onto itself.
:::

::: lean def:ytab-row-column-groups
:::

Let $t_0$ be the tableau with the numbers $1, \dots, n$ in order along the rows. Then $R_{t_0}$ is the Young subgroup $S_\lambda$ of @def:symr-young-subgroup. In general $R_t \cong S_{\lambda_1} \times S_{\lambda_2} \times \cdots$ and $C_t \cong S_{\lambda'_1} \times S_{\lambda'_2} \times \cdots$. Three facts are used again and again.

1. $R_{\sigma t} = \sigma R_t \sigma^{-1}$ and $C_{\sigma t} = \sigma C_t \sigma^{-1}$ for $\sigma \in S_n$. Indeed, the rows of $\sigma t$ are the images under $\sigma$ of the rows of $t$.
2. $R_t \cap C_t = 1$. A permutation in both groups keeps each number in its row and in its column, so in its box.
3. The tabloid $\{t\}$ of @def:symr-tabloid has the stabilizer $R_t$: $\sigma\{t\} = \{t\}$ exactly when $\sigma \in R_t$.

For example, let $t = 124|35$. Then $R_t$ permutes $\{1, 2, 4\}$ and $\{3, 5\}$, so $|R_t| = 3! \cdot 2! = 12$. The columns of $t$ are $\{1, 3\}$, $\{2, 5\}$ and $\{4\}$, so $C_t = \{1, (1\ 3), (2\ 5), (1\ 3)(2\ 5)\}$.

## Listing the standard tableaux

The paths of Young's lattice give a program that lists the standard tableaux. Put the numbers $1, 2, \dots, n$ in order. At each step, the boxes filled so far form a diagram, and the next number goes into a box that extends a row without passing the row above.

::: algorithm alg:ytab-standard (Standard Young tableaux of a shape)
Input: a partition $\lambda$ of $n$. Output: all standard Young tableaux of shape $\lambda$.

1. Start with empty rows, and put $k = 1$.
2. If $k > n$, record the tableau. Otherwise, for each row $i$ with fewer than $\lambda_i$ numbers, and either $i = 1$ or row $i - 1$ longer than row $i$, append $k$ to row $i$, go on with $k + 1$, and remove $k$ again.
:::

```go file=examples/A8/young/young.go region=standard
var place func(k int)
place = func(k int) {
    if k > n {
        c := make(Tableau, len(t))
        for i := range t {
            c[i] = append([]int(nil), t[i]...)
        }
        out = append(out, c)
        return
    }
    for i := range lam {
        if len(t[i]) < lam[i] && (i == 0 || len(t[i-1]) > len(t[i])) {
            t[i] = append(t[i], k)
            place(k + 1)
            t[i] = t[i][:len(t[i])-1]
        }
    }
}
place(1)
```

The condition on row $i - 1$ keeps the filled boxes a diagram, so the columns increase. The rows increase since numbers are appended in increasing order. The test of the package checks that the count is $f^\lambda$ for all $\lambda$ with $n \le 8$.

::: check chk:ytab-opening
1. List the standard tableaux of shape $(2, 2, 1)$.
2. Let $t = 13|24$. Find $R_t$ and $C_t$.
3. Show that $C_t = R_{t'}$, where $t'$ is the reflection of $t$ in the diagonal, a tableau of shape $\lambda'$.
:::
