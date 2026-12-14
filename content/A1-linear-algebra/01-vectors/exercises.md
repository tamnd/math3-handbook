---
title: Exercises
---

::: exercise exr:vector-arithmetic {level=1}
Let $\mathbf{u} = (1, 2, -1)$ and $\mathbf{v} = (3, 0, 2)$. Compute $\mathbf{u} + \mathbf{v}$, $2\mathbf{u} - 3\mathbf{v}$, $\mathbf{u} \cdot \mathbf{v}$, $\lVert \mathbf{u} \rVert$ and $\lVert \mathbf{v} \rVert$.
:::

::: exercise exr:angles-given {level=1}
Find the angle between the two vectors in each pair.

1. $(1, 1, 0)$ and $(0, 1, 1)$.
2. $(1, 2)$ and $(-2, 1)$.
3. $(2, -1)$ and $(-4, 2)$.
:::

::: exercise exr:unit-vectors {level=1}
1. Find the unit vector in the direction of $(3, 4, 12)$.
2. Find the vector of length 2 that points in the direction opposite to $(1, -2, 2)$.
:::

::: exercise exr:combination-2d {level=1}
Write $(5, 3)$ and $(0, 7)$ as linear combinations of $(1, 2)$ and $(3, -1)$. Draw both combinations as routes of arrows.
:::

::: exercise exr:line-plane-equations {level=1}
1. Give a parametric equation of the line through $(2, -1, 3)$ and $(4, 0, 1)$.
2. Give the normal equation of the plane through $(1, 0, 2)$ with normal vector $(3, -1, 4)$.
:::

::: exercise exr:cross-compute {level=1}
Compute $(1, 2, 3) \times (4, 5, 6)$. Check that the result is orthogonal to both factors, and find the area of the parallelogram on $(1, 2, 3)$ and $(4, 5, 6)$.
:::

::: exercise exr:plane-through-points {level=2}
Find the normal equation of the plane through $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, 1)$. Does the point $(2, 3, 4)$ lie on this plane?
:::

::: exercise exr:distances {level=2}
1. Find the distance from the point $(2, 1, 3)$ to the plane $x + y - z = 1$.
2. The planes $x + 2y + 2z = 3$ and $x + 2y + 2z = 12$ have the same normal vector. Find the distance between them.
:::

::: exercise exr:span-a-plane {level=2}
For which number $h$ do the vectors $(1, 2, 0)$, $(0, 1, 1)$ and $(2, h, 1)$ lie in one plane through the origin? For that $h$, write $(2, h, 1)$ as a linear combination of the other two vectors.
:::

::: exercise exr:point-line-distance {level=2}
Find the point on the line $\{\, t(1, 2) : t \in \mathbb{R} \,\}$ that is nearest to $(4, 1)$, and the distance from $(4, 1)$ to the line. Draw the picture.
:::

::: exercise exr:triangle-equality-case {level=2}
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^n$. Prove that $\lVert \mathbf{u} + \mathbf{v} \rVert = \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ exactly when one of the vectors is a multiple $c$ times the other with $c \geq 0$.
:::

::: exercise exr:rhombus-diagonals {level=2}
Let $\mathbf{u}$ and $\mathbf{v}$ be the sides of a parallelogram, so that its diagonals are $\mathbf{u} + \mathbf{v}$ and $\mathbf{u} - \mathbf{v}$. Prove that the diagonals are orthogonal exactly when $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$, that is, when the parallelogram is a rhombus.
:::

::: exercise exr:cs-discriminant {level=3 lean=true}
Give a second proof of @thm:cauchy-schwarz. For vectors $\mathbf{u}$ and $\mathbf{v}$ in $\mathbb{R}^n$ with $\mathbf{v} \neq \mathbf{0}$, look at the function $f(t) = \lVert \mathbf{u} + t\mathbf{v} \rVert^2$ of a real number $t$. Write $f(t)$ as a quadratic in $t$, and use the fact that $f(t) \geq 0$ for each $t$.
:::

::: exercise exr:parallelogram-norms {level=3}
1. Prove that $\mathbf{u} \cdot \mathbf{v} = \tfrac14 \left( \lVert \mathbf{u} + \mathbf{v} \rVert^2 - \lVert \mathbf{u} - \mathbf{v} \rVert^2 \right)$ for all $\mathbf{u}$, $\mathbf{v}$ in $\mathbb{R}^n$. So the lengths fix the dot product.
2. The functions $N_1(x, y) = |x| + |y|$ and $N_\infty(x, y) = \max(|x|, |y|)$ also measure a size of a vector of $\mathbb{R}^2$. Show that neither of them satisfies the parallelogram law of @prop:parallelogram-law.
3. Let $N$ be a function from $\mathbb{R}^2$ to the numbers $\geq 0$ that satisfies $N(\mathbf{u} + \mathbf{v})^2 + N(\mathbf{u} - \mathbf{v})^2 = 2N(\mathbf{u})^2 + 2N(\mathbf{v})^2$ for all $\mathbf{u}$, $\mathbf{v}$. Define $\langle \mathbf{u}, \mathbf{v} \rangle = \tfrac14 \left( N(\mathbf{u} + \mathbf{v})^2 - N(\mathbf{u} - \mathbf{v})^2 \right)$. Prove that $N(\mathbf{0}) = 0$, that $\langle \mathbf{u}, \mathbf{v} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle$, that $\langle \mathbf{u}, \mathbf{u} \rangle = N(\mathbf{u})^2$, and that $\langle \mathbf{u} + \mathbf{w}, \mathbf{v} \rangle + \langle \mathbf{u} - \mathbf{w}, \mathbf{v} \rangle = 2\langle \mathbf{u}, \mathbf{v} \rangle$.
:::

::: exercise exr:lagrange-cs {level=3}
Use Lagrange's identity, part 2 of @prop:cross-orthogonal, to give a second proof of @thm:cauchy-schwarz for vectors in $\mathbb{R}^3$, with its case of equality.
:::

::: exercise exr:double-cross {level=3}
Let $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ be vectors in $\mathbb{R}^3$.

1. Prove that $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \cdot \mathbf{w})\mathbf{v} - (\mathbf{u} \cdot \mathbf{v})\mathbf{w}$.
2. Deduce that $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) + \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) = \mathbf{0}$.
3. Use part 1 to explain the example of non-associativity in @sec:cross-product.
:::

::: exercise exr:cube-diagonals {level=4 source=hefferon2020}
The cube $[-1, 1]^n$ in $\mathbb{R}^n$ has $2^n$ corners, the vectors whose entries are all $1$ or $-1$. A main diagonal joins a corner $\mathbf{c}$ to the opposite corner $-\mathbf{c}$.

1. Find all the angles that occur between two main diagonals, as a function of $n$.
2. Prove that two main diagonals are orthogonal for some choice exactly when $n$ is even.
3. Find the limit, as $n$ grows, of the smallest nonzero angle between two main diagonals, and of the angle between a main diagonal and an edge.
:::

::: exercise exr:heron {level=4 source=heath1921}
A triangle has sides of lengths $a$, $b$, $c$ and area $A$. Put one corner at the origin and the other two corners at $\mathbf{u}$ and $\mathbf{v}$ in $\mathbb{R}^3$, with $\lVert \mathbf{u} \rVert = a$, $\lVert \mathbf{v} \rVert = b$ and $\lVert \mathbf{u} - \mathbf{v} \rVert = c$. Use @prop:cross-orthogonal to prove Heron's formula
$$ 16A^2 = (a + b + c)(-a + b + c)(a - b + c)(a + b - c) . $$
:::

## Talk about it

- Explain to a friend why the vectors $(1, 2)$ and $(2, 4)$ cannot reach every point of the plane, and why $(1, 2)$ and $(2, 3)$ can. Use a drawing and no formulas.
- Discuss with a partner: in $\mathbb{R}^{100}$ you cannot draw an angle. Why does the angle between two vectors still make sense there, and which theorem of this chapter is needed for it?
- Teach the dot product to someone in your own words, as "a length times a shadow". Then ask them to compute the dot product of two shopping lists with a list of prices, and talk about what the number means.
- A small project: write a program that reads two lists of numbers of the same length and prints their dot product, their lengths and the angle between them. Use it on two rows of a table that you care about, such as the daily steps or the marks of two weeks, and show the result to others.
