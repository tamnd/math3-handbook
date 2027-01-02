---
title: Matrices
---

Knuth extended the correspondence from words to matrices [@knuth1970]. Then both tableaux become semistandard, and the bijection proves the Cauchy identity of Chapter 4 by counting. In this section a matrix $A = (a_{ij})_{i, j \ge 1}$ has entries in $\mathbb{N}$, and only finitely many of them are nonzero. Its row sums are $r_i = \sum_j a_{ij}$, and its column sums are $c_j = \sum_i a_{ij}$. Chapter 3 calls such a table with given row sums and column sums a [[contingency-table|contingency table]].

## Two-line arrays

The *two-line array* of $A$ lists each pair $(i, j)$ exactly $a_{ij}$ times, as a column with $i$ on top and $j$ below. The columns come in lexicographic order: first by the top entry, and for equal top entries by the bottom entry. We write the array as

$$ \begin{pmatrix} i_1 & i_2 & \cdots & i_N \\ j_1 & j_2 & \cdots & j_N \end{pmatrix} , \qquad N = \sum_{i, j} a_{ij} . $$

So $i_1 \le i_2 \le \dots \le i_N$, and $j_k \le j_{k+1}$ whenever $i_k = i_{k+1}$. Conversely, each array with these two properties comes from exactly one matrix: $a_{ij}$ is the number of columns equal to $(i, j)$. A permutation $w \in S_n$ gives the array with the top line $1, 2, \dots, n$ and the bottom line $w_1, \dots, w_n$. This is the array of the permutation matrix with $a_{i, w_i} = 1$.

Now insert the bottom line and record the top line. Let $P_0 = Q_0 = \varnothing$. For $k = 1, \dots, N$, let $P_k = P_{k-1} \leftarrow j_k$, and let $Q_k$ be $Q_{k-1}$ with the entry $i_k$ in the new cell of $P_k$. The pair of $A$ is $(P, Q) = (P_N, Q_N)$. For a permutation matrix, this is the pair $(P(w), Q(w))$ of @sec:rskc-robinson-schensted.

Take the matrix with the rows $1\;2$ and $1\;0$. Its array has the top line $1, 1, 1, 2$ and the bottom line $1, 2, 2, 1$. The insertions give $P = 1$, then $1\,2$, then $1\,2\,2$, and last $1\,1\,2 \mid 2$, because the final $1$ bumps a $2$ into row $2$. The first three new cells are in row $1$ and get the entry $1$ in $Q$. The last new cell is $(2, 1)$, with the entry $2$. So $P = 1\,1\,2 \mid 2$ and $Q = 1\,1\,1 \mid 2$. The entries $1$ and $2$ occur twice each in $P$, once for each unit of the column sums $c_1 = c_2 = 2$. In $Q$ the entry $1$ occurs three times and $2$ once, as the row sums $r_1 = 3$ and $r_2 = 1$ say. @fig:rskc-array shows a larger example.

::: figure fig:rskc-array {fig=d6-rskc-array width=0.97}
Left: a matrix $A$ with the rows $1\;0\;1$, $1\;1\;0$ and $0\;1\;1$. Middle, after an arrow: its two-line array, with the top line $1\,1\,2\,2\,3\,3$ and the bottom line $1\,3\,1\,2\,2\,3$. Right, after a second arrow: the tableau $P$ with the rows $1\,1\,2\,2\,3 \mid 3$, and below it the tableau $Q$ with the rows $1\,1\,2\,3\,3 \mid 2$. Each of $1, 2, 3$ occurs twice in $P$ and twice in $Q$, since all row sums and column sums of $A$ are $2$.
:::

Our program computes the pair with the following loop. It is the same loop for words, where the top line is $1, 2, \dots, n$.

```go file=examples/D6/rsk/rsk.go region=rsk-array
for k := range bottom {
    var r int
    p, r, _ = insert(p, bottom[k], dual)
    if r == len(q) {
        q = append(q, nil)
    }
    q[r] = append(q[r], top[k]) // Q gets the new cell of P
}
```

## The bijection

::: theorem thm:rskc-rsk (The RSK correspondence) {lean="none: Mathlib has no row insertion"}
Consider the matrices with entries in $\mathbb{N}$ and finitely many nonzero entries. The map $A \mapsto (P, Q)$ is a bijection from these matrices to the pairs $(P, Q)$ of semistandard tableaux of the same shape. The number of entries $j$ in $P$ is the column sum $c_j$ of $A$. The number of entries $i$ in $Q$ is the row sum $r_i$. In particular, the $m \times n$ matrices correspond to the pairs in which $P$ has entries at most $n$ and $Q$ has entries at most $m$.

This bijection is the **RSK correspondence**, after Robinson, Schensted and Knuth.
:::

The plan of the proof has four steps:

1. The pair has the stated weights, and $Q$ is semistandard, since each block of equal top entries fills a horizontal strip.
2. An inverse map removes the cells of the greatest entry of $Q$ from right to left.
3. The inverse map undoes the insertion, by induction on $N$.
4. The inverse map always gives a two-line array in lexicographic order, and the insertion of this array gives back the pair.

::: proof
Step 1. $P$ is semistandard by @prop:rskc-insertion, and its entries are the letters $j_1, \dots, j_N$. The letter $j$ occurs $c_j$ times among them. The entries of $Q$ are $i_1, \dots, i_N$, and $i$ occurs $r_i$ times. Let $\lambda^{(i)}$ be the shape of $P_k$ after the last column with top entry at most $i$. The columns with top entry $i$ form a block, and their bottom entries increase weakly. By the remark after @lem:rskc-row-bumping, their new cells form the horizontal strip $\lambda^{(i)}/\lambda^{(i-1)}$. These cells are exactly the cells of $Q$ with the entry $i$. So $Q$ is a semistandard tableau by @lem:ptab-strips.

Step 2. Let $(P, Q)$ be a pair of semistandard tableaux of the same shape with $N \ge 1$ cells. Let $i$ be the greatest entry of $Q$, and let $c$ be the rightmost cell of $Q$ with the entry $i$. Then $c$ is a corner. A cell right of $c$ would have an entry $\ge i$, so equal to $i$, against the choice of $c$. A cell below $c$ would have an entry greater than $i$. Reverse bumping from $c$ in $P$ gives a tableau $P'$ and a letter $j$. Let $Q'$ be $Q$ without the cell $c$. Then $(P', Q')$ is again a pair of semistandard tableaux of the same shape. The map $\Phi(P, Q) = \bigl( (P', Q'), (i, j) \bigr)$ splits off the last column $(i, j)$. Repeat it $N$ times. This gives columns $(i_N, j_N), (i_{N-1}, j_{N-1}), \dots, (i_1, j_1)$ in this order.

Step 3. Let $A$ have the array with the columns $(i_k, j_k)$, and let $(P, Q)$ be its pair. The greatest entry of $Q$ is $i_N$. The cells of $Q$ with the entry $i_N$ were created by the last block of columns, from left to right by step 1. So the rightmost of them is the new cell of $P_N = P_{N-1} \leftarrow j_N$. By @prop:rskc-insertion, reverse bumping from this cell gives back $P_{N-1}$ and $j_N$, and $Q'$ is $Q_{N-1}$. So $\Phi(P, Q) = ((P_{N-1}, Q_{N-1}), (i_N, j_N))$, and by induction on $N$ the repeated map gives back the array of $A$.

Step 4. Let $(P, Q)$ be any pair with $N$ cells, and let $\Phi$ split off $(i, j)$ with the cell $c$. If $N \ge 2$, let $\Phi(P', Q')$ split off $(i', j')$ with the cell $c'$. First, $i' \le i$, since $i$ is the greatest entry of $Q$. Next suppose $i' = i$. Then $c'$ is the rightmost cell with the entry $i$ in $Q'$. The cells of $Q$ with the entry $i$ lie in different columns, and $c$ is the rightmost of them. So $c'$ lies strictly left of $c$. It also lies weakly below $c$. Otherwise take the cell in the row of $c$ and the column of $c'$. Its entry in $Q$ would be greater than $i$, by the column of $c'$. It would also be at most $i$, by the row of $c$. Let $P''$ be the first part of $\Phi(P', Q')$. By @prop:rskc-insertion, $P$ arises from $P''$ by inserting $j'$ and then $j$, with the new cells $c'$ and then $c$. If $j' > j$, part 2 of @lem:rskc-row-bumping puts $c$ strictly below $c'$, which is false. So $j' \le j$. Hence the columns come out in lexicographic order, and they form the array of a matrix $A$. By induction on $N$, the insertion of the first $N - 1$ columns of this array gives $(P', Q')$. Then the insertion of $j$ creates the cell $c$ by @prop:rskc-insertion, and $Q$ gets the entry $i$ there. So the pair of $A$ is $(P, Q)$.

Steps 3 and 4 show that the insertion and the repeated map $\Phi$ are inverse to each other. For $m \times n$ matrices, all top entries are at most $m$ and all bottom entries are at most $n$, and conversely.
:::

For the matrix with the rows $1\;2$ and $1\;0$, the inverse map starts with $P = 1\,1\,2 \mid 2$ and $Q = 1\,1\,1 \mid 2$. The greatest entry $2$ of $Q$ is in the cell $(2, 1)$. Reverse bumping takes $2$ out of this cell, and $2$ takes the place of the rightmost $1$ in row $1$. So the last column is $(2, 1)$, and the rest is $P = 1\,2\,2$, $Q = 1\,1\,1$. The three cells of row $1$ then give the columns $(1, 2)$, $(1, 2)$ and $(1, 1)$, in this order. Our test program checked the bijection in both directions. It took all pairs of semistandard tableaux of one shape with at most $5$ cells and entries at most $3$. It also took $1500$ random matrices of size at most $4 \times 4$ with entries at most $3$.

## The Cauchy identity by counting

For a semistandard tableau $T$ we write $x^T = \prod_i x_i^{\alpha_i}$, where $\alpha_i$ is the number of entries $i$ of $T$. So $s_\lambda(x) = \sum_T x^T$ over the semistandard tableaux of shape $\lambda$ (@def:schf-schur).

::: corollary cor:rskc-cauchy (The Cauchy identity by the RSK correspondence) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} s_\lambda(x) \, s_\lambda(y) . $$

Let $\alpha$ and $\beta$ be sequences in $\mathbb{N}$ with finitely many nonzero terms. Count the matrices with the row sums $\alpha$ and the column sums $\beta$. Their number is the number of pairs $(P, Q)$ of semistandard tableaux of the same shape in which $P$ has the weight $\beta$ and $Q$ has the weight $\alpha$.
:::

::: proof
Expand each factor as $1/(1 - x_i y_j) = \sum_{a \ge 0} (x_i y_j)^a$. A term of the product picks an exponent $a_{ij} \ge 0$ for each pair $(i, j)$, with only finitely many $a_{ij} \ne 0$. It is the monomial $\prod_{i, j} (x_i y_j)^{a_{ij}} = x^{r} y^{c}$, where $r$ and $c$ are the row sums and the column sums of $A = (a_{ij})$. A monomial $x^r y^c$ comes from only finitely many matrices. Indeed, $a_{ij} \ne 0$ only if $r_i \ne 0$ and $c_j \ne 0$, and all entries are at most $\sum_i r_i$. So the product is $\sum_A x^{r(A)} y^{c(A)}$ in $\mathbb{Z}[\![x, y]\!]$. By @thm:rskc-rsk, the pair $(P, Q)$ of $A$ has $x^Q = x^{r(A)}$ and $y^P = y^{c(A)}$, and each pair of the same shape comes from exactly one $A$. Hence

$$ \sum_A x^{r(A)} y^{c(A)} = \sum_\lambda \sum_{P, Q} x^Q y^P = \sum_\lambda s_\lambda(x) \, s_\lambda(y) , $$

where $P$ and $Q$ run over the semistandard tableaux of shape $\lambda$. The coefficient of $x^\alpha y^\beta$ on both sides gives the second statement.
:::

Chapter 4 proved the same identity (@thm:schf-cauchy) from the alternants, and Chapter 3 wrote the left side as $\sum_\lambda h_\lambda(x) m_\lambda(y)$ (@thm:hinn-cauchy-kernel). The proof here uses no algebra at all. It matches the terms of the two sides one by one. For the matrix of @fig:rskc-array, the term $x_1^2 x_2^2 x_3^2 \, y_1^2 y_2^2 y_3^2$ on the left matches the term $x^Q y^P$ of the pair in the figure.

::: check chk:rskc-rsk
1. Write down the two-line array of the matrix with the rows $0\;2$ and $1\;1$.
2. Compute the pair $(P, Q)$ of the matrix in item 1, and check the weights.
3. Count the $2 \times 2$ matrices with the row sums $(1, 1)$ and the column sums $(1, 1)$. Then count the pairs of semistandard tableaux of the same shape in which $P$ and $Q$ both have the weight $(1, 1)$.
:::
