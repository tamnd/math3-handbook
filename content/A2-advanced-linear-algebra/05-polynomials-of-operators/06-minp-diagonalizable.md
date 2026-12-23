---
title: Diagonalizability
---

A1 decided diagonalizability by counting eigenvectors: a matrix is diagonalizable when the geometric multiplicity of each eigenvalue equals its algebraic multiplicity (A1, @cor:eig-diagonalizable-multiplicities). The minimal polynomial gives a test that needs no eigenvectors.

::: theorem thm:minp-diagonalizable (Diagonalizability) {lean="none: Mathlib has no diagonalizable operators in the sense of a basis of eigenvectors"}
An operator $T$ on a finite-dimensional space over $F$ is diagonalizable exactly when its minimal polynomial splits over $F$ with distinct roots:
$$ m_T = (x - \lambda_1)(x - \lambda_2) \cdots (x - \lambda_k), \qquad \lambda_i \neq \lambda_j \text{ for } i \neq j. $$
:::

::: proof
Let $T$ have a basis of eigenvectors, and let $\lambda_1, \dots, \lambda_k$ be its distinct eigenvalues. Put $p = (x - \lambda_1) \cdots (x - \lambda_k)$. For an eigenvector $v$ with eigenvalue $\lambda_j$, the factors of $p(T)$ commute, and $(T - \lambda_j I) v = 0$, so $p(T) v = 0$. Thus $p(T)$ is zero on a basis, and $p(T) = 0$. So $m_T$ divides $p$, and it has distinct roots. It has each $\lambda_j$ as a root by @thm:minp-minimal-polynomial, so in fact $m_T = p$.

Conversely, let $m_T = (x - \lambda_1) \cdots (x - \lambda_k)$ with distinct $\lambda_i$. The factors $x - \lambda_i$ are irreducible and distinct, and each has exponent $1$. By @thm:minp-primary-decomposition, $V$ is the direct sum of the spaces $\ker(T - \lambda_i I)$, which are the eigenspaces. A basis of each eigenspace, put together, is a basis of $V$ of eigenvectors.
:::

::: example ex:minp-diagonalizable (Three tests)
1. A projection $P$ satisfies $P^2 = P$, so $m_P$ divides $x^2 - x = x(x - 1)$. This has distinct roots, so each projection is diagonalizable, with eigenvalues $0$ and $1$.
2. If $F$ does not have characteristic $2$, a matrix with $A^2 = I$ is diagonalizable: $m_A$ divides $x^2 - 1 = (x - 1)(x + 1)$, and $1 \neq -1$.
3. The shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ has $m = (x - 1)^2$, with a repeated root. It is not diagonalizable (@fig:minp-roots).
4. The rotation by a right angle has $m = x^2 + 1$. Over $\mathbb{R}$ it does not split, so the rotation is not diagonalizable over $\mathbb{R}$. Over $\mathbb{C}$ it is $(x - i)(x + i)$, and the rotation is diagonalizable over $\mathbb{C}$.
:::

::: pitfall pit:minp-char-two (Characteristic 2)
Over $\mathbb{F}_2$, the matrix $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ satisfies $A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = I$. But $x^2 - 1 = (x + 1)^2$ over $\mathbb{F}_2$, so $m_A = (x + 1)^2$, and $A$ is not diagonalizable. The test of part 2 needs $1 \neq -1$.
:::

::: figure fig:minp-roots {fig=a2-minp-roots width=0.9}
Two matrices with the same characteristic polynomial $(x - 1)^2$ and different minimal polynomials. Left: $I$, with $m = x - 1$; each line is invariant. Right: the shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, with $m = (x - 1)^2$; a grid of points moves along horizontal lines, and only the horizontal axis is an eigenline.
:::

The minimal polynomial of the restriction $T|_U$ to an invariant subspace divides $m_T$, since $m_T$ kills $T|_U$. A divisor of a product of distinct factors $x - \lambda_i$ is again such a product. This gives a short proof of a lemma of Chapter 4 (@lem:inv-restriction-diagonalizable).

::: corollary cor:minp-restriction (Restrictions) {lean="none: Mathlib has the restriction of a semisimple operator, but no diagonalizable operators in the sense of a basis of eigenvectors"}
If $T$ is diagonalizable and $U$ is invariant under $T$, then $T|_U$ is diagonalizable.
:::

## A test with no roots

To apply @thm:minp-diagonalizable, we must know whether $m_T$ has a repeated root. We can decide this without finding the roots. A repeated root $\lambda$ of $m$, with $m = (x - \lambda)^2 g$, is a root of the derivative $m' = 2(x - \lambda) g + (x - \lambda)^2 g'$. Here $m'$ is the formal derivative, defined from the coefficients by $(x^k)' = k x^{k-1}$, and it obeys the product rule over each field.

::: proposition prop:minp-squarefree (Repeated roots)
Let $F$ be $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$. A nonzero polynomial $m$ over $F$ has a repeated root in $\mathbb{C}$ exactly when $\gcd(m, m') \neq 1$.
:::

::: proof
The gcd is the same over $F$ and over $\mathbb{C}$, since Euclid's algorithm runs over $F$ and gives the same remainders over $\mathbb{C}$. If $m = (x - \lambda)^2 g$, then $x - \lambda$ divides both $m$ and $m'$. Conversely, let $x - \lambda$ divide $m$ and $m'$, and write $m = (x - \lambda) h$. Then $m' = h + (x - \lambda) h'$, so $x - \lambda$ divides $h$, and $\lambda$ is a repeated root.
:::

::: lean prop:minp-squarefree
:::

So a rational matrix is diagonalizable over $\mathbb{C}$ exactly when $\gcd(m_A, m_A') = 1$. Both $m_A$ and the gcd come from exact computations over $\mathbb{Q}$: Krylov and Euclid. The matrix of the opening has $m_A = x^2 - 5x - 2$ and $m_A' = 2x - 5$, with the constant remainder $-\tfrac{33}{4}$, so it is diagonalizable over $\mathbb{R}$, with eigenvalues $\tfrac{1}{2}(5 \pm \sqrt{33})$.

::: check chk:minp-diagonalizable
Without finding eigenvectors, decide which of these real matrices are diagonalizable: $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, $\begin{bmatrix} 2 & 5 \\ 0 & 2 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, and a real $3 \times 3$ matrix with $A^3 = A$.
:::
