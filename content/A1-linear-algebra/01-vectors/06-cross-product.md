---
title: The cross product
---

In @ex:plane-three-points we needed a vector orthogonal to both $\mathbf{a} = (-3, 2, 0)$ and $\mathbf{b} = (-3, 0, 1)$, and we found $(2, 3, 6)$ by solving two equations. In $\mathbb{R}^3$ there is a formula that gives such a vector at once. Solve $\mathbf{a} \cdot \mathbf{x} = 0$ and $\mathbf{b} \cdot \mathbf{x} = 0$ for general $\mathbf{a}$ and $\mathbf{b}$ by elimination, and one solution is the vector of the next definition. Each entry uses the two entries of $\mathbf{a}$ and $\mathbf{b}$ in the other two places.

::: definition def:cross-product (Cross product)
Let $\mathbf{u} = (u_1, u_2, u_3)$ and $\mathbf{v} = (v_1, v_2, v_3)$ be vectors in $\mathbb{R}^3$. Their **cross product** is the vector
$$ \mathbf{u} \times \mathbf{v} = (u_2 v_3 - u_3 v_2,\; u_3 v_1 - u_1 v_3,\; u_1 v_2 - u_2 v_1) . $$
:::

::: lean def:cross-product
:::

Here is a way to remember the formula. Entry 1 uses the places 2 and 3, entry 2 uses 3 and 1, and entry 3 uses 1 and 2, in the cyclic order $1 \to 2 \to 3 \to 1$. For the vectors of the opening,
$$ (-3, 2, 0) \times (-3, 0, 1) = (2 \cdot 1 - 0 \cdot 0,\; 0 \cdot (-3) - (-3) \cdot 1,\; (-3) \cdot 0 - 2 \cdot (-3)) = (2, 3, 6) , $$
the normal vector of @ex:plane-three-points. For the standard unit vectors, $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3$, $\mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1$ and $\mathbf{e}_3 \times \mathbf{e}_1 = \mathbf{e}_2$.

::: example ex:cross-area (A cross product and an area)
For $\mathbf{u} = (2, 0, 0)$ and $\mathbf{v} = (1, \tfrac32, 0)$, $\mathbf{u} \times \mathbf{v} = (0 - 0,\; 0 - 0,\; 3 - 0) = (0, 0, 3)$. Both vectors lie in the $xy$-plane, and their cross product stands upright on it. The parallelogram on $\mathbf{u}$ and $\mathbf{v}$ has base 2 and height $\tfrac32$, so its area is 3, the length of $\mathbf{u} \times \mathbf{v}$. @fig:cross-area shows the picture.
:::

::: figure fig:cross-area {fig=a1-cross-area width=0.5}
The cross product $\mathbf{u} \times \mathbf{v} = (0, 0, 3)$ of $\mathbf{u} = (2, 0, 0)$ and $\mathbf{v} = (1, \tfrac32, 0)$ stands at right angles on the parallelogram of $\mathbf{u}$ and $\mathbf{v}$. Its length 3 is the area of the parallelogram.
:::

The cross product is a product of two vectors in $\mathbb{R}^3$ only. Its value is a vector, not a number. For $(1, 2, 3)$ and $(2, 4, 6)$ it is $(12 - 12, 6 - 6, 4 - 4) = \mathbf{0}$: two vectors on one line span no parallelogram, and the area is 0.

::: proposition prop:cross-rules (Rules of the cross product)
Let $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ be vectors in $\mathbb{R}^3$ and let $c$ be a real number. Then:

1. $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$, and in particular $\mathbf{u} \times \mathbf{u} = \mathbf{0}$;
2. $(\mathbf{u} + \mathbf{v}) \times \mathbf{w} = \mathbf{u} \times \mathbf{w} + \mathbf{v} \times \mathbf{w}$;
3. $(c\mathbf{u}) \times \mathbf{v} = c(\mathbf{u} \times \mathbf{v})$.
:::

::: proof
For rule 1, swap $\mathbf{u}$ and $\mathbf{v}$ in the definition: entry 1 becomes $v_2 u_3 - v_3 u_2 = -(u_2 v_3 - u_3 v_2)$, and the other two entries change sign in the same way. With $\mathbf{v} = \mathbf{u}$ this gives $\mathbf{u} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{u})$, so $\mathbf{u} \times \mathbf{u} = \mathbf{0}$. Rules 2 and 3 hold because each entry of $\mathbf{u} \times \mathbf{v}$ is a sum of products $\pm u_i v_j$, and such an expression is linear in $\mathbf{u}$: for example $(u_2 + v_2) w_3 - (u_3 + v_3) w_2 = (u_2 w_3 - u_3 w_2) + (v_2 w_3 - v_3 w_2)$.
:::

::: lean prop:cross-rules
:::

## Orthogonality and area

The next statement is the reason for the formula. It says that the cross product does what @ex:cross-area showed: it is orthogonal to both factors, and its length is an area.

::: proposition prop:cross-orthogonal (The cross product is orthogonal and measures area)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors in $\mathbb{R}^3$. Then:

1. $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{u} = 0$ and $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{v} = 0$;
2. $\lVert \mathbf{u} \times \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2$.

If $\mathbf{u}$ and $\mathbf{v}$ are different from $\mathbf{0}$ and $\theta$ is the angle between them, then $\lVert \mathbf{u} \times \mathbf{v} \rVert = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \sin\theta$, which is the area of the parallelogram on $\mathbf{u}$ and $\mathbf{v}$.
:::

::: proof
For part 1, expand:
$$ (\mathbf{u} \times \mathbf{v}) \cdot \mathbf{u} = (u_2 v_3 - u_3 v_2) u_1 + (u_3 v_1 - u_1 v_3) u_2 + (u_1 v_2 - u_2 v_1) u_3 . $$
The six products cancel in pairs: $u_1 u_2 v_3$ with $-u_1 u_2 v_3$, and so on. The product with $\mathbf{v}$ is 0 by the same count, or by rule 1 of @prop:cross-rules, since $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{v} = -(\mathbf{v} \times \mathbf{u}) \cdot \mathbf{v}$.

For part 2, the left side is the sum of the squares $(u_i v_j - u_j v_i)^2$ over the three pairs $i < j$ of places. On the right side, multiply out:
$$ \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2 = \sum_{i, j} u_i^2 v_j^2 - \sum_{i, j} u_i v_i u_j v_j . $$
The terms with $i = j$ cancel. Each pair $i < j$ keeps $u_i^2 v_j^2 + u_j^2 v_i^2 - 2 u_i v_i u_j v_j = (u_i v_j - u_j v_i)^2$, so both sides are equal.

For the area, @def:angle gives $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$, and part 2 becomes $\lVert \mathbf{u} \times \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 (1 - \cos^2\theta) = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 \sin^2\theta$. Since $0 \leq \theta \leq \pi$, $\sin\theta \geq 0$, and we can take square roots. The parallelogram has base $\lVert \mathbf{u} \rVert$ and height $\lVert \mathbf{v} \rVert \sin\theta$, so this is its area.
:::

Part 2 is [Lagrange's identity]{.idx}. With @thm:cauchy-schwarz it shows that $\mathbf{u} \times \mathbf{v} = \mathbf{0}$ exactly when one of the vectors is a multiple of the other, as for $(1, 2, 3)$ and $(2, 4, 6)$.

::: lean prop:cross-orthogonal
:::

Two vectors have two unit directions orthogonal to both, and the formula picks one of them. The choice follows the [right-hand rule]{.idx}, which @rem:right-hand states.

::: remark rem:right-hand (The right-hand rule)
Point the fingers of your right hand along $\mathbf{u}$ and bend them towards $\mathbf{v}$. If $\mathbf{u} \times \mathbf{v} \neq \mathbf{0}$, your thumb points along $\mathbf{u} \times \mathbf{v}$. This holds for $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3$ when the axes are drawn as in this chapter, and it stays true when $\mathbf{u}$ and $\mathbf{v}$ move without ever lying on one line. The exact form of this statement needs determinants, and Chapter 7 gives it.
:::

## The triple product

Three vectors $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ in $\mathbb{R}^3$ are the edges of a box with parallelograms as faces. Take the parallelogram on $\mathbf{u}$ and $\mathbf{v}$ as the base. Its area is $\lVert \mathbf{u} \times \mathbf{v} \rVert$, and the height of the box is the length of the shadow of $\mathbf{w}$ on the normal $\mathbf{u} \times \mathbf{v}$. By @sec:dot-length-angle that shadow has length $|\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})| / \lVert \mathbf{u} \times \mathbf{v} \rVert$. So the volume, base times height, is the number $|\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})|$.

::: proposition prop:triple-product (The triple product)
Let $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ be vectors in $\mathbb{R}^3$. Then
$$ \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = u_1 v_2 w_3 + u_2 v_3 w_1 + u_3 v_1 w_2 - u_1 v_3 w_2 - u_2 v_1 w_3 - u_3 v_2 w_1 , $$
and $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = \mathbf{v} \cdot (\mathbf{w} \times \mathbf{u}) = \mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})$.
:::

::: proof
By the definition,
$$ \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = u_1 (v_2 w_3 - v_3 w_2) + u_2 (v_3 w_1 - v_1 w_3) + u_3 (v_1 w_2 - v_2 w_1) , $$
which is the six-term formula. Rename the vectors in the cyclic order $\mathbf{u} \to \mathbf{v} \to \mathbf{w} \to \mathbf{u}$: the three terms with a plus sign go to each other, and so do the three terms with a minus sign. So the formula, and with it the number, does not change.
:::

::: lean prop:triple-product
:::

The number $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ is the **triple product** of $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. The six-term formula is the [[determinant>|determinant]] of the 3 by 3 array with rows $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. Chapter 7 defines determinants of each size and proves this again in that setting.

::: example ex:triple-product (A volume)
Take $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 3, 0)$ and $\mathbf{w} = (1, 1, 2)$, the box of @fig:triple-product. Then $\mathbf{v} \times \mathbf{w} = (3 \cdot 2 - 0 \cdot 1,\; 0 \cdot 1 - 1 \cdot 2,\; 1 \cdot 1 - 3 \cdot 1) = (6, -2, -2)$ and $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = 12$. Check with base times height: $\mathbf{u} \times \mathbf{v} = (0, 0, 6)$, so the base has area 6, and the height of $\mathbf{w}$ over the $xy$-plane is 2. The volume is $6 \cdot 2 = 12$.
:::

::: figure fig:triple-product {fig=a1-triple-product width=0.45}
The box on $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 3, 0)$ and $\mathbf{w} = (1, 1, 2)$. The tinted base has area 6, and the dashed segment is the height 2 of $\mathbf{w}$ over the base. The volume $6 \cdot 2 = 12$ is the triple product $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$. The dotted edges are hidden behind the box.
:::

The triple product is 0 exactly when the box is flat, that is, when the three vectors lie in one plane through the origin. This gives a test for the question of @sec:linear-combinations: three vectors in $\mathbb{R}^3$ span all of $\mathbb{R}^3$ when their triple product is not 0. For $\mathbf{w}_1 = (1, 0, 1)$, $\mathbf{w}_2 = (0, 1, 1)$ and $\mathbf{w}_3 = (1, 1, 2)$, the triple product is $1 \cdot (2 - 1) + 0 + 1 \cdot (0 - 1) = 0$, and @ex:three-vectors found that they span only a plane. Chapter 7 proves this test for any number of vectors.

::: pitfall
The cross product is not associative. $(\mathbf{e}_1 \times \mathbf{e}_1) \times \mathbf{e}_2 = \mathbf{0} \times \mathbf{e}_2 = \mathbf{0}$, but $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = \mathbf{e}_1 \times \mathbf{e}_3 = -\mathbf{e}_2$. Always write the brackets.
:::

::: pitfall
The order matters: $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$. A sign error in the cross product turns a normal vector to the opposite direction, against the right-hand rule, but the vector stays on the same line.
:::

::: check chk:cross-product
1. Compute $(1, 0, 0) \times (0, 0, 1)$ and check it with the right-hand rule.
2. Find the area of the triangle with corners $(0, 0, 0)$, $(1, 2, 0)$ and $(3, 1, 0)$.
3. Do $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 0, -1)$ lie in one plane through the origin?
:::
