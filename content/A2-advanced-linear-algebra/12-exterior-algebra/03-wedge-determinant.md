---
title: The determinant again
---

A linear map moves vectors, so it moves wedges of vectors. This gives a linear map on each exterior power, and on the top power $\Lambda^n V$ it is the determinant.

::: proposition prop:wedge-induced (The exterior powers of a linear map)
Let $T : V \to W$ be linear and $k \ge 1$. There is exactly one linear map $\Lambda^k T : \Lambda^k V \to \Lambda^k W$ with
$$ \Lambda^k T \, (v_1 \wedge \dots \wedge v_k) = T v_1 \wedge \dots \wedge T v_k \quad \text{for all } v_1, \dots, v_k \in V . $$
For linear maps $S : U \to V$ and $T : V \to W$, $\Lambda^k (T S) = \Lambda^k T \circ \Lambda^k S$, and $\Lambda^k \mathrm{id}_V = \mathrm{id}$.
:::

::: proof
The map $(v_1, \dots, v_k) \mapsto T v_1 \wedge \dots \wedge T v_k$ is $k$-linear because $T$ is linear and the wedge is $k$-linear, and it is alternating because two equal $v_i$ give two equal $T v_i$. The universal property of @def:wedge-exterior-power gives $\Lambda^k T$. Both sides of $\Lambda^k(TS) = \Lambda^k T \circ \Lambda^k S$ send $u_1 \wedge \dots \wedge u_k$ to $TSu_1 \wedge \dots \wedge TSu_k$, and the wedges span $\Lambda^k U$, so the two linear maps agree. The same argument gives $\Lambda^k \mathrm{id} = \mathrm{id}$.
:::

## The top power

Let $\dim V = n$. By @thm:wedge-basis the space $\Lambda^n V$ has dimension $\binom{n}{n} = 1$. A linear map from a line to itself is the multiplication by one number. So for an operator $T$ on $V$ there is exactly one number $d$ with $\Lambda^n T(\omega) = d\, \omega$ for all $\omega \in \Lambda^n V$. No basis was needed to define $d$.

::: theorem thm:wedge-det-top (The determinant is the action on the top power)
Let $T$ be an operator on a space $V$ of dimension $n \ge 1$, and let $A$ be the matrix of $T$ in a basis $e_1, \dots, e_n$. Then
$$ T v_1 \wedge \dots \wedge T v_n = \det A \; v_1 \wedge \dots \wedge v_n \quad \text{for all } v_1, \dots, v_n \in V . $$ {#eq:wedge-det-top}
So the number $d$ above is $\det A$, and $\det A$ is the same for the matrices of $T$ in all bases.
:::

::: proof
The column $j$ of $A$ holds the coordinates of $T e_j$. By @eq:wedge-coords with $k = n$ there is one set $S = \{1, \dots, n\}$, and $A_S = A$, so $T e_1 \wedge \dots \wedge T e_n = \det A \; e_1 \wedge \dots \wedge e_n$. Since $e_1 \wedge \dots \wedge e_n$ spans $\Lambda^n V$, the map $\Lambda^n T$ is the multiplication by $\det A$, and this is @eq:wedge-det-top. The number $d$ was defined without a basis, so every basis gives the same $\det A$.
:::

We define the determinant $\det T$ of an operator $T$ as this number. The last sentence of the theorem says that similar matrices have the same determinant, and it gives the reason: the determinant belongs to the operator, not to the matrix. @fig:wedge-det-volume shows the theorem in the plane. The unit square $e_1 \wedge e_2$ goes to the parallelogram $T e_1 \wedge T e_2$, whose signed area is $\det T$, and a negative sign means that the sense of turning is reversed.

::: figure fig:wedge-det-volume {fig=a2-wedge-det-volume width=0.95}
(a) $T = \begin{bmatrix} 1.5 & 0.5 \\ 0.25 & 1.75 \end{bmatrix}$ maps the unit square, in grey, to the parallelogram on $T e_1$ and $T e_2$, so $T e_1 \wedge T e_2 = 2.5\, e_1 \wedge e_2$. (b) $S = \begin{bmatrix} 0.5 & 1.5 \\ 1.25 & 0.75 \end{bmatrix}$ gives $S e_1 \wedge S e_2 = -1.5\, e_1 \wedge e_2$: the area is $1.5$, and the turn from $S e_1$ to $S e_2$ is clockwise.
:::

::: corollary cor:wedge-det-rules (Rules of the determinant)
Let $S$ and $T$ be operators on $V$, with $\dim V = n$.

1. $\det(ST) = \det S \det T$ and $\det \mathrm{id} = 1$.
2. $T$ is invertible if and only if $\det T \ne 0$.
:::

::: proof
By @prop:wedge-induced, $\Lambda^n(ST) = \Lambda^n S \circ \Lambda^n T$. The right side multiplies by $\det T$ and then by $\det S$, so $\det(ST) = \det S \det T$, and $\Lambda^n \mathrm{id} = \mathrm{id}$ gives $\det \mathrm{id} = 1$. If $T$ is invertible, then $\det T \det T^{-1} = \det \mathrm{id} = 1$, so $\det T \ne 0$. If $T$ is not invertible, its kernel is not zero, so $T e_1, \dots, T e_n$ are dependent for a basis $e_1, \dots, e_n$. A wedge of dependent vectors is 0 by part 4 of @prop:wedge-alternating-rules, so $T e_1 \wedge \dots \wedge T e_n = 0 = \det T \; e_1 \wedge \dots \wedge e_n$, and $\det T = 0$.
:::

Compare this with A1, where the product rule @thm:det-product needed elementary matrices and a separate argument for singular matrices. Here it is the rule $\Lambda^n(ST) = \Lambda^n S \circ \Lambda^n T$, which holds for every exterior power.

## Compound matrices

For $k < n$ the map $\Lambda^k T$ also has a matrix, in the bases $e_S$. Its entries are the minors of the matrix of $T$. We write $A[S, T]$ for the $k \times k$ submatrix of $A$ on the rows in $S$ and the columns in $T$.

::: proposition prop:wedge-compound (The matrix of $\Lambda^k A$)
Let $A$ be an $m \times n$ matrix, viewed as a map $F^n \to F^m$, and $1 \le k \le \min(m, n)$. In the bases $e_T$ of $\Lambda^k F^n$ and $e_S$ of $\Lambda^k F^m$, the matrix of $\Lambda^k A$ has the entry $\det A[S, T]$ in the row $S$ and the column $T$. This $\binom{m}{k} \times \binom{n}{k}$ matrix is the $k$-th compound matrix $C_k(A)$, and $C_k(AB) = C_k(A)\, C_k(B)$.
:::

::: proof
For $T = \{t_1 < \dots < t_k\}$, $\Lambda^k A (e_T) = A e_{t_1} \wedge \dots \wedge A e_{t_k}$, the wedge of the columns $t_1, \dots, t_k$ of $A$. By @eq:wedge-coords its coefficient on $e_S$ is the minor of these columns on the rows $S$, which is $\det A[S, T]$. The product rule is $\Lambda^k(AB) = \Lambda^k A \circ \Lambda^k B$ in matrices.
:::

@fig:wedge-compound shows one entry of a compound matrix for a $3 \times 3$ matrix.

::: figure fig:wedge-compound {fig=a2-wedge-compound width=0.95}
(a) $A = \begin{bmatrix} 1 & 2 & 0 \\ 3 & 1 & 2 \\ 0 & 1 & 1 \end{bmatrix}$ with the rows $\{1, 2\}$ and the columns $\{1, 3\}$ shaded. (b) The compound matrix $C_2(A)$, the matrix of $\Lambda^2 A$ in the basis $e_{12}, e_{13}, e_{23}$. The shaded entry in the row $12$ and the column $13$ is the minor $\det \begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix} = 2$. Here $\det A = -7$ and $\det C_2(A) = 49$.
:::

The product rule for compound matrices contains a classical formula. Take $k$ equal to the smaller size of the product.

::: corollary cor:wedge-cauchy-binet (Cauchy-Binet formula)
Let $A$ be a $k \times n$ matrix and $B$ an $n \times k$ matrix. Then
$$ \det(AB) = \sum_{S} \det A[\{1, \dots, k\}, S] \; \det B[S, \{1, \dots, k\}] , $$ {#eq:wedge-cauchy-binet}
where $S$ runs over the $k$-element subsets of $\{1, \dots, n\}$. If $k > n$ the sum is empty and $\det(AB) = 0$.
:::

::: proof
The space $\Lambda^k F^k$ has the one basis element $e_{\{1, \dots, k\}}$, so $C_k(AB)$ is the $1 \times 1$ matrix $\det(AB)$ by @thm:wedge-det-top. The matrix $C_k(A)$ is one row with the entries $\det A[\{1, \dots, k\}, S]$, and $C_k(B)$ is one column with the entries $\det B[S, \{1, \dots, k\}]$. So @eq:wedge-cauchy-binet is $C_k(AB) = C_k(A) C_k(B)$. For $k > n$, $\Lambda^k F^n = 0$, and $\Lambda^k(AB)$ factors through the zero space.
:::

::: example ex:wedge-cauchy-binet (Cauchy-Binet with $B = A^{\mathsf T}$)
Let $A$ have the rows $u = (1, 2, 0)$ and $v = (0, 1, 3)$ of @ex:wedge-r3. Then $AA^{\mathsf T} = \begin{bmatrix} 5 & 2 \\ 2 & 10 \end{bmatrix}$ has the determinant $46$. On the right side of @eq:wedge-cauchy-binet, $\det A[\{1, 2\}, S] = \det A^{\mathsf T}[S, \{1, 2\}]$ are the coefficients $1, 3, 6$ of $u \wedge v$, and $1^2 + 3^2 + 6^2 = 46$. With $k = n$ the formula is the product rule; with $k = 1$ it is the formula $a \cdot b = \sum_i a_i b_i$ for the product of a row and a column.
:::

::: check chk:wedge-determinant
1. For the operator $T(x, y) = (x + y, 2y)$ on $F^2$, compute $T e_1 \wedge T e_2$ and read off $\det T$.
2. Let $A$ be $3 \times 3$. What is the size of $C_2(A)$, and what is $C_3(A)$?
3. Use @eq:wedge-cauchy-binet to find $\det(AB)$ for $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$ and $B = A^{\mathsf T}$.
:::
