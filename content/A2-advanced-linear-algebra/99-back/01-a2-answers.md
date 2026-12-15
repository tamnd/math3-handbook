---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:a2-are-you-ready at the start of the book. After each answer, the brackets name the section of A1 or F1 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. Subtract twice the first equation from the second: $x_3 = 2$. Then $x_1 + 2x_2 = -1$. The variable $x_2 = t$ is free, and the solutions are $(x_1, x_2, x_3) = (-1 - 2t, t, 2)$ for all real $t$. (A1, Sections 2.3 and 2.4.)
2. The determinant is $2 \cdot 3 - 1 \cdot 5 = 1$, so the inverse is $\begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. The product $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix} \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$ is the identity matrix. (A1, Section 3.3.)
3. The zero polynomial is in $W$. If $p(1) = 0$ and $q(1) = 0$, then $(p + q)(1) = 0$ and $(cp)(1) = c \cdot 0 = 0$, so $W$ is a subspace. The polynomials $x - 1$, $x^2 - 1$ and $x^3 - 1$ are in $W$ and are independent, since their degrees are different. The map $p \mapsto p(1)$ from $\mathcal{P}_3$ to $\mathbb{R}$ is onto and has the kernel $W$, so $\dim W = 4 - 1 = 3$, and the three polynomials are a basis. (A1, Sections 4.3, 5.3 and 6.3.)
4. No. $(1, 2, 3) - 2(4, 5, 6) + (7, 8, 9) = (0, 0, 0)$. (A1, Section 5.1.)
5. The column space and the row space have dimension 3, the rank. The null space has dimension $6 - 3 = 3$, and the null space of $A^T$ has dimension $4 - 3 = 1$. (A1, Section 5.6.)
6. $T(1) = 0$, $T(x) = 1$ and $T(x^2) = 2x$, so the matrix is $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$. The kernel is the constant polynomials, and the image is $\mathcal{P}_1$, the polynomials of degree at most 1. (A1, Sections 6.2 and 6.4.)
7. For a linear map $T : V \to W$ with $V$ of finite dimension, $\dim V = \dim \ker T + \dim \operatorname{im} T$. Here the image is $\mathbb{R}^3$, so the kernel has dimension $5 - 3 = 2$. (A1, Section 6.3.)
8. $B - \lambda I = P^{-1} A P - \lambda P^{-1} P = P^{-1}(A - \lambda I)P$. By the product rule, $\det(B - \lambda I) = \det(P^{-1}) \det(A - \lambda I) \det(P) = \det(A - \lambda I)$. (A1, Sections 7.6 and 8.2.)
9. The characteristic polynomial is $(2 - \lambda)^2 - 1 = (\lambda - 1)(\lambda - 3)$. The eigenvalue 3 has the eigenvector $(1, 1)$, and the eigenvalue 1 has the eigenvector $(1, -1)$. So $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ and $D = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$. (A1, Sections 8.1 to 8.4.)
10. The only eigenvalue of the first matrix is 1, and its eigenspace is the null space of $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, the line of $(1, 0)$. One line gives no basis of eigenvectors of $\mathbb{R}^2$, so the matrix is not diagonalizable. The second matrix has the characteristic polynomial $\lambda^2 + 1$, so its eigenvalues are $i$ and $-i$. (A1, Sections 8.5 and 8.6.)
11. The projection is $\frac{a \cdot b}{a \cdot a} a = \frac{6}{3}(1, 1, 1) = (2, 2, 2)$. Gram-Schmidt gives $q_1 = \frac{1}{\sqrt{2}}(1, 1, 0)$. Then $(1, 0, 1) - \frac{1}{2}(1, 1, 0) = \frac{1}{2}(1, -1, 2)$, and $q_2 = \frac{1}{\sqrt{6}}(1, -1, 2)$. (A1, Sections 10.4 and 10.5.)
12. A real symmetric matrix has real eigenvalues and an orthonormal basis of eigenvectors, so $A = Q D Q^T$ with $Q$ orthogonal and $D$ diagonal. The matrix has trace 1 and determinant $-6$, so its eigenvalues are 3 and $-2$. One eigenvalue is negative, so the matrix is not positive definite. For example, $(1, -2)$ gives the value $2 - 8 - 4 = -10 < 0$ of the quadratic form. (A1, Sections 12.2 and 12.4.)
13. $84 = 2 \cdot 30 + 24$, $30 = 1 \cdot 24 + 6$ and $24 = 4 \cdot 6$, so $d = 6$. Back from the second line, $6 = 30 - 24 = 30 - (84 - 2 \cdot 30) = 3 \cdot 30 - 84$, so $u = -1$ and $v = 3$. The inverse of 7 modulo 11 is 8, since $7 \cdot 8 = 56 = 5 \cdot 11 + 1$. (F1, Sections 8.4, 8.5 and 9.5.)
14. 5 divides $a - a = 0$, so $a \sim a$. If 5 divides $a - b$, it divides $b - a = -(a - b)$. If 5 divides $a - b$ and $b - c$, it divides their sum $a - c$. The five classes are the sets of integers with remainder 0, 1, 2, 3 and 4 after division by 5. (F1, Sections 6.3 and 9.4.)
15. For each $n$, the subsets of $\{0, 1, \dots, n\}$ form a finite set. The set of finite subsets of $\mathbb{N}$ is the union of these countably many finite sets, so it is countable. Cantor's diagonal argument shows that $\mathbb{R}$ is not countable. (F1, Sections 10.3, 10.4 and 10.5.)
