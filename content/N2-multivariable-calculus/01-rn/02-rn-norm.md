---
title: The norm and the distance
---

How far is the point $(4, 6)$ from the point $(1, 2)$ of the plane? The vector between them is $(3, 4)$, and by the theorem of Pythagoras the distance is $\sqrt{3^2 + 4^2} = 5$. In space, Pythagoras applied twice gives the length $\sqrt{a^2 + b^2 + c^2}$ of the diagonal of a box with the edges $a$, $b$ and $c$. In $\mathbb{R}^n$ we have no picture, and we take the same formula as the definition.

::: definition def:euclidean-norm (Euclidean norm)
The **Euclidean norm** of a vector $\mathbf{x}$ in $\mathbb{R}^n$ is the number
$$ \lVert \mathbf{x} \rVert = \sqrt{\mathbf{x} \cdot \mathbf{x}} = \sqrt{x_1^2 + x_2^2 + \dots + x_n^2} . $$
:::

::: lean def:euclidean-norm
:::

This is the length of A1 (@def:length) under a second name. We use the word norm because @sec:rn-other-norms meets other norms, and the Euclidean norm is the one that comes from the dot product. For $n = 1$ it is $\sqrt{x^2} = |x|$, the absolute value of N1. By @prop:length-rules, $\lVert \mathbf{x} \rVert \ge 0$ with equality only for $\mathbf{x} = \mathbf{0}$, and $\lVert c\mathbf{x} \rVert = |c| \, \lVert \mathbf{x} \rVert$ for each number $c$.

## The Cauchy-Schwarz inequality

A1 proved the inequality $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ with a projection (@thm:cauchy-schwarz). @fig:rn-cauchy-schwarz recalls the picture. Written in coordinates, it is an inequality between sums of numbers, and it has a proof that uses only the inequality $2ab \le a^2 + b^2$ for real numbers. This inequality holds because $a^2 + b^2 - 2ab = (a - b)^2 \ge 0$.

::: figure fig:rn-cauchy-schwarz {fig=n2-cauchy-schwarz width=0.7}
The projection of $\mathbf{y}$ on the line of $\mathbf{x}$ is the vector $\mathbf{p}$, of length $|\mathbf{x} \cdot \mathbf{y}| / \lVert \mathbf{x} \rVert$. The vectors $\mathbf{p}$ and $\mathbf{y} - \mathbf{p}$ meet at a right angle, so $\mathbf{p}$ is not longer than $\mathbf{y}$. This is the Cauchy-Schwarz inequality, with equality when $\mathbf{y}$ lies on the line.
:::

::: proposition prop:rn-cauchy-schwarz-sums (Cauchy-Schwarz inequality for sums)
Let $x_1, \dots, x_n$ and $y_1, \dots, y_n$ be real numbers. Then
$$ \Big| \sum_{i=1}^{n} x_i y_i \Big| \le \sum_{i=1}^{n} |x_i y_i| \le \Big( \sum_{i=1}^{n} x_i^2 \Big)^{1/2} \Big( \sum_{i=1}^{n} y_i^2 \Big)^{1/2} . $$ {#eq:rn-cauchy-schwarz}
In vector form, $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ for all $\mathbf{x}$ and $\mathbf{y}$ in $\mathbb{R}^n$.
:::

::: proof
The first inequality is the triangle inequality of N1 (@thm:reals-triangle), applied $n - 1$ times. For the second, if $\mathbf{x} = \mathbf{0}$ or $\mathbf{y} = \mathbf{0}$, both sides are 0. Otherwise put $\mathbf{u} = \mathbf{x} / \lVert \mathbf{x} \rVert$ and $\mathbf{v} = \mathbf{y} / \lVert \mathbf{y} \rVert$, so that $\sum u_i^2 = \sum v_i^2 = 1$. By $2ab \le a^2 + b^2$ with $a = |u_i|$ and $b = |v_i|$,
$$ \sum_{i=1}^{n} |u_i v_i| \le \sum_{i=1}^{n} \frac{u_i^2 + v_i^2}{2} = \frac{1 + 1}{2} = 1 . $$
Since $|x_i y_i| = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert \, |u_i v_i|$, multiplying by $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ gives the second inequality.
:::

::: lean prop:rn-cauchy-schwarz-sums
:::

The proof also shows when equality holds. The step $2|u_i||v_i| \le u_i^2 + v_i^2$ is an equality only when $|u_i| = |v_i|$, and the first inequality is an equality only when all the products $x_i y_i$ have one sign. Together, $|\mathbf{x} \cdot \mathbf{y}| = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ holds for nonzero vectors only when $\mathbf{u} = \mathbf{v}$ or $\mathbf{u} = -\mathbf{v}$, that is, when $\mathbf{y}$ is a multiple of $\mathbf{x}$. This agrees with A1.

By the inequality, the quotient $\mathbf{x} \cdot \mathbf{y} / (\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert)$ lies between $-1$ and $1$ for nonzero vectors, and the angle of A1 (@def:angle) exists in each $\mathbb{R}^n$. As in A1, the triangle inequality follows (@thm:triangle-inequality):
$$ \lVert \mathbf{x} + \mathbf{y} \rVert^2 = \lVert \mathbf{x} \rVert^2 + 2\, \mathbf{x} \cdot \mathbf{y} + \lVert \mathbf{y} \rVert^2 \le \lVert \mathbf{x} \rVert^2 + 2 \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert + \lVert \mathbf{y} \rVert^2 = \big( \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert \big)^2 , $$
so $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$.

::: example ex:rn-cauchy-schwarz-uses (Two uses of the Cauchy-Schwarz inequality)
1. For positive numbers $a_1, \dots, a_n$, take $x_i = \sqrt{a_i}$ and $y_i = 1/\sqrt{a_i}$. Then $\sum x_i y_i = n$, and @eq:rn-cauchy-schwarz gives $n^2 \le (a_1 + \dots + a_n)(1/a_1 + \dots + 1/a_n)$. For $n = 2$, $a_1 = 1$ and $a_2 = 4$ this reads $4 \le 5 \cdot \tfrac54$.
2. With $y_i = 1$ for each $i$, we get $|x_1 + \dots + x_n| \le \sqrt n \, \lVert \mathbf{x} \rVert$. So the mean of $n$ numbers is at most the square root of the mean of their squares.
:::

## The distance

::: definition def:distance-rn (Distance in $\mathbb{R}^n$)
The **distance** between two points $\mathbf{x}$ and $\mathbf{y}$ of $\mathbb{R}^n$ is the number
$$ d(\mathbf{x}, \mathbf{y}) = \lVert \mathbf{x} - \mathbf{y} \rVert = \sqrt{(x_1 - y_1)^2 + \dots + (x_n - y_n)^2} . $$
:::

::: lean def:distance-rn
:::

For $n = 1$ this is $|x - y|$, the distance of N1. For the points $(1, 2, 3, 4)$ and $(2, 0, 3, 6)$ of $\mathbb{R}^4$ the distance is $\sqrt{1 + 4 + 0 + 4} = 3$.

::: proposition prop:rn-distance-rules (Rules of distance)
For all points $\mathbf{x}$, $\mathbf{y}$ and $\mathbf{z}$ of $\mathbb{R}^n$:

1. $d(\mathbf{x}, \mathbf{y}) \ge 0$, and $d(\mathbf{x}, \mathbf{y}) = 0$ only when $\mathbf{x} = \mathbf{y}$;
2. $d(\mathbf{x}, \mathbf{y}) = d(\mathbf{y}, \mathbf{x})$;
3. $d(\mathbf{x}, \mathbf{z}) \le d(\mathbf{x}, \mathbf{y}) + d(\mathbf{y}, \mathbf{z})$.
:::

::: proof
Parts 1 and 2 follow from the rules of the norm, with $\lVert -\mathbf{v} \rVert = \lVert \mathbf{v} \rVert$. For part 3, apply the triangle inequality to $\mathbf{x} - \mathbf{z} = (\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z})$.
:::

::: lean prop:rn-distance-rules
:::

Part 3 is also called the triangle inequality: a detour through $\mathbf{y}$ is never shorter than the direct way. A function on pairs of points with the three properties of @prop:rn-distance-rules is a [metric]{.idx}. Later volumes study spaces with a metric, and much of Chapter 2 holds in each of them.

The distance controls the coordinates. Since $\lVert \mathbf{x} \rVert^2$ is a sum of squares that contains $x_i^2$,
$$ |x_i - y_i| \le d(\mathbf{x}, \mathbf{y}) \quad \text{for each } i . $$ {#eq:rn-coordinate-bound}
So if two points are close, each pair of coordinates is close. The converse holds too: if $|x_i - y_i| \le \delta$ for each $i$, then $d(\mathbf{x}, \mathbf{y}) \le \sqrt{n\delta^2} = \sqrt n \, \delta$. @sec:rn-other-norms turns these two facts into inequalities between norms.

::: pitfall
The norm is not the sum of the sizes of the coordinates. For $\mathbf{x} = (3, 4)$, $\lVert \mathbf{x} \rVert = 5$, while $|3| + |4| = 7$. In the same way $\lVert \mathbf{x} + \mathbf{y} \rVert$ is in general smaller than $\lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$: for $\mathbf{x} = (1, 0)$ and $\mathbf{y} = (0, 1)$ the two sides are $\sqrt 2$ and $2$.
:::

::: check chk:rn-norm
1. Compute $\lVert (1, -2, 2, 4) \rVert$ and the distance between $(1, 1, 1)$ and $(3, -1, 0)$.
2. Check the Cauchy-Schwarz inequality for $\mathbf{x} = (1, 2, 3)$ and $\mathbf{y} = (4, 5, 6)$, and find the vectors $\mathbf{y}$ for which it is an equality with this $\mathbf{x}$.
3. Find all points $\mathbf{x}$ of $\mathbb{R}^2$ with $d(\mathbf{x}, (0, 0)) = d(\mathbf{x}, (2, 0))$.
:::
