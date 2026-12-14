---
title: Exercises
---

::: exercise exr:independent-test {level=1}
Decide whether each list is linearly independent. For a dependent list, give a dependence.

1. $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, 1)$ in $\mathbb{R}^3$.
2. $(1, 2, 3, 4)$, $(2, 3, 4, 5)$, $(3, 4, 5, 6)$ in $\mathbb{R}^4$.
3. $1 + x$, $1 - x$, $x^2$ in $\mathcal{P}_2$.
4. $\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 0 \\ -1 & 0 \end{bmatrix}$ in $\mathbb{R}^{2 \times 2}$.
:::

::: exercise exr:bases-of-subspaces {level=1}
Find a basis and the dimension of each subspace.

1. The plane $x - y + 2z = 0$ in $\mathbb{R}^3$.
2. The vectors of $\mathbb{R}^4$ with $x_1 + x_2 = 0$ and $x_3 - x_4 = 0$.
3. The polynomials $p$ in $\mathcal{P}_3$ with $p(1) = 0$.
4. The span of $(1, 2, 1)$, $(2, 4, 2)$, $(1, 0, 1)$ and $(0, 2, 0)$ in $\mathbb{R}^3$.
:::

::: exercise exr:dimension-count {level=1}
True or false? Give a reason or an example.

1. Four vectors of $\mathbb{R}^3$ can be linearly independent.
2. Three vectors can span $\mathbb{R}^4$.
3. If four vectors span a space of dimension 4, they are a basis of it.
4. A subspace of $\mathbb{R}^5$ of dimension 5 is $\mathbb{R}^5$.
5. Any two nonzero vectors of $\mathbb{R}^2$ are a basis of $\mathbb{R}^2$.
:::

::: exercise exr:coordinates-r2 {level=1}
1. Find the coordinates of $(1, 0)$, $(0, 1)$ and $(5, 1)$ in the basis $(1, 1)$, $(1, -1)$ of $\mathbb{R}^2$.
2. Find the coordinates of the same three vectors in the basis $(2, 1)$, $(1, 2)$ of @fig:basis-grid.
3. The vector $\mathbf{x}$ has the coordinates $(3, -1)$ in the basis $(2, 1)$, $(1, 2)$. What is $\mathbf{x}$?
:::

::: exercise exr:four-small {level=1}
Find a basis and the dimension of each of the four subspaces of $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix}$. Check that each special solution is orthogonal to the row of $R$, and that the basis of $N(A^{\mathsf T})$ is orthogonal to the columns of $A$.
:::

::: exercise exr:extend-small {level=1}
Use @alg:extend-basis to extend $(1, 2, 0, 0)$ and $(0, 1, 1, 0)$ to a basis of $\mathbb{R}^4$.
:::

::: exercise exr:matrices-conditions {level=2}
Find the dimension of each space of $n \times n$ matrices, with a basis for $n = 3$.

1. The symmetric matrices, $A^{\mathsf T} = A$.
2. The skew-symmetric matrices, $A^{\mathsf T} = -A$.
3. The upper triangular matrices.
4. The matrices with trace 0.
5. For $n = 2$ only: the matrices $A$ with $AJ = JA$, where $J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:polynomials-conditions {level=2}
Find the dimension of each subspace of $\mathcal{P}_4$, with a basis.

1. The polynomials with $p(0) = 0$.
2. The polynomials with $p(1) = p(-1)$.
3. The even polynomials, $p(-x) = p(x)$.
4. The polynomials with $p(0) = 0$ and $p'(0) = 0$.
5. The polynomials with $\int_{-1}^{1} p(x) \, dx = 0$.
:::

::: exercise exr:coordinates-lagrange {level=2}
1. Write the Lagrange basis $L_{-1}$, $L_0$, $L_1$ of $\mathcal{P}_2$ for the points $-1$, $0$, $1$.
2. Find the coordinates of $1$, $x$ and $x^2$ in this basis.
3. Let the columns of the $3 \times 3$ matrix $M$ be the coordinates of $L_{-1}$, $L_0$, $L_1$ in the monomial basis. Let the columns of $V$ be the coordinates of $1$, $x$, $x^2$ in the Lagrange basis. Show that $MV = I$.
:::

::: exercise exr:four-subspaces-3x4 {level=2}
Let $A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 1 & 3 & 1 & 1 \end{bmatrix}$.

1. Reduce $[\,A \mid I\,]$ and find the rank.
2. Find a basis of each of the four subspaces, and check the four dimensions against the table of @sec:four-subspaces.
3. Find the condition on $\mathbf{b}$ for $A\mathbf{x} = \mathbf{b}$ to have a solution, and relate it to $N(A^{\mathsf T})$.
:::

::: exercise exr:sum-dimension-r4 {level=2}
In $\mathbb{R}^4$, let $U$ be spanned by $(1, 1, 0, 0)$ and $(0, 1, 1, 0)$, and let $W$ be spanned by $(1, 2, 1, 0)$ and $(0, 0, 0, 1)$. Find $\dim (U + W)$ and a basis of $U \cap W$, and check @thm:dimension-of-sum.
:::

::: exercise exr:independent-functions {level=2}
Which lists are independent in $\mathcal{F}(\mathbb{R})$?

1. $e^x$, $e^{2x}$, $e^{3x}$.
2. $1$, $x$, $\lvert x \rvert$.
3. $\sin x$, $\sin (x + 1)$, $\sin (x + 2)$.
4. $1$, $\cos 2x$, $\cos^2 x$.
:::

::: exercise exr:three-lines {level=2}
For three finite sets, $|S \cup T \cup X| = |S| + |T| + |X| - |S \cap T| - |S \cap X| - |T \cap X| + |S \cap T \cap X|$. Show that the same formula with $\dim$, sums and intersections of subspaces is false: take three different lines through $\mathbf{0}$ in $\mathbb{R}^2$.
:::

::: exercise exr:dimension-of-sum-proof {level=3 lean=true}
Give a second proof of @thm:dimension-of-sum for subspaces of $\mathbb{R}^m$. Let the columns of the $m \times p$ matrix $A$ be a basis of $U$, and the columns of the $m \times q$ matrix $B$ be a basis of $W$.

1. Show that $U + W = C([\,A \ B\,])$.
2. Show that $(\mathbf{x}, \mathbf{z}) \mapsto A\mathbf{x}$ sends $N([\,A \ B\,])$ onto $U \cap W$, and that different vectors of the null space go to different vectors.
3. Show that a basis of $N([\,A \ B\,])$ goes to a basis of $U \cap W$, and finish the proof with @eq:dim-column-null.
:::

::: exercise exr:rank-of-sum {level=3 lean=true}
Let $A$ and $B$ be $m \times n$ matrices.

1. Show that $C(A + B) \subseteq C(A) + C(B)$.
2. Prove that $\operatorname{rank}(A + B) \le \operatorname{rank} A + \operatorname{rank} B$.
3. Find $2 \times 2$ matrices where equality holds, and others where $\operatorname{rank}(A + B) < \operatorname{rank} A$.
:::

::: exercise exr:sines-independent {level=3}
Prove that the functions $\sin x, \sin 2x, \dots, \sin nx$ are linearly independent in $\mathcal{F}(\mathbb{R})$ for each $n$.
:::

::: exercise exr:hyperplanes {level=3}
A hyperplane of $\mathbb{R}^n$ is a subspace of dimension $n - 1$.

1. Show that the null space of a nonzero $1 \times n$ matrix is a hyperplane, and that each hyperplane is of this form.
2. Prove that $k$ hyperplanes of $\mathbb{R}^n$ meet in a subspace of dimension at least $n - k$.
3. Deduce @cor:more-unknowns again from part 2.
:::

::: exercise exr:oddtown {level=4 lean=true source=babai1992}
A town has $n$ people, and they form $m$ clubs. The rules of the town say that each club has an odd number of members, and that each two different clubs have an even number of members in common. Prove that $m \le n$. Use the vector $\mathbf{v}_i$ in $\mathbb{F}_2^n$ that has a 1 at the place of each member of club $i$, and show that $\mathbf{v}_1, \dots, \mathbf{v}_m$ are independent over $\mathbb{F}_2$. Then find a town with $n$ clubs for each $n$, and show that the bound fails for clubs of even size.

Babai and Frankl give this as the first example of the linear algebra method [@babai1992, Chapter 1].
:::

::: exercise exr:equal-sum-squares {level=4 compute=true source=hefferon2020}
Call a $3 \times 3$ matrix an equal-sum square when its three rows, three columns and two diagonals all have the same sum, the common sum. The entries can be any real numbers. The old puzzles ask for such squares with the entries $1, 2, \dots, 9$.

1. Show that the equal-sum squares form a subspace $\mathcal{M}$ of $\mathbb{R}^{3 \times 3}$.
2. Write the conditions as a homogeneous system in the 9 entries and the common sum, and find $\dim \mathcal{M}$ with a program that uses the Go function `RREF`.
3. Find a basis of $\mathcal{M}$. Check that the square of Lo Shu, with the rows $(4, 9, 2)$, $(3, 5, 7)$, $(8, 1, 6)$, is in $\mathcal{M}$, and find its coordinates in your basis.
4. Show that the center entry of an equal-sum square is always one third of the common sum.
5. Find the dimension of the space of squares where only the rows and the columns must have the same sum.

Hefferon treats these squares in a topic of his book [@hefferon2020].
:::

## Talk about it

- Discuss with a partner why the definition of independence uses all the vectors at once, and not "no vector is a combination of the others". Which form is easier to check by elimination?
- Explain to a friend why a plane through the origin in $\mathbb{R}^3$ has many bases but always dimension 2. Draw two bases of the same plane.
- Discuss why the coordinates of a vector depend on the order of the basis, while the dimension does not depend on the basis at all.
- Teach someone the four subspaces with the matrix $\begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$ of @fig:row-column-rank. Let them find the four lines and check the right angles.
- A small project: find out how a color is stored as coordinates in a basis of three primary colors, and what changes when a screen uses a different basis of colors.
