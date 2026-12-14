---
title: Arrows and lists
---

A ship leaves port and sails 3 kilometres east and 2 kilometres north. Draw the port at the origin of a grid with one square for each kilometre. The trip is the arrow from $(0, 0)$ to $(3, 2)$ in @fig:vectors-opening. Another ship leaves a point 4 kilometres east of the port and makes the same trip. Its arrow starts at $(4, 0)$ and ends at $(7, 2)$. It has another start, but the same length and the same direction, and the same two numbers describe it: 3 east, 2 north.

So a trip is fixed by two numbers, and an arrow is a picture of those numbers. We write them as a column:

$$ \mathbf{v} = \begin{bmatrix} 3 \\ 2 \end{bmatrix}. $$

The column is the object we compute with. The arrow is the object we look at. The rest of this chapter goes back and forth between them.

::: definition def:vector (Vector)
Let $n$ be a positive integer. A **vector** with $n$ entries is a list of $n$ real numbers $v_1, \dots, v_n$, written as a column. The number $v_i$ is the entry $i$ of the vector. Two vectors with $n$ entries are equal when their entries are equal in each place. The set of all vectors with $n$ entries is $\mathbb{R}^n$.
:::

In the Lean library of this book a vector with $n$ entries is a function from the $n$ places $0, 1, \dots, n - 1$ to the real numbers. Lean counts the places from 0, and the book counts them from 1.

::: lean def:vector
:::

In this chapter vectors are bold letters, $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$, and numbers are plain letters. In running text we save space and write the column $\mathbf{v}$ above as $\mathbf{v} = (3, 2)$. The round brackets still mean a column.

## The two views

For $n = 2$ the vector $\mathbf{v} = (v_1, v_2)$ has a picture: the arrow from the origin to the point with coordinates $(v_1, v_2)$. The first entry says how far the arrow goes along the $x$ axis, and the second how far along the $y$ axis. Each point of the plane is the tip of exactly one such arrow, so the vectors of $\mathbb{R}^2$ and the points of the plane match one to one. For $n = 3$ the same holds in space with three axes, and @fig:arrow-in-space in @sec:dot-length-angle shows the arrow of $(1, 2, 2)$.

An arrow may also start at a point other than the origin. The arrow from $P = (p_1, p_2)$ to $Q = (q_1, q_2)$ goes $q_1 - p_1$ along the $x$ axis and $q_2 - p_2$ along the $y$ axis, so it is a picture of the vector $(q_1 - p_1, q_2 - p_2)$. Two arrows with the same length and the same direction give the same two differences, so they are pictures of the same vector. This is why the grey arrows of @fig:vectors-opening all show $\mathbf{v}$.

::: example ex:arrow-between-points (An arrow between two points)
The arrow from $P = (1, 2)$ to $Q = (4, 4)$ goes $4 - 1 = 3$ east and $4 - 2 = 2$ north. It shows the vector $(3, 2)$, the same vector as the arrow from the origin to $(3, 2)$. The arrow from $Q$ back to $P$ shows $(-3, -2)$, a different vector: it has the same length but the opposite direction.
:::

::: example ex:vectors-in-space (Vectors with three entries)
The vector $\mathbf{a} = (1, 2, 2)$ in $\mathbb{R}^3$ is the arrow from the origin to the point that is 1 unit along the $x$ axis, 2 along the $y$ axis and 2 up. The vectors $(1, 2, 2)$ and $(2, 1, 2)$ have the same entries in another order, and they are not equal: their arrows point to different points.
:::

The vectors $(3, 2)$ and $(3, 2, 0)$ are not equal either, and they are not compared at all: the first lies in $\mathbb{R}^2$ and the second in $\mathbb{R}^3$. A vector always comes with its number of entries. In the same way the table row "apples 4, bread 1" is not a vector until we fix which entry is which. The list $(4, 1)$ with the rule "entry 1 counts apples, entry 2 counts bread" is a vector. @sec:r-n uses such vectors for data.

::: pitfall
A point and a vector are not the same thing, although each vector of $\mathbb{R}^2$ matches one point. The point $(3, 2)$ is a place; the vector $(3, 2)$ is a move, and it can start anywhere. When you draw a vector away from the origin, check that its tip minus its tail gives its entries.
:::

::: pitfall
The order of the entries matters. $(2, 1)$ is 2 east and 1 north; $(1, 2)$ is 1 east and 2 north. Read the entries of a column from top to bottom, and match them with the axes in the order $x$, $y$, $z$.
:::

::: check chk:arrows-and-lists
1. Which vector does the arrow from $(2, -1)$ to $(5, 3)$ show?
2. An arrow shows the vector $(4, -2)$ and starts at $(1, 1)$. Where does it end?
3. Are the vectors $(0, 0)$ and $(0, 0, 0)$ equal?
:::
