---
title: Solutions
---

## Check yourself

::: answer chk:schf-opening
1. If one player beats both others, the product is the square of that letter times the letter of the winner of the third game. This gives the six products $x_1^2 x_2$, $x_1^2 x_3$, $x_1 x_2^2$, $x_2^2 x_3$, $x_1 x_3^2$ and $x_2 x_3^2$. They go with the tableaux $11 \mid 2$, $11 \mid 3$, $12 \mid 2$, $22 \mid 3$, $13 \mid 3$ and $23 \mid 3$. The two cycles give $x_1 x_2 x_3$, and they go with $12 \mid 3$ and $13 \mid 2$.
2. There are $2^6 = 64$ tournaments on four players. They should match the tableaux of shape $(3, 2, 1)$ with entries at most $4$.
3. The coefficient counts the tournaments in which the players $1, 2, 3, 4$ win $2, 2, 1, 1$ games. If $1$ beats $2$, then $1$ beats one of $3, 4$, and $2$ beats both. This gives two tournaments, and the case where $2$ beats $1$ gives two more. So the coefficient is $4$.
:::

::: answer chk:schf-tableaux
1. The tableaux of shape $(2, 1)$ with entries at most $2$ are $11 \mid 2$ and $12 \mid 2$. So $s_{21}(x_1, x_2) = x_1^2 x_2 + x_1 x_2^2 = m_{21}(x_1, x_2)$. This agrees with @eq:schf-s21, since $m_{111}(x_1, x_2) = 0$.
2. $K_{(3,1),(2,1,1)} = 2$, from $112 \mid 3$ and $113 \mid 2$. $K_{(2,2),(2,1,1)} = 1$, from $11 \mid 23$.
3. With $r = 2$ and $N = 4$, the shape $(4, 2)/(1, 0)$ becomes $(4 - 0, 4 - 1)/(4 - 2, 4 - 4) = (4, 3)/(2)$. Both shapes have $5$ cells.
:::

::: answer chk:schf-alternants
1. We have $(3, 1, 0) = (1, 0, 0) + \delta$, so $a_{(3,1,0)}/a_\delta = s_1(x_1, x_2, x_3) = x_1 + x_2 + x_3$. Indeed $a_{(3,1,0)} = (x_1 + x_2 + x_3)(x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$.
2. The matrix of $a_{(2,2,0)}$ has two equal columns. The matrix of $a_{(0,1,2)}$ is the matrix of $a_{(2,1,0)}$ with the columns $1$ and $3$ exchanged.
3. Here $\mu + \delta = (3, 2, 0)$. One cell can be added to $(1, 1, 0)$ in two ways, which give $(2, 1, 0)$ and $(1, 1, 1)$. So $a_{(3,2,0)} h_1 = a_{(4,2,0)} + a_{(3,2,1)}$. One cell is a horizontal strip and a vertical strip, so the same holds with $e_1 = h_1$.
:::

::: answer chk:schf-bialternant
1. $s_{11}(x_1, x_2, x_3) = a_{(3,2,0)}/a_{(2,1,0)} = x_1 x_2 + x_1 x_3 + x_2 x_3$. This is the elementary function $e_2(x_1, x_2, x_3)$.
2. The coefficient $c_\lambda$ is $0$ unless $\lvert \lambda \rvert = \lvert \beta \rvert$, and there are finitely many partitions of $\lvert \beta \rvert$.
3. By @eq:schf-staircase with $n = 4$, there are $2^6 = 64$ of them.
:::

::: answer chk:schf-cauchy
1. $K_{(3),(2,1)} = 1$, $K_{(2,1),(2,1)} = 1$ and $K_{(1,1,1),(2,1)} = 0$. So $h_{21} = s_3 + s_{21}$.
2. Part 4 gives $\langle h_{21}, h_{21} \rangle = 1^2 + 1^2 = 2$. The tables are $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, so there are two.
3. By @lem:schf-first-column, $s_\lambda(x_1, \dots, x_n) = 0$ if $\ell(\lambda) > n$. So only the $\lambda$ with $\ell(\lambda) \le n$ give terms.
:::

::: answer chk:schf-pieri
1. The horizontal strips of two cells on $(1, 1)$ give $s_{11} h_2 = s_{31} + s_{211}$. The vertical strips give $s_{11} e_2 = s_{22} + s_{211} + s_{1111}$.
2. $s_{21} h_2 = s_{41} + s_{32} + s_{311} + s_{221}$, and in two variables $s_{41} + s_{32}$ remains.
3. $\langle s_{31/1}, s_\nu \rangle = \langle s_{31}, s_1 s_\nu \rangle$, and by Pieri's rule $s_1 s_\nu$ contains $s_{31}$ only for $\nu = (3)$ and $\nu = (2, 1)$. So $s_{31/1} = s_3 + s_{21}$.
:::

::: answer chk:schf-jacobi-trudi
1. With $r = 2$, $s_{22} = \det \begin{pmatrix} h_2 & h_3 \\ h_1 & h_2 \end{pmatrix} = h_2^2 - h_1 h_3$.
2. Here $\lambda' = (2, 2)$ and $r \ge \lambda_1 = 2$. So $s_{22} = \det \begin{pmatrix} e_2 & e_3 \\ e_1 & e_2 \end{pmatrix} = e_2^2 - e_1 e_3$, of size $2$.
3. $f^{(2,2)} = 4! \, \bigl( \frac{1}{2!} \cdot \frac{1}{2!} - \frac{1}{3!} \cdot \frac{1}{1!} \bigr) = 24 \cdot \frac{1}{12} = 2$.
:::

::: answer chk:schf-hook-content
1. The contents are $0, 1, -1, 0$ and the hooks are $3, 2, 2, 1$. So $s_{22}(1^3) = (3 \cdot 4 \cdot 2 \cdot 3)/(3 \cdot 2 \cdot 2 \cdot 1) = 6$. The tableaux are $11 \mid 22$, $11 \mid 23$, $11 \mid 33$, $12 \mid 23$, $12 \mid 33$ and $22 \mid 33$.
2. The cells $(1, 1), (1, 2), (1, 3), (2, 1)$ have the hooks $4, 2, 1, 1$ and the contents $0, 1, 2, -1$, and $n(\lambda) = 1$. So $s_{31}(1, q, q^2) = q [3][4][5][2]/([4][2][1][1]) = q [3][5]$.
3. The content of $(i, j)$ is $j - i$, and $1 - (n + 1) = -n$.
:::

::: answer chk:schf-plane-partitions
1. The turn gives the rows $0, 1$ and $1, 1$. Adding $1$ to row $1$ and $2$ to row $2$ gives the tableau with rows $1, 2$ and $3, 3$. Its weight is $q^{0 + 1 + 2 + 2} = q^5 = q^{\lvert \pi \rvert + n(\lambda)}$, with $\lvert \pi \rvert = 3$ and $n(\lambda) = 2$.
2. For $a = b = 1$ the formula gives $[c + 1] = 1 + q + \dots + q^c$. It counts the piles of $0, 1, \dots, c$ cubes on one cell, one pile of each volume.
3. The plane partitions of $3$ with one row are $3$, then $2, 1$ and $1, 1, 1$. Those with one column are $2 \mid 1$ and $1 \mid 1 \mid 1$. The sixth one has the two rows $1, 1$ and $1$.
:::

## Exercises

::: solution exr:schf-s22-three
A tableau of shape $(2, 2)$ has the rows $a \le b$ and $c \le d$, with $a < c$ and $b < d$. With entries at most $3$ there are six: $11 \mid 22$, $11 \mid 23$, $11 \mid 33$, $12 \mid 23$, $12 \mid 33$ and $22 \mid 33$. So

$$ s_{22}(x_1, x_2, x_3) = x_1^2 x_2^2 + x_1^2 x_3^2 + x_2^2 x_3^2 + x_1 x_2 x_3 (x_1 + x_2 + x_3) = m_{22} + m_{211} . $$

By @eq:schf-jacobi-trudi-h with $r = 2$, $s_{22} = h_2^2 - h_1 h_3$. By @eq:hinn-transition the coefficient of $m_\mu$ in $h_\nu$ is the number $N_{\nu\mu}$ of contingency tables. For $\mu = (2, 2)$ we get $N_{22,22} - N_{31,22} = 3 - 2 = 1$. For $\mu = (2, 1, 1)$ we get $4 - 3 = 1$. For $\mu = (4)$ and $\mu = (3, 1)$ we get $1 - 1 = 0$ and $2 - 2 = 0$. In three variables $m_{1111} = 0$, so the two results agree.
:::

::: solution exr:schf-kostka-four
The rows are $\lambda$ and the columns are $\mu$, both in the order $(4), (3,1), (2,2), (2,1,1), (1^4)$:

$$ \begin{pmatrix} 1 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 2 & 3 \\ 0 & 0 & 1 & 1 & 2 \\ 0 & 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix} $$

For example, the tableaux of shape $(3, 1)$ and weight $(1^4)$ are $123 \mid 4$, $124 \mid 3$ and $134 \mid 2$. Those of shape $(2, 2)$ are $12 \mid 34$ and $13 \mid 24$. A tableau of weight $(1^4)$ is a standard tableau, so the last column is $f^\lambda = 1, 3, 2, 3, 1$. Then $1 + 9 + 4 + 9 + 1 = 24 = 4!$. The matrix is unitriangular, as @prop:schf-basis says.
:::

::: solution exr:schf-s211-determinants
With $r = \ell(\lambda) = 3$, @eq:schf-jacobi-trudi-h gives

$$ s_{211} = \det \begin{pmatrix} h_2 & h_3 & h_4 \\ 1 & h_1 & h_2 \\ 0 & 1 & h_1 \end{pmatrix} = h_2 h_1^2 - h_2^2 - h_3 h_1 + h_4 . $$

Here $\lambda' = (3, 1)$, and @eq:schf-jacobi-trudi-e needs $r \ge \lambda_1 = 2$. With $r = 2$ it gives $s_{211} = \det \begin{pmatrix} e_3 & e_4 \\ 1 & e_1 \end{pmatrix} = e_1 e_3 - e_4$. So the $h$ form needs size $3$ and the $e$ form needs size $2$. As a check, $s_{31} = h_1 h_3 - h_4$, and $\omega$ maps it to $e_1 e_3 - e_4 = s_{211}$ by @thm:schf-omega.
:::

::: solution exr:schf-s31-h2
By @thm:schf-pieri we add a horizontal strip of two cells to $(3, 1)$, with no two cells in one column. This gives

$$ s_{31} h_2 = s_{51} + s_{42} + s_{411} + s_{33} + s_{321} . $$

The shape $(3, 1, 1, 1)$ does not occur, since its two new cells lie in column $1$. Apply $\operatorname{ex}$, which maps $s_\lambda$ to $f^\lambda t^{\lvert \lambda \rvert}/\lvert \lambda \rvert!$ as in @sec:schf-jacobi-trudi. The left side gives $(3 t^4/4!)(t^2/2!)$, so the right side must have $\sum f^\lambda = 6! \cdot 3/48 = 45$. Indeed $5 + 9 + 10 + 5 + 16 = 45$.
:::

::: solution exr:schf-s22-ones
The contents of $(2, 2)$ are $0, 1, -1, 0$ and the hooks are $3, 2, 2, 1$. So @eq:schf-hook-content-one gives $(4 \cdot 5 \cdot 3 \cdot 4)/12 = 20$. At $x_1 = \dots = x_4 = 1$, $h_k$ is the number of monomials of degree $k$ in four variables, which is $\binom{k+3}{3}$. So $h_1 = 4$, $h_2 = 10$, $h_3 = 20$, and $h_2^2 - h_1 h_3 = 100 - 80 = 20$.
:::

::: solution exr:schf-one-row
From the tableaux: a tableau of shape $(k)$ is a row $i_1 \le \dots \le i_k$. So each monomial of degree $k$ occurs once, and $s_{(k)} = h_k$. A tableau of shape $(1^k)$ is a column $i_1 < \dots < i_k$, so $s_{(1^k)} = e_k$.

From @eq:schf-bialternant: take @lem:schf-alternant-pieri with $\mu = \varnothing$. The shape $\lambda/\varnothing$ is a horizontal strip only if no column has two cells, that is, only for $\lambda = (k)$. So $a_\delta h_k = a_{(k) + \delta}$ in $n \ge 1$ variables, and $h_k = a_{(k)+\delta}/a_\delta = s_{(k)}$. In the same way $\lambda/\varnothing$ is a vertical strip only for $\lambda = (1^k)$, and $\ell(\lambda) = k \le n$. So $e_k = a_{(1^k)+\delta}/a_\delta = s_{(1^k)}$ in $n \ge k$ variables. Both identities have degree $k$, so by @prop:symf-truncation they hold in $\Lambda$.

From @thm:schf-jacobi-trudi: part 1 with $r = 1$ gives $s_{(k)} = \det(h_k) = h_k$. For $(1^k)$ we have $\lambda_1 = 1$ and $\lambda' = (k)$, so part 2 with $r = 1$ gives $s_{(1^k)} = \det(e_k) = e_k$.
:::

::: solution exr:schf-full-column
With tableaux: let $T$ be a tableau of shape $\lambda$ with entries at most $n$. Column $1$ has $n$ cells with entries $1 \le T_{11} < \dots < T_{n1} \le n$, so $T_{i1} = i$. Remove column $1$ and move the rest one place to the left. The rows still weakly increase and the columns still strictly increase, so this gives a tableau $T'$ of shape $\lambda - (1^n)$. Conversely, put the column $1, \dots, n$ in front of a tableau $T'$ of shape $\lambda - (1^n)$. Row $i$ stays weakly increasing, since $T'_{i1} \ge i$ in each tableau. So the map is a bijection, and $x^T = x_1 \cdots x_n \, x^{T'}$.

With @eq:schf-bialternant: the exponents $\lambda_j + n - j$ are all at least $1$, since $\lambda_n \ge 1$. Take the factor $x_i$ out of row $i$ of the matrix, for each $i$. This gives $a_{\lambda+\delta} = x_1 \cdots x_n \, a_{\lambda - (1^n) + \delta}$. Divide by $a_\delta$.
:::

::: solution exr:schf-disjoint-skew
Let $A$ be the set of cells of $\lambda/\mu$ in the rows $1, \dots, p$, and let $B$ be the set of the other cells. Then $A$ is the diagram of $\lambda^\uparrow/\mu^\uparrow$, and $B$ is the diagram of $\lambda^\downarrow/\mu^\downarrow$ moved down by $p$ rows. A cell $(i, j)$ of $A$ has $j > \mu_i \ge \mu_p$. A cell $(i, j)$ of $B$ has $j \le \lambda_i \le \lambda_{p+1} \le \mu_p$. So no column contains cells of both sets.

The conditions of @def:ptab-skew-tableau compare cells in one row or in one column. Each row and each column of $\lambda/\mu$ lies in $A$ or in $B$. So a filling $T$ of $\lambda/\mu$ is a tableau if and only if its restrictions $T_A$ and $T_B$ are tableaux of $\lambda^\uparrow/\mu^\uparrow$ and $\lambda^\downarrow/\mu^\downarrow$. This is a bijection to the pairs of tableaux, and $x^T = x^{T_A} x^{T_B}$. Sum over all $T$.

For $(3, 1)/(1)$ take $p = 1$, since $\lambda_2 = 1 \le \mu_1 = 1$. Then $s_{31/1} = s_{(3)/(1)} \, s_{(1)} = h_2 h_1 = s_3 + s_{21}$, as in @chk:schf-pieri.
:::

::: solution exr:schf-hooks-pieri
We have $s_{(a)} = h_a$ by @exr:schf-one-row. By @thm:schf-pieri, $h_a e_b$ is the sum of $s_\nu$ over the vertical strips $\nu/(a)$ of $b$ cells. A vertical strip has at most one cell in each row. So row $1$ of $\nu$ has the length $a$ or $a + 1$. Each row $i \ge 2$ is empty in $(a)$, so it has at most one cell in $\nu$. Thus $\nu = (a + \theta, 1^{b - \theta})$ with $\theta \in \{0, 1\}$. Both are partitions, since $a \ge 1$, and both differ from $(a)$ by a vertical strip.

Put $T_k = s_{(a+k, 1^{b-k})}$ for $0 \le k \le b$. The first part, with $a + k$ and $b - k$ in place of $a$ and $b$, gives $h_{a+k} e_{b-k} = T_k + T_{k+1}$ for $k < b$. Also $h_{a+b} e_0 = T_b$. So

$$ \sum_{k=0}^{b} (-1)^k h_{a+k} e_{b-k} = \sum_{k=0}^{b-1} (-1)^k (T_k + T_{k+1}) + (-1)^b T_b = T_0 , $$

because the sum telescopes.
:::

::: solution exr:schf-staircase
Row $i$ of $\delta$ has the cells $(i, j)$ with $1 \le j \le n - i$. Column $j$ has the cells $(1, j), \dots, (n - j, j)$. The cell $(i, j)$ has $n - i - j$ cells to its right in its row, and $n - j - i$ cells below it in its column. So its hook length is $2(n - i - j) + 1$. Its content is $j - i$.

Put $m = n - i$. In row $i$ the numbers $n + j - i$ are $m + 1, m + 2, \dots, 2m$, and the hooks are the odd numbers $1, 3, \dots, 2m - 1$. Now $(2m)! = 2^m \, m! \cdot 1 \cdot 3 \cdots (2m - 1)$, since the even factors give $2^m m!$. So the row gives the factor

$$ \frac{(m + 1)(m + 2) \cdots (2m)}{1 \cdot 3 \cdots (2m - 1)} = \frac{(2m)!}{m! \cdot 1 \cdot 3 \cdots (2m - 1)} = 2^m . $$

The rows $i = 1, \dots, n - 1$ have $m = n - 1, \dots, 1$, and row $n$ is empty. By @eq:schf-hook-content-one, $s_\delta(1^n) = 2^{1 + 2 + \dots + (n-1)} = 2^{n(n-1)/2}$.
:::

::: solution exr:schf-box-compute
The test `TestBox` in `examples/D6/schur/schur_test.go` makes this comparison, and the two polynomials agree for all $a, b, c \le 4$. At $q = 1$ the product formula gives the counts $\prod_{i \le a, \, j \le b} (i + j + c - 1)/(i + j - 1)$. These are $980$ for the box $3 \times 3 \times 3$ and $232848$ for the box $4 \times 4 \times 4$.

For the symmetry, map $\pi$ to the array with the entries $c - \pi_{a+1-i, \, b+1-j}$. Its rows and columns weakly decrease again, and its entries lie in $\{0, \dots, c\}$. The map is its own inverse, and it maps the volume $v$ to $abc - v$. So the coefficients of $q^v$ and $q^{abc - v}$ are equal.
:::

::: solution exr:schf-lean-rows
Rows $0$ and $1$ of the matrix are equal, and the two indices are different. The lemma `Matrix.det_zero_of_row_eq` takes the proof `(0 : Fin 3) ≠ 1` and the equality of the rows. The first is checked by `decide`, and the second holds by `rfl`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation

open Matrix

theorem det_two_equal_rows (a b c d e f : ℤ) :
    det !![a, b, c; a, b, c; d, e, f] = 0 :=
  det_zero_of_row_eq (i := 0) (j := 1) (by decide) rfl
```
:::

::: solution exr:schf-content-polynomial
Put $P_\lambda(t) = \prod_{c \in \lambda} (t + \operatorname{ct}(c))/h(c)$. By @eq:schf-hook-content-one, $P_\lambda(n) = s_\lambda(1^n)$ for all $n \ge 1$. If a second polynomial has the same values, the difference has infinitely many zeros, so it is $0$. The polynomial $P_\lambda$ is a product of $\lvert \lambda \rvert$ factors of degree $1$, so it has the degree $\lvert \lambda \rvert$. Its zeros are the integers $-\operatorname{ct}(c)$. For example, the cells $(2, 1), \dots, (\ell(\lambda), 1)$ give the zeros $1, \dots, \ell(\lambda) - 1$, where there are no tableaux.

For the last claim,

$$ P_\lambda(-t) = \prod_{c \in \lambda} \frac{-t + \operatorname{ct}(c)}{h(c)} = (-1)^{\lvert \lambda \rvert} \prod_{c \in \lambda} \frac{t - \operatorname{ct}(c)}{h(c)} . $$

The map $(i, j) \mapsto (j, i)$ is a bijection from the cells of $\lambda$ to the cells of $\lambda'$. It changes the sign of the content, and it keeps the hook length, since it exchanges the terms $\lambda_i - j$ and $\lambda'_j - i$ of @eq:ptab-hook. So the last product is $P_{\lambda'}(t)$.
:::

::: solution exr:schf-complement
Work in the field of rational functions in $x_1, \dots, x_m$. Put $M = N + m - 1$ and $k' = m + 1 - k$. The exponents of $a_{\nu^\vee + \delta}$ are

$$ \nu^\vee_k + m - k = N - \nu_{k'} + m - k = M - (\nu_{k'} + m - k') . $$

So the entry $(i, k)$ of its matrix is $x_i^M (1/x_i)^{\nu_{k'} + m - k'}$. Take $x_i^M$ out of row $i$, and reverse the order of the columns. The reversal gives a sign $\varepsilon_m = \pm 1$ that depends only on $m$. So $a_{\nu^\vee + \delta}(x) = \varepsilon_m (x_1 \cdots x_m)^M a_{\nu + \delta}(1/x)$. The same computation with $N = 0$ and $\nu = \varnothing$ gives $a_\delta(x) = \varepsilon_m (x_1 \cdots x_m)^{m-1} a_\delta(1/x)$. Both $\nu$ and $\nu^\vee$ have at most $m$ parts, so @eq:schf-bialternant applies to both. Divide the two equations:

$$ s_{\nu^\vee}(x) = (x_1 \cdots x_m)^{M - m + 1} \frac{a_{\nu+\delta}(1/x)}{a_\delta(1/x)} = (x_1 \cdots x_m)^N \, s_\nu(1/x) . $$
:::

::: solution exr:schf-jt-zero
Row $i$ of the matrix has the entries $h_{l_i - r + j}$ for $j = 1, \dots, r$. If $l_i = l_k$ with $i \ne k$, then rows $i$ and $k$ are equal, and $J_\alpha = 0$. If $l_i < 0$, then $l_i - r + j \le l_i < 0$ for all $j \le r$, so row $i$ is $0$ and $J_\alpha = 0$.

Now let the $l_i$ be distinct and at least $0$. Let $\sigma \in S_r$ be the permutation with $l_{\sigma(1)} > \dots > l_{\sigma(r)} \ge 0$, and put $\lambda_k = l_{\sigma(k)} - r + k$. Then $\lambda_k - \lambda_{k+1} = l_{\sigma(k)} - l_{\sigma(k+1)} - 1 \ge 0$ and $\lambda_r = l_{\sigma(r)} \ge 0$, so $\lambda$ is a partition with at most $r$ parts. Put row $\sigma(k)$ of the matrix in place $k$. The new row $k$ has the entries $h_{\lambda_k - k + j}$, so the new matrix is the matrix of @eq:schf-jacobi-trudi-h for $\lambda$ and $\mu = \varnothing$. The change of the rows multiplies the determinant by $\operatorname{sgn}(\sigma)$. So $J_\alpha = \operatorname{sgn}(\sigma) \, s_\lambda$, and $s_\lambda \ne 0$ because it is an element of a basis.

In terms of $\alpha$: $J_\alpha = 0$ if and only if $\alpha_i - i = \alpha_k - k$ for some $i \ne k$, or $\alpha_i < i - r$ for some $i$. For example, $\alpha = (0, 2)$ gives $l = (1, 2)$, $\lambda = (1, 1)$ and $J_\alpha = h_2 - h_1^2 = -s_{11}$.
:::

::: solution exr:schf-inverse-kernel
The map $y_j \mapsto -y_j$ for all $j$ is a ring automorphism of $\mathbb{Z}[\![x, y]\!]$. It multiplies a series that is homogeneous of degree $d$ in $y$ by $(-1)^d$. The series $s_{\lambda'}(y)$ is homogeneous of degree $\lvert \lambda \rvert$ by @prop:schf-symmetric. So the map turns @eq:schf-dual-cauchy into the claimed identity.

The product $\prod (1 - x_i y_j)$ is the inverse of $\prod 1/(1 - x_i y_j)$. Indeed, fix $L \ge 1$ and put $x_i = y_j = 0$ for $i, j > L$. This maps the two products to the finite products over $i, j \le L$, and these are inverse to each other. A series is determined by these images for all $L$, since each monomial contains finitely many variables.

Now put $x_i = y_i = 0$ for $i > n$. By @lem:schf-first-column, $s_\lambda(x_1, \dots, x_n) = 0$ if $\ell(\lambda) > n$, and $s_{\lambda'}(y_1, \dots, y_n) = 0$ if $\ell(\lambda') = \lambda_1 > n$. So only the $\lambda$ in the box with $n$ rows of length $n$ remain, and

$$ \sum_{\lambda \subseteq (n^n)} (-1)^{\lvert \lambda \rvert} s_\lambda(x_1, \dots, x_n) \, s_{\lambda'}(y_1, \dots, y_n) = \prod_{i, j \le n} (1 - x_i y_j) . $$

As a check, the term of $\lambda = (n^n)$ is $(-1)^{n^2} (x_1 \cdots x_n)^n (y_1 \cdots y_n)^n$ by @exr:schf-full-column, and this is the term of the highest degree on the right.
:::

::: solution exr:schf-bounded-sum
We wrote this exercise and its proof ourselves and did not compare them with a source. Our test program checked the identity for $n \le 3$ with $c \le 4$, and for $n = 4$ with $c \le 2$.

Notation. For $i = 1, \dots, n$ put $u_i(t) = t^{c + 2n - i} - t^{i - 1}$, and let $\Delta_c = \det(u_i(x_j))_{i, j = 1}^{n}$. The denominator is $\Delta_0$. Put

$$ \Psi = \prod_{j=1}^{n} (x_j - 1) \prod_{1 \le i < j \le n} (x_i x_j - 1) , \qquad \Phi = a_\delta \Psi . $$

Step 1: $\Phi$ divides $\Delta_c$ for each $c \ge 0$, and $\Delta_0 = \Phi$. An exchange of $x_k$ and $x_l$ exchanges two columns, so $\Delta_c$ is skew-symmetric. By @prop:schf-alternants, $a_\delta = \prod_{i<j} (x_i - x_j)$ divides $\Delta_c$. At $x_j = 1$ column $j$ is $0$, so $x_j - 1$ divides $\Delta_c$ by @prop:pring-factor-theorem.

Next let $k \ne l$. We have $u_i(1/t) = -t^{-(c + 2n - 1)} u_i(t)$. Let $\mathcal{A}$ be the ring of polynomials in the $x_i$ with $i \ne k$ and in $1/x_l$. At $x_k = 1/x_l$, column $k$ is a multiple of column $l$, so $\Delta_c$ is $0$ there. By @prop:pring-factor-theorem over $\mathcal{A}$, $\Delta_c = (x_k - 1/x_l) H$ with $H \in \mathcal{A}[x_k]$. Choose $e \ge 1$ with $x_l^{e-1} H \in \mathbb{Z}[x_1, \dots, x_n]$. Then $x_l^e \Delta_c = (x_k x_l - 1) \, x_l^{e-1} H$.

The polynomial $x_k x_l - 1$ is irreducible. It has degree $1$ in $x_k$, so in a factorization one factor has degree $0$ in $x_k$, and this factor divides $x_l$ and $-1$. In the same way the $x_j - 1$ and the $x_i - x_j$ are irreducible. All these irreducible factors of $\Phi$ are different up to sign. The factor $x_k x_l - 1$ does not divide $x_l^e$, so it divides $\Delta_c$ by @cor:pring-z-ufd. So all factors of $\Phi$ divide $\Delta_c$, and $\Phi$ divides $\Delta_c$ by unique factorization.

For $c = 0$ we compare degrees. Each term of $\Delta_0$ in @thm:det-formula has degree at most $\sum_i (2n - i) = n(3n - 1)/2$, since $2n - i > i - 1$. The degree of $\Phi$ is $n + n(n-1)/2 + n(n-1) = n(3n-1)/2$. So $\Delta_0 = \kappa \Phi$ with $\kappa \in \mathbb{Z}$. Look at the monomial $x_1^{2n-1} x_2^{2n-2} \cdots x_n^{n}$. In $\Delta_0$ the exponent $2n - j \ge n$ of $x_j$ must come from $x_j^{2n-i}$ with $i = j$, so only $\sigma = \mathrm{id}$ gives it, with the coefficient $1$. In $\Phi$ we go through $x_1, x_2, \dots$ in turn. The variable $x_k$ occurs in the $2(n - k) + 1$ factors with the smallest index $k$. It also occurs once in the chosen terms $x_i x_k$ with $i < k$, for each $i$. So the exponent $2n - k$ forces the first term of each factor with smallest index $k$. Thus the monomial has the coefficient $1$ in $\Phi$, and $\kappa = 1$.

So $G_c = \Delta_c/\Delta_0$ is a polynomial. It is symmetric, as a quotient of two skew-symmetric polynomials. By @thm:schf-bialternant, $G_c = \sum_{\ell(\lambda) \le n} g^{(c)}_\lambda s_\lambda(x_1, \dots, x_n)$ with integers $g^{(c)}_\lambda$. We prove that $g^{(c)}_\lambda = 1$ if $\lambda_1 \le c$, and $0$ otherwise.

Step 2: $g^{(c)}_\lambda = 0$ if $\lambda_1 > c$. The degree of $\Delta_c$ in $x_1$ is at most $c + 2n - 1$, and the degree of $\Phi$ in $x_1$ is $2n - 1$. So $G_c$ has degree at most $c$ in $x_1$. In a tableau of shape $\lambda$, the entry $1$ occurs only in row $1$. So the coefficient of $x_1^{\lambda_1}$ in $s_\lambda$ is $s_{\bar\lambda}(x_2, \dots, x_n)$, with $\bar\lambda = (\lambda_2, \lambda_3, \dots)$. Let $w$ be the largest $\lambda_1$ with $g^{(c)}_\lambda \ne 0$. The coefficient of $x_1^w$ in $G_c$ is $\sum_{\lambda_1 = w} g^{(c)}_\lambda s_{\bar\lambda}(x_2, \dots, x_n)$. The $\bar\lambda$ are different partitions with at most $n - 1$ parts. By @thm:schf-bialternant in $n - 1$ variables, this coefficient is not $0$. For $n = 1$ this holds since $s_{(k)}(x_1) = x_1^k$. So $w \le c$.

Step 3: if $\lambda_1 \le c$, then $g^{(c)}_\lambda$ does not depend on $c$. Call a monomial small if all its exponents are less than $c + n$. Expand $\Delta_c$ by @thm:det-formula, and expand each product $\prod_j \bigl( x_j^{c + 2n - \sigma(j)} - x_j^{\sigma(j) - 1} \bigr)$. A term that uses a first part has an exponent at least $c + n$. The other terms give $(-1)^n \det(x_j^{i-1}) = \varepsilon a_\delta$, with a sign $\varepsilon$ that depends only on $n$. So $\Delta_c - \varepsilon a_\delta$ has no small monomial.

In $\mathbb{Z}[\![x_1, \dots, x_n]\!]$ the series $\Psi$ has the constant term $\pm 1$, so it has an inverse. From $\Delta_c = G_c a_\delta \Psi$,

$$ G_c \, a_\delta = \varepsilon a_\delta \Psi^{-1} + (\Delta_c - \varepsilon a_\delta) \Psi^{-1} . $$

A monomial that is not small times any monomial is not small. So $G_c a_\delta$ and $\varepsilon a_\delta \Psi^{-1}$ have the same small monomials with the same coefficients. Now $G_c a_\delta = \sum_\mu g^{(c)}_\mu a_{\mu + \delta}$. The monomial $x^{\lambda+\delta}$ has strictly decreasing exponents, so it occurs only in $a_{\lambda+\delta}$, with the coefficient $1$. If $\lambda_1 \le c$, it is small, since its largest exponent is $\lambda_1 + n - 1$. So $g^{(c)}_\lambda$ is the coefficient of $x^{\lambda+\delta}$ in $\varepsilon a_\delta \Psi^{-1}$, which does not depend on $c$.

Step 4: the complement. Let $c \ge 1$ and let $\lambda^\vee$ be the complement of $\lambda$ in the box with $n$ rows of length $c$. From $u_i(1/t) = -t^{-(c+2n-1)} u_i(t)$ we get $\Delta_c(1/x) = (-1)^n (x_1 \cdots x_n)^{-(c + 2n - 1)} \Delta_c(x)$. Divide by the same identity for $c = 0$: $G_c(1/x) = (x_1 \cdots x_n)^{-c} G_c(x)$. By step 2 and @exr:schf-complement,

$$ G_c(x) = (x_1 \cdots x_n)^c \, G_c(1/x) = \sum_{\lambda \subseteq (c^n)} g^{(c)}_\lambda s_{\lambda^\vee}(x) . $$

The map $\lambda \mapsto \lambda^\vee$ is a bijection of the box to itself. Compare the coefficients: $g^{(c)}_{\lambda^\vee} = g^{(c)}_\lambda$.

Step 5: the case $x_n = 0$. Let $n \ge 2$, and write $\Delta^{[n]}_c$ and $G^{[n]}_c$ for the objects in $n$ variables. At $x_n = 0$, column $n$ becomes $(-1, 0, \dots, 0)$, since $c + 2n - i \ge 1$. Expand along this column. For $i \ge 2$ we have $u_i(t) = t \cdot (t^{c + 2(n-1) - (i-1)} - t^{(i-1) - 1})$, which is $t$ times the function $u_{i-1}$ for $n - 1$. So

$$ \Delta^{[n]}_c(x_1, \dots, x_{n-1}, 0) = (-1)^n x_1 \cdots x_{n-1} \, \Delta^{[n-1]}_c(x_1, \dots, x_{n-1}) . $$

Put $x_n = 0$ in $\Delta^{[n]}_c = G^{[n]}_c \Delta^{[n]}_0$, and cancel the factor $(-1)^n x_1 \cdots x_{n-1} \Delta^{[n-1]}_0 \ne 0$. This gives $G^{[n]}_c(x_1, \dots, x_{n-1}, 0) = G^{[n-1]}_c$. Now $s_\lambda(x_1, \dots, x_{n-1}, 0) = s_\lambda(x_1, \dots, x_{n-1})$, and this is $0$ if $\ell(\lambda) = n$. So the coefficients of $s_\lambda$ with $\ell(\lambda) \le n - 1$ agree in $n$ and in $n - 1$ variables.

Step 6: induction on $n$. For $n = 1$, $G_c = (x_1^{c+1} - 1)/(x_1 - 1) = 1 + x_1 + \dots + x_1^c$, the sum of the $s_{(k)}(x_1)$ with $k \le c$. Let $n \ge 2$ and $\lambda \subseteq (c^n)$. If $\lambda_n = 0$, then $g^{(c)}_\lambda = 1$ by step 5 and the induction. If $\lambda_n \ge 1$, put $c' = \lambda_1$, so $1 \le c' \le c$. By step 3, $g^{(c)}_\lambda = g^{(c')}_\lambda$. By step 4 in the box with $n$ rows of length $c'$, $g^{(c')}_\lambda = g^{(c')}_{\lambda^\vee}$. The last part of $\lambda^\vee$ is $c' - \lambda_1 = 0$, so the first case gives $g^{(c')}_{\lambda^\vee} = 1$. With step 2 this proves the identity.
:::
