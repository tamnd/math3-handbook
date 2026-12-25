---
title: Projective n-space
---

## Points as lines

The lines through $0$ of Section 1 make sense in every dimension and over every field.

::: definition def:pvar-space (Projective space)
The **projective n-space** $\mathbb{P}^n$ over $k$ is the set of the one-dimensional subspaces of $k^{n + 1}$. For $a = (a_0, \dots, a_n) \ne 0$ in $k^{n + 1}$ we write $[a]$ or $[a_0 : \dots : a_n]$ for the line spanned by $a$. The numbers $a_0, \dots, a_n$ are homogeneous coordinates of the point $[a]$.
:::

::: lean def:pvar-space
:::

So a point has many coordinate vectors. By definition
$$ [a] = [b] \iff b = \lambda a \text{ for some } \lambda \in k, \ \lambda \ne 0 , $$
and $[0 : \dots : 0]$ is not a point. In $\mathbb{P}^2$ over $\mathbb{C}$ we have $[2 : 4 : 1] = [4 : 8 : 2] = [1 : 2 : \tfrac12]$. Single coordinates have no meaning, but their ratios do, and so does the statement $a_i = 0$. The space $\mathbb{P}^0$ is one point. We write $\mathbb{P}^n(K)$ for the same set over another field $K$, for example $\mathbb{R}$ or a finite field $\mathbb{F}_q$. For $n = 1$, $2$ and $3$ we often write $[s : t]$, $[x : y : z]$ and $[x : y : z : w]$.

## The standard affine pieces

Fix an index $i$. If $a_i \ne 0$, divide by it. The point $[a]$ then has exactly one coordinate vector with $1$ at the place $i$, and the other $n$ entries are free.

::: definition def:pvar-piece (Standard affine piece)
For $i = 0, \dots, n$ the **standard affine piece** $U_i$ is the set of the points $[a] \in \mathbb{P}^n$ with $a_i \ne 0$. The map
$$ \varphi_i : U_i \to \mathbb{A}^n , \qquad [a_0 : \dots : a_n] \longmapsto \left( \frac{a_0}{a_i}, \dots, \frac{a_{i - 1}}{a_i}, \frac{a_{i + 1}}{a_i}, \dots, \frac{a_n}{a_i} \right) , $$
is a bijection. Its inverse puts the number $1$ at the place $i$.
:::

::: lean def:pvar-piece
:::

Each point has some nonzero coordinate, so $\mathbb{P}^n = U_0 \cup \dots \cup U_n$. What does one piece miss? The points with $a_i = 0$. They are the lines through $0$ in a space of dimension $n$, so they form a copy of $\mathbb{P}^{n - 1}$. Unless we say something else, we identify $\mathbb{A}^n$ with $U_0$ by
$$ (a_1, \dots, a_n) \longleftrightarrow [1 : a_1 : \dots : a_n] , $$ {#eq:pvar-embedding}
and we call $H_\infty = \{ x_0 = 0 \}$ the *hyperplane at infinity*. Then
$$ \mathbb{P}^n = \mathbb{A}^n \sqcup H_\infty = \mathbb{A}^n \sqcup \mathbb{A}^{n - 1} \sqcup \dots \sqcup \mathbb{A}^0 . $$ {#eq:pvar-cells}
In the plane with the letters $x, y, z$ we follow the pictures of Section 1 instead: $(x, y)$ is $[x : y : 1]$, and $z = 0$ is the line at infinity. Which coordinate we put at infinity is a choice, and @fig:pvar-pieces shows what it does to one curve.

::: figure fig:pvar-pieces {fig=g7-pvar-pieces width=0.98}
The curve $x^2 = yz$ in the three standard affine pieces of the plane. (a) For $z = 1$ it is the parabola $y = x^2$. (b) For $y = 1$ it is the parabola $z = x^2$. (c) For $x = 1$ it is the hyperbola $yz = 1$. The points $P = [1 : 1 : 1]$ and $Q = [2 : 4 : 1]$ appear in all three pictures.
:::

::: example ex:pvar-pieces (One curve in three pieces)
The equation $x^2 = yz$ does not change its truth when we multiply $x$, $y$ and $z$ by $\lambda$, since both sides get the factor $\lambda^2$. So it defines a set of points of $\mathbb{P}^2$. Now let $k = \mathbb{C}$. The point $Q = [2 : 4 : 1]$ lies on the curve. In the piece $z \ne 0$ it is $(x, y) = (2, 4)$. In the piece $y \ne 0$ we divide by $4$, and $Q$ is $(x, z) = (\tfrac12, \tfrac14)$. In the piece $x \ne 0$ it is $(y, z) = (2, \tfrac12)$. The first piece misses the point $[0 : 1 : 0]$ of the curve, which is the origin of the second picture. The third piece misses $[0 : 1 : 0]$ and $[0 : 0 : 1]$.
:::

## Linear subspaces

For a subspace $W$ of $k^{n + 1}$ of dimension $r + 1$, the points of $\mathbb{P}^n$ that lie in $W$ form a *linear subspace* of $\mathbb{P}^n$ of dimension $r$. We write $\mathbb{P}(W)$ for it. It is a copy of $\mathbb{P}^r$: a basis of $W$ gives homogeneous coordinates. For $r = 0, 1, 2$ it is a point, a line and a plane, and for $r = n - 1$ a hyperplane, the zero set of one nonzero linear form. The empty set is $\mathbb{P}(0)$, of dimension $-1$. Two different points $[a]$ and $[b]$ lie on exactly one line, the line $\mathbb{P}(\operatorname{span}(a, b))$. Its points are $[sa + tb]$ with $(s, t) \ne (0, 0)$.

::: proposition prop:pvar-linear (Linear subspaces meet) {lean="none: Mathlib has the dimension formula for subspaces, but no linear subspaces of P^n with the projective dimension and the line through a point that meets two of them"}
Let $L$ and $M$ be linear subspaces of $\mathbb{P}^n$ of dimensions $r$ and $s$.

1. If $r + s \ge n$, then $L \cap M$ is a linear subspace of dimension at least $r + s - n$. In particular it is not empty.
2. If $r + s = n - 1$ and $L \cap M = \emptyset$, then through each point outside $L \cup M$ passes exactly one line that meets both $L$ and $M$.
:::

::: proof
@exr:pvar-linear proves part 2. For part 1 let $L = \mathbb{P}(V)$ and $M = \mathbb{P}(W)$. A line of $k^{n + 1}$ lies in $V$ and in $W$ exactly when it lies in $V \cap W$, so $L \cap M = \mathbb{P}(V \cap W)$. By the dimension formula (A1, @thm:dimension-of-sum),
$$ \dim(V \cap W) = \dim V + \dim W - \dim(V + W) \ge (r + 1) + (s + 1) - (n + 1) = r + s - n + 1 . $$
So $L \cap M$ has dimension at least $r + s - n$.
:::

Two lines in $\mathbb{P}^2$ meet, since $1 + 1 \ge 2$. A line and a plane in $\mathbb{P}^3$ meet, and two planes in $\mathbb{P}^3$ share a line. Two lines in $\mathbb{P}^3$ need not meet, and lines that do not meet are called *skew*. Part 2 says that from each point off two skew lines there is one line that touches both.

::: pitfall pit:pvar-coordinates (Coordinates are not functions)
Take $k = \mathbb{C}$. The value of $x$ at $[1 : 2 : 3]$ is not $1$, because $[1 : 2 : 3] = [2 : 4 : 6]$. The ratio $x/z$ is a function on the piece $z \ne 0$. A polynomial such as $x + 1$ has no zero set in projective space: it is $0$ at the vector $(-1, 0, 0)$ and not at $(1, 0, 0)$, and both are the same point.
:::

::: check chk:pvar-space
1. In which standard affine pieces of $\mathbb{P}^2$ over $\mathbb{C}$ does the point $[0 : 3 : 6]$ lie, and what are its coordinates there?
2. Find the common point of the lines $x + y = z$ and $x + y = 2z$ of $\mathbb{P}^2$.
3. Two planes in $\mathbb{P}^4$ always meet. In how many points, at least? What does @prop:pvar-linear say about two planes in $\mathbb{P}^5$?
:::
