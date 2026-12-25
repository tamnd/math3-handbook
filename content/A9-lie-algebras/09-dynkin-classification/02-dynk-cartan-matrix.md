---
title: Cartan matrices
---

A base has $n$ vectors, and we put their pairings in a square matrix.

## The matrix of a base

::: definition def:dynk-cartan-matrix (Cartan matrix)
Let $\alpha_1, \dots, \alpha_n$ be the elements of a base $\Delta$ of $\Phi$, in a fixed order. The **Cartan matrix** of the base is the matrix $C = (c_{ij})$ with $c_{ij} = \langle\alpha_i, \alpha_j\rangle$.
:::

::: lean def:dynk-cartan-matrix
:::

The first index is the root in the linear place. The second one is the root by whose squared length we divide:
$$ c_{ij} = \frac{2(\alpha_i, \alpha_j)}{(\alpha_j, \alpha_j)}, \qquad s_{\alpha_j}(\alpha_i) = \alpha_i - c_{ij}\alpha_j . $$ {#eq:dynk-entry}
This is the convention of Bourbaki and Humphreys. Some books use the transposed matrix.

Another order of the base permutes the rows and the columns of $C$ in the same way. We call this a reordering of $C$.

What do the entries look like? The diagonal entries are $2$. Let $i \neq j$. By @lem:rsys-obtuse, $(\alpha_i, \alpha_j) \leq 0$, so $c_{ij}$ and $c_{ji}$ are $\leq 0$, and either both are $0$ or none is. By @prop:rsys-pairs the product $c_{ij}c_{ji}$ is $0$, $1$, $2$ or $3$. So a pair $(c_{ij}, c_{ji})$ of entries that are not $0$ is $(-1, -1)$, or it is $(-1, -m)$ or $(-m, -1)$ with $m \in \{2, 3\}$.

::: example ex:dynk-rank-two-matrices (Rank 2)
For $A_1 \times A_1$ both entries off the diagonal are $0$, and for $A_2$ they are $-1$. The base $\alpha_1 = \varepsilon_1 - \varepsilon_2$, $\alpha_2 = \varepsilon_2$ of $B_2$ has $(\alpha_1, \alpha_2) = -1$. So $c_{12} = -2/1 = -2$ and $c_{21} = -2/2 = -1$. For $G_2$ we take $\alpha_1$ and $\alpha_2$ from @ex:rsys-g2-coordinates. The matrices of $B_2$ and $G_2$ are
$$ \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}, \qquad \begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix} . $$
In $B_2$ the second root is short, and in $G_2$ the first one. In both cases the entry below $-1$ stands in the column of the short root, because we divide by its squared length.
:::

@fig:dynk-cartan-g2 shows the matrix of $G_2$ beside its diagram and its two simple roots.

::: figure fig:dynk-cartan-g2 {fig=a9-dynk-cartan-g2 width=1}
The Cartan matrix of $G_2$ (a), its diagram (b) and its root system (c), with the simple roots $\alpha_1$ (short) and $\alpha_2$ (long). The entry $-3$ says that the reflection of $\alpha_1$ moves $\alpha_2$ to $\alpha_2 + 3\alpha_1$, along the dashed line.
:::

::: example ex:dynk-classical-matrices (The classical types)
For the bases of @prop:rsys-classical, neighbors in the chain $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3, \dots$ have the inner product $-1$ and the length $\sqrt2$, so their entries are $-1$. Two roots of the chain that are not neighbors are orthogonal. This gives $A_n$. In the other types the last root $\alpha_n$ is different.

- In $B_n$, $\alpha_n = \varepsilon_n$ has $(\alpha_{n-1}, \alpha_n) = -1$ and $(\alpha_n, \alpha_n) = 1$. So $c_{n-1,n} = -2$ and $c_{n,n-1} = -1$.
- In $C_n$, $\alpha_n = 2\varepsilon_n$ has $(\alpha_{n-1}, \alpha_n) = -2$ and $(\alpha_n, \alpha_n) = 4$. So $c_{n-1,n} = -1$ and $c_{n,n-1} = -2$.
- In $D_n$ with $n \geq 3$, $\alpha_n = \varepsilon_{n-1} + \varepsilon_n$ is orthogonal to $\alpha_{n-1}$ and has the inner product $-1$ with $\alpha_{n-2}$. So $c_{n-2,n} = c_{n,n-2} = -1$.

These are the integers that the rule of Section 9.1 reads from the first four diagrams of @fig:dynk-opening.
:::

A program computes the matrix from the vectors with exact fractions.

::: algorithm alg:dynk-cartan (Cartan matrix and diagram of a base)
Input: a base $\alpha_1, \dots, \alpha_n$. Output: the matrix $C$ and the list of the edges of the diagram.

1. For all $i$ and $j$ compute $c_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_j, \alpha_j)$.
2. For each pair $i < j$ with $c_{ij} \neq 0$ record $c_{ij}c_{ji}$ lines between $i$ and $j$. If $c_{ij} < -1$, record an arrow from $i$ to $j$. If $c_{ji} < -1$, record one from $j$ to $i$.
:::

```go file=examples/A9/dynkin/dynkin.go region=cartan
for i := range base {
    c[i] = make([]int, n)
    for j := range base {
        c[i][j] = int(rootsys.Pairing(base[i], base[j]).Num().Int64())
    }
}
```

## The matrix determines the root system

The Cartan matrix contains only $n^2$ integers. In @ex:rsys-g2-positive two of them were enough to find all roots of $G_2$. This works in general.

::: theorem thm:dynk-cartan-determines (The Cartan matrix determines the root system)
Let $\alpha_1, \dots, \alpha_n$ be a base of $\Phi$ in $E$, and let $\alpha'_1, \dots, \alpha'_n$ be a base of a root system $\Phi'$ in $E'$. Suppose that the two Cartan matrices are equal. Then the linear map $f \colon E \to E'$ with $f(\alpha_i) = \alpha'_i$ for all $i$ is an isomorphism from $\Phi$ to $\Phi'$.
:::

::: proof
By (B1), $f$ is a linear isomorphism. Let $(c_{ij})$ be the common Cartan matrix.

*The positive roots.* We show by induction on $h \geq 1$: for integers $k_i \geq 0$ with $\sum k_i = h$, the vector $\sum k_i\alpha_i$ is a root exactly when $\sum k_i\alpha'_i$ is a root. For $h = 1$ both are simple roots. Suppose that the claim holds for all sums up to $h$.

Let $\beta = \sum k_j\alpha_j$ be a root of height $h$. By induction $f(\beta)$ is a root. Fix $i$. We claim that $\beta + \alpha_i \in \Phi$ exactly when $f(\beta) + \alpha'_i \in \Phi'$. If $\beta = \alpha_i$, both are false by (R2). Otherwise let $r$ and $q$ be the numbers of the string of $\beta$ along $\alpha_i$. Since $\beta$ is not a multiple of $\alpha_i$, it has a positive coefficient at another simple root. So $\beta - j\alpha_i$ with $j \geq 1$ can be a root only if it is positive, and then its height is less than $h$. By induction $\beta - j\alpha_i$ is a root exactly when $f(\beta) - j\alpha'_i$ is one. So $r$ is the same number for the string of $f(\beta)$ along $\alpha'_i$. Also
$$ \langle\beta, \alpha_i\rangle = \sum_j k_jc_{ji} = \langle f(\beta), \alpha'_i\rangle . $$
By @prop:rsys-strings, $q = r - \langle\beta, \alpha_i\rangle$ is the same number for both strings. The vector $\beta + \alpha_i$ is a root exactly when $q \geq 1$, and this proves the claim.

By part 2 of @prop:rsys-add-simple, every positive root of height $h + 1$ is $\beta + \alpha_i$ for a root $\beta$ of height $h$ and some $i$, and the same holds in $\Phi'$. So the statement holds for $h + 1$.

*All roots and their pairings.* The induction shows that $f$ maps the positive roots of $\Phi$ onto those of $\Phi'$. With the negatives we get $f(\Phi) = \Phi'$. Let $\alpha, \beta \in \Phi$. If $\beta = \pm\alpha$, then $\langle\beta, \alpha\rangle = \pm2 = \langle f(\beta), f(\alpha)\rangle$. Otherwise $\langle\beta, \alpha\rangle = r - q$ by @prop:rsys-strings. Since $f(\beta + i\alpha) = f(\beta) + if(\alpha)$ and $f(\Phi) = \Phi'$, the two strings have the same $r$ and the same $q$. So the pairings agree.
:::

::: lean thm:dynk-cartan-determines
:::

The proof is also a method: it finds all positive roots from the matrix, one height after the other. The converse is easy. An isomorphism $f$ sends a base to a base with the same Cartan matrix, since it keeps the pairings.

## The determinant

Which matrices of integers are Cartan matrices? The next statement gives a condition that a computer can test. A principal minor of a matrix is the determinant that remains when we delete some rows, or none, and the columns with the same numbers.

::: proposition prop:dynk-det (Determinants of Cartan matrices) {lean="none: this library has only the positive determinant and the values of the exceptional types, not the principal minors and not the values of the types A to D"}
1. All principal minors of a Cartan matrix are positive. In particular $\det C > 0$.
2. The matrices of the nine diagrams have the following determinants.

| Type | $A_n$ | $B_n$ | $C_n$ | $D_n$ | $E_6$ | $E_7$ | $E_8$ | $F_4$ | $G_2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Determinant | $n + 1$ | $2$ | $2$ | $4$ | $3$ | $2$ | $1$ | $1$ | $1$ |
:::

::: proof
1. Let $S$ be a set of indices, and let $G_S$ be the matrix with the entries $(\alpha_i, \alpha_j)$ for $i, j \in S$. It is positive definite, because $\sum x_ix_j(\alpha_i, \alpha_j)$ is the squared length of $\sum x_i\alpha_i$. So $\det G_S > 0$. The part of $C$ with the rows and columns in $S$ arises from $G_S$ when we multiply each column $j$ by $2/(\alpha_j, \alpha_j) > 0$. So its determinant is positive.

2. Let $v$ be a vertex that is joined to one vertex $w$ only. We write $C - v$ for the matrix without the row and the column of $v$. We expand $\det C$ along the row of $v$ and then along the column of $v$, and get
$$ \det C = 2\det(C - v) - c_{vw}c_{wv}\det(C - v - w) . $$ {#eq:dynk-leaf}
The empty matrix has the determinant $1$.

For $A_n$ the numbers $a_n = \det C$ satisfy $a_0 = 1$, $a_1 = 2$ and $a_n = 2a_{n-1} - a_{n-2}$, so $a_n = n + 1$. For $B_n$ and $C_n$ remove the last vertex. The rest is $A_{n-1}$, and $2n - 2(n - 1) = 2$. For $D_n$ remove the vertex $n$, which is joined to $n - 2$. The rest is $A_{n-1}$. Without $n - 2$ too, the rest is $A_{n-3}$ and the single vertex $n - 1$. We get $2n - (n - 2) \cdot 2 = 4$.

For the types E remove the last vertex and then the one before. The vertices $1, \dots, 5$ of $E_6$ form a diagram $D_5$ with the determinant $4$, and the vertices $1, \dots, 4$ form $A_4$ with the determinant $5$. So $E_6$ gives $2 \cdot 4 - 5 = 3$, $E_7$ gives $2 \cdot 3 - 4 = 2$, and $E_8$ gives $2 \cdot 2 - 3 = 1$. For $F_4$ remove the vertex $4$. The rest is $B_3$, and without the vertex $3$ it is $A_2$. So the determinant is $2 \cdot 2 - 3 = 1$. For $G_2$ it is $4 - 3 = 1$.
:::

The step from $E_7$ to $E_8$ shows why the series stops. If we append one more vertex to the long arm of $E_8$, the determinant is $2 \cdot 1 - 2 = 0$. So this matrix is not a Cartan matrix, and the same recursion gives negative numbers after it.

::: pitfall pit:dynk-transpose
$C$ is not symmetric when there are two lengths, and the transposed matrix belongs to the dual root system. The transposed matrix of $B_n$ is the one of $C_n$, and these are different types for $n \geq 3$. Before you use a table or a program, find out which index belongs to the linear place.
:::

::: check chk:dynk-cartan-matrix
1. Find the Cartan matrix of the base $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3, 2\varepsilon_3$ of $C_3$ and its determinant.
2. Let $\langle\alpha_1, \alpha_2\rangle = -2$ and $\langle\alpha_2, \alpha_1\rangle = -1$. Find all positive roots with the method of the proof of @thm:dynk-cartan-determines.
3. Can the matrix with the rows $(2, -1, -1)$, $(-1, 2, -1)$, $(-1, -1, 2)$ be a Cartan matrix?
:::
