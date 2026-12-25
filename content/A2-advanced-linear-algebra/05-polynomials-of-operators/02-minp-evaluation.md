---
title: Evaluating at an operator
---

From now on, $V$ is a vector space over $F$ of finite dimension $n \geq 1$, and $T$ is an operator on $V$. We can add operators, multiply them by scalars and compose them. So we can put $T$ into a polynomial.

::: definition def:minp-evaluation (Polynomial of an operator)
Let $p(x) = a_0 + a_1 x + \dots + a_m x^m$ be a polynomial over $F$. The operator
$$ p(T) = a_0 I + a_1 T + a_2 T^2 + \dots + a_m T^m $$
is the **polynomial of the operator** $T$ given by $p$. Here $T^k$ is $T$ composed with itself $k$ times, and $T^0 = I$. For an $n \times n$ matrix $A$, the matrix $p(A)$ is defined in the same way.
:::

::: lean def:minp-evaluation
:::

The constant term becomes $a_0 I$, not $a_0$. For $p(x) = x^2 - 5x - 2$ and the matrix $A$ of the opening, $p(A) = A^2 - 5A - 2I = 0$. If $[T]$ is the matrix of $T$ in a basis, then $p(T)$ has the matrix $p([T])$, because sums, scalar multiples and products of operators go to the same operations on their matrices.

::: proposition prop:minp-evaluation (Evaluation keeps sums and products)
For polynomials $p$ and $q$ over $F$ and a scalar $c$:
$$ (p + q)(T) = p(T) + q(T), \qquad (cp)(T) = c\,p(T), \qquad (pq)(T) = p(T)\,q(T). $$
In particular, $p(T)$ and $q(T)$ commute.
:::

::: proof
The first two rules hold because the coefficients of $p + q$ and $cp$ are $a_i + b_i$ and $c a_i$. For the product, both sides are linear in $p$ and in $q$ by the first two rules. So it is enough to check $p = x^i$ and $q = x^j$, where both sides are $T^{i+j}$. Since $pq = qp$, we get $p(T) q(T) = (pq)(T) = (qp)(T) = q(T) p(T)$.
:::

::: lean prop:minp-evaluation
:::

The proposition lets us factor. For instance $T^2 - 5T + 6I = (T - 2I)(T - 3I) = (T - 3I)(T - 2I)$, as for numbers. But operators in general do not commute: $p(S, T)$ for two operators $S$ and $T$ has no such rules. The proof uses only powers of one operator, and they commute.

::: corollary cor:minp-kernel-invariant (Kernels of polynomials in T)
For each polynomial $p$, the subspaces $\ker p(T)$ and $\operatorname{im} p(T)$ are invariant under $T$, and under each operator that commutes with $T$.
:::

::: proof
If $ST = TS$, then $S$ commutes with each power of $T$, so with $p(T)$. By Chapter 4 (@prop:inv-commuting-eigenspaces), an operator keeps the kernel and the image of each operator that it commutes with.
:::

::: lean cor:minp-kernel-invariant
:::

The eigenspace $E_\lambda = \ker(T - \lambda I)$ is the case $p = x - \lambda$. Most invariant subspaces of this part of the book are kernels of polynomials in $T$.

## Eigenvectors and polynomials

On an eigenvector, a polynomial in $T$ acts as a number.

::: proposition prop:minp-eigen-poly (Polynomials on eigenvectors)
If $Tv = \lambda v$, then $p(T)v = p(\lambda) v$ for each polynomial $p$.
:::

::: proof
By induction, $T^k v = \lambda^k v$: $T^{k+1} v = T(\lambda^k v) = \lambda^k Tv = \lambda^{k+1} v$. Then $p(T)v = \sum a_k T^k v = \sum a_k \lambda^k v = p(\lambda) v$.
:::

::: lean prop:minp-eigen-poly
:::

So if $T$ has a basis of eigenvectors $v_1, \dots, v_n$ with eigenvalues $\lambda_1, \dots, \lambda_n$, then $p(T)$ has the same eigenvectors, with eigenvalues $p(\lambda_1), \dots, p(\lambda_n)$ (@fig:minp-functional-calculus). In matrix form, $A = SDS^{-1}$ with $D$ diagonal gives
$$ p(A) = S\,p(D)\,S^{-1}, \qquad p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)). $$
The first identity holds for each invertible $S$ and each $D$, because $(SDS^{-1})^k = SD^kS^{-1}$.

::: figure fig:minp-functional-calculus {fig=a2-minp-functional-calculus width=0.9}
The matrix $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has eigenvectors $(1, 1)$ and $(1, -1)$, with eigenvalues $3$ and $1$. For $p(x) = x^2 - 3x + 1$, the matrix $p(A)$ has the same eigenvectors, with eigenvalues $p(3) = 1$ and $p(1) = -1$. Left: a circle and its image under $A$. Right: the same circle and its image under $p(A)$.
:::

The same holds for a triangular matrix. The diagonal entries of a product of upper triangular matrices are the products of the diagonal entries. So if $A$ is upper triangular with diagonal $\lambda_1, \dots, \lambda_n$, then $p(A)$ is upper triangular with diagonal $p(\lambda_1), \dots, p(\lambda_n)$. With the triangular form of Chapter 4 (@thm:inv-triangularization), this gives the next result.

::: proposition prop:minp-spectral-mapping (Eigenvalues of p(T)) {lean="none: Mathlib has the spectral mapping theorem for polynomials over an algebraically closed field, but not the characteristic polynomial of p(T)"}
Let the characteristic polynomial of $T$ split, as $\chi_T = (x - \lambda_1) \cdots (x - \lambda_n)$. Then the characteristic polynomial of $p(T)$ is $(x - p(\lambda_1)) \cdots (x - p(\lambda_n))$. In particular, the eigenvalues of $p(T)$ are the numbers $p(\lambda)$ for the eigenvalues $\lambda$ of $T$.
:::

::: proof
Choose a basis in which $T$ has an upper triangular matrix $A$ with diagonal $\lambda_1, \dots, \lambda_n$. Then $p(A)$ is upper triangular with diagonal $p(\lambda_1), \dots, p(\lambda_n)$, and the characteristic polynomial of a triangular matrix is the product of the factors $x - a_{ii}$.
:::

::: example ex:minp-nilpotent-shift (The derivative and the shift)
1. Let $D$ be the derivative on the space $\mathcal{P}_{n-1}$ of polynomials of degree at most $n - 1$. Each derivative lowers the degree, so $D^n = 0$ but $D^{n-1} x^{n-1} = (n-1)!$, which is not $0$ over $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$. Thus $p(D) = 0$ for $p = x^n$, and for no polynomial $x^k$ with $k < n$.
2. Let $N$ be the shift on $F^n$, with $Ne_1 = 0$ and $Ne_j = e_{j-1}$ for $j \geq 2$. Its matrix has ones directly above the diagonal. Then $N^k e_j = e_{j-k}$ for $j > k$ and $N^k e_j = 0$ otherwise. So $N^n = 0$ and $N^{n-1} e_n = e_1 \neq 0$.
:::

::: check chk:minp-evaluation
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ and $p(x) = x^2 - 3x$. Compute $p(A)$ in two ways: from $A^2$, and as $A(A - 3I)$.
:::
