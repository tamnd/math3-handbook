---
title: Coordinates
---

A basis gives each vector a name made of numbers. By @prop:unique-combination each vector $\mathbf{x}$ is one combination of the basis vectors, so the weights of that combination identify $\mathbf{x}$. With these weights a computation in any space of dimension $n$ becomes a computation in $\mathbb{R}^n$, or in $\mathbb{F}^n$ over a field $\mathbb{F}$.

::: definition def:coordinates (Coordinate vector)
Let $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ be a basis of $V$, and let $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. The **coordinate vector** of $\mathbf{x}$ in the basis $\mathcal{B}$ is
$$ [\mathbf{x}]_{\mathcal{B}} = (c_1, \dots, c_n) . $$
The numbers $c_i$ are the coordinates of $\mathbf{x}$ in $\mathcal{B}$.
:::

The coordinates depend on the order of the basis: if we exchange $\mathbf{v}_1$ and $\mathbf{v}_2$, then $c_1$ and $c_2$ change places. In the standard basis of $\mathbb{R}^n$ the coordinates of $\mathbf{x}$ are its entries, $[\mathbf{x}]_{\mathcal{E}} = \mathbf{x}$, where $\mathcal{E} = (\mathbf{e}_1, \dots, \mathbf{e}_n)$. In $\mathcal{P}_n$ with the basis $1, x, \dots, x^n$, the coordinates of a polynomial are its coefficients.

## Coordinates in the plane

Take the basis $\mathbf{b}_1 = (2, 1)$, $\mathbf{b}_2 = (1, 2)$ of $\mathbb{R}^2$, and the vector $\mathbf{x} = (4, 5)$. Then $\mathbf{x} = \mathbf{b}_1 + 2\mathbf{b}_2$, so $[\mathbf{x}]_{\mathcal{B}} = (1, 2)$. @fig:basis-grid draws the lines where $c_1$ is an integer and the lines where $c_2$ is an integer. They make a grid of parallelograms, and the coordinates of $\mathbf{x}$ count the steps along the grid from $\mathbf{0}$ to $\mathbf{x}$.

::: figure fig:basis-grid {fig=a1-basis-grid width=0.9}
The grid of the basis $\mathbf{b}_1 = (2, 1)$, $\mathbf{b}_2 = (1, 2)$, over the grid of the standard basis. (a) The vector $\mathbf{x} = (4, 5)$ is one step along $\mathbf{b}_1$ and two steps along $\mathbf{b}_2$, so $[\mathbf{x}]_{\mathcal{B}} = (1, 2)$. (b) In the standard basis the same vector has the coordinates $(4, 5)$.
:::

To find the coordinates of a vector of $\mathbb{R}^n$ we solve a linear system. Let $B$ be the $n \times n$ matrix with the columns $\mathbf{b}_1, \dots, \mathbf{b}_n$. Then $c_1\mathbf{b}_1 + \dots + c_n\mathbf{b}_n = B\mathbf{c}$, so the coordinates are the solution of $B\mathbf{c} = \mathbf{x}$. The columns of $B$ are independent, so $B$ is invertible by @thm:invertible-elementary, and
$$ [\mathbf{x}]_{\mathcal{B}} = B^{-1}\mathbf{x} , \qquad \mathbf{x} = B\,[\mathbf{x}]_{\mathcal{B}} . $$ {#eq:coordinates-inverse}
For the basis of the figure,
$$ B^{-1}\mathbf{x} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}\begin{bmatrix} 4 \\ 5 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 3 \\ 6 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} . $$
In practice we solve $B\mathbf{c} = \mathbf{x}$ by elimination and do not compute $B^{-1}$. For two bases $\mathcal{B}$ and $\mathcal{C}$ of $\mathbb{R}^n$, with the matrices $B$ and $C$, @eq:coordinates-inverse gives $C[\mathbf{x}]_{\mathcal{C}} = B[\mathbf{x}]_{\mathcal{B}}$, so $[\mathbf{x}]_{\mathcal{C}} = C^{-1}B\,[\mathbf{x}]_{\mathcal{B}}$. Chapter 6 studies this change of basis.

## Coordinates are linear

The coordinates of a sum are the sums of the coordinates. This is the fact that lets us compute in $\mathbb{F}^n$ in place of $V$.

::: proposition prop:coordinates-linear (Coordinates respect the operations)
Let $\mathcal{B}$ be a basis of $V$. For all vectors $\mathbf{x}$, $\mathbf{y}$ of $V$ and each scalar $c$,
$$ [\mathbf{x} + \mathbf{y}]_{\mathcal{B}} = [\mathbf{x}]_{\mathcal{B}} + [\mathbf{y}]_{\mathcal{B}} , \qquad [c\mathbf{x}]_{\mathcal{B}} = c\,[\mathbf{x}]_{\mathcal{B}} . $$
Each list $(c_1, \dots, c_n)$ in $\mathbb{F}^n$ is the coordinate vector of exactly one vector of $V$.
:::

::: proof
Let $\mathbf{x} = \sum a_i\mathbf{v}_i$ and $\mathbf{y} = \sum b_i\mathbf{v}_i$. Then $\mathbf{x} + \mathbf{y} = \sum (a_i + b_i)\mathbf{v}_i$ and $c\mathbf{x} = \sum (ca_i)\mathbf{v}_i$ by the rules of a vector space. By @prop:unique-combination these are the combinations that give the coordinates, so the coordinates of $\mathbf{x} + \mathbf{y}$ are $a_i + b_i$ and those of $c\mathbf{x}$ are $ca_i$. The list $(c_1, \dots, c_n)$ is the coordinate vector of $\sum c_i\mathbf{v}_i$, and of no other vector, again by @prop:unique-combination.
:::

::: lean prop:coordinates-linear
:::

So $\mathbf{x} \mapsto [\mathbf{x}]_{\mathcal{B}}$ is a one-to-one match between $V$ and $\mathbb{F}^n$ that respects sums and multiples. A combination in $V$ goes to the same combination of the coordinate vectors, and $\mathbf{0}$ goes to $\mathbf{0}$. So vectors of $V$ are independent exactly when their coordinate vectors are, and a vector is in the span of others exactly when its coordinate vector is in the span of theirs. Each question of this chapter about a space of dimension $n$ becomes a question about $\mathbb{F}^n$, and elimination answers it. Chapter 6 calls such a match an isomorphism.

::: example ex:polynomials-by-coordinates (Polynomials by elimination)
Are $p_1 = 1 + 2x + x^2$, $p_2 = 2 + 5x + 3x^2$ and $p_3 = x + x^2$ a basis of $\mathcal{P}_2$? In the basis $1, x, x^2$ the coordinate vectors are $(1, 2, 1)$, $(2, 5, 3)$ and $(0, 1, 1)$. Put them as columns and reduce:
$$ \begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ 1 & 3 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix} . $$
The rank is 2, so the three polynomials are dependent and are not a basis. The third column of the reduced form gives the dependence $p_3 = -2p_1 + p_2$, and indeed $-2 - 4x - 2x^2 + 2 + 5x + 3x^2 = x + x^2$.
:::

## A second basis of polynomials

The monomials are not always the best basis of $\mathcal{P}_2$. Take three points $0$, $1$, $2$ and the polynomials
$$ L_0 = \tfrac{1}{2}(x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac{1}{2}x(x - 1) . $$
Each $L_j$ has the value 1 at the point $j$ and the value 0 at the other two points, as @fig:polynomial-basis shows. They are independent: if $a L_0 + b L_1 + c L_2 = 0$, then the values at $0$, $1$, $2$ give $a = 0$, $b = 0$, $c = 0$. So by @cor:n-vectors-basis they are a basis of $\mathcal{P}_2$, the Lagrange basis for these points.

::: figure fig:polynomial-basis {fig=a1-polynomial-basis width=0.95}
Two bases of $\mathcal{P}_2$. (a) The monomials $1$, $x$, $x^2$. (b) The Lagrange basis $L_0$, $L_1$, $L_2$ for the points $0$, $1$, $2$: each $L_j$ is 1 at the point $j$ and 0 at the other two points.
:::

The coordinates in the Lagrange basis are values. For $p$ in $\mathcal{P}_2$, the polynomial $p(0)L_0 + p(1)L_1 + p(2)L_2$ has the same values as $p$ at the three points. The difference of the two has degree at most 2 and three roots, so it is the zero polynomial. So
$$ [p]_{\mathcal{L}} = \bigl( p(0), p(1), p(2) \bigr) . $$
For $p = 1 + x + x^2$ the monomial coordinates are $(1, 1, 1)$ and the Lagrange coordinates are $(1, 3, 7)$. A question about values, such as "find the polynomial of degree at most 2 through three given points", has its answer at once in the Lagrange basis. A question about coefficients has its answer in the monomial basis. @exr:interpolation of Chapter 2 found such a parabola with a linear system. The Lagrange basis gives the answer with no system to solve.

The Lean library of this book defines $[\mathbf{x}]_{\mathcal{B}}$ for a Mathlib basis `b` through `b.repr`, the map that Mathlib attaches to each basis. It proves that the coordinates rebuild $\mathbf{x}$, that they are the only weights that do, and @prop:coordinates-linear.

::: lean def:coordinates
:::

::: check chk:coordinates
1. Find the coordinates of $(3, 3)$ in the basis $(2, 1)$, $(1, 2)$ of $\mathbb{R}^2$.
2. Find the coordinates of $x^2$ in the basis $1$, $1 + x$, $(1 + x)^2$ of $\mathcal{P}_2$.
3. What are the coordinates of $L_1$ in the monomial basis?
:::
