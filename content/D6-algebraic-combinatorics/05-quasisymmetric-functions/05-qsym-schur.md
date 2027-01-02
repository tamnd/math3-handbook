---
title: Schur functions in the fundamental basis
---

A skew Schur function is symmetric, so it lies in $\operatorname{QSym}$. This section finds its expansion in the basis $F_\alpha$. There is one term for each standard tableau, and the index of the term is the descent set of the tableau. The proof is a bijection in the style of the fundamental lemma. It cuts a semistandard tableau into a standard tableau and a weakly increasing sequence.

## Descents of a standard tableau

We use the skew diagrams and skew tableaux of @def:ptab-skew-diagram and @def:ptab-skew-tableau. The cell $(r, c)$ lies in row $r$ and column $c$, and rows are counted from the top. Let $\operatorname{SYT}(\lambda/\mu)$ be the set of the standard tableaux of shape $\lambda/\mu$.

::: definition def:qsym-tableau-descent (Descent of a standard tableau) {lean="none: Mathlib has no skew tableaux"}
Let $T$ be a standard tableau of shape $\lambda/\mu$ with $n$ cells. A **descent of a standard tableau** $T$ is a number $j \in \{1, \dots, n - 1\}$ such that $j + 1$ lies in a lower row of $T$ than $j$. The descent set $\operatorname{Des}(T)$ is the set of the descents of $T$.
:::

The shape $(2, 1)$ has two standard tableaux. The tableau with rows $1\,2 \mid 3$ has the descent set $\{2\}$, and the tableau with rows $1\,3 \mid 2$ has the descent set $\{1\}$. The shape $(2, 2)$ also has two. The tableau with rows $1\,2 \mid 3\,4$ has the descent set $\{2\}$, and the tableau with rows $1\,3 \mid 2\,4$ has the descent set $\{1, 3\}$.

A step from $j$ to $j + 1$ can go down or up in the tableau, but not in every direction. The next lemma says where it can go.

::: lemma lem:qsym-descent-cells (Where the next entry lies) {lean="none: Mathlib has no skew tableaux"}
Let $T$ be a standard tableau of a skew shape, and let the entries $j$ and $j + 1$ lie in the cells $(r, c)$ and $(r', c')$.

1. If $j$ is a descent of $T$, then $r' > r$ and $c' \le c$: the entry $j + 1$ lies strictly lower and weakly to the left.
2. If $j$ is not a descent, then $r' \le r$ and $c' > c$: the entry $j + 1$ lies weakly higher and strictly to the right.
:::

::: proof
First a fact about the shape. Let $(r_1, c_1)$ and $(r_2, c_2)$ be cells of $\lambda/\mu$ with $r_1 \le r_2$ and $c_1 \le c_2$. Then each cell $(r, c)$ with $r_1 \le r \le r_2$ and $c_1 \le c \le c_2$ is in $\lambda/\mu$. Indeed, $(r, c)$ is in $\lambda$, since it lies weakly above and to the left of $(r_2, c_2) \in \lambda$. It is not in $\mu$, since it lies weakly below and to the right of $(r_1, c_1) \notin \mu$.

1. Here $r' > r$. Suppose $c' > c$. The cell $(r, c')$ lies in the rectangle of the two cells, so it is in the shape. Its entry is larger than $j$, because it is to the right of $j$ in row $r$. It is smaller than $j + 1$, because it is above $j + 1$ in column $c'$. No integer lies strictly between $j$ and $j + 1$, so $c' \le c$.
2. Here $r' \le r$. If $r' = r$, the rows increase, so $c' > c$. Let $r' < r$, and suppose $c' \le c$. The cell $(r', c)$ lies in the rectangle of the two cells, so it is in the shape. If $c' = c$, then $j + 1$ stands above $j$ in one column, which the columns forbid. If $c' < c$, the entry of $(r', c)$ is larger than $j + 1$, since it is to the right of $j + 1$ in its row. It is also smaller than $j$, since it is above $j$ in its column. This is impossible, so $c' > c$.
:::

## Standardization

A semistandard tableau can repeat entries. Standardization replaces the entries by $1, \dots, n$ and keeps their order, with a rule for equal entries.

::: definition def:qsym-standardization (Standardization) {lean="none: Mathlib has no skew tableaux"}
Let $U$ be a skew tableau of shape $\lambda/\mu$ with $n$ cells. Its **standardization** $\operatorname{std}(U)$ is the filling of the same shape with $1, \dots, n$ that is made as follows. First number the cells with the least entry of $U$ from left to right. Then number the cells with the next entry from left to right, and go on in this way.
:::

By @lem:ptab-strips the cells of $U$ with one entry $v$ form a horizontal strip, so no two of them lie in one column. Hence "from left to right" is a total order on them, and $\operatorname{std}(U)$ is well defined.

@fig:qsym-standardization shows an example. Let $U$ have the shape $(4, 3)/(2)$, with rows $\cdot\,\cdot\,1\,2 \mid 1\,1\,3$. The three cells with the entry $1$ are $(2, 1)$, $(2, 2)$ and $(1, 3)$, from left to right. They get the numbers $1, 2, 3$. The cell with $2$ gets $4$, and the cell with $3$ gets $5$. So $T = \operatorname{std}(U)$ has rows $\cdot\,\cdot\,3\,4 \mid 1\,2\,5$. Its only descent is $4$. The entries of $U$ in the cells of $1, 2, \dots, 5$ of $T$ are $1, 1, 1, 2, 3$. They increase weakly, and strictly from place $4$ to place $5$.

::: figure fig:qsym-standardization {fig=d6-qsym-standardization width=0.97}
Left: a skew tableau $U$ of shape $(4, 3)/(2)$; the two dashed cells belong to $\mu$. Right: its standardization $T$. The three entries $1$ of $U$ become $1, 2, 3$ from left to right, the entry $2$ becomes $4$, and the entry $3$ becomes $5$.
:::

The package sorts the cells by their entries and breaks ties by the column.

```go file=examples/D6/quasi/quasi.go region=standardize
sort.Slice(cs, func(a, b int) bool {
    if u[cs[a]] != u[cs[b]] {
        return u[cs[a]] < u[cs[b]]
    }
    return cs[a][1] < cs[b][1]
})
```

## The expansion

::: theorem thm:qsym-schur (Skew Schur functions in the basis F) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $\mu \subseteq \lambda$ be partitions and $n = \lvert \lambda/\mu \rvert$. Consider the pairs $(T, i)$ of a tableau $T \in \operatorname{SYT}(\lambda/\mu)$ and a sequence $i_1 \le \dots \le i_n$ of positive integers with $i_j < i_{j+1}$ for all $j \in \operatorname{Des}(T)$. These pairs are in bijection with the skew tableaux $U$ of shape $\lambda/\mu$. The bijection puts $T = \operatorname{std}(U)$, and $i_j$ is the entry of $U$ in the cell of $j$ in $T$. Hence

$$ s_{\lambda/\mu} = \sum_{T \in \operatorname{SYT}(\lambda/\mu)} F_{n, \operatorname{Des}(T)} . $$ {#eq:qsym-schur}
:::

::: proof
From $U$ to a pair. Let $T = \operatorname{std}(U)$ and let $i_j$ be the entry of $U$ in the cell of $j$.

1. $T$ is standard. In a row the entries of $U$ increase weakly. So a cell to the right gets a larger number, either by its entry or by the rule for equal entries. In a column the entries of $U$ increase strictly, so a lower cell gets a larger number.
2. The sequence $i$ increases weakly, since the numbering goes through the entries of $U$ in increasing order. Let $j \in \operatorname{Des}(T)$ and suppose $i_j = i_{j+1}$. Then the rule for equal entries puts $j + 1$ strictly to the right of $j$. But by part 1 of @lem:qsym-descent-cells, $j + 1$ lies weakly to the left of $j$. So $i_j < i_{j+1}$.

From a pair to $U$. Let $(T, i)$ be a pair and write $i_j$ into the cell of $j$ in $T$. Call this filling $U$. Along a row the numbers of $T$ increase, and so the values $i_j$ increase weakly. Let the cells of $j < k$ lie in one column, $j$ above $k$. Suppose $i_j = i_k$. Then $i_j = i_{j+1} = \dots = i_k$, so none of $j, \dots, k - 1$ is a descent. By part 2 of @lem:qsym-descent-cells each step from $j$ to $k$ moves strictly to the right. Then $k$ is not in the column of $j$, which is false. So $i_j < i_k$, and $U$ is a skew tableau.

The maps are inverse. Start with $(T, i)$ and let $v$ be a value of the sequence. The numbers $j$ with $i_j = v$ form a run $a, a + 1, \dots, b$ without descents. By part 2 of the lemma, their cells go strictly from left to right. So standardization gives them the numbers $a, \dots, b$ in this order, and the cells with smaller values get smaller numbers. Hence $\operatorname{std}(U) = T$, and the entries give back $i$. In the other direction, the pair made from $U$ writes each entry of $U$ back into its own cell.

The monomial $x^U$ is $x_{i_1} \cdots x_{i_n}$. So the tableaux $U$ with $\operatorname{std}(U) = T$ contribute the terms of $F_{n, \operatorname{Des}(T)}$, and @def:schf-schur gives @eq:qsym-schur.
:::

For the shapes above, @eq:qsym-schur gives

$$ s_{21} = F_{3, \{2\}} + F_{3, \{1\}} = F_{21} + F_{12} , \qquad s_{22} = F_{4, \{2\}} + F_{4, \{1, 3\}} = F_{22} + F_{121} . $$

The package tests @eq:qsym-schur on $1872$ pairs $(\lambda, \mu)$. These are all pairs with $1 \le \lvert \lambda/\mu \rvert = m \le 5$ and $\lvert \lambda \rvert \le 2m + 2$. For each pair it counts the skew tableaux directly and compares with the sum over the standard tableaux.

## Kostka numbers from descents

The coefficient of a monomial in $s_{\lambda/\mu}$ now has a second description.

::: corollary cor:qsym-kostka-descent (Kostka numbers by descent sets) {lean="none: Mathlib has no skew tableaux"}
Let $\mu \subseteq \lambda$, $n = \lvert \lambda/\mu \rvert \ge 1$ and $\alpha \vDash n$. Then

$$ K_{\lambda/\mu, \alpha} = \#\{T \in \operatorname{SYT}(\lambda/\mu) : \operatorname{Des}(T) \subseteq D(\alpha)\} . $$ {#eq:qsym-kostka-descent}

The right side does not change if we permute the parts of $\alpha$.
:::

::: proof
By @prop:schf-symmetric the coefficient of $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ in $s_{\lambda/\mu}$ is $K_{\lambda/\mu, \alpha}$. This is the coefficient of $M_\alpha$. By part 2 of @prop:qsym-bases the function $F_{n, D}$ contains $M_\alpha$ once if $D \subseteq D(\alpha)$, and not at all otherwise. Apply this to each term of @eq:qsym-schur. The second claim holds because $s_{\lambda/\mu}$ is symmetric, so $K_{\lambda/\mu, \alpha}$ depends only on the multiset of the parts of $\alpha$.
:::

For $\lambda = (2, 1)$, $\mu = \varnothing$ and $\alpha = (1, 2)$, the set $D(\alpha) = \{1\}$ contains the descent set of $1\,3 \mid 2$ only. For $\alpha = (2, 1)$, the set $\{2\}$ contains the descent set of $1\,2 \mid 3$ only. Both counts are $1$, as the corollary says. If $\alpha$ is a partition, the left side is the Kostka number $K_{\lambda\alpha}$ of @eq:schf-kostka.

::: check chk:qsym-schur
1. List the standard tableaux of shape $(3, 1)$ with their descent sets, and expand $s_{31}$ in the basis $F_\alpha$.
2. Standardize the tableau with rows $1\,1\,2 \mid 2\,3$, and find its descent set.
3. Use @eq:qsym-kostka-descent to find $K_{31, (2, 2)}$.
:::
