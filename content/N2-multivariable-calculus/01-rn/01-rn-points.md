---
title: Points and vectors
---

As in A1, $\mathbb{R}^n$ is the set of the lists $\mathbf{x} = (x_1, x_2, \dots, x_n)$ of $n$ real numbers, and $x_i$ is the coordinate $i$ of $\mathbf{x}$. For $n = 1$ this is the line of N1, for $n = 2$ the plane and for $n = 3$ space. We write the elements of $\mathbb{R}^n$ in bold, and a single number in plain type, as A1 does.

An element of $\mathbb{R}^n$ has two readings. As a point it is a place: the place of the drone, or a state of a machine given by $n$ measurements. As a vector it is a displacement: the arrow from the origin to that place, or from one place to another. The algebra is the same for both. We add two lists entry by entry and multiply a list by a number entry by entry (@def:sum-and-multiple):
$$ \mathbf{x} + \mathbf{y} = (x_1 + y_1, \dots, x_n + y_n) , \qquad c\mathbf{x} = (c x_1, \dots, c x_n) . $$
The difference $\mathbf{y} - \mathbf{x}$ is the vector that leads from the point $\mathbf{x}$ to the point $\mathbf{y}$, since $\mathbf{x} + (\mathbf{y} - \mathbf{x}) = \mathbf{y}$. The midpoint of $\mathbf{x}$ and $\mathbf{y}$ is $\tfrac12(\mathbf{x} + \mathbf{y})$, and the points $\mathbf{x} + t(\mathbf{y} - \mathbf{x})$ for $0 \le t \le 1$ form the segment from $\mathbf{x}$ to $\mathbf{y}$.

The vectors $\mathbf{e}_1 = (1, 0, \dots, 0)$, $\mathbf{e}_2 = (0, 1, 0, \dots, 0)$, up to $\mathbf{e}_n = (0, \dots, 0, 1)$ form the standard basis of $\mathbb{R}^n$. Each $\mathbf{x}$ is the combination
$$ \mathbf{x} = x_1\mathbf{e}_1 + x_2\mathbf{e}_2 + \dots + x_n\mathbf{e}_n , $$ {#eq:rn-standard-basis}
with the coordinates as weights. @fig:rn-vectors-r3 shows this for a point of $\mathbb{R}^3$: three steps along the axes lead to the point. In $\mathbb{R}^2$ and $\mathbb{R}^3$ we often write $(x, y)$ and $(x, y, z)$ in place of $(x_1, x_2)$ and $(x_1, x_2, x_3)$.

::: figure fig:rn-vectors-r3 {fig=n2-vectors-r3 width=0.75}
The point $\mathbf{p} = (2, 3, 2)$ of $\mathbb{R}^3$, reached from the origin by the steps $2\mathbf{e}_1$, $3\mathbf{e}_2$ and $2\mathbf{e}_3$ along the edges of a box. The arrow from $\mathbf{p}$ to the point $\mathbf{q} = (1, 1, 3)$ is the vector $\mathbf{q} - \mathbf{p} = (-1, -2, 1)$.
:::

## Functions of several variables

The objects of this volume are functions whose input is a point of a subset $D$ of $\mathbb{R}^n$. If the output is a number, we write $f \colon D \to \mathbb{R}$ and call $f$ a [scalar function]{.idx}. If the output is a point of $\mathbb{R}^m$, we write $\mathbf{f} \colon D \to \mathbb{R}^m$, and the coordinates of $\mathbf{f}(\mathbf{x})$ give $m$ scalar functions, the [components]{.idx} of $\mathbf{f}$:
$$ \mathbf{f}(\mathbf{x}) = \big(f_1(\mathbf{x}), \dots, f_m(\mathbf{x})\big) . $$

::: example ex:rn-functions (Functions of several variables)
1. $f(x, y) = x^2 + y^2$ is a scalar function on $\mathbb{R}^2$. It gives the squared distance of $(x, y)$ from the origin.
2. $f(x, y, z) = xyz$ is the volume of a box with the edges $x$, $y$ and $z$, for positive $x$, $y$ and $z$.
3. $\mathbf{f}(x, y) = (x + y, x - y, xy)$ maps $\mathbb{R}^2$ to $\mathbb{R}^3$, with the components $x + y$, $x - y$ and $xy$.
4. The coordinate functions $\pi_i(\mathbf{x}) = x_i$ map $\mathbb{R}^n$ to $\mathbb{R}$. Each one is linear, and $\pi_i(\mathbf{x}) = \mathbf{e}_i \cdot \mathbf{x}$.
5. A map $\mathbf{x} \mapsto A\mathbf{x}$ with an $m \times n$ matrix $A$ maps $\mathbb{R}^n$ to $\mathbb{R}^m$. Its components are the dot products of the rows of $A$ with $\mathbf{x}$.
:::

A scalar function of two variables has a graph $\{(x, y, f(x, y))\}$ in $\mathbb{R}^3$, which is a surface over the domain. For three or more variables the graph lies in $\mathbb{R}^4$ or higher, and we can no longer draw it. We then draw [level sets]{.idx} $\{\mathbf{x} : f(\mathbf{x}) = c\}$ in place of the graph, as a map draws contour lines in place of the mountains. Chapter 2 draws both.

A function of a point is not the same as a list of functions of one variable each. The function $f(x, y) = xy$ is not a sum $g(x) + h(y)$, and its value at $(x, y)$ depends on both coordinates together. Much of this volume is about what changes when the variables move together: in Chapter 2 a limit along each line through a point can exist while the limit at the point does not.

::: check chk:rn-points
1. Find the vector from $(1, 0, 2, -1)$ to $(3, 1, 0, 1)$ in $\mathbb{R}^4$, and the midpoint of the two points.
2. Write $(4, -1, 2)$ as a combination of $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$.
3. Give the components of $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$, and compute $\mathbf{f}(1, 2)$.
:::
