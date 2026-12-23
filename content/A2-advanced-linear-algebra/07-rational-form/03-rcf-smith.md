---
title: Matrices over F[x] and the Smith form
---

The invariants of $A$ come from the matrix $xI - A$, whose entries are polynomials. This section reduces such matrices by row and column operations, as A1 reduced matrices of numbers. The difference is that we can divide only by the nonzero constants, the polynomials of degree $0$. So the target is not the identity but a diagonal matrix of polynomials.

## Elementary operations over F[x]

Let $M$ be an $m \times k$ matrix with entries in $F[x]$. The elementary operations on its rows are:

1. exchange two rows;
2. multiply a row by a nonzero constant $c$ in $F$;
3. add $q$ times one row to another row, for a polynomial $q$ in $F[x]$.

The column operations are the same with columns. Each operation has an inverse of the same type: the third is undone with $-q$. Each operation is a product with an elementary matrix over $F[x]$, on the left for rows and on the right for columns. Two matrices are [equivalent over F[x]]{.idx}, written $M \approx N$, when a finite sequence of elementary operations takes $M$ to $N$. Then $N = PMQ$ with $P$ and $Q$ products of elementary matrices, and $\det P$ and $\det Q$ are nonzero constants.

Multiplying a row by $x$ is not allowed. Its inverse would multiply by $1/x$, which is not a polynomial.

::: definition def:rcf-smith-form (Smith form)
An $m \times k$ matrix over $F[x]$ is in **Smith form** if it is diagonal,
$$ \operatorname{diag}(d_1, d_2, \dots, d_r, 0, \dots, 0), $$
with each $d_i$ monic and $d_1 \mid d_2 \mid \dots \mid d_r$. The trailing zeros may be absent.
:::

::: lean def:rcf-smith-form
:::

To prove that the Smith form exists and is unique, we need one invariant of the operations. For $1 \leq j \leq \min(m, k)$, let $D_j(M)$ be the monic gcd of all the $j \times j$ minors of $M$, or $0$ if all of them are $0$.

::: lemma lem:rcf-minors (The gcds of the minors) {lean="none: Mathlib has no gcd of the minors of a matrix over a polynomial ring, the determinantal divisors"}
If $M \approx N$, then $D_j(M) = D_j(N)$ for each $j$.
:::

::: proof
It is enough to check one row operation; columns are the same. An exchange or a constant factor changes each $j \times j$ minor at most by a constant factor. Let $N$ come from $M$ by adding $q$ times row $s$ to row $t$. A $j \times j$ minor of $N$ that does not use row $t$, or that uses both rows $s$ and $t$, equals the same minor of $M$. A minor that uses row $t$ but not row $s$ equals the minor of $M$ plus $q$ times a minor of $M$, by the rule for a sum in one row (A1, @thm:det-unique). In each case the minor of $N$ is a combination of minors of $M$ over $F[x]$, so $D_j(M)$ divides $D_j(N)$. The inverse operation gives the converse, and both are monic.
:::

::: theorem thm:rcf-smith-form (The Smith form) {lean="none: Mathlib has the Smith normal form of a submodule over a principal ideal domain, but not the Smith form of a matrix over F[x] with its entries from the minors"}
Each matrix $M$ over $F[x]$ is equivalent to exactly one matrix in Smith form. Its diagonal entries are
$$ d_1 = D_1(M), \qquad d_j = \frac{D_j(M)}{D_{j-1}(M)} \quad (j = 2, \dots, r), $$
where $r$ is the largest $j$ with $D_j(M) \neq 0$.
:::

::: proof
Existence. If $M = 0$, there is nothing to do. Otherwise, move an entry of least degree to the place $(1, 1)$, and call it the pivot $a$. Divide each other entry $b$ of column $1$ by $a$, as $b = qa + r$ with $\deg r < \deg a$ (@prop:minp-division). Subtract $q$ times row $1$ from the row of $b$, which leaves $r$ in its place. Do the same for row $1$ with column operations. If some remainder is not $0$, it has a smaller degree than $a$, and we start again with it as the pivot. If all the remainders are $0$, the first row and column are $0$ apart from $a$. If $a$ divides each other entry, we stop. Otherwise, add the row of an entry that $a$ does not divide to row $1$, and start again: the division leaves a remainder of smaller degree. The degree of the pivot falls at each new start, so the process stops. Make $a$ monic, and repeat on the matrix without row $1$ and column $1$. Its entries are multiples of $a$, so each later pivot is a multiple of $a$.

Uniqueness. For a matrix $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ in Smith form, a nonzero $j \times j$ minor is a product of $j$ of the $d_i$. Since $d_1 \mid d_2 \mid \dots$, each such product is a multiple of $d_1 d_2 \cdots d_j$, which is one of them. So $D_j = d_1 \cdots d_j$ for $j \leq r$, and $D_j = 0$ for $j > r$. By @lem:rcf-minors these gcds are the same for $M$, and they give the $d_j$ as in the statement.
:::

The existence proof is an algorithm. It uses only division with remainder, so it runs over each field where we can compute exactly. The function `Smith` of `examples/A2/smith` runs it over $\mathbb{Q}$.

::: algorithm alg:rcf-smith (Smith form)
1. for $k = 1, 2, \dots$ while the rows and columns from $k$ on have a nonzero entry
2. | move a nonzero entry of least degree to $(k, k)$
3. | divide the rest of column $k$ and of row $k$ by it, and subtract the multiples
4. | if a remainder is not $0$, go to step 2
5. | if $(k, k)$ does not divide an entry $(i, j)$ with $i, j > k$, add row $i$ to row $k$ and go to step 2
6. | make the entry $(k, k)$ monic
7. return the diagonal
:::

::: example ex:rcf-smith-two (A 2 by 2 Smith form)
Let $M = \begin{bmatrix} x^2 & x + 1 \\ x - 1 & x^2 \end{bmatrix}$ over $\mathbb{Q}[x]$. The pivot is $x + 1$, of degree $1$. Exchange the columns. Since $x^2 = (x - 1)(x + 1) + 1$, subtract $x - 1$ times row $1$ from row $2$, and $x - 1$ times column $1$ from column $2$:
$$ \begin{bmatrix} x + 1 & x^2 \\ x^2 & x - 1 \end{bmatrix} \approx \begin{bmatrix} x + 1 & 1 \\ 1 & x^2 - x^3 \end{bmatrix}. $$
The remainders are $1$, of degree $0$, so $1$ is the new pivot. Exchange the rows, subtract $x + 1$ times row $1$ from row $2$, and clear row $1$:
$$ \begin{bmatrix} 1 & x^2 - x^3 \\ x + 1 & 1 \end{bmatrix} \approx \begin{bmatrix} 1 & 0 \\ 0 & x^4 - x^2 + 1 \end{bmatrix}. $$
As a check, $D_1 = 1$ and $D_2 = \det M = x^4 - x^2 + 1$. @fig:rcf-smith-steps follows the degrees.
:::

::: figure fig:rcf-smith-steps {fig=a2-rcf-smith-steps width=1.0}
The degrees of the entries of $M$ in @ex:rcf-smith-two through the algorithm. A dash is a zero entry. The pivot, framed, has degree $1$, then $0$. The entry at $(2, 2)$ takes the degree $4 = \deg \det M$.
:::

For larger matrices the formula $d_j = D_j / D_{j-1}$ is a good check, and for small ones it is often the fastest method. @fig:rcf-smith-diagonal shows the shape of a Smith form with its gcds.

::: example ex:rcf-smith-jordan (The Smith form of xI - J)
Let $J = J_2(2) \oplus J_1(2)$ and
$$ xI - J = \begin{bmatrix} x - 2 & -1 & 0 \\ 0 & x - 2 & 0 \\ 0 & 0 & x - 2 \end{bmatrix}. $$
The entry $-1$ gives $D_1 = 1$. Each $2 \times 2$ minor is a multiple of $x - 2$, and the minor of rows $1, 3$ and columns $2, 3$ is $-(x - 2)$. So $D_2 = x - 2$. Last, $D_3 = (x - 2)^3$. The Smith form is $\operatorname{diag}(1, x - 2, (x - 2)^2)$.
:::

::: figure fig:rcf-smith-diagonal {fig=a2-rcf-smith-diagonal width=0.8}
A $3 \times 4$ matrix in Smith form, with $d_1 = 1$, $d_2 = x$ and $d_3 = x^2 (x + 1)$. Each arrow is a divisibility. On the right are the gcds of the minors, $D_j = d_1 \cdots d_j$.
:::

::: pitfall pit:rcf-row-only (Row operations need column operations)
With row operations only, $M$ reaches a triangular form (the Hermite form), but not a diagonal one in general. Take $M = \begin{bmatrix} x & 1 \\ 0 & x \end{bmatrix}$. Each row that row operations make is $f \cdot (x, 1) + g \cdot (0, x)$. Such a row has the form $(a, 0)$ only when $f = -gx$, and then $a = -gx^2$. A row $(0, b)$ needs $f = 0$, so $b$ is a multiple of $x$. So a diagonal form $\operatorname{diag}(a, b)$ would have $\det$ a multiple of $x^3$, not $x^2$. With column operations too, the Smith form is $\operatorname{diag}(1, x^2)$.
:::

::: check chk:rcf-smith
Find the Smith form of $\begin{bmatrix} x & 0 \\ 0 & x + 1 \end{bmatrix}$ and of $\begin{bmatrix} x - 1 & 0 \\ 0 & x - 1 \end{bmatrix}$ over $\mathbb{Q}[x]$, from the gcds of the minors.
:::
