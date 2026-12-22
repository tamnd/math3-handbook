---
title: How many equations
---

In space, one polynomial equation $f(x, y, z) = 0$ cuts out a surface, and two equations usually cut out a curve. How many equations does a given curve need? A line needs two. This chapter shows that over an algebraically closed field a curve can never be cut out by fewer than two, and that some curves need more than two as generators of their ideal. Over $\mathbb{R}$ this fails: the single equation $x^2 + y^2 = 0$ cuts out a line in space. The theorem is about primes, and the prime $(x^2 + y^2)$ has height $1$ all the same.

## The twisted cubic

Let $k$ be a field. The twisted cubic is the curve $C$ in projective space $\mathbb{P}^3$ of the points
$$ (x : y : z : w) = (s^3 : s^2 t : s t^2 : t^3) . $$ {#eq:kpit-cubic}
Its points satisfy three quadratic equations, the $2 \times 2$ minors of a matrix:
$$ \begin{pmatrix} x & y & z \\ y & z & w \end{pmatrix} , \qquad xz - y^2 = 0 , \quad xw - yz = 0 , \quad yw - z^2 = 0 . $$ {#eq:kpit-minors}
@sec:kpit-examples proves that these three quadrics generate a prime ideal $\mathfrak{P}$. When $k$ is infinite, $\mathfrak{P}$ is the ideal of all polynomials that vanish on the cone over $C$. Two of them are not enough. The surfaces $xz = y^2$ and $yw = z^2$ meet in $C$ together with the line $L$ where $y = z = 0$ (@fig:kpit-opening). Indeed, in the chart $w = 1$ the second equation gives $y = z^2$, and then the first reads $z(x - z^3) = 0$. For $z \neq 0$ this is the point $(z^3 : z^2 : z : 1)$ of $C$, and for $z = 0$ it is a point of $L$. For $w = 0$ the second equation gives $z = 0$ and the first gives $y = 0$. This is the point $(1 : 0 : 0 : 0)$, which lies on both.

## Two numbers

An ideal has two numbers attached to it. One is the least number of generators. The other is its height, the least height of a prime that contains it. Geometrically the height is the codimension of the zero set. For $\mathfrak{P}$ the cone over $C$ in $k^4$ is a surface, so the codimension is $4 - 2 = 2$. Yet $\mathfrak{P}$ needs three generators.

Krull's height theorem compares the two numbers. A prime minimal over an ideal with $n$ generators has height at most $n$. So over an algebraically closed field, $n$ equations never cut out a nonempty set of codimension more than $n$. The twisted cubic shows that no converse holds for the ideal itself. A weaker converse holds: by @thm:kpit-converse, $\mathfrak{P}$ is minimal over some ideal with two generators. Over an algebraically closed field two equations even cut out $C$ as a set, as @sec:kpit-examples proves.

@sec:kpit-avoidance proves prime avoidance and defines the height of an ideal. @sec:kpit-principal proves the principal ideal theorem, and @sec:kpit-height extends it to $n$ generators. @sec:kpit-converse proves the converse for primes, and @sec:kpit-consequences draws two consequences, a test for unique factorization and $\dim A[x] = \dim A + 1$. @sec:kpit-examples treats the twisted cubic and Nagata's ring of infinite dimension, and @sec:kpit-fibres bounds the dimension of a ring by its fibres.

::: check chk:kpit-opening
1. Check that the points of @eq:kpit-cubic satisfy the three equations of @eq:kpit-minors.
2. Show that the line $y = z = 0$ lies on the quadrics $xz = y^2$ and $yw = z^2$, and that it meets the quadric $xw = yz$ in two points.
:::
