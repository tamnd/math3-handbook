---
title: Orthogonal complements
---

A plane through the origin in $\mathbb{R}^3$ has a [[normal-vector|normal vector]] $\mathbf{n}$, and the plane is the set of vectors orthogonal to $\mathbf{n}$. Turn this around. The set of all vectors orthogonal to each vector of the plane is the line through $\mathbf{n}$. The line and the plane meet only at $\mathbf{0}$, and together they give all of space: each vector is a vector of the line plus a vector of the plane. This section turns the pair "line and normal plane" into a pair of subspaces that exists for each subspace of each finite-dimensional inner product space. For a matrix, the pair gives the orthogonality of the four subspaces that Chapter 5 drew in @fig:four-subspaces.

## The definition

::: definition def:orthogonal-complement (Orthogonal complement)
Let $W$ be a subspace of an inner product space $V$. The **orthogonal complement** of $W$ is the set
$$ W^{\perp} = \{ \mathbf{v} \in V : \langle \mathbf{v}, \mathbf{w} \rangle = 0 \text{ for every } \mathbf{w} \in W \} . $$
:::

::: lean def:orthogonal-complement
:::

The symbol $W^{\perp}$ is read "W perp". A vector $\mathbf{v}$ is orthogonal to $W$ when it is orthogonal to each vector of $W$, so $W^{\perp}$ is the set of the vectors orthogonal to $W$.

::: proposition prop:orth-complement-subspace (The complement is a subspace)
Let $W$ be a subspace of an inner product space $V$.

1. $W^{\perp}$ is a [[subspace]] of $V$, and $W \cap W^{\perp} = \{\mathbf{0}\}$.
2. If $W = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$, then a vector $\mathbf{v}$ lies in $W^{\perp}$ exactly when $\langle \mathbf{v}, \mathbf{w}_i \rangle = 0$ for $i = 1, \dots, k$.
3. If $U \subseteq W$, then $W^{\perp} \subseteq U^{\perp}$. Also $\{\mathbf{0}\}^{\perp} = V$ and $V^{\perp} = \{\mathbf{0}\}$.
:::

::: proof
1. $\langle \mathbf{0}, \mathbf{w} \rangle = 0$ for each $\mathbf{w}$, so $\mathbf{0} \in W^{\perp}$. If $\mathbf{u}$ and $\mathbf{v}$ lie in $W^{\perp}$ and $c$ is a number, then $\langle \mathbf{u} + c\mathbf{v}, \mathbf{w} \rangle = \langle \mathbf{u}, \mathbf{w} \rangle + c\langle \mathbf{v}, \mathbf{w} \rangle = 0$ for each $\mathbf{w}$ in $W$. If $\mathbf{v}$ lies in $W$ and in $W^{\perp}$, it is orthogonal to itself, so $\langle \mathbf{v}, \mathbf{v} \rangle = 0$ and $\mathbf{v} = \mathbf{0}$ by positivity.
2. If $\mathbf{v}$ is orthogonal to each $\mathbf{w}_i$ and $\mathbf{w} = c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k$, then $\langle \mathbf{v}, \mathbf{w} \rangle = c_1\langle \mathbf{v}, \mathbf{w}_1 \rangle + \dots + c_k\langle \mathbf{v}, \mathbf{w}_k \rangle = 0$. The converse holds because each $\mathbf{w}_i$ lies in $W$.
3. A vector orthogonal to each vector of $W$ is orthogonal to each vector of the smaller set $U$. Each vector is orthogonal to $\mathbf{0}$. A vector of $V^{\perp}$ lies in $V$ and in $V^{\perp}$, so it is $\mathbf{0}$ by part 1.
:::

::: lean prop:orth-complement-subspace
:::

Part 2 turns the computation of $W^{\perp}$ into a finite list of equations: you test against a spanning list, not against all the infinitely many vectors of $W$.

::: example ex:orth-complements (Complements)
1. In $\mathbb{R}^3$ let $L$ be the line through $\mathbf{n} = (1, 2, 2)$. Then $L^{\perp}$ is the plane $x + 2y + 2z = 0$, by part 2. @fig:complement-line-plane shows the pair.
2. In $\mathbb{R}^2$ the complement of the $x$-axis is the $y$-axis.
3. Let $V$ be the polynomials of degree at most 1 with $\langle p, q \rangle = \int_0^1 p q \, dx$, and let $W$ be the constants. A polynomial $a + bx$ lies in $W^{\perp}$ exactly when $\langle a + bx, 1 \rangle = a + b/2 = 0$. So $W^{\perp}$ is the line spanned by $x - \tfrac12$, the function of panel (b) of @fig:function-angle.
:::

::: figure fig:complement-line-plane {fig=a1-complement-line-plane width=0.6}
The line $L$ through $\mathbf{n} = (1, 2, 2)$ and its complement $L^{\perp}$, the plane $x + 2y + 2z = 0$. The vector $(3, 3, 0)$ splits as $(1, 2, 2) + (2, 1, -2)$, one part on each.
:::

## The four subspaces, again

A vector $\mathbf{x}$ lies in the [[null-space|null space]] $N(A)$ when $A\mathbf{x} = \mathbf{0}$. Row by row, this says that $\mathbf{x}$ is orthogonal to each row of $A$. The rows span the [[row-space|row space]] $C(A^{\mathsf T})$, so part 2 of @prop:orth-complement-subspace gives the first half of the next statement.

::: proposition prop:fundamental-orthogonality (Orthogonality of the four subspaces)
For each $m \times n$ matrix $A$,
$$ N(A) = C(A^{\mathsf T})^{\perp} \quad\text{in } \mathbb{R}^n, \qquad N(A^{\mathsf T}) = C(A)^{\perp} \quad\text{in } \mathbb{R}^m . $$ {#eq:orth-four-subspaces}
:::

::: proof
The entry $i$ of $A\mathbf{x}$ is the dot product of row $i$ of $A$ with $\mathbf{x}$. So $A\mathbf{x} = \mathbf{0}$ exactly when $\mathbf{x}$ is orthogonal to each row, and by part 2 of @prop:orth-complement-subspace, exactly when $\mathbf{x}$ lies in $C(A^{\mathsf T})^{\perp}$. Apply this to $A^{\mathsf T}$ in place of $A$: the rows of $A^{\mathsf T}$ are the columns of $A$, and so $N(A^{\mathsf T}) = C(A)^{\perp}$.
:::

::: lean prop:fundamental-orthogonality
:::

@fig:row-null-orthogonal shows the first half for a $2 \times 3$ matrix. The second half is the reason for the name [[left-null-space|left null space]]: a vector $\mathbf{y}$ with $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ is orthogonal to each column. For the matrix of the figure, $\operatorname{rank} A = 2$, so $\dim N(A) = 3 - 2 = 1$ by @eq:dim-column-null, and $1 + 2 = 3$. This count is no accident.

::: figure fig:row-null-orthogonal {fig=a1-row-null-orthogonal width=0.6}
For $A$ with the rows $(1, 0, -1)$ and $(1, 1, 1)$, the row space $C(A^{\mathsf T})$ is a plane in $\mathbb{R}^3$ and the null space $N(A)$ is the line through $(1, -2, 1)$. The line stands at a right angle to the plane.
:::

## Complements in $\mathbb{R}^n$

::: theorem thm:complement (Orthogonal complement)
Let $W$ be a subspace of $\mathbb{R}^n$ with the dot product. Then
$$ \mathbb{R}^n = W \oplus W^{\perp}, \qquad \dim W + \dim W^{\perp} = n, \qquad (W^{\perp})^{\perp} = W . $$ {#eq:orth-complement}
:::

::: proof
Let $k = \dim W$, and let $\mathbf{w}_1, \dots, \mathbf{w}_k$ be a basis of $W$; if $k = 0$, then $W^{\perp} = \mathbb{R}^n$ and all three claims hold. Let $A$ be the $k \times n$ matrix with the rows $\mathbf{w}_1^{\mathsf T}, \dots, \mathbf{w}_k^{\mathsf T}$. Then $C(A^{\mathsf T}) = W$, and $W^{\perp} = N(A)$ by @prop:fundamental-orthogonality. The rows are independent, so $\operatorname{rank} A = \dim C(A^{\mathsf T}) = k$ by @thm:row-rank-column-rank. By @eq:dim-column-null,
$$ \dim W^{\perp} = \dim N(A) = n - \operatorname{rank} A = n - k . $$
The sum $W + W^{\perp}$ is direct by @thm:direct-sum-criterion, since $W \cap W^{\perp} = \{\mathbf{0}\}$. By @thm:dimension-of-sum, $\dim(W + W^{\perp}) = \dim W + \dim W^{\perp} - \dim(W \cap W^{\perp}) = k + (n - k) - 0 = n$, and $W + W^{\perp} = \mathbb{R}^n$ by @prop:subspace-dimension.

For the last claim, each $\mathbf{w}$ in $W$ is orthogonal to each vector of $W^{\perp}$, so $W \subseteq (W^{\perp})^{\perp}$. The second claim applied to $W^{\perp}$ gives $\dim (W^{\perp})^{\perp} = n - (n - k) = k = \dim W$. A subspace of $(W^{\perp})^{\perp}$ with the same dimension is all of it, by @prop:subspace-dimension.
:::

::: lean thm:complement
:::

The proof uses the dot product on $\mathbb{R}^n$ to turn $W^{\perp}$ into a null space. @cor:orth-complement-any of @sec:gram-schmidt proves the same three claims in each finite-dimensional inner product space, with an orthonormal basis in place of the matrix. In a space of infinite dimension the third claim can fail; A2 meets this.

With $W = C(A^{\mathsf T})$, the theorem says that $N(A)$ and $C(A^{\mathsf T})$ split $\mathbb{R}^n$, and that the row space is the complement of the null space: $C(A^{\mathsf T}) = N(A)^{\perp}$. Each $\mathbf{x}$ in $\mathbb{R}^n$ is $\mathbf{x}_r + \mathbf{x}_n$ with $\mathbf{x}_r$ in the row space and $\mathbf{x}_n$ in the null space, and $A\mathbf{x} = A\mathbf{x}_r$. In the same way $\mathbb{R}^m = C(A) \oplus N(A^{\mathsf T})$. This is the promise of Chapter 5, and the picture of @fig:four-subspaces now has right angles in it.

::: example ex:orth-complement-r4 (A complement in $\mathbb{R}^4$)
Let $W$ be the span of $\mathbf{w}_1 = (1, 1, 0, 0)$ and $\mathbf{w}_2 = (0, 1, 1, 1)$ in $\mathbb{R}^4$. Find a basis of $W^{\perp}$.

The vector $\mathbf{x}$ lies in $W^{\perp}$ when $x_1 + x_2 = 0$ and $x_2 + x_3 + x_4 = 0$. This is $A\mathbf{x} = \mathbf{0}$ with the rows $\mathbf{w}_1$ and $\mathbf{w}_2$. The matrix is already in echelon form, with pivots in columns 1 and 2 and free variables $x_3$ and $x_4$. The special solutions are
$$ \mathbf{s}_1 = (1, -1, 1, 0) \quad (x_3 = 1, x_4 = 0), \qquad \mathbf{s}_2 = (1, -1, 0, 1) \quad (x_3 = 0, x_4 = 1) . $$
So $\dim W^{\perp} = 2 = 4 - \dim W$, as @thm:complement says. Check: $\mathbf{s}_1 \cdot \mathbf{w}_1 = 0$, $\mathbf{s}_1 \cdot \mathbf{w}_2 = -1 + 1 = 0$, $\mathbf{s}_2 \cdot \mathbf{w}_1 = 0$ and $\mathbf{s}_2 \cdot \mathbf{w}_2 = -1 + 1 = 0$. The basis $\mathbf{s}_1, \mathbf{s}_2$ is not orthogonal, since $\mathbf{s}_1 \cdot \mathbf{s}_2 = 2$. The basis $\mathbf{s}_1$, $\mathbf{s}_2 - \mathbf{s}_1 = (0, 0, -1, 1)$ is orthogonal; @sec:gram-schmidt makes this step a method.
:::

::: pitfall pit:orth-perpendicular-planes
Two subspaces can be "perpendicular" in the everyday sense without being orthogonal complements, or even orthogonal. The plane $z = 0$ and the plane $x = 0$ of $\mathbb{R}^3$ meet at a right angle, but both contain $\mathbf{e}_2 = (0, 1, 0)$, which is not orthogonal to itself. The complement of the plane $z = 0$ is the line of the $z$-axis, and $2 + 1 = 3$. Two subspaces $U$ and $W$ of $\mathbb{R}^n$ with $U \subseteq W^{\perp}$ have $\dim U + \dim W \le n$, so two planes in $\mathbb{R}^3$ are never orthogonal.
:::

::: check chk:complements
1. Find $W^{\perp}$ for the plane $W$ spanned by $(1, 0, 1)$ and $(0, 1, 1)$ in $\mathbb{R}^3$.
2. A $3 \times 5$ matrix $A$ has rank 2. What are the dimensions of $C(A^{\mathsf T})^{\perp}$ and $C(A)^{\perp}$?
3. Is the line through $(1, 1, 1)$ the orthogonal complement of the line through $(1, -1, 0)$ in $\mathbb{R}^3$?
:::
