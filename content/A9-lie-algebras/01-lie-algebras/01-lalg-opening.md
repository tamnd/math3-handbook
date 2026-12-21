---
title: Products that are not associative
---

Most products in algebra are associative. The product of this volume is not, and this section shows it in two places where the reader has met it already: the cross product of A1 and the products $XY - YX$ of square matrices.

## The cross product

The cross product of @def:cross-product takes two vectors of $\mathbb{R}^3$ to a third. By @prop:cross-rules it is bilinear and anticommutative: $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$, and in particular $\mathbf{u} \times \mathbf{u} = \mathbf{0}$. On the standard basis it gives
$$ \mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3, \qquad \mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1, \qquad \mathbf{e}_3 \times \mathbf{e}_1 = \mathbf{e}_2 . $$ {#eq:lalg-cross-basis}

It is not associative. On one side $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = \mathbf{e}_1 \times \mathbf{e}_3 = -\mathbf{e}_2$. On the other side $(\mathbf{e}_1 \times \mathbf{e}_1) \times \mathbf{e}_2 = \mathbf{0} \times \mathbf{e}_2 = \mathbf{0}$. So the place of the brackets matters, and no rule of the form $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \times \mathbf{v}) \times \mathbf{w}$ can hold.

A weaker rule holds in its place. A1 proves the rule $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \cdot \mathbf{w})\mathbf{v} - (\mathbf{u} \cdot \mathbf{v})\mathbf{w}$ in @exr:double-cross. Write it three times, with the letters moved in a cycle:
$$ \begin{aligned} \mathbf{u} \times (\mathbf{v} \times \mathbf{w}) &= (\mathbf{u} \cdot \mathbf{w})\mathbf{v} - (\mathbf{u} \cdot \mathbf{v})\mathbf{w}, \\ \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) &= (\mathbf{v} \cdot \mathbf{u})\mathbf{w} - (\mathbf{v} \cdot \mathbf{w})\mathbf{u}, \\ \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) &= (\mathbf{w} \cdot \mathbf{v})\mathbf{u} - (\mathbf{w} \cdot \mathbf{u})\mathbf{v}. \end{aligned} $$
The six terms on the right cancel in pairs, since the dot product is symmetric. So
$$ \mathbf{u} \times (\mathbf{v} \times \mathbf{w}) + \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) = \mathbf{0} . $$ {#eq:lalg-cross-jacobi}

This is the Jacobi identity. With anticommutativity it says that $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \times \mathbf{v}) \times \mathbf{w} + \mathbf{v} \times (\mathbf{u} \times \mathbf{w})$. In words, the map $\mathbf{w} \mapsto \mathbf{u} \times \mathbf{w}$ obeys a product rule for the cross product, as a derivative obeys it for the product of functions.

## The commutator of two matrices

For two $n \times n$ matrices $X$ and $Y$ over a field, put $[X, Y] = XY - YX$. This product is bilinear, since the matrix product is bilinear. It gives $[X, X] = XX - XX = 0$, and so $[Y, X] = -[X, Y]$. The Jacobi identity also holds. Expand the three terms:
$$ \begin{aligned} [X, [Y, Z]] &= XYZ - XZY - YZX + ZYX, \\ [Y, [Z, X]] &= YZX - YXZ - ZXY + XZY, \\ [Z, [X, Y]] &= ZXY - ZYX - XYZ + YXZ. \end{aligned} $$
Each of the six words in $X$, $Y$ and $Z$ appears once with a plus sign and once with a minus sign, so the sum is $0$.

This product is not associative either. Take the $2 \times 2$ matrices
$$ e = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \qquad h = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} . $$ {#eq:lalg-efh}
Then $[e, f] = h$ and $[e, h] = eh - he = -e - e = -2e$. So $[e, [e, f]] = [e, h] = -2e$, while $[[e, e], f] = [0, f] = 0$. The three matrices $e$, $h$, $f$ come back in Section 1.3. They span the matrices of trace $0$, and the bracket of two such matrices has trace $0$ again.

## Small rotations

Let $L_1$, $L_2$, $L_3$ be the matrices
$$ L_1 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}, \qquad L_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \qquad L_3 = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$ {#eq:lalg-l-matrices}
On the plane of the second and third coordinates, $L_1$ acts as the matrix $J$ of @ex:dyn-exp-examples, and it kills $\mathbf{e}_1$. So the matrix exponential (@def:matrix-exponential) $e^{tL_1}$ is the rotation by the angle $t$ about the $x$ axis. In the same way $e^{tL_2}$ and $e^{tL_3}$ are the rotations by $t$ about the $y$ and $z$ axes.

A direct product of the matrices gives $L_1 L_2 = E_{21}$ and $L_2 L_1 = E_{12}$, where $E_{ij}$ is the matrix unit with $1$ in place $(i, j)$. So
$$ [L_1, L_2] = E_{21} - E_{12} = L_3 , $$
and in the same way $[L_2, L_3] = L_1$ and $[L_3, L_1] = L_2$. These are the rules @eq:lalg-cross-basis of the cross product, with $L_i$ in the place of $\mathbf{e}_i$.

Now compare the two orders of two small rotations. The series of $e^{tX}$ starts with $I + tX + \tfrac12 t^2 X^2$. Multiply two such series and keep the terms up to $t^2$:
$$ e^{tX} e^{tY} = I + t(X + Y) + t^2 \left( \tfrac12 X^2 + XY + \tfrac12 Y^2 \right) + t^3 (\dots) . $$
The product $e^{tY} e^{tX}$ has the same terms with $YX$ in the place of $XY$. So the difference of the two products is $t^2 [X, Y]$ plus terms of order $t^3$. For $X = L_1$ and $Y = L_2$ the difference is $t^2 L_3$ to this order, the first step of a rotation about the $z$ axis. This is what @fig:lalg-opening shows. Section 1.8 makes the terms of order $t^3$ precise, with the group commutator of @prop:lalg-group-commutator.

## The question of this volume

Three products have now shown the same two rules: they are bilinear with $[x, x] = 0$, and they satisfy the Jacobi identity. Section 1.2 takes these rules as the definition of a Lie algebra. Every space of matrices that is closed under $XY - YX$ is then a Lie algebra, and so is $\mathbb{R}^3$ with the cross product. Which spaces of matrices are closed under the bracket? Which of them cannot be cut into smaller ones, and how do the others break up? Chapter 9 answers the second question over $\mathbb{C}$. It lists the simple Lie algebras of finite dimension, and the classical algebras of Section 1.3 fill four of its infinite families.

::: check chk:lalg-opening
1. Compute $\mathbf{e}_2 \times (\mathbf{e}_2 \times \mathbf{e}_3)$ and $(\mathbf{e}_2 \times \mathbf{e}_2) \times \mathbf{e}_3$.
2. For the matrices of @eq:lalg-efh, compute $[h, f]$.
3. Is the product $XY + YX$ of two square matrices anticommutative?
:::
