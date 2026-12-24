---
title: Sets with two distances
---

## The question

A finite set of points in $\mathbb{R}^n$ is a **two-distance set** if there are two numbers $a > b > 0$ such that every two different points of it have the distance $a$ or $b$. How many points can it have?

With one distance the answer is $n + 1$, attained by the corners of a regular simplex (@exr:ldim-one-distance). With two distances the plane has the regular pentagon, with 5 points. Its sides and its diagonals are the two distances. In space the octahedron has 6 points, with the distances 1 and $\sqrt 2$ if an edge has length 1. @fig:ldim-two-distance shows both.

::: figure fig:ldim-two-distance {fig=d7-ldim-two-distance width=1}
Three two-distance sets. Accent segments have one length, and gray segments the other. Left: the regular pentagon, 5 points in the plane. Middle: the octahedron, 6 points in space. It is the set of @ex:ldim-pairs for $n = 3$. Right: the same construction for $n = 2$ gives the three points $e_1 + e_2$, $e_1 + e_3$, $e_2 + e_3$ in the plane $x_1 + x_2 + x_3 = 2$. This is only a triangle, and one distance occurs.
:::

::: example ex:ldim-pairs (A construction with $\binom{n+1}{2}$ points)
Let $e_1, \dots, e_{n+1}$ be the standard basis of $\mathbb{R}^{n+1}$, and take the points $e_i + e_j$ with $i < j$. If two of these pairs $\{i, j\}$ have a common element, the points differ in two coordinates, and their distance is $\sqrt 2$. If not, they differ in four coordinates, and the distance is 2. All the points lie in the hyperplane $x_1 + \dots + x_{n+1} = 2$, and it is a copy of $\mathbb{R}^n$. So for each $n \ge 3$ there is a two-distance set with $\binom{n+1}{2}$ points in $\mathbb{R}^n$. For $n = 3$ it is the octahedron.
:::

The number of points in this example grows as $n^2/2$. The next theorem shows that no two-distance set is much larger. The first bound of this kind was $\frac12 (n+1)(n+4)$ [@larman1977]. Blokhuis added a step that gives the bound below [@blokhuis1984].

::: theorem thm:ldim-two-distance (Two distances)
Let $n \ge 1$. A two-distance set in $\mathbb{R}^n$ has at most $\binom{n+2}{2}$ points.
:::

The idea is to give each point $x$ of the set a polynomial that is not zero at $x$ and is zero at all other points. Such polynomials are independent. Then we look for a small space that contains all of them.

::: proof
Let $X$ be the set, with the distances $a$ and $b$. For $x \in X$ define a polynomial in $y = (y_1, \dots, y_n)$ by

$$ f_x(y) = \bigl( \lvert y - x \rvert^2 - a^2 \bigr) \bigl( \lvert y - x \rvert^2 - b^2 \bigr) . $$ {#eq:ldim-fx}

Then $f_x(x) = a^2 b^2 \ne 0$, and $f_x(x') = 0$ for each $x' \in X$ with $x' \ne x$.

*The space.* Let $q = y_1^2 + \dots + y_n^2$. Then $\lvert y - x \rvert^2 = q - 2 x \cdot y + \lvert x \rvert^2$. Multiply out @eq:ldim-fx. With $r = 2 \lvert x \rvert^2 - a^2 - b^2$ and some real number $s$ we get

$$ f_x(y) = q^2 - 4 q \, (x \cdot y) + 4 (x \cdot y)^2 + r \, q - 2 r \, (x \cdot y) + s . $$ {#eq:ldim-expand}

So each $f_x$ is in the space $W$ that is spanned by the polynomials $q^2$, $q y_i$, $y_i y_j$ with $i \le j$, $y_i$ and $1$. The term $r q$ is a sum of the $y_i y_i$. These are $1 + n + \binom{n+1}{2} + n + 1$ polynomials, so

$$ \dim W \le \tbinom{n+1}{2} + 2n + 2 = \tbinom{n+2}{2} + n + 1 . $$

*More independent polynomials.* We show that the polynomials $f_x$ with $x \in X$ and the $n + 1$ polynomials $1, y_1, \dots, y_n$ together are linearly independent. Suppose that

$$ \sum_{x \in X} c_x f_x(y) = \alpha + \beta \cdot y $$ {#eq:ldim-relation}

for real numbers $c_x$, $\alpha$ and a vector $\beta \in \mathbb{R}^n$. Compare the terms of degree 4 and of degree 3 in @eq:ldim-expand. The right side of @eq:ldim-relation has none, so

$$ q^2 \sum_x c_x = 0 \quad \text{and} \quad -4 q \Bigl( \sum_x c_x x \Bigr) \cdot y = 0 . $$

So $\sum_x c_x = 0$ and $\sum_x c_x x = 0$. Next put $y = x$ into @eq:ldim-relation, for a point $x \in X$. Only one term on the left is not 0, and we get $c_x a^2 b^2 = \alpha + \beta \cdot x$. Multiply by $c_x$ and add over all $x \in X$:

$$ a^2 b^2 \sum_x c_x^2 = \alpha \sum_x c_x + \beta \cdot \sum_x c_x x = 0 . $$

So all $c_x$ are 0, and then $\alpha + \beta \cdot y$ is the zero polynomial, so $\alpha = 0$ and $\beta = 0$.

*The count.* Now $W$ contains $\lvert X \rvert + n + 1$ independent polynomials, so $\lvert X \rvert + n + 1 \le \dim W \le \binom{n+2}{2} + n + 1$.
:::

The step with the extra polynomials is a trick that is worth remembering. If the independent objects do not fill the space, then try to add more objects from the space. The dimension stays the same, and the bound becomes smaller.

## How good is the bound?

For $n = 1$ the bound is 3. The points $0, 1, 2$ on a line have the distances 1 and 2, so the bound is attained. For $n = 2$ the bound is 6, and the largest set has 5 points, the regular pentagon. For $n = 8$ the bound is 45, and a set with 45 points exists [@lisonek1997]. So the theorem is exact in dimension 8. In general we know only that the largest size is between $\binom{n+1}{2}$ and $\binom{n+2}{2}$ for $n \ge 3$. The two numbers differ by $n + 1$. The value 5 for the plane and the set for $n = 8$ are stated here without proof.

::: pitfall pit:ldim-span (Independent, but where?)
Independence of the $f_x$ is the easy half. The bound is the dimension of a space that contains them. All polynomials of degree at most 4 in $n$ variables form a space of dimension $\binom{n+4}{4}$, and this gives only a bound of the order $n^4$. The gain comes from @eq:ldim-expand: the terms of degree 4 and 3 are always $q^2$ and $q y_i$.
:::

If all points of the set lie on a sphere with center 0, then $q$ is a constant on the set. The polynomials get simpler, and the bound becomes $\frac12 n(n+3)$, see @exr:ldim-sphere. The set of @ex:ldim-pairs lies on a sphere, so for a sphere the bound is exactly $n$ larger than the example.

::: check chk:ldim-two-distance
1. What is the bound of @thm:ldim-two-distance for $n = 3$, and how many points has the example?
2. Why can $a^2 b^2$ not be 0?
3. Are the four corners of a square a two-distance set?
:::
