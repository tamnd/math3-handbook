---
title: The fundamental theorem
---

The opening needed one fact: a symmetric expression in the roots of a monic integer polynomial is an integer. The reason is that every symmetric function is a polynomial in the elementary ones, with integer coefficients. This section proves it with a matrix of zeros and ones.

::: definition def:symf-elementary (Elementary symmetric function) {lean="none: Mathlib has esymm only in finitely many variables"}
For $k \ge 1$ the **elementary symmetric function** $e_k = m_{1^k}$ is the sum of all products of $k$ different variables. We set $e_0 = 1$. For a partition $\lambda$ we write $e_\lambda = e_{\lambda_1} e_{\lambda_2} \cdots e_{\lambda_\ell}$, with $e_\emptyset = 1$.
:::

So $e_1 = m_1$, $e_2 = \sum_{i < j} x_i x_j$, and $e_\lambda \in \Lambda^{\lvert \lambda \rvert}$. In $n$ variables, $\pi_n(e_k) = 0$ for $k > n$, and

$$ (t - x_1)(t - x_2) \cdots (t - x_n) = t^n - e_1 t^{n-1} + e_2 t^{n-2} - \cdots + (-1)^n e_n , $$ {#eq:symf-vieta}

where $e_k$ means $e_k(x_1, \dots, x_n)$. To see this, expand the product: the coefficient of $t^{n-k}$ collects one product of $k$ different $-x_i$ for each set of $k$ factors.

## Zero-one matrices

Expand $e_\lambda$ as a product of sums. A term chooses, for each $i \le \ell(\lambda)$, a set $S_i$ of $\lambda_i$ different variables. Write the choice as a matrix $A$ with $\ell(\lambda)$ rows and entries $0$ and $1$: $A_{ij} = 1$ exactly when $x_j \in S_i$. Row $i$ has the sum $\lambda_i$. The term is $x^\alpha$, where $\alpha_j$ is the sum of column $j$. So the coefficient of $x^\alpha$ in $e_\lambda$ is the number of $0$-$1$ matrices with row sums $\lambda$ and column sums $\alpha$. For $\alpha = \mu$, a partition, we call this number $M_{\lambda\mu}$.

::: example ex:symf-matrices-21 (Four zero-one matrices) {lean="none: a worked example"}
Take $\lambda = (2, 1)$. For $\mu = (1, 1, 1)$, the one $1$ of the second row stands in one of three columns, and the first row fills the other two columns. So $M_{(2,1),(1,1,1)} = 3$. For $\mu = (2, 1)$, both rows have a $1$ in column $1$, and the first row has its second $1$ in column $2$. So $M_{(2,1),(2,1)} = 1$. For $\mu = (3)$ there is no matrix, since a column of two rows has a sum of at most $2$. @fig:symf-matrices shows the four matrices. Therefore $e_{21} = m_{21} + 3 m_{111}$, the identity of @ex:symf-product-two.
:::

::: figure fig:symf-matrices {fig=d6-symf-matrices width=0.8}
The $0$-$1$ matrices with row sums $(2, 1)$. On the left, the three matrices with column sums $(1, 1, 1)$. On the right, the one matrix with column sums $(2, 1, 0)$, which is the diagram of $(2, 1)$ itself.
:::

The dominance order of @def:symr-dominance compares two partitions of one number by their partial sums. A8 writes $\mu \trianglerighteq \lambda$. In D6 we write $\lambda \le \mu$ for the same relation: $\lambda_1 + \dots + \lambda_k \le \mu_1 + \dots + \mu_k$ for all $k$. By @prop:symr-dominance-transpose, $\lambda \le \mu$ if and only if $\mu' \le \lambda'$.

::: proposition prop:symf-zero-one (Zero-one matrices) {lean="none: a statement about the ring of symmetric functions, which Mathlib lacks"}
For every partition $\lambda$ of $n$,

$$ e_\lambda = \sum_{\mu \vdash n} M_{\lambda\mu} \, m_\mu . $$

Here $M_{\lambda\mu} = 0$ unless $\mu \le \lambda'$, and $M_{\lambda\lambda'} = 1$.
:::

::: proof
The expansion holds because $e_\lambda \in \Lambda^n$, so its coefficient at $x^\mu$ is its coefficient at $m_\mu$ (@prop:symf-ring-basis).

Let $A$ be a $0$-$1$ matrix with row sums $\lambda$ and column sums $\mu$, and fix $k \ge 1$. Row $i$ has at most $\min(\lambda_i, k)$ ones in the first $k$ columns. Now $\sum_i \min(\lambda_i, k)$ is the number of cells of the diagram of $\lambda$ in its first $k$ columns, which is $\lambda'_1 + \dots + \lambda'_k$. So

$$ \mu_1 + \dots + \mu_k \le \lambda'_1 + \dots + \lambda'_k \qquad \text{for all } k , $$

that is, $\mu \le \lambda'$. Now let $\mu = \lambda'$. Then equality holds for every $k$, so row $i$ has exactly $\min(\lambda_i, k)$ ones in the first $k$ columns, for every $k$. This forces the ones of row $i$ into the columns $1, \dots, \lambda_i$. So $A$ is the diagram of $\lambda$, filled with ones, and its column sums are indeed $\lambda'$. Hence $M_{\lambda\lambda'} = 1$.
:::

## The theorem

We order the partitions of $d$ lexicographically. This order extends dominance: if $\mu \le \lambda$ and $\mu \neq \lambda$, let $i$ be the first place with $\mu_i \neq \lambda_i$. The partial sums agree before $i$, so $\mu_i < \lambda_i$.

::: theorem thm:symf-fundamental (Fundamental theorem of symmetric functions) {lean="none: Mathlib proves the finite form as MvPolynomial.esymmAlgEquiv, and has no ring of symmetric functions"}
For each $d \ge 0$, the $e_\lambda$ with $\lambda \vdash d$ form a basis of $\Lambda^d$. So every $f \in \Lambda$ is a polynomial in $e_1, e_2, \dots$ with integer coefficients, and this polynomial is unique. In $n$ variables, every $f \in \Lambda_n$ is a unique polynomial in $e_1(x_1, \dots, x_n), \dots, e_n(x_1, \dots, x_n)$ with integer coefficients.
:::

The theorem is the **fundamental theorem of symmetric functions**. Uniqueness says that the $e_k$ are algebraically independent: no nonzero polynomial in them is $0$.

::: proof
The plan of the proof has four steps:

1. Write $e_{\lambda'}$ in the $m_\mu$ with a triangular matrix.
2. Invert this matrix over $\mathbb{Z}$.
3. Translate bases of the $\Lambda^d$ into polynomials in the $e_k$.
4. Repeat the argument in $n$ variables.

Step 1. Replace $\lambda$ by $\lambda'$ in @prop:symf-zero-one. Since $\lambda'' = \lambda$,

$$ e_{\lambda'} = m_\lambda + \sum_{\mu < \lambda} M_{\lambda'\mu} \, m_\mu , $$ {#eq:symf-triangular}

where $\mu < \lambda$ means $\mu \le \lambda$ and $\mu \neq \lambda$. So $\mu$ comes before $\lambda$ in the lexicographic order. List the partitions of $d$ in this order. The matrix that writes the $e_{\lambda'}$ in the $m_\mu$ is lower triangular, with integer entries and ones on the diagonal.

Step 2. Such a matrix has an inverse of the same kind. Indeed, we solve @eq:symf-triangular for $m_\lambda$ and use induction in the lexicographic order: $m_\lambda = e_{\lambda'} - \sum_{\mu < \lambda} M_{\lambda'\mu} m_\mu$, and each $m_\mu$ on the right is already an integer combination of the $e_{\nu'}$. The diagonal entries are $1$, so we never divide. Hence the $e_{\lambda'}$, and so the $e_\lambda$, span $\Lambda^d$. There are $p(d)$ of them, and the matrix is invertible, so they are a basis.

Step 3. A product of $e_k$ with $k \ge 1$ is $e_\lambda$ for one partition $\lambda$, the sorted list of the indices. So a polynomial in the $e_k$ is an integer combination of the $e_\lambda$, and different monomials give different $\lambda$. Spanning gives every $f \in \Lambda$ as a polynomial. If a polynomial in the $e_k$ is $0$, its part of each degree $d$ is a combination of the $e_\lambda$ with $\lambda \vdash d$ equal to $0$. So all its coefficients are $0$.

Step 4. Apply $\pi_n$ to @eq:symf-triangular for a partition $\lambda$ with $\ell(\lambda) \le n$. The terms with $\ell(\mu) > n$ become $0$. On the left, $\lambda'$ has the largest part $\ell(\lambda) \le n$, so $e_{\lambda'}$ uses only $e_1, \dots, e_n$. Steps 1 to 3 now run in $\Lambda_n^d$. The $m_\lambda(x_1, \dots, x_n)$ with $\ell(\lambda) \le n$ form its basis by @prop:symf-monomial-basis. The $e_\nu$ with $\nu_1 \le n$ correspond to them by $\nu = \lambda'$. The products of $e_1, \dots, e_n$ are exactly these $e_\nu$.
:::

## Integer values at roots

Let $t^n + c_1 t^{n-1} + \dots + c_n$ have integer coefficients and the complex roots $a_1, \dots, a_n$, repeated by multiplicity. By @eq:symf-vieta, $e_k(a_1, \dots, a_n) = (-1)^k c_k$. Take $f \in \Lambda_n$. By @thm:symf-fundamental, $f = F(e_1, \dots, e_n)$ with integer coefficients, so $f(a_1, \dots, a_n) = F(-c_1, c_2, \dots, (-1)^n c_n)$ is an integer. For the opening, $x^3 - x - 1$ gives $e_1 = 0$, $e_2 = -1$ and $e_3 = 1$, and each $p_k(a, b, c)$ is an integer.

::: example ex:symf-discriminant (The discriminant of a cubic) {lean="none: a worked example"}
The discriminant $\Delta = \prod_{i < j} (x_i - x_j)^2$ in three variables lies in $\Lambda_3^6$. By @thm:symf-fundamental it is an integer combination of the $e_\nu$ with $\nu \vdash 6$ and $\nu_1 \le 3$. We need it only when $e_1 = 0$. Then the terms with a part $1$ vanish, and the partitions of $6$ into parts $2$ and $3$ are $(2, 2, 2)$ and $(3, 3)$. So $\Delta = \alpha e_2^3 + \beta e_3^2$ when $e_1 = 0$.

For the roots of $x^3 + p x + q$ we have $e_1 = 0$, $e_2 = p$ and $e_3 = -q$. Two cubics give $\alpha$ and $\beta$. For $x^3 - x$, the roots are $0, 1, -1$, so $\Delta = 1 \cdot 1 \cdot 4 = 4 = \alpha (-1)^3$ and $\alpha = -4$. For $x^3 - 1$, the roots are $1, \zeta, \zeta^2$ with $\zeta = e^{2\pi i/3}$. Here $(1 - \zeta)(1 - \zeta^2) = 3$ and $(\zeta - \zeta^2)^2 = -3$, so $\Delta = -27 = \beta \cdot 1$. Therefore the discriminant of $x^3 + px + q$ is $-4p^3 - 27q^2$. For $x^3 - x - 1$ it is $4 - 27 = -23$.
:::

The full expansion, with $e_1$, is $e_1^2 e_2^2 - 4 e_2^3 - 4 e_1^3 e_3 + 18 e_1 e_2 e_3 - 27 e_3^2$. The two coefficients above are the last two of this list.

::: check chk:symf-elementary
1. Compute $M_{(2,2),(2,1,1)}$ and $M_{(2,2),(1,1,1,1)}$, and write $e_{22}$ in the $m_\mu$.
2. Write $m_{21}$ in three variables as a polynomial in $e_1$, $e_2$ and $e_3$.
3. Why does Step 2 of the proof of @thm:symf-fundamental fail for a triangular matrix with a $2$ on the diagonal?
:::
