---
title: Eigenvalues against singular values
---

The last two sections bound singular values. For an integral equation $u - \lambda K u = g$ we want to know the eigenvalues. If $K$ is self-adjoint, or only normal, then $s_n = |\mu_n|$, and the two lists agree. For a general kernel they are different. The operator $V$ of integration has the singular values $\frac{1}{(n - \frac12) \pi}$ and no eigenvalue. So singular values give no lower bound for eigenvalues. But they give an upper bound, in the following sense.

Let $H \ne \{0\}$ be a complex Hilbert space and $T$ a compact operator on $H$. For each eigenvalue $\mu \ne 0$ the spaces $\ker (\mu - T)^m$, $m = 1, 2, \dots$, are finite-dimensional and stop growing (@thm:fred-riesz, @prop:fred-chains). The dimension of their union $E(\mu)$ is the [[algebraic-multiplicity|algebraic multiplicity]] of $\mu$. We write the nonzero eigenvalues of $T$ in a list $\mu_1, \mu_2, \dots$ with $|\mu_1| \ge |\mu_2| \ge \cdots$, and each eigenvalue is repeated by its algebraic multiplicity. The list can be empty, finite or infinite, and $\mu_n \to 0$ if it is infinite (@thm:fred-spectrum).

::: theorem thm:hske-weyl (Weyl's multiplicative inequality) {lean="none: the library has singular values only in finite dimension, and no inequality of Weyl"}
Let $T$ be a compact operator on a complex Hilbert space, with the eigenvalues $\mu_1, \mu_2, \dots$ as above and the singular values $s_1 \ge s_2 \ge \cdots$. For each $n$ that is not larger than the number of eigenvalues in the list, $T$ has at least $n$ singular values, and
$$ |\mu_1 \mu_2 \cdots \mu_n| \le s_1 s_2 \cdots s_n . $$ {#eq:hske-weyl}
:::

::: proof
The plan: we restrict $T$ to an invariant subspace of dimension $n$ on which its determinant is $\mu_1 \cdots \mu_n$. The modulus of a determinant is the product of the singular values, and a restriction does not make singular values larger.

*Step 1: the subspace.* The order of eigenvalues with the same modulus does not matter for @eq:hske-weyl. So we can suppose that equal eigenvalues stand side by side. Let $\nu_1, \dots, \nu_q$ be the different numbers among $\mu_1, \dots, \mu_n$. All $E(\nu_i)$ with $i < q$ are used up by the list, and of $E(\nu_q)$ we use only a number $m \le \dim E(\nu_q)$ of dimensions. The space $E(\nu_q)$ is invariant under $T$. By @thm:spec-schur it has an orthonormal basis in which $T$ is upper triangular. The span $E'$ of the first $m$ vectors of this basis is invariant, and $T|_{E'}$ is triangular with $\nu_q$ on the diagonal. Generalized eigenvectors for different eigenvalues are linearly independent (@thm:jor-decomposition), so the sum
$$ M = E(\nu_1) \oplus \dots \oplus E(\nu_{q-1}) \oplus E' $$
is direct. It has dimension $n$ and is invariant under $T$. Let $S = T|_M \colon M \to M$. On $E(\nu_i)$ the operator $T - \nu_i$ is nilpotent, so $S$ has the characteristic polynomial $\prod_{j \le n} (z - \mu_j)$, and $\det S = \mu_1 \cdots \mu_n$.

*Step 2: the determinant.* The space $M$ has the scalar product of $H$. In an orthonormal basis of $M$ the matrix of $S^*$ is the conjugate transpose of the matrix of $S$. So
$$ |\det S|^2 = \det (S^* S) = \prod_{j \le n} s_j(S)^2 , $$
since $s_j(S)^2$ are the eigenvalues of $S^* S$. No $s_j(S)$ is 0, since $\det S \ne 0$.

*Step 3: restriction.* Let $B \colon M \to H$ be the inclusion, $B x = x$. For $x \in M$ we have $\lVert T B x \rVert = \lVert S x \rVert$, so $(TB)^* (TB) = S^* S$ and $s_j(S) = s_j(TB)$. By part 4 of @lem:hske-approximation-numbers $s_j(TB) \le s_j(T) \lVert B \rVert = s_j(T)$. So all $s_j(T)$ with $j \le n$ are positive, and $|\mu_1 \cdots \mu_n| = \prod_{j \le n} s_j(S) \le \prod_{j \le n} s_j(T)$.
:::

This is **Weyl's multiplicative inequality**. It compares products and not single numbers: $|\mu_1| \le s_1$, but $|\mu_2|$ can be larger than $s_2$. From products we go to sums of powers.

::: corollary cor:hske-weyl-sums (Sums of powers) {lean="none: the library has singular values only in finite dimension, and no inequality of Weyl"}
With $T$, $\mu_j$ and $s_j$ as in @thm:hske-weyl, let $p > 0$. Then for each $n$ that is not larger than the number of eigenvalues in the list
$$ \sum_{j \le n} |\mu_j|^p \le \sum_{j \le n} s_j^p , \qquad \text{and so} \qquad \sum_j |\mu_j|^p \le \sum_j s_j^p . $$ {#eq:hske-weyl-sums}
Let $C, c > 0$ and $\rho > 1$. If $s_n \le C n^{-c}$ for all $n$, then $|\mu_n| \le C e^c n^{-c}$ for all $n$ in the list. If $s_n \le C \rho^{-n}$ for all $n$, then $|\mu_n| \le C \rho^{-(n+1)/2}$ for all $n$ in the list.
:::

::: proof
Let $a_j = \ln |\mu_j|$ and $b_j = \ln s_j$ for $j \le n$. The theorem says that $B_j = \sum_{i \le j} (b_i - a_i) \ge 0$ for each $j \le n$. The graph of $t \mapsto e^{pt}$ lies above its tangents, so $e^{p b_j} - e^{p a_j} \ge c_j (b_j - a_j)$ with $c_j = p e^{p a_j} = p |\mu_j|^p$. The numbers $c_j$ are positive and they fall. With $B_0 = 0$ and $b_j - a_j = B_j - B_{j-1}$,
$$ \sum_{j \le n} (s_j^p - |\mu_j|^p) \ge \sum_{j \le n} c_j (B_j - B_{j-1}) = c_n B_n + \sum_{j < n} (c_j - c_{j+1}) B_j \ge 0 . $$
If the list of eigenvalues is finite, take for $n$ its length. If it is infinite, let $n \to \infty$. This gives the second inequality in @eq:hske-weyl-sums, where the right side can be $\infty$.

For the last part we use $|\mu_n|^n \le |\mu_1 \cdots \mu_n| \le s_1 \cdots s_n$. In the first case the right side is at most $C^n (n!)^{-c}$, and $n! \ge (n/e)^n$, since $e^n \ge \frac{n^n}{n!}$. So $|\mu_n| \le C (e/n)^c$. In the second case the right side is at most $C^n \rho^{-n(n+1)/2}$.
:::

For $p = 2$ this is Schur's inequality of 1909, which bounds the eigenvalues by the kernel:
$$ \sum_j |\mu_j|^2 \le \sum_j s_j^2 = \int_I \int_I |k(x, y)|^2 \, dx \, dy . $$ {#eq:hske-schur}
The proof of @thm:fdet-regularized has it for operators of finite rank, by the triangular form, and @exr:hske-schur goes the same way for all Hilbert-Schmidt operators. For $p = 1$ we learn when the sum of the eigenvalues converges absolutely. By @thm:hske-smooth with $r = 1$ we have $s_n \le C n^{-3/2}$ if one derivative of the kernel in $x$ is in $L^2$. So then $\sum |\mu_j| \le \sum s_j < \infty$. A kernel that is only continuous need not have this property. @exr:fdet-circle-kernel builds one with $\sum |\mu_j| = \infty$.

::: example ex:hske-weyl-matrix (One matrix)
Let $A$ be the matrix with 8 rows and 8 columns and the entries $a_{ij} = \frac1j$ for $i \le j$ and $a_{ij} = 0$ for $i > j$. Its eigenvalues are on the diagonal, $\mu_j = \frac1j$. The program finds the singular values.

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mu_j$ | 1 | 0.5000 | 0.3333 | 0.2500 | 0.2000 | 0.1667 | 0.1429 | 0.1250 |
| $s_j$ | 1.3798 | 0.7058 | 0.4110 | 0.2701 | 0.1909 | 0.1409 | 0.1064 | 0.0801 |
| $\mu_1 \cdots \mu_j$ | 1 | 0.5 | 0.167 | 0.0417 | 0.00833 | 0.00139 | 0.000198 | 0.0000248 |
| $s_1 \cdots s_j$ | 1.380 | 0.974 | 0.400 | 0.108 | 0.0206 | 0.00291 | 0.000310 | 0.0000248 |

From $j = 5$ on, $\mu_j$ is larger than $s_j$. But the products stay in the right order, and the last two are equal, since both are $|\det A|$. The sums are $2.718 \le 3.285$, and the sums of the squares are $1.527 \le 2.718$. @fig:hske-weyl shows the products.
:::

::: figure fig:hske-weyl {fig=n24-hske-weyl width=0.72}
The products $\mu_1 \cdots \mu_j$ of the eigenvalues and $s_1 \cdots s_j$ of the singular values for the matrix of @ex:hske-weyl-matrix, on a logarithmic scale. The two products are equal for $j = 8$.
:::

::: check chk:hske-weyl
1. Why does @thm:hske-weyl for $n = 1$ say no more than $r(T) \le \lVert T \rVert$?
2. A continuous kernel on $[0, 1]^2$ has two continuous derivatives in $x$. What do you know about the size of $\mu_n$?
3. Give a matrix with 2 rows and 2 columns that has $|\mu_2| > s_2$.
:::
