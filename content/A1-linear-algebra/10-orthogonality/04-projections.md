---
title: Orthogonal projections
---

Stand in a field at the point $\mathbf{b}$ and look for the nearest point of a straight road through the origin. You walk to the road at a right angle. The foot of your path is the point $\mathbf{p}$ of the road nearest to $\mathbf{b}$, and the path $\mathbf{b} - \mathbf{p}$ is orthogonal to the road. The opening figure of this chapter shows the same thing with a plane in place of the road. This section finds $\mathbf{p}$ for a subspace of any dimension and proves that it is the nearest point.

## Projection on a line

Let the line be spanned by a nonzero vector $\mathbf{a}$. The point $\mathbf{p}$ is a multiple $\hat{t}\mathbf{a}$, and the error $\mathbf{e} = \mathbf{b} - \hat{t}\mathbf{a}$ must be orthogonal to $\mathbf{a}$:
$$ \langle \mathbf{b} - \hat{t}\mathbf{a}, \mathbf{a} \rangle = 0, \qquad \hat{t} = \frac{\langle \mathbf{b}, \mathbf{a} \rangle}{\langle \mathbf{a}, \mathbf{a} \rangle}, \qquad \mathbf{p} = \frac{\langle \mathbf{b}, \mathbf{a} \rangle}{\langle \mathbf{a}, \mathbf{a} \rangle}\mathbf{a} . $$ {#eq:orth-project-line}
This is the projection of @sec:dot-length-angle, and the number $\hat t$ is the one that appeared in the proof of @thm:orth-cauchy-schwarz. In $\mathbb{R}^m$ with the dot product, $\mathbf{p} = \mathbf{a}(\mathbf{a}^{\mathsf T}\mathbf{b}) / (\mathbf{a}^{\mathsf T}\mathbf{a}) = P\mathbf{b}$ with the matrix
$$ P = \frac{\mathbf{a}\mathbf{a}^{\mathsf T}}{\mathbf{a}^{\mathsf T}\mathbf{a}} . $$ {#eq:orth-line-matrix}

::: example ex:orth-project-line (Projection on a line in the plane)
Let $\mathbf{a} = (2, 1)$ and $\mathbf{b} = (1, 3)$. Then $\mathbf{a} \cdot \mathbf{b} = 5$ and $\mathbf{a} \cdot \mathbf{a} = 5$, so $\hat t = 1$, $\mathbf{p} = (2, 1)$ and $\mathbf{e} = (-1, 2)$. Check: $\mathbf{e} \cdot \mathbf{a} = -2 + 2 = 0$. The matrix is
$$ P = \frac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}, \qquad P\mathbf{b} = \frac15 \begin{bmatrix} 4 + 6 \\ 2 + 3 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \end{bmatrix} . $$
@fig:projection-line draws the three vectors. The line is the line of @fig:dot-shadow in Chapter 1, and the projection is the same.
:::

::: figure fig:projection-line {fig=a1-projection-line width=0.6}
The projection of $\mathbf{b} = (1, 3)$ on the line through $\mathbf{a} = (2, 1)$. The error $\mathbf{e} = \mathbf{b} - \mathbf{p} = (-1, 2)$ meets the line at a right angle, at $\mathbf{p} = (2, 1)$.
:::

## Projection on a subspace

::: definition def:orthogonal-projection (Orthogonal projection)
Let $W$ be a subspace of an inner product space $V$, and let $\mathbf{b}$ be in $V$. A vector $\mathbf{p}$ is the **orthogonal projection** of $\mathbf{b}$ on $W$ when $\mathbf{p}$ lies in $W$ and $\mathbf{b} - \mathbf{p}$ lies in $W^{\perp}$.
:::

::: lean def:orthogonal-projection
:::

There is at most one such $\mathbf{p}$. If $\mathbf{p}$ and $\mathbf{p}'$ both qualify, then $\mathbf{p} - \mathbf{p}' = (\mathbf{b} - \mathbf{p}') - (\mathbf{b} - \mathbf{p})$ lies in $W$ and in $W^{\perp}$, so it is $\mathbf{0}$ by @prop:orth-complement-subspace. When $W$ has an orthonormal basis, the projection exists, and a formula gives it.

::: proposition prop:orth-projection-formula (Projection by an orthonormal basis)
Let $\mathbf{q}_1, \dots, \mathbf{q}_k$ be an orthonormal basis of a subspace $W$ of $V$. For each $\mathbf{b}$ in $V$, the orthogonal projection of $\mathbf{b}$ on $W$ is
$$ \mathbf{p} = \langle \mathbf{b}, \mathbf{q}_1 \rangle \mathbf{q}_1 + \dots + \langle \mathbf{b}, \mathbf{q}_k \rangle \mathbf{q}_k . $$ {#eq:orth-projection}
:::

::: proof
The vector $\mathbf{p}$ is a combination of the $\mathbf{q}_i$, so it lies in $W$. For each $j$,
$$ \langle \mathbf{b} - \mathbf{p}, \mathbf{q}_j \rangle = \langle \mathbf{b}, \mathbf{q}_j \rangle - \sum_{i=1}^{k} \langle \mathbf{b}, \mathbf{q}_i \rangle \langle \mathbf{q}_i, \mathbf{q}_j \rangle = \langle \mathbf{b}, \mathbf{q}_j \rangle - \langle \mathbf{b}, \mathbf{q}_j \rangle = 0 , $$
since only the term with $i = j$ is left. So $\mathbf{b} - \mathbf{p}$ is orthogonal to each $\mathbf{q}_j$, and it lies in $W^{\perp}$ by part 2 of @prop:orth-complement-subspace.
:::

::: lean prop:orth-projection-formula
:::

Each term of @eq:orth-projection is the projection of $\mathbf{b}$ on the line of one $\mathbf{q}_i$. For an orthonormal basis the projections on the lines add up to the projection on the subspace. If $\mathbf{b}$ lies in $W$, then $\mathbf{p} = \mathbf{b}$, and @eq:orth-projection is @eq:orth-coordinates again. @sec:gram-schmidt shows that each finite-dimensional subspace has an orthonormal basis, so the projection always exists there.

## The normal equations

In $\mathbb{R}^m$ the subspace $W$ often comes as the column space $C(A)$ of an $m \times n$ matrix $A$ with independent columns, not with an orthonormal basis. Then $\mathbf{p} = A\hat{\mathbf{x}}$ for a vector $\hat{\mathbf{x}}$ of weights, and the condition $\mathbf{b} - A\hat{\mathbf{x}} \in C(A)^{\perp} = N(A^{\mathsf T})$ of @prop:fundamental-orthogonality reads $A^{\mathsf T}(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$:
$$ A^{\mathsf T}A\,\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b} . $$ {#eq:orth-normal-equations}
These are the [normal equations]{.idx}, the $n$ equations "the error is orthogonal to each column". Chapter 11 meets them again as the equations of least squares.

::: proposition prop:orth-gram-invertible (The matrix $A^{\mathsf T}A$)
Let $A$ be an $m \times n$ matrix. Then $N(A^{\mathsf T}A) = N(A)$. So if the columns of $A$ are independent, the $n \times n$ matrix $A^{\mathsf T}A$ is invertible, and the projection of $\mathbf{b}$ on $C(A)$ is
$$ \mathbf{p} = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b} . $$ {#eq:orth-projection-matrix}
:::

::: proof
If $A\mathbf{x} = \mathbf{0}$, then $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$. Conversely, if $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$, then
$$ 0 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x})^{\mathsf T}(A\mathbf{x}) = \lVert A\mathbf{x} \rVert^2 , $$
so $A\mathbf{x} = \mathbf{0}$. If the columns of $A$ are independent, $N(A) = \{\mathbf{0}\}$ by @prop:independence-test, so the square matrix $A^{\mathsf T}A$ has only the zero solution and is invertible. Then $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$ solves @eq:orth-normal-equations, and $A\hat{\mathbf{x}}$ lies in $C(A)$ with $\mathbf{b} - A\hat{\mathbf{x}}$ in $C(A)^{\perp}$.
:::

::: lean prop:orth-gram-invertible
:::

The matrix $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ is the **projection matrix** on $C(A)$. For one column $\mathbf{a}$ it is @eq:orth-line-matrix. If the columns of $A = Q$ are orthonormal, $Q^{\mathsf T}Q = I$ and the formula becomes $P = QQ^{\mathsf T}$, which is @eq:orth-projection in matrix form: $QQ^{\mathsf T}\mathbf{b} = \sum \mathbf{q}_i(\mathbf{q}_i^{\mathsf T}\mathbf{b})$.

::: proposition prop:orth-projection-matrix (Projection matrices)
Let $P$ be the projection matrix on a subspace $W = C(A)$ of $\mathbb{R}^m$. Then $P^2 = P$ and $P^{\mathsf T} = P$. The matrix $I - P$ is the projection matrix on $W^{\perp}$, and $\mathbf{b} = P\mathbf{b} + (I - P)\mathbf{b}$ is the splitting of $\mathbf{b}$ by $\mathbb{R}^m = W \oplus W^{\perp}$.
:::

::: proof
With $G = A^{\mathsf T}A$, which is symmetric, $P^2 = AG^{-1}(A^{\mathsf T}A)G^{-1}A^{\mathsf T} = AG^{-1}A^{\mathsf T} = P$. By @prop:transpose-product, $P^{\mathsf T} = (A^{\mathsf T})^{\mathsf T}(G^{-1})^{\mathsf T}A^{\mathsf T} = AG^{-1}A^{\mathsf T}$, because the inverse of a symmetric matrix is symmetric. For the last claims, $(I - P)\mathbf{b} = \mathbf{b} - P\mathbf{b}$ lies in $W^{\perp}$, and $\mathbf{b} - (I - P)\mathbf{b} = P\mathbf{b}$ lies in $W \subseteq (W^{\perp})^{\perp}$. So $(I - P)\mathbf{b}$ is the projection of $\mathbf{b}$ on $W^{\perp}$.
:::

::: lean prop:orth-projection-matrix
:::

$P^2 = P$ says that a second projection changes nothing, since $P\mathbf{b}$ already lies in $W$.

::: example ex:orth-project-plane (Projection on a plane)
Let $W$ be the plane in $\mathbb{R}^3$ spanned by $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$, and let $\mathbf{b} = (2, 2, 3)$. With these vectors as the columns of $A$,
$$ A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 4 \\ 5 \end{bmatrix} . $$
The normal equations $2\hat x_1 + \hat x_2 = 4$, $\hat x_1 + 2\hat x_2 = 5$ give $\hat x_1 = 1$ and $\hat x_2 = 2$. So $\mathbf{p} = \mathbf{a}_1 + 2\mathbf{a}_2 = (1, 3, 2)$ and $\mathbf{e} = \mathbf{b} - \mathbf{p} = (1, -1, 1)$. Check: $\mathbf{e} \cdot \mathbf{a}_1 = 0$ and $\mathbf{e} \cdot \mathbf{a}_2 = 0$. The projection matrix is
$$ P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T} = \frac13 \begin{bmatrix} 2 & 1 & -1 \\ 1 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}, \qquad I - P = \frac13 \begin{bmatrix} 1 & -1 & 1 \\ -1 & 1 & -1 \\ 1 & -1 & 1 \end{bmatrix} . $$
The matrix $I - P$ is $\mathbf{n}\mathbf{n}^{\mathsf T}/3$ with $\mathbf{n} = (1, -1, 1)$, the projection on the line $W^{\perp}$. @fig:orthogonality-opening shows $\mathbf{b}$, $\mathbf{p}$ and $\mathbf{e}$.
:::

## The nearest point

::: theorem thm:best-approximation (Best approximation)
Let $W$ be a subspace of an inner product space $V$, let $\mathbf{b}$ be in $V$, and let $\mathbf{p}$ be the orthogonal projection of $\mathbf{b}$ on $W$. Then for each $\mathbf{w}$ in $W$,
$$ \lVert \mathbf{b} - \mathbf{w} \rVert^2 = \lVert \mathbf{b} - \mathbf{p} \rVert^2 + \lVert \mathbf{p} - \mathbf{w} \rVert^2 . $$
So $\lVert \mathbf{b} - \mathbf{w} \rVert > \lVert \mathbf{b} - \mathbf{p} \rVert$ for each $\mathbf{w} \neq \mathbf{p}$ in $W$: the projection is the one point of $W$ nearest to $\mathbf{b}$.
:::

::: lean thm:best-approximation
:::

@fig:best-approximation shows the right triangle of the proof.

::: proof
Write $\mathbf{b} - \mathbf{w} = (\mathbf{b} - \mathbf{p}) + (\mathbf{p} - \mathbf{w})$. The first part lies in $W^{\perp}$, and the second lies in $W$, since $\mathbf{p}$ and $\mathbf{w}$ do. So the two parts are orthogonal, and @prop:orth-pythagoras gives the equation. If $\mathbf{w} \neq \mathbf{p}$, the last term is positive.
:::

::: figure fig:best-approximation {fig=a1-best-approximation width=0.6}
Each point $\mathbf{w}$ of $W$ other than $\mathbf{p}$ is farther from $\mathbf{b}$ than $\mathbf{p}$ is. The points $\mathbf{b}$, $\mathbf{p}$ and $\mathbf{w}$ form a right triangle with the right angle at $\mathbf{p}$, and $\lVert \mathbf{b} - \mathbf{w} \rVert$ is its long side.
:::

The theorem holds in every inner product space, so it also finds the nearest function. In the space of continuous functions on $[0, 1]$, the constant nearest to $f(x) = x$ is the projection on the constants: the constant 1 has length 1, so $\mathbf{p} = \langle x, 1 \rangle \cdot 1 = \tfrac12$. No constant has a smaller mean squared gap to $x$ than $\tfrac12$. Chapter 11 projects functions on spaces of polynomials and of trigonometric sums.

## Computing a projection

::: algorithm alg:projection (Projection on a column space)
1. make the columns of $A$ orthonormal: $\mathbf{q}_1, \dots, \mathbf{q}_n$ (@sec:gram-schmidt)
2. $\mathbf{p} \leftarrow \mathbf{0}$
3. for $i = 1, \dots, n$:
4. | $c \leftarrow \mathbf{q}_i \cdot \mathbf{b}$
5. | $\mathbf{p} \leftarrow \mathbf{p} + c\,\mathbf{q}_i$
6. return $\mathbf{p}$
:::

The Go function `Project` of the package `qr` follows these steps. It makes the columns orthonormal by the function `Modified` of @sec:gram-schmidt, and then adds up the parts along the $\mathbf{q}_i$. Its test projects $\mathbf{b} = (2, 2, 3)$ on the plane of @ex:orth-project-plane and gets $(1, 3, 2)$.

```go file=examples/A1/qr/project.go region=project
p := make([]float64, len(b))
for i := range q[0] {
    qi := Column(q, i)
    c := Dot(qi, b) // the coordinate of the projection along q_i
    for k := range p {
        p[k] += c * qi[k]
    }
}
return p, nil
```

You can also solve the normal equations @eq:orth-normal-equations by elimination. For a small exact example that is the fastest way. In floating point it loses accuracy when the columns of $A$ are close to dependent, and @sec:householder and Chapter 11 explain why.

::: pitfall pit:orth-sum-needs-orthogonal
The sum of the projections on the lines adds up to the projection on the subspace only for an orthogonal basis. For the plane of @ex:orth-project-plane, the projections of $\mathbf{b} = (2, 2, 3)$ on the lines of $\mathbf{a}_1$ and $\mathbf{a}_2$ are $2\mathbf{a}_1 = (2, 2, 0)$ and $\tfrac52\mathbf{a}_2 = (0, \tfrac52, \tfrac52)$. Their sum $(2, \tfrac92, \tfrac52)$ is not $(1, 3, 2)$. The vectors $\mathbf{a}_1$ and $\mathbf{a}_2$ are not orthogonal, since $\mathbf{a}_1 \cdot \mathbf{a}_2 = 1$.
:::

::: pitfall pit:orth-projection-not-invertible
A projection matrix $P$ on a subspace $W \neq \mathbb{R}^m$ is not invertible: each vector of $W^{\perp}$ goes to $\mathbf{0}$. The formula $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ does not simplify to $AA^{-1}(A^{\mathsf T})^{-1}A^{\mathsf T} = I$, because a matrix $A$ that is not square has no inverse.
:::

::: check chk:projections
1. Project $\mathbf{b} = (1, 2, 3)$ on the line through $\mathbf{a} = (1, 1, 1)$, and find the error.
2. Find the projection matrix on the line through $(1, 2)$, and check that $P^2 = P$.
3. What is the projection of $\mathbf{b}$ on $W$ when $\mathbf{b}$ lies in $W^{\perp}$?
:::
