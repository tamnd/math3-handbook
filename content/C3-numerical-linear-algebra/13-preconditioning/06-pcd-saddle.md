---
title: Saddle point systems
---

Constrained problems lead to symmetric matrices that are not definite. The Stokes equations, the optimality conditions of a quadratic program and a least squares problem with constraints all give a **saddle point system**
$$ K \begin{pmatrix} u \\ v \end{pmatrix} = \begin{pmatrix} f \\ g \end{pmatrix} , \qquad K = \begin{pmatrix} A & B^{\mathsf T} \\ B & 0 \end{pmatrix} , $$ {#eq:pcd-saddle}
with $A$ symmetric positive definite of order $n$ and $B$ of size $m \times n$ with rank $m < n$. The block elimination $K = \begin{pmatrix} I & 0 \\ B A^{-1} & I \end{pmatrix} \begin{pmatrix} A & 0 \\ 0 & -S \end{pmatrix} \begin{pmatrix} I & A^{-1} B^{\mathsf T} \\ 0 & I \end{pmatrix}$ uses the Schur complement $S = B A^{-1} B^{\mathsf T}$, which is positive definite. By Sylvester's law of inertia, $K$ has $n$ positive and $m$ negative eigenvalues. So CG does not apply, and the method of choice is MINRES (@def:gmr-minres).

The example of this section has $n = 20$, $m = 8$, $A = \operatorname{tridiag}(-1, 4, -1)$ and $b_{ij} = \sin(i j)$. The 28 eigenvalues of $K$ lie in $[-2.436, 7.461]$, 8 of them negative, and $\kappa(K) = 6.137$. MINRES needs 26 steps to reduce the residual by $10^{8}$. Murphy, Golub and Wathen showed that a block diagonal preconditioner ends it in 3 steps [@murphy2000].

::: theorem thm:pcd-saddle-three (Three eigenvalues)
Let $K$ be as in @eq:pcd-saddle and $P = \operatorname{diag}(A, S)$ with $S = B A^{-1} B^{\mathsf T}$. Then $P^{-1} K$ is diagonalizable with the eigenvalues 1 of multiplicity $n - m$ and $(1 + \sqrt{5})/2$ and $(1 - \sqrt{5})/2$, each of multiplicity $m$. So $q(P^{-1} K) = 0$ for $q(\lambda) = (\lambda - 1)(\lambda^{2} - \lambda - 1)$.
:::

::: proof
Let $P^{-1} K x = \lambda x$ with $x = (u, v) \ne 0$. Then $A u + B^{\mathsf T} v = \lambda A u$ and $B u = \lambda S v$, that is,
$$ (\lambda - 1) A u = B^{\mathsf T} v , \qquad B u = \lambda S v . $$ {#eq:pcd-saddle-eig}

Case $\lambda = 1$. Then $B^{\mathsf T} v = 0$, so $v = 0$, since $B^{\mathsf T}$ has full column rank. Then $B u = 0$. Conversely, every $u \ne 0$ in the null space of $B$ gives an eigenvector $(u, 0)$ for $\lambda = 1$. That null space has dimension $n - m$.

Case $\lambda \ne 1$. Then $u = A^{-1} B^{\mathsf T} v / (\lambda - 1)$, so $v \ne 0$, and the second equation becomes $S v / (\lambda - 1) = \lambda S v$. Since $S$ is invertible, $\lambda (\lambda - 1) = 1$, so $\lambda = (1 \pm \sqrt{5})/2$. Conversely, for each root $\lambda$ and each $v \ne 0$, the pair $(A^{-1} B^{\mathsf T} v / (\lambda - 1), v)$ solves @eq:pcd-saddle-eig. A basis of $\mathbb{R}^{m}$ for $v$ gives $m$ independent eigenvectors for each root.

Eigenvectors for distinct eigenvalues are independent, so we have $(n - m) + 2m = n + m$ independent eigenvectors, and $P^{-1} K$ is diagonalizable. Then $q(P^{-1} K) = 0$, because $q$ vanishes at every eigenvalue.
:::

::: lean thm:pcd-saddle-three
:::

MINRES needs a symmetric matrix. Factor $P = C C^{\mathsf T}$ with $C = \operatorname{diag}(L_A, L_S)$ from the Cholesky factors of $A$ and $S$, and put $H = C^{-1} K C^{-\mathsf T}$. It is symmetric and similar to $P^{-1} K$, so $q(H) = 0$. Since $q(0) = 1$, the polynomial $q$ is admissible in the residual bound of MINRES. So the residual is zero after 3 steps, by @prop:gmr-finite. @fig:pcd-saddle shows the three eigenvalues. In @fig:pcd-saddle-minres the residuals of MINRES on $H$ are 1, 0.6039, 0.4611 and then below $10^{-14}$.

::: algorithm alg:pcd-saddle (Block diagonal preconditioner with MINRES)
1. factor $A = L_A L_A^{\mathsf T}$, form $S = B A^{-1} B^{\mathsf T}$, factor $S = L_S L_S^{\mathsf T}$
2. $C \leftarrow \operatorname{diag}(L_A, L_S)$
3. run @alg:gmr-minres on $H y = C^{-1} (f, g)$ with $H = C^{-1} K C^{-\mathsf T}$, applying $C^{-1}$ and $C^{-\mathsf T}$ by triangular solves
4. return $(u, v) = C^{-\mathsf T} y$
:::

::: figure fig:pcd-saddle {fig=c3-pcd-saddle width=0.85}
The eigenvalues of the saddle point matrix $K$ (top, 28 values in $[-2.436, 7.461]$, 8 negative) and of $P^{-1} K$ (bottom). The second set is $(1 - \sqrt{5})/2$ eight times, 1 twelve times and $(1 + \sqrt{5})/2$ eight times, to $10^{-12}$.
:::

The theorem describes an ideal case. Forming $S$ costs as much as solving the system. In practice one replaces $A$ and $S$ by spectrally equivalent matrices $\hat{A}$ and $\hat{S}$ that are cheap to apply. For the Stokes equations $\hat{A}$ is one multigrid cycle for the Laplacian and $\hat{S}$ is the diagonal of the pressure mass matrix. Then the eigenvalues of $\hat{P}^{-1} K$ lie in $[-a, -b] \cup [c, d]$ with $a, b, c, d > 0$ independent of $h$, and near the three points when $\hat{A}$ and $\hat{S}$ are close to $A$ and $S$. As in @prop:gmr-minres-intervals, the number of MINRES steps is then bounded independently of $h$ [@benzigolubliesen2005].

::: figure fig:pcd-saddle-minres {fig=c3-pcd-saddle-minres width=0.85}
MINRES residuals for the saddle point system: on $K$ (26 steps to $10^{-8}$) and on $H = C^{-1} K C^{-\mathsf T}$ with the block diagonal preconditioner (1, 0.6039, 0.4611, then below $10^{-14}$ at step 3).
:::

::: check chk:pcd-saddle
1. How many negative eigenvalues does $K$ have, and why?
2. What is $\kappa(H)$, from the three eigenvalues?
3. Why does the method not form $S = B A^{-1} B^{\mathsf T}$ in practice?
:::
