---
title: Directions that do not turn
---

Take the matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ of the opening figure and multiply it with a few vectors:
$$ A\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 2 \end{bmatrix}, \quad A\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \end{bmatrix}, \quad A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix}, \quad A\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2 \\ -4 \end{bmatrix} . $$
The first two images point in new directions. The last two are multiples of the vectors we started with: $A(1, 1) = 5(1, 1)$ and $A(1, -2) = 2(1, -2)$. @fig:av-circle tests all directions at once. At each point $\mathbf{v}$ of the unit circle it draws the vector $A\mathbf{v}$, made shorter so that the picture stays readable. At most points the arrow leans away from the radius. At four points it lies on the radius: these are the directions of $(1, 1)$ and $(1, -2)$ and their negatives.

::: figure fig:av-circle {fig=a1-av-circle width=0.6}
At 24 points $\mathbf{v}$ of the unit circle, $15^\circ$ apart, and at the two points on the line through $(1, -2)$, an arrow shows the direction of $A\mathbf{v}$ for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, at one fifth of its length. Most arrows lean off the radius. On the two lines in the accent, through $(1, 1)$ and $(1, -2)$, the arrow lies on the radius: there $A\mathbf{v}$ is a multiple of $\mathbf{v}$.
:::

## Eigenvectors and eigenvalues

::: definition def:eigenvector (Eigenvector)
Let $A$ be an $n \times n$ matrix. A vector $\mathbf{v}$ in $\mathbb{R}^n$ is an **eigenvector** of $A$ if $\mathbf{v} \neq \mathbf{0}$ and there is a number $\lambda$ with
$$ A\mathbf{v} = \lambda \mathbf{v} . $$ {#eq:eig-equation}
:::

::: lean def:eigenvector
:::

::: definition def:eigenvalue (Eigenvalue)
Let $A$ be an $n \times n$ matrix. A number $\lambda$ is an **eigenvalue** of $A$ if there is a vector $\mathbf{v} \neq \mathbf{0}$ with $A\mathbf{v} = \lambda\mathbf{v}$. Each such $\mathbf{v}$ is an eigenvector of $A$ for the eigenvalue $\lambda$, and the pair $\lambda$, $\mathbf{v}$ is an [eigenpair]{.idx}.
:::

::: lean def:eigenvalue
:::

The word "eigen" is German for "own": an eigenvector is a vector that keeps its own line, and its eigenvalue is the factor of the stretch along that line. A negative eigenvalue turns the vector round on its line, and the eigenvalue 0 sends it to $\mathbf{0}$. For the matrix $A$ above, $5$ and $2$ are eigenvalues, with the eigenvectors $(1, 1)$ and $(1, -2)$.

Each nonzero multiple of an eigenvector is an eigenvector too. If $A\mathbf{v} = \lambda\mathbf{v}$, then $A(c\mathbf{v}) = cA\mathbf{v} = \lambda (c\mathbf{v})$ for each number $c$, for the same $\lambda$. So we speak of eigenvectors up to a nonzero factor, and we pick a multiple with small integers.

::: example ex:eig-diagonal (Diagonal and triangular matrices)
For a diagonal matrix $D$ with the diagonal entries $d_1, \dots, d_n$, the standard basis vector $\mathbf{e}_i$ satisfies $D\mathbf{e}_i = d_i\mathbf{e}_i$. So each $d_i$ is an eigenvalue, with the eigenvector $\mathbf{e}_i$. For the identity, every nonzero vector is an eigenvector for $\lambda = 1$; for the zero matrix, every nonzero vector is an eigenvector for $\lambda = 0$.

An upper triangular matrix such as $T = \begin{bmatrix} 2 & 5 \\ 0 & 3 \end{bmatrix}$ has $T\mathbf{e}_1 = 2\mathbf{e}_1$, so 2 is an eigenvalue. Its second eigenvector is not $\mathbf{e}_2$: $T\mathbf{e}_2 = (5, 3)$. Try $\mathbf{v} = (a, 1)$. Then $T\mathbf{v} = (2a + 5, 3)$, and this is $3\mathbf{v} = (3a, 3)$ when $2a + 5 = 3a$, that is $a = 5$. So $(5, 1)$ is an eigenvector for $\lambda = 3$. @sec:characteristic-polynomial shows that the eigenvalues of a triangular matrix are always its diagonal entries.
:::

## Eigenvectors from a picture

For a matrix that does something we can see, we find its eigenvectors without a computation. @fig:eigen-gallery shows four maps of the plane.

::: example ex:eig-gallery (Four maps of the plane)
1. The projection onto the line $L$ through $\mathbf{u} = (2, 1)$ is $P = \tfrac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$. It keeps each vector of $L$, so $P\mathbf{u} = \mathbf{u}$: the eigenvalue is 1. It sends each vector of the perpendicular line to $\mathbf{0}$, so $P(-1, 2) = \mathbf{0}$: the eigenvalue is 0.
2. The reflection across the same line $L$ is $R = 2P - I = \tfrac15 \begin{bmatrix} 3 & 4 \\ 4 & -3 \end{bmatrix}$. It keeps $\mathbf{u}$, so 1 is an eigenvalue, and it turns $(-1, 2)$ round: $R(-1, 2) = (1, -2)$, so $-1$ is an eigenvalue.
3. The shear $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ slides each horizontal line by its height: $S(x, y) = (x + y, y)$. The $x$-axis stays in place, so $\mathbf{e}_1$ is an eigenvector for $\lambda = 1$. Every vector with $y \neq 0$ moves sideways and leaves its line. So the shear has one line of eigenvectors, not two.
4. The rotation by $90^\circ$ is $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. It turns every nonzero vector off its line, so it has no real eigenvector and no real eigenvalue. @sec:complex-eigenvalues finds its eigenvalues among the complex numbers.
:::

::: figure fig:eigen-gallery {fig=a1-eigen-gallery width=1}
The eigenvectors of four maps, in the accent, with a few other vectors $\mathbf{x}$ and their images in grey. (a) A projection onto the line $L$: the eigenvalues 1 along $L$ and 0 across it. (b) The reflection across $L$: the eigenvalues 1 and $-1$. (c) A shear: one line of eigenvectors, for the eigenvalue 1. (d) A rotation by $90^\circ$: no real eigenvector.
:::

The check of a proposed eigenvector is one product, and the check of a proposed eigenvalue is one system.

::: example ex:eig-test (Testing a vector and a number)
Is $(1, 2)$ an eigenvector of $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$? The product is $A(1, 2) = (6, 8)$, which is not a multiple of $(1, 2)$, since $6/1 \neq 8/2$. So it is not.

Is $3$ an eigenvalue of $A$? We need a nonzero solution of $A\mathbf{v} = 3\mathbf{v}$, that is, of $(A - 3I)\mathbf{v} = \mathbf{0}$ with $A - 3I = \begin{bmatrix} 1 & 1 \\ 2 & 0 \end{bmatrix}$. Elimination gives two pivots, so the only solution is $\mathbf{v} = \mathbf{0}$, and 3 is not an eigenvalue. For $\lambda = 5$ the matrix $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$ has one pivot, and the special solution $(1, 1)$ is the eigenvector we know.
:::

The second test is the idea of the next section: $\lambda$ is an eigenvalue exactly when $A - \lambda I$ has a nonzero null space.

## First properties

::: proposition prop:eig-zero-singular (The eigenvalue 0)
A square matrix $A$ has the eigenvalue 0 exactly when $A$ is not invertible.
:::

::: proof
The number 0 is an eigenvalue exactly when $A\mathbf{v} = 0\mathbf{v} = \mathbf{0}$ has a solution $\mathbf{v} \neq \mathbf{0}$. By @thm:invertible-elementary this happens exactly when $A$ is not invertible.
:::

::: lean prop:eig-zero-singular
:::

So "0 is not an eigenvalue of $A$" joins the list of statements that say that $A$ is invertible.

::: proposition prop:eig-powers (Powers, inverses and shifts)
Let $A\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$, and let $c$ be a number. Then:

1. $A^k\mathbf{v} = \lambda^k\mathbf{v}$ for each $k \ge 1$;
2. $(A + cI)\mathbf{v} = (\lambda + c)\mathbf{v}$;
3. if $A$ is invertible, then $\lambda \neq 0$ and $A^{-1}\mathbf{v} = \lambda^{-1}\mathbf{v}$.

So $\mathbf{v}$ is an eigenvector of $A^k$, of $A + cI$ and of $A^{-1}$, for the eigenvalues $\lambda^k$, $\lambda + c$ and $1/\lambda$.
:::

::: proof
1. By induction on $k$. The case $k = 1$ is the hypothesis. If $A^k\mathbf{v} = \lambda^k\mathbf{v}$, then $A^{k+1}\mathbf{v} = A(\lambda^k\mathbf{v}) = \lambda^k A\mathbf{v} = \lambda^{k+1}\mathbf{v}$.
2. $(A + cI)\mathbf{v} = A\mathbf{v} + c\mathbf{v} = (\lambda + c)\mathbf{v}$.
3. By @prop:eig-zero-singular, $\lambda \neq 0$. Multiply $A\mathbf{v} = \lambda\mathbf{v}$ on the left by $A^{-1}$ to get $\mathbf{v} = \lambda A^{-1}\mathbf{v}$, and divide by $\lambda$.
:::

::: lean prop:eig-powers
:::

Part 1 is the reason why eigenvectors matter for processes that repeat one step. On an eigenvector, a hundred steps of $A$ are one multiplication by the number $\lambda^{100}$.

::: remark rem:eig-other-spaces (Eigenvectors of linear maps)
The definition makes sense for a linear map $T \colon V \to V$ of any vector space: a vector $\mathbf{v} \neq \mathbf{0}$ with $T(\mathbf{v}) = \lambda\mathbf{v}$ is an eigenvector of $T$. If you know derivatives, take $V$ the space of the functions on $\mathbb{R}$ that have derivatives of every order, and $T(f) = f'$. The function $f(t) = e^{ct}$ has $f' = cf$, so it is an eigenvector of the derivative for the eigenvalue $c$. Chapter 9 builds the solutions of differential equations from this fact.
:::

::: pitfall pit:eig-zero-vector
The zero vector is never an eigenvector, although $A\mathbf{0} = \lambda\mathbf{0}$ holds for every $\lambda$. If we allowed it, every number would be an eigenvalue. The eigenvalue 0, on the other hand, is allowed: it means that some nonzero vector goes to $\mathbf{0}$.
:::

::: pitfall pit:eig-row-operations
Row operations change the eigenvalues. Elimination takes $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ to $U = \begin{bmatrix} 4 & 1 \\ 0 & 5/2 \end{bmatrix}$, whose eigenvalues are 4 and $\tfrac52$, not 5 and 2. Elimination keeps the solutions of $A\mathbf{x} = \mathbf{b}$, but the equation $A\mathbf{v} = \lambda\mathbf{v}$ has $\mathbf{v}$ on both sides, and a row operation on the matrix $A$ by itself breaks it. Use elimination on $A - \lambda I$, never on $A$.
:::

::: check chk:eig-eigenvectors
1. Is $(1, -1)$ an eigenvector of $\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$? If so, for which eigenvalue?
2. A matrix $A$ has $A\mathbf{v} = 3\mathbf{v}$. Find $A^4\mathbf{v}$ and $(A - 5I)\mathbf{v}$.
3. Without a computation, give the eigenvalues and eigenvectors of the reflection across the $x$-axis.
:::
