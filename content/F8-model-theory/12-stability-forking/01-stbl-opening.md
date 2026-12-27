---
title: A staircase that never appears
---

In this chapter $T$ is a [[complete-theory|complete theory]] with infinite models, in a language $\mathcal{L}$. The letters $x, y, z$ stand for tuples of variables, and $a, b, c$ for tuples of elements. We do not mark this in the notation. In a formula $\varphi(x, y)$ the tuple $x$ stands for an object and the tuple $y$ for a parameter. So $\varphi(x, b)$ defines one set for each $b$.

Let $\mathfrak{M}$ be a structure. A *staircase of length* $n$ for $\varphi(x, y)$ in $\mathfrak{M}$ consists of tuples $a_1, \dots, a_n$ and $b_1, \dots, b_n$ in $\mathfrak{M}$ such that for all $i, j$ from $1$ to $n$
$$ \mathfrak{M} \models \varphi(a_i, b_j) \quad \text{if and only if} \quad i < j . $$
The table of $\varphi$ on these tuples has ones above the diagonal, and zeros on the diagonal and below it. If there is a staircase of length $n$, there is one of each smaller length: leave out the last tuples.

::: example ex:stbl-first-staircases (Order, equality and vectors)
In $(\mathbb{Z}, <)$ the formula $x < y$ has staircases of each length. Take $a_i = b_i = i$.

Let $E$ be an equivalence relation and let $\varphi(x, y)$ say that $x$ is in relation $E$ to $y$. Two classes give a staircase of length $2$: put $a_1$ and $b_2$ into one class and $b_1$ and $a_2$ into the other one. No staircase has length $3$. There $a_1 \mathrel{E} b_2$, $a_1 \mathrel{E} b_3$ and $a_2 \mathrel{E} b_3$ would hold. So $a_2$ and $b_2$ lie in the class of $a_1$, and $a_2 \mathrel{E} b_2$ holds too. The table has a $0$ in this place.

This covers equality. It also covers vectors. Fix a vector $c$ in a vector space and let $\varphi(x, y)$ say that $x - y$ is a multiple of $c$. This is an equivalence relation, whose classes are the cosets of the line through $c$. So the longest staircase has length $2$ if the space has two such cosets.
:::

For points and lines the bound is $3$. Write the line as $x_2 = y_1 x_1 + y_2$, with the point $(x_1, x_2)$ and the parameter $(y_1, y_2)$. Suppose that there is a staircase of length $4$. The points $a_1$ and $a_2$ both lie on the lines $b_3$ and $b_4$. They are different points, since $a_1$ lies on $b_2$ and $a_2$ does not. Two different points lie on at most one line, so $b_3 = b_4$. But $a_3$ lies on $b_4$ and not on $b_3$. This is a contradiction.

This argument uses a fact on lines. The next one works for each equation. It counts the [[rank-of-matrix|rank]] of a matrix.

::: proposition prop:stbl-polynomial (Staircases of an equation)
Let $K$ be a field, and let $g_1, \dots, g_N$ and $h_1, \dots, h_N$ be functions from sets $X$ and $Y$ to $K$. Then a staircase for the relation
$$ g_1(x) h_1(y) + \dots + g_N(x) h_N(y) = 0 $$
between $X$ and $Y$ has length at most $N$.
:::

::: proof
Let $f(x, y)$ be the sum on the left, and let $a_1, \dots, a_n$ and $b_1, \dots, b_n$ be a staircase. Consider the $n \times n$ matrix $F$ with the entries $f(a_i, b_j)$. Its entries above the diagonal are $0$, and its entries on the diagonal are not $0$. So $F$ is lower triangular, and its determinant is the product of the diagonal entries, which is not $0$ (@prop:triangular-det). So the $n$ columns of $F$ are independent.

Let $v_k$ be the column with the entries $g_k(a_1), \dots, g_k(a_n)$. The column of $F$ with the number $j$ is $h_1(b_j) v_1 + \dots + h_N(b_j) v_N$. So all columns of $F$ lie in the space that $v_1, \dots, v_N$ span. The dimension of this space is at most $N$. So $n \leq N$.
:::

Each polynomial $f(x, y)$ over $K$ has this form: collect the terms with the same monomial in $x$. So $N$ can be the number of the monomials in $x$ that occur in $f$. For the line $x_2 - y_1 x_1 - y_2 = 0$ these are $x_2$, $x_1$ and $1$. The proposition gives the bound $3$, and @exr:stbl-half-graph asks for a staircase that reaches it.

::: example ex:stbl-circles (Points and circles)
The circle with the center $(y_1, y_2)$ and the square of the radius $y_3$ has the equation
$$ (x_1^2 + x_2^2) - 2 y_1 x_1 - 2 y_2 x_2 + (y_1^2 + y_2^2 - y_3) = 0 . $$
Here $N = 4$ with the functions $x_1^2 + x_2^2$, $x_1$, $x_2$ and $1$ of the point. So a table of points and circles has no staircase of length $5$. Over $\mathbb{R}$ there is one of length $4$. Take three points that are not on one line. Then take circles through none, one, two and all three of them, with a fourth point on none of the four circles.
:::

An equation $g(x) = h(y)$ is the case $N = 2$, with $g(x) \cdot 1 - 1 \cdot h(y) = 0$. So it has no staircase of length $3$. For $E$ on $X$ let $g = h$ be the map from an element to its class, and you have the bound of the first example again.

A bound for equations is not yet a bound for all formulas, since a formula can also use "or", "not" and quantifiers. Quantifiers can do harm. In the field $\mathbb{R}$ the formula
$$ \exists z \, (z \neq 0 \wedge x + z^2 = y) $$
says $x < y$, so it has staircases of each length. No order is in the language of fields, and still one appears. In the field $\mathbb{C}$ the same formula says only $x \neq y$. @cor:stbl-first-stable shows that in $\mathbb{C}$ no formula at all has staircases of each length.

::: pitfall pit:stbl-both-directions
A staircase asks for zeros as well as for ones. The formula $x = x$ is true for all pairs, so its table has a $1$ everywhere, and it has no staircase of length $1$: the entry for $i = j = 1$ must be $0$. A large table full of ones is no sign of an order.
:::

::: check chk:stbl-opening

1. Find the longest staircases for the formula $x \neq y$ in an infinite set.
2. Let $K$ be a field and let $\varphi(x, y)$ be $x_1 y_1 + x_2 y_2 = 1$. Which bound does @prop:stbl-polynomial give?
3. In a graph let $\varphi(x, y)$ say that there is an edge between $x$ and $y$. Describe a staircase of length $3$ as a graph on six vertices.
:::
