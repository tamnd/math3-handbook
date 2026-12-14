---
title: Exercises
---

::: exercise exr:orth-check-inner {level=1}
Which of these are inner products on $\mathbb{R}^2$? For each one that is not, name a rule that fails and give vectors that show it.

1. $\langle \mathbf{x}, \mathbf{y} \rangle = 2x_1y_1 + x_2y_2$
2. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_1 + x_2y_2 + 1$
3. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_2 + x_2y_1$
4. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_1 + x_1y_2 + x_2y_1 + 2x_2y_2$
:::

::: exercise exr:orth-project-lines {level=1}
Project $\mathbf{b}$ on the line through $\mathbf{a}$, find the error $\mathbf{e}$, and check that $\mathbf{e} \cdot \mathbf{a} = 0$.

1. $\mathbf{b} = (1, 1)$ and $\mathbf{a} = (3, 4)$.
2. $\mathbf{b} = (1, 2, 2)$ and $\mathbf{a} = (1, 0, 1)$.
3. $\mathbf{b} = (1, 0, 0, 0)$ and $\mathbf{a} = (1, 1, 1, 1)$.
:::

::: exercise exr:orth-check-orthonormal {level=1}
Let $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$, $\mathbf{q}_2 = \tfrac12(1, 1, -1, -1)$, $\mathbf{q}_3 = \tfrac12(1, -1, 1, -1)$ and $\mathbf{q}_4 = \tfrac12(1, -1, -1, 1)$.

1. Show that they form an orthonormal basis of $\mathbb{R}^4$.
2. Find the coordinates of $\mathbf{v} = (1, 2, 3, 4)$ in this basis with four dot products, and check @eq:orth-parseval.
:::

::: exercise exr:orth-gs-hand {level=1}
Apply the Gram-Schmidt process to $\mathbf{a}_1 = (1, 1, 1, 1)$ and $\mathbf{a}_2 = (1, 2, 3, 4)$. Write the result as $A = QR$, where $A$ is the $4 \times 2$ matrix with the columns $\mathbf{a}_1$ and $\mathbf{a}_2$.
:::

::: exercise exr:orth-angle-functions {level=1}
Use the inner product $\langle f, g \rangle = \int_0^1 f g \, dx$.

1. Find the lengths of $x$ and $x^2$ and the angle between them.
2. Find the number $c$ for which $x^2 - cx$ is orthogonal to $x$.
:::

::: exercise exr:orth-complement-compute {level=1}
Find a basis of $W^{\perp}$.

1. $W$ is the line through $(1, 2, 3)$ in $\mathbb{R}^3$.
2. $W$ is the span of $(1, 0, 1, 0)$ and $(0, 1, 0, 1)$ in $\mathbb{R}^4$.
3. $W$ is the plane $x + y + z = 0$ in $\mathbb{R}^3$.
:::

::: exercise exr:orth-projection-matrix {level=2}
Let $W$ be the plane in $\mathbb{R}^3$ spanned by $(1, 0, 1)$ and $(1, 1, 0)$.

1. Find the projection matrix $P$ on $W$ with @eq:orth-projection-matrix, and check that $P^2 = P = P^{\mathsf T}$.
2. Find a normal vector $\mathbf{n}$ of $W$ and check that $I - P = \mathbf{n}\mathbf{n}^{\mathsf T}/(\mathbf{n}^{\mathsf T}\mathbf{n})$.
3. Show that each matrix $P$ with $P^2 = P = P^{\mathsf T}$ is the projection matrix on its own column space $C(P)$: for each $\mathbf{b}$, $P\mathbf{b}$ lies in $C(P)$ and $\mathbf{b} - P\mathbf{b}$ is orthogonal to $C(P)$.
:::

::: exercise exr:orth-qr-small {level=2}
Find the factorization $A = QR$ of @thm:qr for $A = \begin{bmatrix} 1 & 3 \\ 1 & 1 \\ 1 & 1 \\ 1 & 3 \end{bmatrix}$. Then use $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ to find the projection of $\mathbf{b} = (1, 2, 3, 4)$ on $C(A)$.
:::

::: exercise exr:orth-four-subspaces {level=2}
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 1 \end{bmatrix}$. Find a basis of each of the four subspaces of $A$, and check that $N(A) = C(A^{\mathsf T})^{\perp}$ and $N(A^{\mathsf T}) = C(A)^{\perp}$. Split $\mathbf{x} = (1, 1, 1)$ as $\mathbf{x}_r + \mathbf{x}_n$ with $\mathbf{x}_r$ in the row space and $\mathbf{x}_n$ in the null space, and check that $A\mathbf{x} = A\mathbf{x}_r$.
:::

::: exercise exr:orth-parallelogram {level=2}
1. Prove the parallelogram law $\lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2$ in each inner product space. What does it say about the diagonals of a parallelogram?
2. On $\mathbb{R}^2$ let $\lVert \mathbf{x} \rVert_{\max} = \max(|x_1|, |x_2|)$. Show that no inner product has $\langle \mathbf{x}, \mathbf{x} \rangle = \lVert \mathbf{x} \rVert_{\max}^2$ for every $\mathbf{x}$.
:::

::: exercise exr:orth-reflector-three {level=2}
Let $\mathbf{x} = (1, 2, 2)$.

1. Find the vector $\mathbf{v}$ and the number $\alpha$ that `Reflector` returns, and the matrix $H$ of @eq:orth-householder.
2. Check that $H\mathbf{x} = \alpha\mathbf{e}_1$, that $H$ is symmetric and that $H^2 = I$.
3. Compute $H(0, 3, 0)$ and check that its length is 3.
:::

::: exercise exr:orth-nearest-line {level=2}
Use $\langle f, g \rangle = \int_0^1 f g \, dx$. Find the polynomial $a + bx$ nearest to $x^2$, by the normal equations for the basis $1, x$. Check that the error is orthogonal to $1$ and to $x$, and compute the distance.
:::

::: exercise exr:orth-complement-proof {level=3 lean=true}
Let $W$ be a subspace of a finite-dimensional inner product space $V$, of dimensions $k$ and $n$.

1. Let $\mathbf{q}_1, \dots, \mathbf{q}_k$ be an orthonormal basis of $W$, extended to an orthonormal basis $\mathbf{q}_1, \dots, \mathbf{q}_n$ of $V$ by @cor:orth-basis-exists. Prove that $W^{\perp} = \operatorname{span}(\mathbf{q}_{k+1}, \dots, \mathbf{q}_n)$. Deduce the three claims of @thm:complement for $V$ in place of $\mathbb{R}^n$.
2. Let $U$ be a second subspace. Prove that $(U + W)^{\perp} = U^{\perp} \cap W^{\perp}$ and $(U \cap W)^{\perp} = U^{\perp} + W^{\perp}$.
:::

::: exercise exr:orth-group {level=3 lean=true}
1. Prove again that the product of two orthogonal $n \times n$ matrices is orthogonal and that $\det Q = \pm 1$ for each orthogonal $Q$.
2. Prove that an orthogonal matrix that is upper triangular is diagonal, with each diagonal entry $1$ or $-1$.
3. Use part 2 to give a second proof of the uniqueness in @thm:qr for a square $A$: from $Q_1R_1 = Q_2R_2$, look at $Q_2^{\mathsf T}Q_1 = R_2R_1^{-1}$.
:::

::: exercise exr:orth-legendre {level=3}
On the polynomials of degree at most 3, use $\langle p, q \rangle = \int_{-1}^{1} p q \, dx$.

1. Apply the Gram-Schmidt process to $1, x, x^2, x^3$, but leave out the scaling to length 1. Show that you get $1$, $x$, $x^2 - \tfrac13$ and $x^3 - \tfrac35 x$.
2. Scale each polynomial so that its value at $x = 1$ is 1. These are the Legendre polynomials $P_0, \dots, P_3$.
3. Explain why each odd power of $x$ is orthogonal to each even power for this inner product, and how this halves the work in part 1.
:::

::: exercise exr:orth-reorthogonalize {level=3 compute=true}
Write a function that runs classical Gram-Schmidt with a second pass: after $\mathbf{v}_j$ is computed as in @alg:gram-schmidt, subtract its projection on $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ once more before you scale it. Measure $\lVert Q^{\mathsf T}Q - I \rVert$ for the Hilbert matrices of the orders 6, 8, 10 and 12 for classical Gram-Schmidt, modified Gram-Schmidt and your function. Explain the result with the argument of @sec:householder.
:::

::: exercise exr:orth-householder-count {level=4 compute=true source=householder1958}
1. Count the multiplications and additions of steps 3 to 5 of @alg:householder-qr for an $m \times n$ matrix, and show that the total is about $2mn^2 - \tfrac23 n^3$.
2. Count the operations of @alg:gram-schmidt in the same way, and compare.
3. Add a counter to the Go functions `Householder` and `Modified`, run them on random matrices with $m = 2n$ and $m = n$ for a few sizes, and compare the counts with your formulas. Householder's paper compares his method with elimination in the same way.
:::

::: exercise exr:orth-cartan-dieudonne {level=4 source=gallier2011}
Prove that each orthogonal $n \times n$ matrix $Q$ is a product of at most $n$ Householder reflections, where the product of no reflections is $I$. Deduce that $\det Q = 1$ exactly when the number of reflections is even. This is the theorem of Cartan and Dieudonné for $\mathbb{R}^n$.
:::

## Talk about it

- Explain to a friend why the nearest point of a plane to a point above it is the foot of the perpendicular. Use a sheet of paper as the plane, a pen as the error, and the theorem of Pythagoras.
- Discuss with a partner what it means for two functions to be orthogonal. Draw $1$ and $x - \tfrac12$ on $[0, 1]$ and show where the areas cancel, then try $\sin x$ and $\cos x$ on $[-\pi, \pi]$.
- Explain why a computer that can compute $A = QR$ exactly would not care whether it uses Gram-Schmidt or reflections, and why a real computer does care.
- A small project: write a program that runs Gram-Schmidt on the columns of a matrix that you type in, and prints $Q$, $R$ and $\lVert Q^{\mathsf T}Q - I \rVert$. Try it on the Hilbert matrices of @sec:cost and on a matrix with random entries, and show the difference to others.
