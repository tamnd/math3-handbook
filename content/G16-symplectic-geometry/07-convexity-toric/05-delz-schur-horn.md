---
title: The theorem of Schur and Horn
---

We return to the matrices. Let $\lambda = (\lambda_1, \dots, \lambda_n) \in \mathbb{R}^n$, and let $\mathcal{O}_\lambda$ be the set of the Hermitian matrices with the eigenvalues $\lambda_1, \dots, \lambda_n$, counted with multiplicity. For a permutation $\sigma$ let $\lambda_\sigma = (\lambda_{\sigma(1)}, \dots, \lambda_{\sigma(n)})$.

::: theorem thm:delz-schur-horn (Schur and Horn) {lean="none: planned for a later Lean file of this chapter"}
A vector $x \in \mathbb{R}^n$ is the diagonal of a matrix in $\mathcal{O}_\lambda$ exactly if $x$ lies in the convex hull of the vectors $\lambda_\sigma$. The set of the matrices in $\mathcal{O}_\lambda$ with the diagonal $x$ is connected.
:::

This is the **Schur-Horn theorem**. Schur proved in 1923 that the diagonal lies in the hull [@schur1923], and Horn proved the converse in 1954 [@horn1954].

::: proof
By @prop:momt-unitary-orbits, $\mathcal{O}_\lambda$ is a compact coadjoint orbit of $U(n)$, and it is symplectic (@thm:momt-kks). It is connected, since $U(n)$ is connected. By @prop:momt-diagonal the torus $T^n$ of the diagonal unitary matrices acts on it with the moment map $\mu(A) = \pi(a_{11}, \dots, a_{nn})$. The fixed points are the diagonal matrices in $\mathcal{O}_\lambda$. Their diagonals are the vectors $\lambda_\sigma$. By @thm:delz-convexity the image of $\mu$ is the convex hull of the points $\pi\lambda_\sigma$, and the fibers are connected. Divide by $\pi$.
:::

If all eigenvalues are equal, $\mathcal{O}_\lambda$ is a point, and the theorem holds. The action of $T^n$ is never effective, because the scalar matrices act as the identity. The convexity theorem allows this.

## The shape of the polytope

::: example ex:delz-permutations (Edges at a vertex)
Let $n = 3$ and $\lambda_1 > \lambda_2 > \lambda_3$, and let $A = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$. The entry $a_{jk}$ goes to $e^{-2\pi i(t_j - t_k)}a_{jk}$. So the weights at the fixed point $A$ are $\pm(e_j - e_k)$ for the three pairs $j < k$. In a $2 \times 2$ block with the eigenvalues $\lambda_j > \lambda_k$ the first diagonal entry can only fall below $\lambda_j$. This fixes the signs. The local cone consists of the sums of
$$ e_2 - e_1 , \qquad e_3 - e_1 , \qquad e_3 - e_2 $$
with coefficients $\ge 0$. The middle vector is the sum of the other two. So two edges leave the vertex $\lambda$. They lead to the permutations that exchange $\lambda_1$ with $\lambda_2$, or $\lambda_2$ with $\lambda_3$. The polytope is a hexagon in the plane $x_1 + x_2 + x_3 = \lambda_1 + \lambda_2 + \lambda_3$.

If $\lambda_1 = \lambda_2 > \lambda_3$, there are three permutations. The polytope is a triangle, and $\mathcal{O}_\lambda$ is $\mathbb{C}P^2$ by @ex:momt-orbit-list.
:::

In the coordinates $(a_{11}, a_{22})$ we see the projection of this hexagon. For $\lambda = (3, 1, 0)$ it has the area $\frac{13}{2}$, and the experiment of @sec:delz-opening is explained. The matrix @eq:delz-matrix has the point $(2, 1)$ inside the hexagon of its own spectrum.

::: example ex:delz-converse (A matrix with a given diagonal)
We look for a Hermitian matrix with the eigenvalues $3, 1, 0$ and all diagonal entries equal to $\frac43$. The vector $(\frac43, \frac43, \frac43)$ is the mean of the six permutations, so the theorem gives such a matrix. Here is one. Let $\zeta = e^{2\pi i/3}$ and $U = \frac{1}{\sqrt3}(\zeta^{jk})$ for $0 \le j, k \le 2$. All entries of $U$ have the absolute value $1/\sqrt3$, so by @eq:delz-diagonal-entry each diagonal entry of $U\operatorname{diag}(3, 1, 0)U^*$ is $\frac43$.
:::

## Schur's half by matrices

The first half of the theorem has a direct proof. If $A = U\operatorname{diag}(\lambda)U^*$, then
$$ a_{ii} = \sum_{j = 1}^n p_{ij}\lambda_j , \qquad p_{ij} = \lvert u_{ij}\rvert^2 . $$ {#eq:delz-doubly-stochastic}
The numbers $p_{ij}$ are $\ge 0$. All rows and all columns of $(p_{ij})$ have the sum $1$, because $U$ is unitary. Such a matrix is called *doubly stochastic*. @exr:delz-schur derives from this that the diagonal lies in the hull. The second half needs more, because not each doubly stochastic matrix has the form $(\lvert u_{ij}\rvert^2)$. An example is the matrix with the rows $(\frac12, \frac12, 0)$, $(0, \frac12, \frac12)$, $(\frac12, 0, \frac12)$. The product of the first two rows of $U$ would have the absolute value $\frac12$, but these rows are orthogonal.

## A look at other groups

The theorem is the case of $U(n)$ of a statement on compact groups. Let $G$ be a compact connected Lie group with a maximal torus $T$, and let $\mathcal{O}$ be a coadjoint orbit. By restriction to $\mathfrak{t}$ we get a map $\mathcal{O} \to \mathfrak{t}^*$, the moment map of $T$. By @thm:delz-convexity its image is the convex hull of the values at the fixed points of $T$ in $\mathcal{O}$. The fixed points form one orbit of the finite Weyl group, a fact that we do not prove here. Kostant published this theorem in 1973, together with a version for noncompact groups [@kostant1973]. His work is older than the convexity theorem for general manifolds.

The set $\mathcal{O}_\lambda$ also contains real symmetric matrices. Their diagonals fill the same polytope (@exr:delz-real-schur-horn), although the real matrices are not a symplectic manifold.

::: check chk:delz-schur-horn
1. Is $(2, 2, 0)$ the diagonal of a Hermitian matrix with the eigenvalues $3$, $1$, $0$?
2. Describe the possible diagonals for $n = 2$ and $\lambda = (1, 0)$. What is the set of the matrices with the diagonal $(\frac12, \frac12)$?
3. Why does the proof not need that the eigenvalues are different?
:::
