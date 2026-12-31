---
title: Solutions
---

## Check yourself

::: answer chk:hinn-opening
1. Write the table as $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Then $c + d = 1$. If $c = 0$, then $a = 2$, $b = 1$, $d = 1$. If $c = 1$, then $a = 1$, $b = 2$, $d = 0$. So there are two tables, and their transposes are the two tables with row sums $(2, 2)$ and column sums $(3, 1)$.
2. Each row and each column has the sum $1$, so each row has one entry $1$, in different columns. These tables are the six permutation matrices of size $3$.
3. Put $a_{11} = \min(\lambda_1, \mu_1)$. Then the first row or the first column is full. Remove it, lower the other sum by $a_{11}$, and go on with the smaller table. The two totals stay equal at each step, so the process ends with all sums $0$.
:::

::: answer chk:hinn-transition
1. For $R_{(2,1,1),(2,2)}$ the part $2$ goes to one place, and the two parts $1$ go to the other. There are two choices of the place, so $R = 2$. For $R_{(2,2),(3,1)}$ the place with the sum $1$ cannot take a part $2$, so $R = 0$.
2. $p_{22} = m_4 + 2 m_{22}$. The two parts can go to one place, in $1$ way, or to two places, in $2! = 2$ ways. No other $\mu$ is possible.
3. All parts of $\lambda$ go to the single place, and their sum is $n$. This is one way.
:::

::: answer chk:hinn-kernel
1. The part of bidegree $(2, 2)$ is $e_2(x) m_2(y) + e_{11}(x) m_{11}(y)$. In power sums it is $-\frac{1}{2} p_2(x) p_2(y) + \frac{1}{2} p_{11}(x) p_{11}(y)$, since $\varepsilon_{(2)} = -1$, $z_{(2)} = 2$, $\varepsilon_{(1,1)} = 1$ and $z_{(1,1)} = 2$.
2. The monomial has the bidegree $(3, 3)$. In $\sum_\lambda h_\lambda(x) m_\lambda(y)$ only $\lambda = (1,1,1)$ gives $y_1 y_2 y_3$, with the coefficient $1$. The coefficient of $x_1^2 x_2$ in $h_1^3$ is $3$. In the other way, it is the number of tables with row sums $(2, 1)$ and column sums $(1, 1, 1)$. The second row has its $1$ in one of three columns, so the number is $3$.
3. The product $\prod (1 - x_i y_j)$ is the sum over the $0$-$1$ matrices $A$ of $(-1)^{\lvert A \rvert} x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$, where $\lvert A \rvert$ is the number of entries $1$. Its truncation $\pi_N$ is the finite product of the $1 - x_i y_j$ with $i, j \le N$. So $\pi_N$ of its product with $K$ is $1$ for each $N$, and the product is $1$.
:::

::: answer chk:hinn-inner-product
1. With $h_2 = (p_2 + p_{11})/2$, $e_2 = (p_{11} - p_2)/2$ and $z_{(2)} = z_{(1,1)} = 2$: $\langle h_2, h_2 \rangle = \frac{1}{4}(2 + 2) = 1$, $\langle h_2, e_2 \rangle = \frac{1}{4}(-2 + 2) = 0$ and $\langle e_2, e_2 \rangle = 1$.
2. The coefficient of $p_n$ in $h_n$ is $1/z_{(n)} = 1/n$, and in $e_n$ it is $(-1)^{n-1}/n$. Pair with $p_n$, which has the norm $z_{(n)} = n$.
3. $v_\lambda = m_\lambda$, by @eq:hinn-kernel-hm. In each degree the $h_\lambda$ are a basis, so @thm:hinn-dual-bases makes $v$ the dual basis of $h$. The equations $\langle h_\lambda, v_\mu \rangle = \delta_{\lambda\mu}$ fix the coefficients of $v_\mu$ in the basis $m$.
:::

::: answer chk:hinn-orthonormal
1. By @prop:hinn-orthonormal-unique each such basis is $\{\pm h_2, \pm e_2\}$ in some order. Two orders and four choices of signs give $8$ ordered bases.
2. By the hint, $\langle h_n, e_n \rangle$ is the coefficient of $x_1^n$ in $e_n$. Each monomial of $e_n$ has $n$ different variables, so this coefficient is $0$ for $n \ge 2$.
3. From $p_{21} = m_3 + m_{21}$ and $p_3 = m_3$ we get $m_{21} = p_{21} - p_3$. With $\varepsilon_{(2,1)} = -1$ and $\varepsilon_{(3)} = 1$, $f_{21} = -p_{21} - p_3 = -2 m_3 - m_{21}$.
:::

::: answer chk:hinn-coproduct
1. $m_{211}(x, y) = m_{211}(x) + m_{21}(x) m_1(y) + m_{11}(x) m_2(y) + m_2(x) m_{11}(y) + m_1(x) m_{21}(y) + m_{211}(y)$. The multiset $\{2, 1, 1\}$ has six submultisets, so there are $6$ terms.
2. $\langle p_n, g k \rangle = \langle p_n(x) \cdot 1 + 1 \cdot p_n(y), \, g(x) k(y) \rangle = \langle p_n, g \rangle \langle 1, k \rangle + \langle 1, g \rangle \langle p_n, k \rangle$. Both terms are $0$, since $1$ is orthogonal to each homogeneous function of positive degree.
3. $m_1 m_2 = m_3 + m_{21}$, so the value is $1$. In the other way, the terms of $h_{21}(x, y) = (h_2(x) + h_1(x) h_1(y) + h_2(y))(h_1(x) + h_1(y))$ of bidegree $(1, 2)$ are $h_1(x) h_2(y)$ and $h_1(x) h_{11}(y)$. They pair with $m_1(x) m_2(y)$ to $1 \cdot 1 + 1 \cdot 0 = 1$.
:::

::: answer chk:hinn-skewing
1. In $m_{211}(x, y)$ the terms with $y^1$ form $y \, m_{21}(x)$, and the terms with $y^2$ form $y^2 m_{11}(x)$. So $h_1^\perp m_{211} = m_{21}$ and $h_2^\perp m_{211} = m_{11}$.
2. We have $h_0^\perp h_1 = h_1$, $h_1^\perp h_1 = 1$ and $h_i^\perp h_1 = 0$ for $i \ge 2$. Applied twice, part 4 gives a sum over the ways to split $2$ into three parts at most $1$. There are three, so $h_2^\perp (h_1^3) = 3 h_1$. With part 2, $h_2^\perp = \frac{1}{2}(p_2^\perp + (p_1^\perp)^2)$ by part 1, and this maps $p_1^3$ to $\frac{1}{2}(0 + 6 p_1) = 3 p_1$.
3. $p_{21}^\perp p_{321} = p_1^\perp (p_2^\perp p_{321}) = p_1^\perp (2 p_{31}) = 2 p_3$.
:::

::: answer chk:hinn-regular-graphs
1. The part of degree $2$ of the exponential is the term $m = 1$ of the exponent, $(p_1^2 - p_2)/2 = e_2$. So $G_2 = e_2$, and $r_1(2) = \langle h_1^2, e_2 \rangle$ is the coefficient of $x_1 x_2$ in $e_2$, which is $1$.
2. Each edge adds $2$ to the degree of $x^\Gamma$. In the formula, each term of the exponent has an even degree, so all terms of the exponential have even degrees.
3. $5 \cdot 12 + 10 \cdot 1 = 70$.
:::

## Exercises

::: solution exr:hinn-n-three
Order the partitions as $(3), (2, 1), (1, 1, 1)$. A table with one row is fixed by its column sums, so $N_{(3),\mu} = 1$. For the row sums $(2, 1)$ and the column sums $(2, 1)$ the entry $a_{21}$ is $0$ or $1$, and it fixes the rest: $N = 2$. For the column sums $(1, 1, 1)$ the second row has its $1$ in one of three columns: $N = 3$. The permutation matrices give $N_{(1,1,1),(1,1,1)} = 6$. The matrix is $((1, 1, 1), (1, 2, 3), (1, 3, 6))$, as in @ex:hinn-matrices-three. For $\lambda = (2, 2)$ and $\mu = (4), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)$ the first row fixes the second row. It is a row of entries $a_j \le \mu_j$ with the sum $2$. So $N_{(2,2),\mu}$ is $1, 2, 3, 4, 6$.
:::

::: solution exr:hinn-h21-p21
First way: $h_{21} = h_2 h_1 = \frac{1}{2}(p_{21} + p_{111})$, and $z_{(2,1)} = 2$, so $\langle h_{21}, p_{21} \rangle = \frac{1}{2} \cdot 2 = 1$. Second way: by @def:hinn-hall-inner-product, $\langle h_{21}, p_{21} \rangle$ is the coefficient of $m_{21}$ in $p_{21}$, which is $R_{(2,1),(2,1)} = 1! \cdot 1! = 1$.
:::

::: solution exr:hinn-e3-h3
By the symmetry of the form, $\langle e_\lambda, h_\mu \rangle$ is the coefficient of $m_\mu$ in $e_\lambda$. The function $e_3$ has no term $x_1^3$, so $\langle e_3, h_3 \rangle = 0$. From $e_{21} = m_{21} + 3 m_{111}$ we get $\langle e_{21}, h_{21} \rangle = 1$.
:::

::: solution exr:hinn-p21-m
$R_{(2,1),(3)} = 1$, $R_{(2,1),(2,1)} = 1$ (the part $2$ to the first place), and $R_{(2,1),(1,1,1)} = 0$. So $p_{21} = m_3 + m_{21}$. Check: $(x_1^2 + x_2^2 + \dots)(x_1 + x_2 + \dots)$ has the terms $x_i^3$ and $x_i^2 x_j$ with $i \ne j$, each once.
:::

::: solution exr:hinn-skew-small
Since $e_1 = p_1$, @ex:hinn-skew-h4 gives $e_1^\perp h_n = h_{n-1}$ for $n \ge 1$, and $e_1^\perp h_0 = 0$. For the second, use part 3 of @prop:hinn-skewing. With one more variable $y$, $e_n(x, y) = e_n(x) + y \, e_{n-1}(x)$, since no monomial of $e_n$ contains $y^2$. So $h_2^\perp e_n = 0$ for all $n$.
:::

::: solution exr:hinn-hh-tables
By @prop:hinn-transition, $h_\mu = \sum_\nu N_{\mu\nu} m_\nu$. By the definition of the form, $\langle h_\lambda, h_\mu \rangle = N_{\mu\lambda}$. The transpose of a table exchanges the row sums and the column sums, so $N_{\mu\lambda} = N_{\lambda\mu}$.
:::

::: solution exr:hinn-eh-matrices
By @cor:hinn-isometry, $\langle e_\lambda, h_\mu \rangle = \langle h_\mu, e_\lambda \rangle$. This is the coefficient of $m_\mu$ in $e_\lambda = \sum_\nu M_{\lambda\nu} m_\nu$ (@prop:symf-zero-one), that is, $M_{\lambda\mu}$.
:::

::: solution exr:hinn-h1n
Write $f = \sum_\mu c_\mu m_\mu$. Then $\langle f, h_1^n \rangle = \langle h_{(1^n)}, f \rangle = c_{(1^n)}$, and the coefficient of $x_1 \cdots x_n$ in $f$ is $c_{(1^n)}$. For $f = h_1^n = (x_1 + x_2 + \dots)^n$, the coefficient of $x_1 \cdots x_n$ is the number of orders of the $n$ variables, $n!$. It is also $N_{(1^n),(1^n)}$, the number of permutation matrices.
:::

::: solution exr:hinn-kernel-finite
Put $x_i = 0$ for $i > a$ and $y_j = 0$ for $j > b$ in @eq:hinn-kernel-hm. As for $\pi_N$, this is a ring homomorphism, and it keeps exactly the terms in $x_1, \dots, x_a, y_1, \dots, y_b$. On the left it keeps the matrices with $a_{ij} = 0$ outside the rectangle $i \le a$, $j \le b$, so we get the finite product. On the right, $m_\lambda(y_1, \dots, y_b) = 0$ if $\ell(\lambda) > b$, by @prop:symf-truncation.
:::

::: solution exr:hinn-omega-skew
By @cor:hinn-isometry and $\omega^2 = 1$, $\langle \omega u, w \rangle = \langle \omega^2 u, \omega w \rangle = \langle u, \omega w \rangle$. So for each $k$,
$$ \langle \omega(f^\perp g), k \rangle = \langle f^\perp g, \omega k \rangle = \langle g, f \, \omega k \rangle = \langle \omega g, \omega(f \, \omega k) \rangle = \langle \omega g, (\omega f) k \rangle = \langle (\omega f)^\perp \omega g, k \rangle . $$
Here we used that $\omega$ is a ring homomorphism. Now apply $\omega$ to the rule for $h_k^\perp$ with $\omega f$ and $\omega g$ in place of $f$ and $g$. Since $\omega h_i = e_i$, this gives $e_k^\perp (fg) = \sum_i (e_i^\perp f)(e_{k-i}^\perp g)$.
:::

::: solution exr:hinn-tables-333
The number is $55$. Directly: choose the first two rows, each a row with the sum $3$ and entries at most the column sums left, and the third row is fixed. A program that runs over these rows finds $55$. With `symfun`, build $h_3^3$ with `H` and `Mul`, and call `Inner`. It gives $\langle h_3^3, h_3^3 \rangle = N_{(3,3,3),(3,3,3)} = 55$, by @exr:hinn-hh-tables.
:::

::: solution exr:hinn-no-monomial-orthonormal
By @exr:hinn-hh-tables the Gram matrix of $h_2, h_{11}$ is $((1, 1), (1, 2))$. The basis $m$ is dual to $h$, so its Gram matrix is the inverse, $((2, -1), (-1, 1))$. Indeed $m_2 = p_2$ and $m_{11} = e_2$, and $\langle p_2, e_2 \rangle = -1$. So $\langle a m_2, b m_{11} \rangle = -ab$. This is $0$ only if $a = 0$ or $b = 0$, and then the two vectors are no basis.
:::

::: solution exr:hinn-lean-transpose
The entry `Aᵀ j i` is `A i j`. So the claim is the exchange of two finite sums. This code is written but not compiled.

```lean
import Mathlib.LinearAlgebra.Matrix.Defs
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

open Finset Matrix

theorem sum_transpose_eq {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℕ) :
    ∑ j, ∑ i, Aᵀ j i = ∑ i, ∑ j, A i j := by
  simp only [Matrix.transpose_apply]
  exact Finset.sum_comm
```
:::

::: solution exr:hinn-gram-det
The $h_\lambda$ and the $m_\lambda$ with $\lambda \vdash n$ are both $\mathbb{Z}$-bases of $\Lambda^n$ (@cor:symf-complete-generators, @prop:symf-monomial-basis). So $h_\lambda = \sum_\nu A_{\lambda\nu} m_\nu$ with an integer matrix $A$ whose inverse is also an integer matrix. Then $\det A \cdot \det A^{-1} = 1$ with two integers, so $\det A = \pm 1$. By the definition of the form, $\langle h_\lambda, h_\mu \rangle = A_{\mu\lambda}$, so the Gram matrix is $A^{\mathsf{T}}$, with the determinant $\pm 1$. The form is positive definite by @cor:hinn-isometry. A real symmetric matrix of a positive definite form has positive eigenvalues, so its determinant is positive. Hence it is $1$. For $n = 3$: $\det((1, 1, 1), (1, 2, 3), (1, 3, 6)) = 3 - 3 + 1 = 1$.
:::

::: solution exr:hinn-cycle-recursion
The empty graph is the only graph on no vertices, so $a_0 = 1$. On one or two vertices no vertex can have two different neighbors, so $a_1 = a_2 = 0$. Let $n \ge 3$, and look at the cycle of a $2$-regular graph $\Gamma$ that contains the vertex $n$. Let $\ell \ge 3$ be its length.

If $\ell = 3$, the cycle is $\{n, i, j\}$ for one of the $\binom{n-1}{2}$ pairs $i < j$ below $n$. The other cycles form a $2$-regular graph on the other $n - 3$ vertices, after we number them $1, \dots, n - 3$ in their order. This gives $\binom{n-1}{2} a_{n-3}$ graphs. For $n = 3$ the rest is empty, and $a_0 = 1$ counts it.

If $\ell \ge 4$, let $u$ and $w$ be the two neighbors of $n$. They are not joined in $\Gamma$, since a cycle of length at least $4$ has no chord. Remove $n$ with its two edges, and add the edge $\{u, w\}$. The result $\Gamma'$ is a $2$-regular graph on $1, \dots, n - 1$ with a marked edge $\{u, w\}$. Conversely, take a $2$-regular graph on $1, \dots, n - 1$ and one of its edges. Put $n$ in the middle of this edge. This gives a cycle through $n$ of length at least $4$, and the two maps are inverse. A $2$-regular graph on $n - 1$ vertices has $n - 1$ edges, so this case gives $(n - 1) a_{n-1}$ graphs. The sum of the two cases is the recursion.
:::

::: solution exr:hinn-multigraphs
A multigraph without loops on $1, \dots, N$ is a choice of a multiplicity $a_{ij} \ge 0$ for each pair $i < j$. Its monomial is $\prod (x_i x_j)^{a_{ij}}$, a term of the product of the geometric series $1/(1 - x_i x_j)$. As in @sec:hinn-regular-graphs, the sum over all multigraphs with finitely many edges is a series with $\pi_N$ equal to this finite product, and the count is a coefficient.

For the formula, part 3 of @lem:smb-exp-log with $A = t$ gives $1/(1 - t) = \exp \sum_{m \ge 1} t^m/m$. Steps 3 and 4 of the proof of @thm:hinn-regular-graphs go through without change, with $1$ in place of $(-1)^{m-1}$.

For $k = 2$ a multigraph is a set of cycles of length at least $3$ and of double edges, which cover all vertices. For $n = 1, \dots, 5$ we get $0$, $1$, $1$, $3 + 3 = 6$ and $12 + \binom{5}{2} = 22$. For $n = 4$, the $3$ come from the cycles and the $3$ from the two double edges. For $n = 5$, a double edge needs a triangle on the other three vertices. A direct count by a program confirms these numbers and gives $130$ for $n = 6$.
:::

::: solution exr:hinn-lattice-norm-one
If $u_1, \dots, u_r$ is an orthonormal $\mathbb{Z}$-basis, then these vectors have norm $1$ and span $L$.

Conversely, let $S$ be the set of vectors of norm $1$, and let $u, v \in S$. First let $u, v$ be linearly dependent, so $c v = d u$ with integers $c, d$, not both $0$. Then $c^2 = c^2 \langle v, v \rangle = d^2 \langle u, u \rangle = d^2$, so $v = \pm u$. Now let $u, v$ be linearly independent, and put $b = \langle u, v \rangle \in \mathbb{Z}$. Then $u - b v \ne 0$, so $0 < \langle u - b v, u - b v \rangle = 1 - 2b^2 + b^2 = 1 - b^2$. Hence $b = 0$.

So $S$ is a union of pairs $\{u, -u\}$, and vectors from different pairs are orthogonal. Take one vector from each pair. Orthogonal vectors $w_1, \dots, w_s$ of norm $1$ are linearly independent: if $\sum c_i w_i = 0$, pair with $w_j$ to get $c_j = 0$. So $s \le r$, and the chosen vectors are a finite set. They span $L$ by the hypothesis, so they are a $\mathbb{Z}$-basis, and it is orthonormal. For $\Lambda^n$ with the Hall form this gives again @prop:hinn-orthonormal-unique: the basis is the set $S$ up to signs.
:::
