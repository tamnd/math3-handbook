---
title: Multiplicities
---

The matrices
$$ 2I = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix} \quad\text{and}\quad J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix} $$
have the same characteristic polynomial $(\lambda - 2)^2$. For $2I$ every nonzero vector is an eigenvector, and the eigenspace $E_2$ is the whole plane. For $J$ the matrix $J - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has rank 1, and $E_2$ is only the $x$-axis. The polynomial counts the eigenvalue 2 twice, but $J$ has one direction of eigenvectors, not two. @fig:shear-defective shows the difference. This section gives the two counts names and compares them.

::: figure fig:shear-defective {fig=a1-shear-defective}
Arrows from points $\mathbf{x}$ on the unit circle along the image vectors, drawn at a quarter of their length. (a) For $2I$ each arrow points straight out from the origin: every direction is an eigenvector direction. (b) For $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ the arrows lean to the right above the axis and to the left below it, and only the two points on the $x$-axis have arrows along their own direction.
:::

## Two counts

::: definition def:algebraic-multiplicity (Algebraic multiplicity)
Let $\lambda$ be an eigenvalue of the $n \times n$ matrix $A$. The **algebraic multiplicity** of $\lambda$ is the largest $m$ such that $(t - \lambda)^m$ divides $p_A(t)$. It is the number of times $\lambda$ occurs as a root of the characteristic polynomial.
:::

::: lean def:algebraic-multiplicity
:::

::: definition def:geometric-multiplicity (Geometric multiplicity)
The **geometric multiplicity** of an eigenvalue $\lambda$ of $A$ is the dimension of its eigenspace, $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
:::

::: lean def:geometric-multiplicity
:::

In this section we write $t$ for the variable of $p_A$, so that $\lambda$ can stay a fixed eigenvalue.

::: example ex:eig-multiplicities (Counting both)
1. For $2I$, the eigenvalue 2 has the algebraic multiplicity 2 and the geometric multiplicity 2.
2. For $J$, the eigenvalue 2 has the algebraic multiplicity 2 and the geometric multiplicity 1.
3. For $B = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ of @ex:eig-eigenspaces-b, with $p_B(t) = (t - 1)^2(t - 4)$, the eigenvalue 1 has both multiplicities equal to 2, and the eigenvalue 4 has both equal to 1.
4. For $M = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$, the trace is 4 and the determinant is 4, so $p_M(t) = t^2 - 4t + 4 = (t - 2)^2$. Then $M - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ has rank 1. The eigenvalue 2 has the algebraic multiplicity 2 and the geometric multiplicity 1, with $E_2$ the line through $(1, -1)$. Nothing in the entries of $M$ shows this at first sight.
:::

In each example the geometric multiplicity is at most the algebraic one. This is always so.

::: theorem thm:multiplicity-bound (Geometric is at most algebraic)
Let $\lambda$ be an eigenvalue of the $n \times n$ matrix $A$. Then
$$ 1 \le \dim E_\lambda \le \text{(algebraic multiplicity of } \lambda) . $$ {#eq:eig-multiplicity-bound}
:::

::: proof
The first inequality holds because an eigenvalue has an eigenvector, so $E_\lambda \neq \{\mathbf{0}\}$.

For the second, let $g = \dim E_\lambda$ and let $\mathbf{v}_1, \dots, \mathbf{v}_g$ be a basis of $E_\lambda$. Extend it to a basis $\mathbf{v}_1, \dots, \mathbf{v}_n$ of $\mathbb{R}^n$, as Chapter 5 allows, and let $P$ have these columns. Then $P$ is invertible, and we look at $M = P^{-1}AP$. For $j \le g$, column $j$ of $M$ is
$$ P^{-1}A\mathbf{v}_j = P^{-1}(\lambda\mathbf{v}_j) = \lambda P^{-1}\mathbf{v}_j = \lambda\mathbf{e}_j , $$
since $P\mathbf{e}_j = \mathbf{v}_j$. So the first $g$ columns of $M$ are $\lambda$ times the first $g$ columns of $I$:
$$ M = \begin{bmatrix} \lambda I_g & X \\ 0 & Y \end{bmatrix} $$
for some $g \times (n - g)$ block $X$ and some square block $Y$. The first column of $tI - M$ is $(t - \lambda)\mathbf{e}_1$. Expand $\det(tI - M)$ along it by @prop:cofactor-expansion. This gives $(t - \lambda)$ times the determinant of the matrix without row 1 and column 1, which has the same form with $g - 1$ in place of $g$. After $g$ steps,
$$ \det(tI - M) = (t - \lambda)^g \det(tI - Y) . $$
(This is the rule for block triangular matrices of @exr:block-triangular.) By @prop:similar-charpoly, $p_A(t) = p_M(t) = (t - \lambda)^g \det(tI - Y)$. So $(t - \lambda)^g$ divides $p_A$, and the algebraic multiplicity is at least $g$.
:::

::: lean thm:multiplicity-bound
:::

## Back to diagonalization

When $p_A$ is a product of real linear factors, the algebraic multiplicities add up to the degree $n$. Then the bound gives a test for diagonalization one eigenvalue at a time.

::: corollary cor:eig-diagonalizable-multiplicities (Diagonalizable means no shortfall)
Let $A$ be an $n \times n$ matrix whose characteristic polynomial is a product of real linear factors, $p_A(t) = (t - \lambda_1)^{m_1} \cdots (t - \lambda_k)^{m_k}$ with distinct $\lambda_i$. Then $A$ is diagonalizable exactly when $\dim E_{\lambda_i} = m_i$ for every $i$.
:::

::: proof
The degrees give $m_1 + \dots + m_k = n$. By @thm:multiplicity-bound, $\dim E_{\lambda_i} \le m_i$ for each $i$, so
$$ \sum_i \dim E_{\lambda_i} \le \sum_i m_i = n , $$
with equality exactly when each $\dim E_{\lambda_i} = m_i$. By @thm:diagonalizable-criterion, equality is the condition for $A$ to be diagonalizable.
:::

::: lean cor:eig-diagonalizable-multiplicities
:::

A matrix that is not diagonalizable is called [defective]{.idx}. By the corollary, a defective matrix with real eigenvalues has a repeated eigenvalue whose eigenspace is too small. An eigenvalue of algebraic multiplicity 1 never causes trouble, since then $1 \le \dim E_\lambda \le 1$.

::: example ex:eig-family (A family of matrices)
Let $J_a = \begin{bmatrix} 2 & a \\ 0 & 2 \end{bmatrix}$ for a number $a$. For each $a$, $p_{J_a}(t) = (t - 2)^2$. If $a = 0$, then $J_0 = 2I$ is diagonal. If $a \neq 0$, then $J_a - 2I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ has rank 1, the geometric multiplicity is 1, and $J_a$ is defective. So one value of $a$ out of all real numbers gives a diagonalizable matrix.

Now change the corner instead: $K_\varepsilon = \begin{bmatrix} 2 & 1 \\ 0 & 2 + \varepsilon \end{bmatrix}$. For $\varepsilon \neq 0$ the eigenvalues 2 and $2 + \varepsilon$ are distinct, so $K_\varepsilon$ is diagonalizable by @cor:distinct-eigenvalues, with the eigenvectors $(1, 0)$ and $(1, \varepsilon)$. As $\varepsilon \to 0$ the second eigenvector turns into the first, and the basis of eigenvectors collapses onto one line.
:::

::: remark rem:eig-jordan (What replaces the diagonal form)
A defective matrix cannot be made diagonal, but it can be made almost diagonal. Each square matrix with a characteristic polynomial that factors completely is similar to a [Jordan form]{.idx}, a block diagonal matrix whose blocks look like $J$ [@axler2024, Chapter 8]. Each block has one eigenvalue on the diagonal and the entry 1 above each diagonal entry but the first. The second volume of linear algebra proves this. In this book you meet defective matrices again in Chapter 9, where they produce solutions like $t e^{\lambda t}$ of differential equations.
:::

::: pitfall pit:eig-repeated-not-defective
A repeated eigenvalue does not make a matrix defective. The matrix $B$ has the repeated eigenvalue 1 and is diagonalizable. You must compute $\operatorname{rank}(A - \lambda I)$ to know.
:::

::: pitfall pit:eig-count-roots
Count roots with their multiplicity when you use the trace and the determinant. For $J$, the eigenvalues "add up to the trace" means $2 + 2 = 4$, not $2 = 4$.
:::

::: check chk:eig-multiplicities
1. Find both multiplicities of each eigenvalue of $\begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Is the matrix diagonalizable?
2. An eigenvalue of a $5 \times 5$ matrix has the algebraic multiplicity 2. What can its geometric multiplicity be?
3. For which numbers $b$ is $\begin{bmatrix} 1 & b \\ 0 & 4 \end{bmatrix}$ diagonalizable?
:::
