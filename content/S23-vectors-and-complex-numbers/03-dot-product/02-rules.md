---
title: Rules of the dot product
---

We compute with sums and multiples by the rules of Chapter 1. The dot product has rules of its own. Most of them look like the rules for products of numbers, but not all.

::: proposition prop:dot-rules (Rules of the dot product)
Let $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{w}$ be vectors and let $t$ be a number. Then

(a) $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$;

(b) $\mathbf{u} \cdot (\mathbf{v} + \mathbf{w}) = \mathbf{u} \cdot \mathbf{v} + \mathbf{u} \cdot \mathbf{w}$;

(c) $(t\mathbf{u}) \cdot \mathbf{v} = t(\mathbf{u} \cdot \mathbf{v}) = \mathbf{u} \cdot (t\mathbf{v})$;

(d) $\mathbf{v} \cdot \mathbf{v} \ge 0$, and $\mathbf{v} \cdot \mathbf{v} = 0$ only for $\mathbf{v} = \mathbf{0}$.
:::

::: proof
Each rule follows from @eq:dot-coordinates and a rule of numbers. For (a), $u_1 v_1 + u_2 v_2 = v_1 u_1 + v_2 u_2$. For (b),
$$ u_1(v_1 + w_1) + u_2(v_2 + w_2) = (u_1 v_1 + u_2 v_2) + (u_1 w_1 + u_2 w_2). $$
For (c), $(t u_1) v_1 + (t u_2) v_2 = t(u_1 v_1 + u_2 v_2)$, and the same for $u_1 (t v_1) + u_2 (t v_2)$. For (d), $v_1^2 + v_2^2$ is a sum of two squares. It is 0 only when $v_1 = 0$ and $v_2 = 0$.
:::

::: lean prop:dot-rules
:::

With (a) and (b), the dot product of two sums expands as a product of two brackets of numbers. Each term of the first bracket meets each term of the second.

::: example ex:dot-expand
For all vectors $\mathbf{u}$ and $\mathbf{v}$:
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} + \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} + \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{u} + \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-square-sum}
In the same way,
$$ \lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2, \qquad (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-square-difference}
These are the formulas $(a + b)^2$, $(a - b)^2$ and $(a + b)(a - b)$ of algebra, with dot products in place of products.
:::

The identities give facts of geometry with no picture of the angles. Here is one about the parallelogram.

::: example ex:dot-diagonals
In a parallelogram with sides $\mathbf{u}$ and $\mathbf{v}$, the diagonals are $\mathbf{u} + \mathbf{v}$ and $\mathbf{u} - \mathbf{v}$ (@fig:dot-diagonals). Add the first two identities:
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2. $$
So the squares of the two diagonals add up to the squares of the four sides. For a rectangle with sides 3 and 4 both diagonals are 5, and $25 + 25 = 2 \cdot 9 + 2 \cdot 16$.
:::

::: figure fig:dot-diagonals {fig=s23-dot-diagonals width=0.6}
A parallelogram with sides $\mathbf{u} = (4, 1)$ and $\mathbf{v} = (1, 3)$. Its diagonals are $\mathbf{u} + \mathbf{v} = (5, 4)$ and $\mathbf{u} - \mathbf{v} = (3, -2)$, and $41 + 13 = 2 \cdot 17 + 2 \cdot 10$.
:::

## Rules that fail

Two rules of numbers have no copy for the dot product.

For numbers, $ab = ac$ with $a \ne 0$ gives $b = c$. For vectors this fails. Let $\mathbf{u} = (2, 1)$, $\mathbf{v} = (3, 0)$ and $\mathbf{w} = (1, 4)$. Then $\mathbf{u} \cdot \mathbf{v} = 6$ and $\mathbf{u} \cdot \mathbf{w} = 2 + 4 = 6$, but $\mathbf{v} \ne \mathbf{w}$. @fig:dot-no-cancel shows why: the dot product with $\mathbf{u}$ only measures how far a vector goes in the direction of $\mathbf{u}$. Section 4 makes this exact.

::: figure fig:dot-no-cancel {fig=s23-dot-no-cancel width=0.55}
The vectors $\mathbf{v} = (3, 0)$ and $\mathbf{w} = (1, 4)$ have the same dot product 6 with $\mathbf{u} = (2, 1)$. Their arrows from $O$ end on one line at a right angle to $\mathbf{u}$. Each vector that ends on this line has dot product 6 with $\mathbf{u}$.
:::

::: pitfall pit:dot-no-cancel (No cancelling in a dot product)
From $\mathbf{u} \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{w}$ you may not conclude $\mathbf{v} = \mathbf{w}$, even when $\mathbf{u} \ne \mathbf{0}$. You may conclude $\mathbf{u} \cdot (\mathbf{v} - \mathbf{w}) = 0$, by rule (b). Also there is no division by a vector: $\mathbf{u} \cdot \mathbf{v} = 6$ does not give $\mathbf{v} = 6 / \mathbf{u}$.
:::

The second rule that fails is the law $(ab)c = a(bc)$. For vectors, $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ is a multiple of $\mathbf{w}$, and $\mathbf{u}\,(\mathbf{v} \cdot \mathbf{w})$ is a multiple of $\mathbf{u}$. These are different vectors in general. With $\mathbf{u} = \mathbf{e}_1$, $\mathbf{v} = \mathbf{e}_1$ and $\mathbf{w} = \mathbf{e}_2$, the first is $\mathbf{e}_2$ and the second is $\mathbf{0}$.

::: check chk:dot-rules
1. Let $\lVert \mathbf{u} \rVert = 2$, $\lVert \mathbf{v} \rVert = 5$ and $\mathbf{u} \cdot \mathbf{v} = 3$. Find $\lVert \mathbf{u} + \mathbf{v} \rVert^2$ and $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v})$.
2. Expand $(2\mathbf{u} - \mathbf{v}) \cdot \mathbf{w}$.
3. Find a vector $\mathbf{w} \ne (0, 5)$ with $(1, 1) \cdot \mathbf{w} = (1, 1) \cdot (0, 5)$.
:::
