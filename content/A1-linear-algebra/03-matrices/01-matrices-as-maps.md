---
title: Matrices as maps of R^n
---

In Chapter 2 a matrix held the coefficients of a system. Here we give the matrix its own name and its own life.

::: definition def:matrix (Matrix)
Let $m$ and $n$ be positive integers. An $m \times n$ **matrix** is a table of $mn$ real numbers with $m$ rows and $n$ columns. The number in row $i$ and column $j$ of a matrix $A$ is the entry $a_{ij}$, and we write $A = [a_{ij}]$. Two matrices are equal when they have the same size and the same entry in each place. The set of all $m \times n$ matrices is $\mathbb{R}^{m \times n}$.
:::

In Lean an $m \times n$ matrix is a function of a row place and a column place, with Mathlib's type `Matrix`:

::: lean def:matrix
:::

An $n \times n$ matrix is a [square matrix]{.idx}. Column $j$ of an $m \times n$ matrix is a vector $\mathbf{a}_j$ in $\mathbb{R}^m$, and row $i$ is a list of $n$ numbers. Matrices of the same size add entry by entry, and a number multiplies each entry, as for vectors. The $m \times n$ matrix with all entries 0 is the [zero matrix]{.idx} $0$.

## A matrix moves vectors

The [[matrix-vector-product|matrix-vector product]] of Chapter 2 is the combination of the columns with the entries of $\mathbf{x}$ as weights:

$$ A\mathbf{x} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \dots + x_n \mathbf{a}_n . $$

So an $m \times n$ matrix $A$ takes each vector $\mathbf{x}$ in $\mathbb{R}^n$ to a vector $A\mathbf{x}$ in $\mathbb{R}^m$. We call $\mathbf{x} \mapsto A\mathbf{x}$ the [map of a matrix]{.idx}, and we say that $A$ acts on $\mathbb{R}^n$. Take $\mathbf{x} = \mathbf{e}_j$, the standard unit vector with entry 1 in place $j$. All weights are 0 except the weight of $\mathbf{a}_j$, so

$$ A\mathbf{e}_j = \mathbf{a}_j . $$ {#eq:columns-images}

Column $j$ of $A$ is the place where $A$ sends $\mathbf{e}_j$. This one fact lets you read a matrix as a picture and write a picture as a matrix. @fig:columns-image shows this for a $2 \times 2$ matrix.

::: figure fig:columns-image {fig=a1-columns-image width=0.95}
The columns of $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ are the images of $\mathbf{e}_1$ and $\mathbf{e}_2$. (a) The vector $\mathbf{x} = (1, 2)$ is $\mathbf{e}_1 + 2\mathbf{e}_2$ on the square grid. (b) Its image $A\mathbf{x} = (5, 5)$ is $\mathbf{a}_1 + 2\mathbf{a}_2$ on the grid that the columns span.
:::

::: example ex:columns-image (A point and its image)
Let $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ and $\mathbf{x} = (1, 2)$. Then $\mathbf{x} = 1\mathbf{e}_1 + 2\mathbf{e}_2$, and
$$ A\mathbf{x} = 1 \begin{bmatrix} 3 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix}. $$
The vector $\mathbf{x}$ is one step along $\mathbf{e}_1$ and two steps along $\mathbf{e}_2$. Its image is one step along $\mathbf{a}_1$ and two steps along $\mathbf{a}_2$, as in @fig:columns-image. The map keeps the weights and changes the arrows.
:::

The map of a matrix keeps sums and multiples: $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y}$ and $A(c\mathbf{x}) = cA\mathbf{x}$, by @prop:mulvec-linear. This has three consequences that you can see in @fig:matrices-opening. The origin stays where it is, because $A\mathbf{0} = \mathbf{0}$. A line $\mathbf{p} + t\mathbf{d}$ goes to the set of points $A\mathbf{p} + tA\mathbf{d}$, which is a line or, if $A\mathbf{d} = \mathbf{0}$, one point. Points that are evenly spaced on a line, as $\mathbf{p}$, $\mathbf{p} + \mathbf{d}$, $\mathbf{p} + 2\mathbf{d}$, stay evenly spaced. So a square grid goes to a grid of parallelograms, or it collapses.

## A gallery of maps of the plane

Each map of the plane in the list below keeps sums and multiples. By @eq:columns-images, its matrix has the image of $\mathbf{e}_1$ as its first column and the image of $\mathbf{e}_2$ as its second column. @fig:map-gallery shows each map acting on a house.

1. The [rotation]{.idx} by the angle $\theta$ turns $\mathbf{e}_1$ to $(\cos\theta, \sin\theta)$ and $\mathbf{e}_2$ to $(-\sin\theta, \cos\theta)$.
2. The [reflection]{.idx} in the line $y = x$ exchanges $\mathbf{e}_1$ and $\mathbf{e}_2$.
3. The [shear]{.idx} keeps $\mathbf{e}_1$ and moves $\mathbf{e}_2$ to $(1, 1)$. Points slide to the right, and the slide is in proportion to their height.
4. The stretch by 2 along the $x$ axis doubles $\mathbf{e}_1$ and keeps $\mathbf{e}_2$.
5. The [projection]{.idx} onto the $x$ axis keeps $\mathbf{e}_1$ and sends $\mathbf{e}_2$ to $\mathbf{0}$.

$$ R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}. $$

::: figure fig:map-gallery {fig=a1-map-gallery width=1.0}
Five maps of the plane act on a house, drawn in grey before and in colour after. (a) The rotation by $90^\circ$. (b) The reflection in the line $y = x$. (c) The shear. (d) The stretch by 2 along the $x$ axis. (e) The projection onto the $x$ axis, which flattens the house onto a segment.
:::

::: example ex:rotation-matrix (The rotation by 90 degrees)
For $\theta = 90^\circ$, $\cos\theta = 0$ and $\sin\theta = 1$, so
$$ R_{90} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad R_{90}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} -y \\ x \end{bmatrix}. $$
The point $(2, 1)$ goes to $(-1, 2)$. The dot product $(2, 1) \cdot (-1, 2) = 0$, so the image is at a right angle to the point, and both have length $\sqrt5$.
:::

The projection loses information: the points $(3, 0)$ and $(3, 5)$ have the same image $(3, 0)$. The other four maps lose nothing, and @sec:inverses shows how to undo them.

::: remark rem:every-linear-map
The list could go on. Take any map $T$ of $\mathbb{R}^n$ to $\mathbb{R}^m$ with $T(\mathbf{x} + \mathbf{y}) = T\mathbf{x} + T\mathbf{y}$ and $T(c\mathbf{x}) = cT\mathbf{x}$. Let $A$ be the matrix with the columns $T\mathbf{e}_1, \dots, T\mathbf{e}_n$. Then $T\mathbf{x} = T(x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n) = x_1 T\mathbf{e}_1 + \dots + x_n T\mathbf{e}_n = A\mathbf{x}$. So each such map is the map of exactly one matrix. Chapter 6 calls these maps linear maps and builds on this fact.
:::

::: pitfall
A move of every point by the same vector $\mathbf{b} \neq \mathbf{0}$, $\mathbf{x} \mapsto \mathbf{x} + \mathbf{b}$, is not the map of a matrix. It moves the origin, and the map of a matrix never does. Computer graphics adds a third coordinate equal to 1 to make such moves into matrices, the idea of @exr:translation-trick.
:::

::: check chk:matrices-as-maps
1. Write the $2 \times 3$ matrix $A$ with $a_{ij} = i + j$, and compute $A(1, 0, -1)$.
2. Find the matrix of the map of the plane that sends $\mathbf{e}_1$ to $(1, 2)$ and $\mathbf{e}_2$ to $(0, -1)$.
3. Find the matrix of the reflection in the $x$ axis, and the image of $(3, 4)$.
:::
