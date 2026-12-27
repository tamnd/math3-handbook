---
title: Diagonals of matrices
---

Take a Hermitian $3 \times 3$ matrix $A$ with the eigenvalues $3$, $1$, $0$. Which vectors can be its diagonal? The trace gives $a_{11} + a_{22} + a_{33} = 4$, so $a_{11}$ and $a_{22}$ determine the third entry. Each entry lies between the smallest and the largest eigenvalue. Thus $0 \le a_{11}, a_{22} \le 3$ and $1 \le a_{11} + a_{22} \le 4$, and these inequalities describe the hexagon of @fig:delz-hexagon. They do not tell us which points of the hexagon occur.

## An experiment

To get a random $A$, fill a $3 \times 3$ matrix with independent complex Gaussian numbers. Make its columns orthonormal with the Gram-Schmidt process, and call the result $U$. Then $A = U\operatorname{diag}(3, 1, 0)U^*$ has the diagonal
$$ a_{ii} = 3\lvert u_{i1}\rvert^2 + \lvert u_{i2}\rvert^2 . $$ {#eq:delz-diagonal-entry}
Each point of the cloud in @fig:delz-hexagon is one matrix. The points fill a hexagon with the vertices
$$ (3, 1), \quad (1, 3), \quad (0, 3), \quad (0, 1), \quad (1, 0), \quad (3, 0) . $$ {#eq:delz-hexagon-vertices}
These points are the first two entries of the six permutations of $(3, 1, 0)$, so they come from the diagonal matrices with this spectrum. The hexagon has the area $\frac{13}{2}$. No hole appears.

::: example ex:delz-hexagon-point (One matrix)
The matrix
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix} $$ {#eq:delz-matrix}
has the characteristic polynomial $x^3 - 4x^2 + 3x + 1$, with the roots $2.802$, $1.445$ and $-0.247$. The six permutations of these numbers give another hexagon. The diagonal $(2, 1, 1)$ gives a point inside, because each entry lies strictly between $-0.247$ and $2.802$.
:::

The diagonal is a moment map. By @prop:momt-diagonal the group $T^3$ of the diagonal unitary matrices acts on the set $\mathcal{O}_\lambda$ of the matrices with the spectrum $\lambda$, and
$$ \mu(A) = \pi(a_{11}, a_{22}, a_{33}) . $$
The fixed points are the diagonal matrices in $\mathcal{O}_\lambda$. So the picture says that the image of $\mu$ is the convex hull of the values at the fixed points. We saw the same for spheres and for $\mathbb{C}P^2$ in @sec:momt-image.

## Two questions

*Why is there no hole?* The cloud is the image of a compact connected manifold under a smooth map. Such an image can have holes and dents. A torus in $\mathbb{R}^3$ that lies flat on a plane has a ring as its shadow.

*Why are the edges straight?* The inequalities only say that the image lies inside the hexagon. The boundary of a shadow is most often curved, as for a sphere.

Both questions have a local answer and a global one. Near a point $x$ a torus action has a normal form, in which the moment map is linear in the squares $\lvert z_j\rvert^2$. So the image of a small neighborhood of $x$ is a piece of a convex cone, with flat sides (@sec:delz-normal-form). It remains to put the pieces together. For this we measure lengths in the image and show that a shortest path is a straight segment (@sec:delz-local-global). The result is the convexity theorem of @sec:delz-convexity, and the experiment is a case of it (@sec:delz-schur-horn).

## Which manifolds does the polytope know?

The orbit $\mathcal{O}_\lambda$ with $\lambda = (3, 1, 0)$ has the dimension $6$. The scalar matrices act as the identity, so a torus of dimension $2$ acts effectively. The fiber over an inner point of the hexagon has the dimension $4$, but an orbit has at most the dimension $2$. So the fiber contains more than the hexagon can tell.

The situation is better if a torus of dimension $n$ acts effectively on a manifold of dimension $2n$. This is the largest possible dimension by @thm:momt-torus-dimension. Then each fiber of the moment map is one orbit, and the polytope determines the manifold with its form and its action. Another hexagon will appear in @sec:delz-reading. It belongs to a manifold of dimension $4$, the projective plane with three points blown up.

In the second half of the chapter we find the polytopes that occur (@sec:delz-construction), prove that they determine the manifold (@sec:delz-uniqueness), and read volumes, Betti numbers and areas from them (@sec:delz-reading).

::: check chk:delz-opening
1. Which side of the hexagon belongs to $a_{33} = 0$, and which one to $a_{33} = 3$?
2. Let $A$ be Hermitian with the eigenvalues $1$, $1$, $0$. Which triangle do the six permutations give?
3. Why can the orbit $\mathcal{O}_\lambda$ not have an effective action of a torus of dimension $4$ with a moment map?
:::
