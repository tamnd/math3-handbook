---
title: After convergence
---

When @alg:qra-francis stops, $H$ has become a block upper triangular matrix $T$ with blocks of order 1 and 2 on its diagonal. This section shows that such a form always exists, and reads off the eigenvalues and eigenvectors.

## The real Schur form

::: definition def:qra-real-schur (Real Schur form)
A **real Schur form** of a real $n \times n$ matrix $A$ is a factorization $A = Z T Z^{\mathsf T}$ with $Z$ real orthogonal and $T$ real block upper triangular. Each diagonal block of $T$ is of order 1, or of order 2 with a pair of complex conjugate eigenvalues.
:::

::: lean def:qra-real-schur
:::

The complex [[schur-form|Schur form]] of A2 (@thm:spec-schur) makes $T$ triangular, but with complex entries. The [[real-schur-form|real Schur form]] keeps all arithmetic real. Each complex pair costs a $2 \times 2$ block.

::: theorem thm:qra-real-schur (Real Schur form) {lean="none: the proof needs a real invariant subspace of dimension 1 or 2 for every real matrix and an induction on the order, and Mathlib has no real Schur form"}
Every real square matrix has a real Schur form.
:::

::: proof
Induction on $n$; the cases $n = 1$ and $n = 2$ hold with $Z = I$, after a rotation if a $2 \times 2$ matrix has real eigenvalues. Let $n \ge 3$ and let $\lambda$ be an eigenvalue of $A$.

If $\lambda$ is real, take a real unit eigenvector $q$ and an orthogonal $Q = [q, Q_2]$. Then $Q^{\mathsf T} A Q$ has the first column $\lambda e_1$, and the block $B = Q_2^{\mathsf T} A Q_2$ of order $n - 1$ remains.

If $\lambda = \alpha + i \beta$ with $\beta \ne 0$, take an eigenvector $y + i z$ with real $y$ and $z$. The real and imaginary parts of $A (y + i z) = \lambda (y + i z)$ give
$$ A y = \alpha y - \beta z , \qquad A z = \beta y + \alpha z . $$ {#eq:qra-real-pair}
If $y$ and $z$ were dependent, the eigenvector would be a complex multiple of a real vector, and $\lambda$ would be real. So they span a real plane that $A$ maps into itself. Let $W$ have orthonormal columns spanning it. Then $A W = W S$ with a real $2 \times 2$ matrix $S$, whose eigenvalues are $\lambda$ and $\bar\lambda$ by @eq:qra-real-pair. With an orthogonal $Q = [W, Q_2]$,
$$ Q^{\mathsf T} A Q = \begin{pmatrix} S & W^{\mathsf T} A Q_2 \\ 0 & Q_2^{\mathsf T} A Q_2 \end{pmatrix} . $$
In both cases apply the induction hypothesis to the trailing block and combine the orthogonal matrices.
:::

A $2 \times 2$ block with rows $(a, b)$ and $(c, d)$ has the eigenvalues
$$ \frac{a + d}{2} \pm \sqrt{\Bigl( \frac{a - d}{2} \Bigr)^{2} + b c} . $$ {#eq:qra-block-eig}
When the root is real, `Francis` splits the block by a rotation that turns an eigenvector into $e_1$. So in the output a block of order 2 always holds a complex pair, as in @fig:qra-schur.

::: figure fig:qra-schur {fig=c3-qra-schur width=0.8}
The real Schur form of a random $8 \times 8$ matrix. The accent $2 \times 2$ blocks in rows 1 and 2, 4 and 5, and 6 and 7 hold the pairs $0.0084 \pm 0.805 i$, $0.445 \pm 0.290 i$ and $-0.350 \pm 0.273 i$. The dark diagonal cells 3 and 8 are the real eigenvalues 0.714 and $-0.098$.
:::

## Eigenvectors

The eigenvectors of $T$ come by back substitution, and those of $A$ follow as $Z x$. For a real eigenvalue $\lambda = t_{kk}$, set $x_k = 1$ and $x_j = 0$ for $j > k$, and solve the rows $k - 1, \dots, 1$ of $(T - \lambda I) x = 0$ upward. A $2 \times 2$ block above row $k$ gives a $2 \times 2$ system.

For a complex pair in the block of rows $k$ and $k + 1$, with rows $(a, b)$ and $(c, d)$, take the eigenvalue $\lambda$ with positive imaginary part. The vector $(b, \lambda - a)$ is an eigenvector of the block, since $(a - \lambda) b + b (\lambda - a) = 0$. Back substitution then runs in complex arithmetic.

::: algorithm alg:qra-schur-vectors (Eigenvectors from the real Schur form)
1. for each diagonal block of $T$, from the last to the first:
2. $\quad$ if it is $t_{kk}$: $\lambda \leftarrow t_{kk}$, $x_k \leftarrow 1$
3. $\quad$ if it is the block of rows $k, k + 1$: $\lambda \leftarrow$ the eigenvalue of @eq:qra-block-eig with positive imaginary part, $(x_k, x_{k + 1}) \leftarrow (t_{k, k + 1}, \lambda - t_{kk})$
4. $\quad$ set the entries of $x$ below the block to 0
5. $\quad$ for each block above, from the bottom up, solve $(T_{jj} - \lambda I) x_j = - \sum_{i > j} T_{ji} x_i$, replacing a divisor of size below $2^{-52} \max(\max_{ij} \lvert t_{ij} \rvert, 1)$ by that number
6. $\quad$ return $Z x / \lVert Z x \rVert$, and its conjugate for $\bar\lambda$
:::

The replaced divisor handles close eigenvalues: the vector then grows large, but its direction is still a good eigenvector of a nearby matrix. `Vectors` in `examples/C3/hqr/` follows the algorithm, at a cost of order $n^{3}$ flops for all eigenvectors.

## Balancing

The backward error of @alg:qra-francis is a multiple of $u \lVert A \rVert$. A matrix with rows and columns of widely different sizes has a large norm compared with its eigenvalues. Balancing replaces $A$ by $D^{-1} A D$ with $D$ diagonal, chosen so that each row and the matching column have about the same norm. The method of Parlett and Reinsch uses powers of 2 for the entries of $D$, so the scaling is exact [@golubvanloan2013, Section 7.5]. `Balance` in `examples/C3/hqr/` cycles through the rows until no factor of 2 helps.

## Roots of polynomials

The companion matrix $C$ of $p(x) = x^{n} + c_{n - 1} x^{n - 1} + \dots + c_0$ has ones below the diagonal and $-c_0, \dots, -c_{n - 1}$ in its last column. Its characteristic polynomial is $p$ (@prop:evc-companion). So the roots of $p$ are the eigenvalues of $C$, and `Roots` computes them by balancing and @alg:qra-francis. The [[companion-matrix|companion matrix]] is already Hessenberg, so no reduction is needed. This is how MATLAB's `roots` works.

Edelman and Murakami showed that the computed roots are the exact roots of a polynomial with nearby coefficients [@edelmanmurakami1995]. How far the roots move is then a matter of their condition. Let $\kappa_k = \sum_j \lvert c_j \rvert k^{j} / (k \lvert p'(k) \rvert)$ be the relative condition number of the root $k$ under small relative changes of the coefficients.

@fig:qra-roots applies `Roots` to Wilkinson's polynomial of degree 20. Root 1 is correct to below $10^{-11}$, and roots 1 to 4 to $10^{-6}$. The error is largest near the root 15, between 0.2 and about 1, and falls below 0.02 at the root 20. The rest depends on the rounding of the machine. On one all computed roots are real; on another some neighbouring roots, such as 15 and 16, come out as a complex pair. The condition number $\kappa_{15}$ is about $5.0 \cdot 10^{13}$, and every error is at most 50 times the estimate $\kappa_k u k$. The algorithm is about as accurate as the problem allows.

::: figure fig:qra-roots {fig=c3-qra-roots width=0.9}
The roots of Wilkinson's polynomial $(x - 1)(x - 2) \cdots (x - 20)$ from its rounded coefficients, as eigenvalues of the balanced companion matrix. Dots: the distance from $k$ to the $k$-th computed root, in the order of the real parts. Dashed: the estimate $\kappa_k u k$.
:::

::: check chk:qra-schur
1. Find the eigenvalues of the block with rows $(1, -2)$ and $(1, 1)$ by @eq:qra-block-eig.
2. Why must the plane in the proof of @thm:qra-real-schur be invariant under $A$?
3. Write the companion matrix of $x^{3} - 6 x^{2} + 11 x - 6$ and check that its eigenvalues are 1, 2 and 3.
:::
