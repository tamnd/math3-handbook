---
title: Exercises
---

::: exercise exr:usim-schur-three {level=1}
Find $\lVert A \rVert_F^2$, $\sum_i |\lambda_i|^2$ and $\operatorname{dep}(A)$ for
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 0 & 0 & 1 \end{pmatrix} . $$
Which of them are normal?
:::

::: exercise exr:usim-range-triangle {level=1}
Find $W(A)$ and $w(A)$ for $A = \operatorname{diag}(0, 2, 1 + i)$, and find a unit vector $x$ with $\langle x, Ax \rangle = 1$.
:::

::: exercise exr:usim-reverse {level=1}
Show that $\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ and $\begin{pmatrix} 3 & 2 \\ 0 & 1 \end{pmatrix}$ are unitarily similar.
:::

::: exercise exr:usim-halmos-diag {level=1}
Write down the Halmos dilation of $A = \operatorname{diag}(\tfrac35, \tfrac{5}{13})$. Show that a permutation of the coordinates turns it into the direct sum of two reflections of the plane.
:::

::: exercise exr:usim-normal-product {level=2}
Let $A$ and $B$ be normal, and let $AB$ be normal. Show that $BA$ is normal. Hint: show $\lVert BA \rVert_F = \lVert AB \rVert_F$, and use that $AB$ and $BA$ have the same eigenvalues.
:::

::: exercise exr:usim-positive-commutator {level=2}
Let $A^*A - AA^*$ be positive semidefinite. Show that $A$ is normal.
:::

::: exercise exr:usim-real-range {level=2}
Show that $W(A) \subseteq \mathbb{R}$ if and only if $A$ is Hermitian.
:::

::: exercise exr:usim-square-zero {level=2}
Let $A^2 = 0$. Show that $w(A) = \tfrac12 \lVert A \rVert$. Hint: write a unit vector as $y + z$ with $z \in \ker A$ and $y \perp \ker A$.
:::

::: exercise exr:usim-radius-equal-norm {level=2}
Let $w(A) = \lVert A \rVert$. Show that $A$ has an eigenvalue $\lambda$ with $|\lambda| = \lVert A \rVert$, so $\rho(A) = \lVert A \rVert$.
:::

::: exercise exr:usim-crouzeix-two {level=2}
Use $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $p(z) = z$ to show that no constant $C < 2$ works in @eq:usim-crouzeix.
:::

::: exercise exr:usim-shift-radius {level=3}
Let $S_n \in M_n$ have the entries $1$ directly above the diagonal and $0$ elsewhere. Show that $w(S_n) = \cos\bigl( \pi/(n + 1) \bigr)$. Hint: a diagonal unitary similarity takes $H_\theta$ to $H_0$, and the eigenvalues of $H_0$ are the numbers $\cos\bigl( k\pi/(n + 1) \bigr)$.
:::

::: exercise exr:usim-zero-diagonal-steps {level=3}
This exercise proves @prop:usim-zero-diagonal without @thm:usim-toeplitz-hausdorff. Let $\operatorname{tr} A = 0$.

1. Show that $f(U) = \sum_i |(U^*AU)_{ii}|^2$ has a minimum on the set of unitary $U \in M_n$.
2. Let $C = \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}$ with $\alpha \ne \delta$. Use @prop:usim-ellipse to find a unitary $V \in M_2$ such that $V^*CV$ has the diagonal $\tfrac12(\alpha + \delta), \tfrac12(\alpha + \delta)$, and show that this lowers $|\alpha|^2 + |\delta|^2$.
3. Conclude that at a minimum all diagonal entries are equal, so they are $0$.
:::

::: exercise exr:usim-jacobson {level=3}
Let $C = XY - YX$ commute with $X$. Show that $\operatorname{tr} C^k = 0$ for all $k \ge 1$, and conclude that $C$ is nilpotent.
:::

::: exercise exr:usim-von-neumann-fails {level=3}
Let $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.

1. Show that $w(A) = 1$, so $W(A)$ lies in the closed unit disc, and that @thm:usim-von-neumann fails for $A$.
2. Let $C$ be a contraction and $S$ invertible. Show that $\lVert p(SCS^{-1}) \rVert \le \lVert S \rVert \lVert S^{-1} \rVert \max_{|z| \le 1} |p(z)|$, and write $A$ in this form with $\lVert S \rVert \lVert S^{-1} \rVert = 2$.
:::

::: exercise exr:usim-corner {level=4 source=donoghue1957}
A point $\lambda$ of $W(A)$ is a corner if $W(A)$ has two supporting lines through $\lambda$ at different angles. Show that a corner is an eigenvalue.

1. Reduce to $\lambda = 0$, and take a unit $x$ with $\langle x, Ax \rangle = 0$.
2. Let $Ax \ne 0$. Show that $Ax \notin \operatorname{span}(x)$. Take a unit $y \perp x$ with $Ax \in \operatorname{span}(x, y)$, and let $B$ be the compression of $A$ to $\operatorname{span}(x, y)$. Show that $0$ is a corner of $W(B)$.
3. Use @prop:usim-ellipse: an elliptical disc has no corners, so $W(B)$ is a segment with the end $0$ and $B$ is normal. Derive $Ax = 0$, a contradiction.
:::

::: exercise exr:usim-lean-triangular {level=2 lean=true}
Let $A = \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ be a complex matrix with $A^*A = AA^*$. Prove that $b = 0$.
:::

## Talk about it

- Explain to a friend why the two matrices of @fig:usim-opening are the same up to a change of basis, but not up to a rotation of the plane.
- The numerical range sees the departure from normality and the eigenvalues. Discuss which of the two it sees in @fig:usim-ellipse.
- Small project: with `examples/A17/numrange`, draw $W(A)$ for random $3 \times 3$ matrices, compute $\lVert A^k \rVert$ and $\max_{z \in W(A)} |z|^k$ for $k = 1, 2, 3$, and look at the largest ratio that you find.
