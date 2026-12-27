---
title: Length, angle and the dot product
---

How long is the arrow $(3, 4)$? It is the long side of a right triangle with legs 3 and 4, so by the theorem of Pythagoras its length is $\sqrt{3^2 + 4^2} = 5$. In space we use the theorem twice. The arrow $\mathbf{a} = (1, 2, 2)$ in @fig:arrow-in-space is the diagonal of a box with edges 1, 2 and 2. The diagonal of the floor of the box has square $1^2 + 2^2 = 5$, and it meets the vertical edge at a right angle. So the length of $\mathbf{a}$ is $\sqrt{5 + 2^2} = 3$.

::: figure fig:arrow-in-space {fig=a1-arrow-in-space width=0.6}
The arrow $\mathbf{a} = (1, 2, 2)$ is the diagonal of a box with edges 1, 2 and 2. The dashed lines show the floor of the box, a rectangle with the sides 1 and 2, the diagonal of the floor, and the vertical edge 2 up to the tip of $\mathbf{a}$. Two uses of the theorem of Pythagoras give its length 3.
:::

In each case the square of the length is the sum of the squares of the entries. That sum is the case $\mathbf{u} = \mathbf{v}$ of a product of two vectors that this section is about.

::: definition def:dot-product (Dot product)
Let $\mathbf{u} = (u_1, \dots, u_n)$ and $\mathbf{v} = (v_1, \dots, v_n)$ be vectors in $\mathbb{R}^n$. Their **dot product** is the number
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + \dots + u_n v_n . $$
:::

::: lean def:dot-product
:::

For $\mathbf{u} = (2, 1)$ and $\mathbf{v} = (1, 3)$ we get $\mathbf{u} \cdot \mathbf{v} = 2 + 3 = 5$. For $(1, 2, 2)$ and $(2, 1, 2)$ we get $2 + 2 + 4 = 8$. The dot product of two vectors is a number, not a vector.

::: proposition prop:dot-product-rules (Rules of the dot product)
Let $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ be vectors in $\mathbb{R}^n$ and let $c$ be a real number. Then:

1. $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w} = \mathbf{u} \cdot \mathbf{w} + \mathbf{v} \cdot \mathbf{w}$ and $(c\mathbf{u}) \cdot \mathbf{v} = c(\mathbf{u} \cdot \mathbf{v})$;
3. $\mathbf{v} \cdot \mathbf{v} \geq 0$, and $\mathbf{v} \cdot \mathbf{v} = 0$ exactly when $\mathbf{v} = \mathbf{0}$.
:::

::: proof
Rule 1 holds because $u_i v_i = v_i u_i$ for each $i$. For rule 2, $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w} = \sum_i (u_i + v_i) w_i = \sum_i u_i w_i + \sum_i v_i w_i$, and $(c\mathbf{u}) \cdot \mathbf{v} = \sum_i c u_i v_i = c \sum_i u_i v_i$. For rule 3, $\mathbf{v} \cdot \mathbf{v} = v_1^2 + \dots + v_n^2$ is a sum of squares, so it is at least 0. A sum of numbers that are all at least 0 is 0 only when each of them is 0, and $v_i^2 = 0$ only when $v_i = 0$. So $\mathbf{v} \cdot \mathbf{v} = 0$ exactly when each entry of $\mathbf{v}$ is 0.
:::

::: lean prop:dot-product-rules
:::

By rules 1 and 2 the dot product is linear in each of its two places. In particular, for any vectors $\mathbf{u}$ and $\mathbf{v}$,
$$ (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} + \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} + 2\, \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{v} , $$ {#eq:expand-square}
the same pattern as $(a + b)^2 = a^2 + 2ab + b^2$ for numbers.

## Length

::: definition def:length (Length)
The **length** of a vector $\mathbf{v}$ in $\mathbb{R}^n$ is the number $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}} = \sqrt{v_1^2 + \dots + v_n^2}$. A vector of length 1 is a **unit vector**.
:::

::: lean def:length
:::

The square root exists because $\mathbf{v} \cdot \mathbf{v} \geq 0$. In $\mathbb{R}^2$ and $\mathbb{R}^3$ the length is the length of the arrow, by the computation at the start of this section. In $\mathbb{R}^n$ there is no arrow to measure, and the definition is the meaning of the word.

::: proposition prop:length-rules (Rules of length)
Let $\mathbf{v}$ be a vector in $\mathbb{R}^n$ and let $c$ be a real number. Then $\lVert c\mathbf{v} \rVert = |c| \, \lVert \mathbf{v} \rVert$, and $\lVert \mathbf{v} \rVert = 0$ exactly when $\mathbf{v} = \mathbf{0}$.
:::

::: proof
By @prop:dot-product-rules, $(c\mathbf{v}) \cdot (c\mathbf{v}) = c^2 (\mathbf{v} \cdot \mathbf{v})$. Take square roots: $\sqrt{c^2} = |c|$, so $\lVert c\mathbf{v} \rVert = |c| \, \lVert \mathbf{v} \rVert$. The second claim is rule 3 of @prop:dot-product-rules, since $\sqrt{x} = 0$ exactly when $x = 0$.
:::

::: lean prop:length-rules
:::

If $\mathbf{v} \neq \mathbf{0}$, then $\mathbf{v} / \lVert \mathbf{v} \rVert$ is a unit vector in the direction of $\mathbf{v}$, by the first rule with $c = 1 / \lVert \mathbf{v} \rVert$. For $\mathbf{v} = (3, 4)$ this is $(\tfrac35, \tfrac45)$. The standard unit vectors $\mathbf{e}_i$ of @sec:linear-combinations are unit vectors.

## Orthogonal vectors and the shadow

::: definition def:orthogonal (Orthogonal vectors)
Two vectors $\mathbf{u}$ and $\mathbf{v}$ in $\mathbb{R}^n$ are **orthogonal** when $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: lean def:orthogonal
:::

The word means "at right angles", and the next statement shows why the definition fits that picture: for orthogonal vectors the theorem of Pythagoras holds.

::: proposition prop:pythagoras (Pythagoras for vectors)
Let $\mathbf{u}$ and $\mathbf{v}$ be orthogonal vectors in $\mathbb{R}^n$. Then $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$.
:::

::: proof
By @eq:expand-square, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2$, and the middle term is 0.
:::

::: lean prop:pythagoras
:::

The zero vector is orthogonal to each vector. The vectors $(2, 1)$ and $(-1, 2)$ are orthogonal, since $-2 + 2 = 0$; so are $(1, 1, 0)$ and $(1, -1, 5)$.

Now take two vectors that are not orthogonal, $\mathbf{u} = (4, 2)$ and $\mathbf{v} = (1, 3)$, as in @fig:dot-shadow. Shine a light straight down onto the line of $\mathbf{u}$. The shadow of $\mathbf{v}$ is a vector $\mathbf{p} = t\mathbf{u}$ on that line, and the part $\mathbf{v} - \mathbf{p}$ that the light cuts off must be orthogonal to $\mathbf{u}$. That condition fixes $t$:
$$ \mathbf{u} \cdot (\mathbf{v} - t\mathbf{u}) = 0 \quad\Longleftrightarrow\quad t = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{u} \cdot \mathbf{u}} . $$
Here $\mathbf{u} \cdot \mathbf{v} = 4 + 6 = 10$ and $\mathbf{u} \cdot \mathbf{u} = 20$, so $t = \tfrac12$ and $\mathbf{p} = (2, 1)$. The cut-off part is $\mathbf{v} - \mathbf{p} = (-1, 2)$, and $\mathbf{u} \cdot (-1, 2) = -4 + 4 = 0$. The vector $\mathbf{p}$ is the [projection]{.idx} of $\mathbf{v}$ on the line of $\mathbf{u}$.

::: figure fig:dot-shadow {fig=a1-dot-projection width=0.7}
The dot product as a shadow. The projection $\mathbf{p} = (2, 1)$ of $\mathbf{v} = (1, 3)$ on the line of $\mathbf{u} = (4, 2)$ has length $\sqrt5$, and $\mathbf{u} \cdot \mathbf{v} = 10 = \lVert \mathbf{u} \rVert \cdot \sqrt5$: the length of $\mathbf{u}$ times the length of the shadow.
:::

The figure shows what the dot product measures. The length of $\mathbf{u}$ is $\sqrt{20}$, the length of the shadow is $\lVert \mathbf{p} \rVert = \sqrt5$, and their product is $\sqrt{100} = 10 = \mathbf{u} \cdot \mathbf{v}$. In general $\mathbf{u} \cdot \mathbf{v}$ is the length of $\mathbf{u}$ times the length of the shadow of $\mathbf{v}$ on $\mathbf{u}$. The product gets a minus sign when the shadow points away from $\mathbf{u}$.

## The Cauchy-Schwarz inequality

A shadow is never longer than the object that casts it. In the language of vectors this becomes an inequality between the dot product and the two lengths, and it holds in $\mathbb{R}^n$ for every $n$.

::: theorem thm:cauchy-schwarz (Cauchy-Schwarz inequality)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^n$. Then
$$ |\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert , $$
and equality holds exactly when one of the two vectors is a scalar multiple of the other.
:::

::: proof
If $\mathbf{u} = \mathbf{0}$, both sides are 0, and $\mathbf{u} = 0\mathbf{v}$ is a multiple of $\mathbf{v}$; so the claim holds. Let $\mathbf{u} \neq \mathbf{0}$. Put $t = (\mathbf{u} \cdot \mathbf{v}) / (\mathbf{u} \cdot \mathbf{u})$, $\mathbf{p} = t\mathbf{u}$ and $\mathbf{r} = \mathbf{v} - \mathbf{p}$. Then $\mathbf{u} \cdot \mathbf{r} = \mathbf{u} \cdot \mathbf{v} - t\, \mathbf{u} \cdot \mathbf{u} = 0$, so $\mathbf{p} \cdot \mathbf{r} = t\, (\mathbf{u} \cdot \mathbf{r}) = 0$. By @prop:pythagoras applied to $\mathbf{v} = \mathbf{p} + \mathbf{r}$,
$$ \lVert \mathbf{v} \rVert^2 = \lVert \mathbf{p} \rVert^2 + \lVert \mathbf{r} \rVert^2 \geq \lVert \mathbf{p} \rVert^2 = t^2 \lVert \mathbf{u} \rVert^2 = \frac{(\mathbf{u} \cdot \mathbf{v})^2}{\lVert \mathbf{u} \rVert^2} . $$
Multiply by $\lVert \mathbf{u} \rVert^2$ and take square roots to get $|\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$.

Equality holds exactly when $\lVert \mathbf{r} \rVert = 0$, that is, when $\mathbf{v} = t\mathbf{u}$. So if equality holds, $\mathbf{v}$ is a multiple of $\mathbf{u}$. Conversely, let one vector be a multiple of the other. If $\mathbf{v} = c\mathbf{u}$, then $|\mathbf{u} \cdot \mathbf{v}| = |c| \, \lVert \mathbf{u} \rVert^2 = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ by @prop:length-rules. If $\mathbf{u} = c\mathbf{v}$ with $\mathbf{u} \neq \mathbf{0}$, then $c \neq 0$ and $\mathbf{v} = c^{-1}\mathbf{u}$, which is the case before.
:::

@fig:cauchy-schwarz shows both cases of the proof. When $\mathbf{v}$ is off the line of $\mathbf{u}$, the cut-off part $\mathbf{r}$ is not zero and the shadow is shorter than $\mathbf{v}$. When $\mathbf{v}$ lies on the line, the shadow is $\mathbf{v}$ itself.

::: figure fig:cauchy-schwarz {fig=a1-cauchy-schwarz width=0.9}
The two cases of the Cauchy-Schwarz inequality for $\mathbf{u} = (3, 1)$. In (a) $\mathbf{v}$ is off the line of $\mathbf{u}$, and the projection $\mathbf{p}$ (the tinted segment) is shorter than $\mathbf{v}$: the inequality is strict. In (b) $\mathbf{v}$ lies on the line of $\mathbf{u}$, so $\mathbf{p} = \mathbf{v}$ and equality holds.
:::

Lean checks this theorem in the library math3-lean, and the box below shows the statement that it checks. This is the first such box of the volume. The appendix "How to read Lean" explains how to read it; you can skip each box without loss for the rest of the text.

::: lean thm:cauchy-schwarz
:::

## The angle between two vectors

In a triangle with sides $a$ and $b$ and the angle $\theta$ between them, the third side $c$ satisfies the law of cosines $c^2 = a^2 + b^2 - 2ab\cos\theta$. Apply it to the triangle of @fig:angle-cosine, with sides $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{u} - \mathbf{v}$. By @eq:expand-square with $-\mathbf{v}$ in place of $\mathbf{v}$,
$$ \lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 . $$
Compare the two formulas: $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$. In the plane and in space this is a fact about triangles. In $\mathbb{R}^n$ we turn it around and use it to define the angle.

::: figure fig:angle-cosine {fig=a1-angle-cosine width=0.65}
The triangle with sides $\mathbf{u} = (4, 1)$, $\mathbf{v} = (1, 3)$ and $\mathbf{u} - \mathbf{v}$, of lengths $a$, $b$ and $c$. The law of cosines $c^2 = a^2 + b^2 - 2ab\cos\theta$ on this triangle gives $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$.
:::

::: definition def:angle (Angle)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^n$, both different from $\mathbf{0}$. The **angle** between them is the number $\theta$ with $0 \leq \theta \leq \pi$ and
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert} . $$
:::

::: lean def:angle
:::

The definition needs @thm:cauchy-schwarz: the quotient lies between $-1$ and $1$, so there is exactly one such $\theta$. The angle is $\pi/2$ exactly when $\mathbf{u} \cdot \mathbf{v} = 0$, so for vectors different from $\mathbf{0}$, orthogonal means "at the angle $\pi/2$". The angle is 0 when $\mathbf{v}$ is a positive multiple of $\mathbf{u}$, and $\pi$ when it is a negative multiple.

::: example ex:angles (Two angles)
For $\mathbf{u} = (2, 1)$ and $\mathbf{v} = (1, 3)$: $\mathbf{u} \cdot \mathbf{v} = 5$, $\lVert \mathbf{u} \rVert = \sqrt5$ and $\lVert \mathbf{v} \rVert = \sqrt{10}$, so $\cos\theta = 5 / \sqrt{50} = 1/\sqrt2$ and $\theta = \pi/4$, or 45 degrees. For the triangle of @fig:angle-cosine, $\cos\theta = 7 / \sqrt{170} \approx 0.537$ and $\theta \approx 57.5$ degrees.
:::

## The triangle inequality

The straight side of a triangle is never longer than the path along the other two sides. In @fig:triangle-inequality, the path is first $\mathbf{u}$, then $\mathbf{v}$, and the straight side is $\mathbf{u} + \mathbf{v}$.

::: figure fig:triangle-inequality {fig=a1-triangle-inequality width=0.6}
The triangle inequality: the arrow $\mathbf{u} + \mathbf{v}$ is never longer than the path $\mathbf{u}$ then $\mathbf{v}$. The two lengths are equal only when $\mathbf{u}$ and $\mathbf{v}$ point the same way.
:::

::: theorem thm:triangle-inequality (Triangle inequality)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^n$. Then $\lVert \mathbf{u} + \mathbf{v} \rVert \leq \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$.
:::

::: proof
By @eq:expand-square and @thm:cauchy-schwarz,
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 \leq \lVert \mathbf{u} \rVert^2 + 2 \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = \left( \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert \right)^2 . $$
Both $\lVert \mathbf{u} + \mathbf{v} \rVert$ and $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ are at least 0, so we can take square roots and keep the inequality.
:::

::: lean thm:triangle-inequality
:::

The same expansion gives one more identity, which compares the two diagonals of a parallelogram with its sides, as in @fig:parallelogram-law.

::: proposition prop:parallelogram-law (Parallelogram law)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^n$. Then
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2 . $$
:::

::: proof
Add the expansion @eq:expand-square of $\lVert \mathbf{u} + \mathbf{v} \rVert^2$ and the expansion of $\lVert \mathbf{u} - \mathbf{v} \rVert^2$ above. The terms $2\, \mathbf{u} \cdot \mathbf{v}$ and $-2\, \mathbf{u} \cdot \mathbf{v}$ cancel.
:::

::: lean prop:parallelogram-law
:::

::: figure fig:parallelogram-law {fig=a1-parallelogram-law width=0.65}
The parallelogram law. The squares of the two diagonals $\mathbf{u} + \mathbf{v}$ and $\mathbf{u} - \mathbf{v}$ add up to the squares of the four sides.
:::

::: pitfall
The length of a sum is not the sum of the lengths. For $\mathbf{u} = (3, 0)$ and $\mathbf{v} = (0, 4)$, $\lVert \mathbf{u} + \mathbf{v} \rVert = 5$, but $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert = 7$. @exr:triangle-equality-case asks when the two numbers are equal.
:::

::: pitfall
The formula for the angle needs both vectors different from $\mathbf{0}$. The zero vector has no direction, and it has no angle with any vector, although it is orthogonal to each of them.
:::

::: check chk:dot-product
1. Compute $(1, -2, 2) \cdot (3, 0, 4)$ and the lengths of both vectors.
2. Find the unit vector in the direction of $(1, -2, 2)$.
3. Find the angle between $(1, 0)$ and $(-1, 1)$.
4. For which $h$ are $(h, 2)$ and $(3, -6)$ orthogonal?
:::
