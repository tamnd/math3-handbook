---
title: Ritz values
---

The Arnoldi process gives a basis. To get eigenvalue estimates from it, we ask for an approximate eigenvector in the subspace whose residual is orthogonal to the subspace. This is the Galerkin condition, and it is the same idea as the finite element method.

## The Rayleigh-Ritz procedure

::: definition def:arn-ritz (Rayleigh-Ritz procedure)
Let $\mathcal{K}$ be a subspace of $\mathbb{R}^{n}$ of dimension $k$ with an orthonormal basis, the columns of $V$. The **Rayleigh-Ritz procedure** finds the pairs $(\theta, y)$ with $y \in \mathcal{K}$, $y \ne 0$ and
$$ A y - \theta y \perp \mathcal{K} . $$
With $y = V s$ the condition reads $V^{\mathsf T} A V s = \theta s$, so $\theta$ is an eigenvalue of the $k \times k$ matrix $V^{\mathsf T} A V$ and $s$ is an eigenvector. Each such $\theta$ is a **Ritz value** of $A$ for $\mathcal{K}$, and $y$ is a **Ritz vector**.
:::

For the Krylov subspace with the Arnoldi basis, $V_k^{\mathsf T} A V_k = H_k$ by @thm:arn-arnoldi-relation. So the Ritz values are the eigenvalues of the small Hessenberg matrix $H_k$, which the QR algorithm of Chapter 7 computes in $O(k^{3})$ flops. If $A$ is symmetric, then $H_k$ is symmetric, the Ritz values are real, and $\theta = y^{\mathsf T} A y / y^{\mathsf T} y$ is the Rayleigh quotient of its Ritz vector. They then lie in $[\lambda_{\min}, \lambda_{\max}]$.

The Ritz vectors are never formed until we need them. The residual of a Ritz pair comes from the small matrix, at no extra cost.

::: proposition prop:arn-residual (The residual of a Ritz pair)
Suppose the Arnoldi process runs $k$ steps without stopping, and let $H_k s = \theta s$ with $\lVert s \rVert = 1$ and $y = V_k s$. Then
$$ \lVert A y - \theta y \rVert = \lvert h_{k + 1, k} \rvert \, \lvert e_k^{\mathsf T} s \rvert . $$ {#eq:arn-residual}
If $A$ is symmetric, then some eigenvalue $\lambda$ of $A$ satisfies $\lvert \lambda - \theta \rvert \le \lvert h_{k + 1, k} \rvert \, \lvert e_k^{\mathsf T} s \rvert$.
:::

::: proof
By @eq:arn-arnoldi, $A y = A V_k s = V_k H_k s + h_{k + 1, k} v_{k + 1} e_k^{\mathsf T} s = \theta y + h_{k + 1, k} (e_k^{\mathsf T} s) \, v_{k + 1}$. Since $\lVert v_{k + 1} \rVert = 1$, this gives @eq:arn-residual.

Let $A$ be symmetric with orthonormal eigenvectors $u_i$ and eigenvalues $\lambda_i$. The vector $y$ is a unit vector, since $V_k$ has orthonormal columns, so $y = \sum_i c_i u_i$ with $\sum_i c_i^{2} = 1$. Then
$$ \lVert A y - \theta y \rVert^{2} = \sum_i c_i^{2} (\lambda_i - \theta)^{2} \ge \min_i (\lambda_i - \theta)^{2} . $$
:::

For example, let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $v = e_1$. One step gives $H_1 = (2)$ and $h_{21} = 1$, so the Ritz value 2 has the residual 1. The eigenvalues are 1 and 3, both at the distance 1, so the bound is sharp. Programs stop when the residual of each wanted Ritz pair is below a tolerance times $\lvert \theta \rvert$.

## The best monic polynomial

Every vector of $\mathcal{K}_k(A, v_1)$ has the form $q(A) v_1$ with $q$ a polynomial of degree less than $k$. The Ritz values have a description by polynomials, which is the basis of all the convergence results of this chapter.

::: theorem thm:arn-minimal (The characteristic polynomial of $H_k$ is optimal)
Suppose the Arnoldi process runs $k$ steps without stopping, and let $p_k(t) = \det(t I - H_k)$. Then for every monic polynomial $p$ of degree $k$,
$$ \lVert p_k(A) v_1 \rVert \le \lVert p(A) v_1 \rVert , $$
with equality only for $p = p_k$. Moreover $p_k(A) v_1 = (h_{21} h_{32} \cdots h_{k + 1, k}) \, v_{k + 1}$.
:::

::: proof
First we show that $A^{j} v_1 = V_k H_k^{j} e_1$ for $0 \le j \le k - 1$, and that
$$ A^{k} v_1 = V_k H_k^{k} e_1 + c \, v_{k + 1} , \qquad c = h_{21} h_{32} \cdots h_{k + 1, k} . $$
For $j = 0$ we have $v_1 = V_k e_1$. Suppose $A^{j} v_1 = V_k H_k^{j} e_1$ with $j \le k - 1$. By @eq:arn-arnoldi,
$$ A^{j + 1} v_1 = A V_k H_k^{j} e_1 = V_k H_k^{j + 1} e_1 + h_{k + 1, k} (e_k^{\mathsf T} H_k^{j} e_1) \, v_{k + 1} . $$
Since $H_k$ is upper Hessenberg, $H_k^{j} e_1$ has zeros after its entry $j + 1$, and that entry is $h_{21} h_{32} \cdots h_{j + 1, j}$. So $e_k^{\mathsf T} H_k^{j} e_1 = 0$ for $j \le k - 2$, and $e_k^{\mathsf T} H_k^{k - 1} e_1 = h_{21} \cdots h_{k, k - 1}$. This proves both claims.

So $q(A) v_1 = V_k q(H_k) e_1$ for every polynomial $q$ of degree less than $k$, and $p_k(A) v_1 = V_k p_k(H_k) e_1 + c v_{k + 1}$. By the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), $p_k(H_k) = 0$, so $p_k(A) v_1 = c v_{k + 1}$, which is orthogonal to $\mathcal{K}_k$.

A monic $p$ of degree $k$ is $p = p_k + q$ with $\deg q < k$. Then $p(A) v_1 = c v_{k + 1} + q(A) v_1$, where $q(A) v_1 \in \mathcal{K}_k$ is orthogonal to $v_{k + 1}$. So
$$ \lVert p(A) v_1 \rVert^{2} = c^{2} + \lVert q(A) v_1 \rVert^{2} \ge c^{2} = \lVert p_k(A) v_1 \rVert^{2} . $$
Equality forces $q(A) v_1 = 0$. The vectors $v_1, A v_1, \dots, A^{k - 1} v_1$ span $\mathcal{K}_k$, which has dimension $k$, so they are independent and $q = 0$.
:::

So the Ritz values are the roots of the monic polynomial that is smallest on $v_1$. If $A$ is symmetric with $v_1 = \sum_i c_i u_i$, then $\lVert p(A) v_1 \rVert^{2} = \sum_i c_i^{2} p(\lambda_i)^{2}$, and the polynomial must be small at each eigenvalue where $v_1$ has weight. @fig:arn-ritz-polynomial shows this for $A = \operatorname{diag}(1, \dots, 20)$ and $v_1$ with equal entries. After four steps the Ritz values are 1.9327, 7.1256, 13.8744 and 19.0673, and $\lVert p_4(A) v_1 \rVert = h_{21} h_{32} h_{43} h_{54} = 733.4$. Four roots at the Chebyshev points of $[1, 20]$ give 751.1, and four equally spaced roots give 1851.8.

::: figure fig:arn-ritz-polynomial {fig=c3-arn-ritz-polynomial width=0.85}
The monic polynomial $p_4$ whose roots are the four Ritz values of four Lanczos steps for $A = \operatorname{diag}(1, \dots, 20)$ and $v_1$ with equal entries (solid), and the monic polynomial with four equally spaced roots in $[1, 20]$ (dashed). The eigenvalues are marked on the axis. The program checks that $\lVert p_4(A) v_1 \rVert = 733.4$, against 1851.8 for the dashed polynomial, and that a least squares fit of the lower coefficients of a monic quartic gives $p_4$ again.
:::

The outer Ritz values lie near the ends of the spectrum, 1.93 near 1 and 19.07 near 20. A polynomial that is small on all of $[1, 20]$ must have its roots spread out, with more of them near the ends, as the Chebyshev points are. @sec:arn-convergence turns this into a bound.

## Harmonic Ritz values and nonnormal matrices

The Ritz values approximate the extreme eigenvalues well, but an eigenvalue inside the spectrum is hard to reach. A Ritz value can lie near an interior eigenvalue even when its Ritz vector is a poor eigenvector. A different condition helps here. A **harmonic Ritz value** is a number $\theta$ with
$$ A y - \theta y \perp A \mathcal{K}_k , \qquad y \in \mathcal{K}_k , \ y \ne 0 . $$
With $z = A y$ the condition reads $A^{-1} z - \theta^{-1} z \perp A \mathcal{K}_k$. So $1/\theta$ is a Ritz value of $A^{-1}$ for the space $A \mathcal{K}_k$, and the harmonic Ritz values approximate the eigenvalues of $A$ nearest to 0 from the outside. With $A - \sigma I$ in place of $A$, they approximate the eigenvalues nearest to $\sigma$. With $y = V_k s$ and @eq:arn-arnoldi, the condition becomes $\tilde{H}_k^{\mathsf T} \tilde{H}_k s = \theta H_k^{\mathsf T} s$, and if $H_k$ is invertible,
$$ \bigl( H_k + h_{k + 1, k}^{2} H_k^{-\mathsf T} e_k e_k^{\mathsf T} \bigr) s = \theta s . $$
So the harmonic Ritz values come from a small matrix too. Chapter 11 meets them again: they are the roots of the GMRES polynomial.

For a matrix that is not normal, the Ritz values can stay far from the eigenvalues for many steps. A Ritz value is $\theta = s^{*} H_k s = y^{*} A y$ with a unit eigenvector $s$ of $H_k$ and $y = V_k s$. So it lies in the numerical range $W(A)$ of A2, the set of the numbers $x^{*} A x$ for the unit vectors $x \in \mathbb{C}^{n}$ (@exr:arn-field-of-values). For a normal matrix, $W(A)$ is the convex hull of the eigenvalues. For a nonnormal matrix it can be much larger.

@fig:arn-nonsymmetric shows the Grcar matrix of order 100, with 1 on the diagonal and on the three superdiagonals and $-1$ on the subdiagonal. Its eigenvalues have real parts from 0.07 to 1.68, but $W(A)$ reaches 2.99 on the real axis. The Ritz values after 20 and after 40 steps lie between the eigenvalues and the boundary of $W(A)$. After 40 steps no Ritz value is within 0.058 of an eigenvalue.

::: figure fig:arn-nonsymmetric {fig=c3-arn-nonsymmetric width=0.85}
Arnoldi for the Grcar matrix of order 100, from a start vector with pseudo-random entries. The closed curve is the boundary of the numerical range $W(A)$, the dots are the eigenvalues, and the grey and the coloured marks are the Ritz values after 20 and after 40 steps. The program checks that every Ritz value lies in $W(A)$, that $W(A)$ reaches 2.99 on the real axis, and that after 40 steps the nearest Ritz value is 0.058 away from an eigenvalue.
:::

The eigenvalues of such a matrix are sensitive to perturbations, and the Ritz values approximate the eigenvalues of nearby matrices. Chapter 11 returns to this, since the convergence of GMRES depends on the same sets.

::: check chk:arn-ritz
1. After $k$ steps, $h_{k + 1, k} = 10^{-3}$, and the last entries of the unit eigenvectors of $H_k$ are $0.9$, $0.1$ and $10^{-6}$. Which Ritz pairs have small residuals?
2. Why are the Ritz values of a symmetric matrix in $[\lambda_{\min}, \lambda_{\max}]$?
3. For $A = \operatorname{diag}(1, \dots, 20)$, why is $\lVert p_4(A) v_1 \rVert$ at most 751.1 without computing the Ritz values?
:::
