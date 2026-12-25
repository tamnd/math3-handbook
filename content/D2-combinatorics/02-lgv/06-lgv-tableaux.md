---
title: Semistandard tableaux
---

A partition has a picture, the Ferrers diagram of @def:integer-partition. Fill its cells with numbers that grow along the rows and strictly down the columns, and you get a tableau. These fillings are the main objects of the theory of symmetric functions in D6. This section counts them with paths.

## Tableaux

Let $\lambda = (\lambda_1, \dots, \lambda_k)$ be a partition with $\lambda_1 \ge \dots \ge \lambda_k \ge 1$. Its [Young diagram]{.idx} has a row of $\lambda_i$ cells for each $i$, flush left, with row 1 at the top. This is the Ferrers diagram of D1 with the cells in the place of the dots. The cell $(i, j)$ is the $j$-th cell in row $i$.

::: definition def:lgv-semistandard-tableau (Semistandard tableau)
Let $\lambda$ be a partition with $k$ parts and let $n \ge 1$. A **semistandard tableau** of shape $\lambda$ with entries at most $n$ is a filling $T$ of the cells of the Young diagram of $\lambda$ with numbers in $\{1, \dots, n\}$. The numbers increase weakly along each row and strictly down each column: $T(i, j) \le T(i, j + 1)$ and $T(i, j) < T(i + 1, j)$.
:::

::: lean def:lgv-semistandard-tableau
:::

For the shape $(2, 1)$ and $n = 2$ there are two tableaux: the rows $1\,1$ over $2$, and $1\,2$ over $2$. A column has distinct entries, so a column of length more than $n$ cannot be filled. There are no tableaux when $k > n$.

## Tableaux as paths

The paths come from the rows. Row $i$ of $T$ gives the lattice path $L_i$ from $A_i = (1 - i, 1)$ to $B_i = (\lambda_i - i + 1, n)$ whose steps E lie at the heights $T(i, 1), \dots, T(i, \lambda_i)$. All its other steps are N. @fig:lgv-tableau-paths shows the three paths of a tableau of shape $(3, 2, 1)$.

::: figure fig:lgv-tableau-paths {fig=d2-lgv-tableau-paths width=1.0}
The tableau with the rows $1\,1\,3$, $2\,3$ and $4$, of shape $(3, 2, 1)$ with entries at most 4, and its three paths, coloured by the row. The steps E of the path of row $i$ lie at the heights of the entries of row $i$.
:::

::: theorem thm:lgv-tableau-count (Tableaux as a determinant) {lean="none: rests on LGV"}
Let $\lambda$ be a partition with $k$ parts and let $n \ge 1$. The number of semistandard tableaux of shape $\lambda$ with entries at most $n$ is
$$ \det \left( \binom{\lambda_j - j + i + n - 1}{n - 1} \right)_{i,j=1}^{k} , $$ {#eq:lgv-tableau-det}
where $\binom{m}{n - 1} = 0$ for all integers $m < n - 1$.
:::

::: proof
A path from $A_i$ to $B_j$ has $\lambda_j - j + i$ steps E and $n - 1$ steps N. So by @eq:lgv-lattice-count the matrix in @eq:lgv-tableau-det is the path matrix, and it is 0 when $\lambda_j - j + i < 0$.

Each row of a filling with entries in $\{1, \dots, n\}$ that increases weakly gives one path from $A_i$ to $B_i$, and each such path comes from one row. Now take the rows $i$ and $i + 1$. Path $L_{i+1}$ starts at $(-i, 1)$ and $L_i$ starts one place to its right, at the same height. Path $L_i$ has $\lambda_i \ge \lambda_{i+1}$ steps E. So @lem:lgv-side-by-side applies with $L = L_{i+1}$ and $L' = L_i$, and they do not meet if and only if $T(i, t) < T(i + 1, t)$ for $t = 1, \dots, \lambda_{i+1}$. This is the condition on the columns. All the paths reach all the heights from 1 to $n$. So if each pair of neighbours avoids each other, then at each height the paths lie from right to left in the order $L_1, L_2, \dots, L_k$, and no two of them meet. So the tableaux correspond to the nonintersecting families with $\sigma = \mathrm{id}$.

The sources and the sinks lie from right to left, since $\lambda_i - i + 1 > \lambda_{i+1} - i$. In the reversed orders $A_k, \dots, A_1$ and $B_k, \dots, B_1$ both lists are in southeast order. So by @thm:lgv-noncrossing-count the number of families is the determinant of the path matrix with its rows and columns in the reversed order. Reversing the rows and the columns by the same permutation does not change the determinant.
:::

For one row, $k = 1$, the formula gives $\binom{\lambda_1 + n - 1}{n - 1}$, the number of weakly increasing words of length $\lambda_1$ in $n$ letters. For the shape $(3, 2, 1)$ and $n = 4$ the determinant is
$$ \det \begin{pmatrix} \binom{6}{3} & \binom{4}{3} & \binom{2}{3} \\ \binom{7}{3} & \binom{5}{3} & \binom{3}{3} \\ \binom{8}{3} & \binom{6}{3} & \binom{4}{3} \end{pmatrix} = \det \begin{pmatrix} 20 & 4 & 0 \\ 35 & 10 & 1 \\ 56 & 20 & 4 \end{pmatrix} = 64 . $$
The test `TestTableaux` compares @eq:lgv-tableau-det with a count of all fillings for small shapes, and @exr:lgv-shape-two-one finds the formula $n(n^2 - 1)/3$ for the shape $(2, 1)$.

## Outlook: Schur functions

Give the step E at the height $h$ the weight $x_h$, for variables $x_1, \dots, x_n$. Then a tableau $T$ has the weight $x^T = \prod_{\text{cells}} x_{T(i,j)}$, and the weighted path matrix has the entries $h_{\lambda_j - j + i}(x_1, \dots, x_n)$. Here $h_m$ is the sum of all monomials of degree $m$, the weight of all paths with $m$ steps E. @thm:lgv-lemma then gives the Jacobi-Trudi identity: the sum of $x^T$ over all tableaux of shape $\lambda$ is $\det(h_{\lambda_i - i + j})$. This sum is the Schur function $s_\lambda$. D6 Chapters 1 and 4 build the theory of these functions, and Gessel and Viennot [@gessel1985] give this proof of the identity.

::: check chk:lgv-tableaux
1. List the semistandard tableaux of shape $(2, 1)$ with entries at most 3. Compare with $n(n^2 - 1)/3$ for $n = 3$.
2. Draw the three paths of the tableau with the rows $1\,2\,2$, $3\,3$ and $4$, and check that they do not meet.
:::
