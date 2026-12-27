---
title: Linear maps
---

A matrix $A$ turns each vector $\mathbf{x}$ into the vector $A\mathbf{x}$, and by @prop:mulvec-linear it keeps sums and multiples. In @rem:every-linear-map we saw the converse: each map of $\mathbb{R}^n$ to $\mathbb{R}^m$ that keeps sums and multiples comes from a matrix. Chapter 4 brought many more vector spaces, such as the polynomials, the matrices and the functions. The maps between them that keep sums and multiples are the subject of this chapter.

::: definition def:linear-map (Linear map)
Let $V$ and $W$ be vector spaces. A map $T$ from $V$ to $W$ is a **linear map** if
$$ T(\mathbf{u} + \mathbf{v}) = T\mathbf{u} + T\mathbf{v} \qquad \text{and} \qquad T(c\mathbf{v}) = c\,T\mathbf{v} $$
for all vectors $\mathbf{u}$, $\mathbf{v}$ of $V$ and each number $c$.
:::

We write $T \colon V \to W$. The space $V$ is the [domain]{.idx} of $T$ and $W$ is its [target]{.idx}. We write $T\mathbf{v}$ or $T(\mathbf{v})$ for the value of $T$ at $\mathbf{v}$, and call it the image of $\mathbf{v}$ under $T$. A linear map of a space $V$ to itself is a [linear operator]{.idx} on $V$, or an operator for short. Some books say linear transformation in place of linear map. The two names mean the same thing.

The two rules say that it does not matter whether we first combine and then apply $T$, or first apply $T$ and then combine. Three more rules follow from them.

::: proposition prop:linear-map-rules (Rules for linear maps)
Let $T \colon V \to W$ be linear. Then $T\mathbf{0} = \mathbf{0}$ and $T(-\mathbf{v}) = -T\mathbf{v}$ for each $\mathbf{v}$ in $V$. For vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ of $V$ and numbers $c_1, \dots, c_n$,
$$ T(c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n) = c_1\,T\mathbf{v}_1 + \dots + c_n\,T\mathbf{v}_n . $$ {#eq:linear-combination-map}
:::

::: proof
By @prop:scalar-rules, $\mathbf{0} = 0\mathbf{0}$ in $V$, so $T\mathbf{0} = T(0\mathbf{0}) = 0\,T\mathbf{0} = \mathbf{0}$, again by @prop:scalar-rules in $W$. In the same way $-\mathbf{v} = (-1)\mathbf{v}$, so $T(-\mathbf{v}) = (-1)T\mathbf{v} = -T\mathbf{v}$. For @eq:linear-combination-map we use induction on $n$. For $n = 1$ it is the second rule of linearity. For $n > 1$, the first rule splits off the last term, $T(\sum_{i<n} c_i\mathbf{v}_i + c_n\mathbf{v}_n) = T(\sum_{i<n} c_i\mathbf{v}_i) + T(c_n\mathbf{v}_n)$. Induction turns the first part into $\sum_{i<n} c_i\,T\mathbf{v}_i$, and the second rule turns the second part into $c_n\,T\mathbf{v}_n$.
:::

::: lean prop:linear-map-rules
:::

So a linear map sends each linear combination to the same combination of the images. This is the property that all of the chapter uses. The test $T\mathbf{0} = \mathbf{0}$ is also a quick way to see that a map is not linear.

## Examples

Linear maps are everywhere in mathematics. Here are the ones that this chapter uses again.

::: example ex:linear-map-examples (Linear maps)
1. Each $m \times n$ matrix $A$ gives the linear map $\mathbf{x} \mapsto A\mathbf{x}$ of $\mathbb{R}^n$ to $\mathbb{R}^m$, by @prop:mulvec-linear. We use the same letter $A$ for the matrix and for this map.
2. The [zero map]{.idx} sends each vector to $\mathbf{0}$. The [identity map]{.idx} $I \colon V \to V$ sends each vector to itself. For a number $c$, the map $\mathbf{v} \mapsto c\mathbf{v}$ is linear too.
3. The derivative $D \colon \mathcal{P}_n \to \mathcal{P}_n$, $Dp = p'$, is linear, because $(p + q)' = p' + q'$ and $(cp)' = cp'$. For example $D(1 + 4x - x^3) = 4 - 3x^2$.
4. Integration from 0 is the map $J \colon \mathcal{P}_n \to \mathcal{P}_{n+1}$ with $(Jp)(x) = \int_0^x p(t)\,dt$. It is linear because integrals keep sums and multiples. For example $J(1 + 2x) = x + x^2$.
5. Fix a number $a$. [Evaluation]{.idx} at $a$ is the map $\mathcal{P}_n \to \mathbb{R}$, $p \mapsto p(a)$. It is linear, because $(p + q)(a) = p(a) + q(a)$ and $(cp)(a) = c\,p(a)$.
6. The transpose $A \mapsto A^{\mathsf T}$ is a linear map of $\mathbb{R}^{m \times n}$ to $\mathbb{R}^{n \times m}$, and the trace $A \mapsto \operatorname{tr} A$, the sum of the diagonal entries of a square matrix, is a linear map of $\mathbb{R}^{n \times n}$ to $\mathbb{R}$.
7. On the space of sequences $(a_1, a_2, a_3, \dots)$ of numbers, the [left shift]{.idx} $L(a_1, a_2, a_3, \dots) = (a_2, a_3, a_4, \dots)$ and the [right shift]{.idx} $R(a_1, a_2, a_3, \dots) = (0, a_1, a_2, \dots)$ are linear.
:::

In each case the check is the same: the operation on the left of the two rules is done entry by entry, or term by term, so it respects sums and multiples. For the derivative and the integral, the rules are the sum rule and the constant factor rule of calculus. Linear algebra gives these old rules one name.

## Maps that are not linear

Most maps are not linear. @fig:not-linear shows two maps of the plane that fail. A translation $\mathbf{v} \mapsto \mathbf{v} + \mathbf{t}$ with $\mathbf{t} \ne \mathbf{0}$ moves the origin, so it breaks $T\mathbf{0} = \mathbf{0}$. The map $(x, y) \mapsto (x, y + x^2/4)$ keeps the origin, but it bends straight lines into parabolas. A linear map sends the line $\mathbf{p} + t\mathbf{d}$ to the set of the points $T\mathbf{p} + t\,T\mathbf{d}$, which is a line or, if $T\mathbf{d} = \mathbf{0}$, a single point.

::: figure fig:not-linear {fig=a1-not-linear width=0.95}
Two maps of the plane that are not linear, each drawn by the image of a square grid. (a) The translation by $(1, 0.5)$ keeps the grid square, but it moves the origin, marked by the dot. (b) The map $(x, y) \mapsto (x, y + x^2/4)$ keeps the origin, but it bends the horizontal grid lines to parabolas.
:::

::: example ex:not-linear (Three maps that are not linear)
The map $f(x) = x^2$ of $\mathbb{R}$ to $\mathbb{R}$ is not linear: $f(1 + 1) = 4$, but $f(1) + f(1) = 2$. The map $T(x, y) = (xy, x)$ of $\mathbb{R}^2$ to itself is not linear: $T(2(1, 1)) = (4, 2)$, but $2T(1, 1) = (2, 2)$. The map $p \mapsto p + 1$ of $\mathcal{P}_2$ to itself is not linear, since it sends the zero polynomial to $1$.
:::

::: pitfall pit:affine-not-linear
In school a function $f(x) = mx + b$ is called linear, since its graph is a line. In linear algebra it is linear only for $b = 0$, because $f(0) = b$. For $b \ne 0$ it is an [affine map]{.idx}: a linear map followed by a translation. @sec:graphics shows how to treat affine maps with matrices.
:::

::: pitfall pit:one-rule-not-enough
Both rules of @def:linear-map are needed. The map $T(x, y) = (x^3 + y^3)^{1/3}$ of $\mathbb{R}^2$ to $\mathbb{R}$, with the real cube root, satisfies $T(c\mathbf{v}) = c\,T\mathbf{v}$ for each $c$. But $T(1, 0) + T(0, 1) = 2$, while $T(1, 1) = 2^{1/3}$. So it is not linear.
:::

## Composition

If $T \colon V \to W$ and $S \colon W \to U$, we can apply $T$ first and $S$ second. The result is the [composition]{.idx} $S \circ T \colon V \to U$, $(S \circ T)\mathbf{v} = S(T\mathbf{v})$. We often write $ST$ for $S \circ T$. As with matrices, $ST$ means: first $T$, then $S$.

::: proposition prop:composition-linear (Composition)
If $T \colon V \to W$ and $S \colon W \to U$ are linear, then $S \circ T$ is linear.
:::

::: proof
For $\mathbf{u}$, $\mathbf{v}$ in $V$, $S(T(\mathbf{u} + \mathbf{v})) = S(T\mathbf{u} + T\mathbf{v}) = S(T\mathbf{u}) + S(T\mathbf{v})$, by linearity of $T$ and then of $S$. In the same way $S(T(c\mathbf{v})) = S(c\,T\mathbf{v}) = c\,S(T\mathbf{v})$.
:::

::: lean prop:composition-linear
:::

For the maps of matrices, @thm:product-composition says that $A \circ B$ is the map of $AB$. For other spaces composition gives new maps. The composition $DJ$ on $\mathcal{P}_n$ is the identity, since the derivative of $\int_0^x p$ is $p$. The other order is not: $JD$ sends $p$ to $p - p(0)$, and $JD(1 + x) = x$. Composition of linear maps is associative, since composition of any maps is, but it is not commutative.

Linear maps can also be added and multiplied by numbers. For $S, T \colon V \to W$, the sum $S + T$ is the map $\mathbf{v} \mapsto S\mathbf{v} + T\mathbf{v}$, and $cT$ is the map $\mathbf{v} \mapsto c\,T\mathbf{v}$. Both are linear, and with these operations the linear maps of $V$ to $W$ form a vector space, which we write $\mathcal{L}(V, W)$. Its zero vector is the zero map. @exr:space-of-maps finds its dimension.

## A linear map is fixed by a basis

A linear map is a large object: it has a value at each of the infinitely many vectors of $V$. But @eq:linear-combination-map shows that the values at a few vectors fix all others. If $\mathbf{v}_1, \dots, \mathbf{v}_n$ span $V$, then each $\mathbf{v}$ is a combination $\sum c_i\mathbf{v}_i$, and $T\mathbf{v} = \sum c_i\,T\mathbf{v}_i$. For a [[basis]] we can also choose the values freely.

::: proposition prop:map-from-basis (A map is fixed by a basis)
Let $\mathbf{v}_1, \dots, \mathbf{v}_n$ be a basis of $V$, and let $\mathbf{w}_1, \dots, \mathbf{w}_n$ be any vectors of $W$. There is exactly one linear map $T \colon V \to W$ with $T\mathbf{v}_i = \mathbf{w}_i$ for $i = 1, \dots, n$.
:::

::: proof
By @prop:unique-combination, each $\mathbf{v}$ in $V$ is $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ for exactly one list of numbers $c_i$. Define $T\mathbf{v} = c_1\mathbf{w}_1 + \dots + c_n\mathbf{w}_n$. Then $T\mathbf{v}_i = \mathbf{w}_i$, since $\mathbf{v}_i$ has the coefficient 1 at place $i$ and 0 elsewhere. If $\mathbf{u} = \sum a_i\mathbf{v}_i$ and $\mathbf{v} = \sum c_i\mathbf{v}_i$, then $\mathbf{u} + \mathbf{v} = \sum (a_i + c_i)\mathbf{v}_i$, so $T(\mathbf{u} + \mathbf{v}) = \sum (a_i + c_i)\mathbf{w}_i = T\mathbf{u} + T\mathbf{v}$. In the same way $T(c\mathbf{v}) = c\,T\mathbf{v}$, so $T$ is linear. If $S$ is a second linear map with $S\mathbf{v}_i = \mathbf{w}_i$, then by @eq:linear-combination-map $S\mathbf{v} = \sum c_i\,S\mathbf{v}_i = \sum c_i\mathbf{w}_i = T\mathbf{v}$ for each $\mathbf{v}$, so $S = T$.
:::

::: lean prop:map-from-basis
:::

The basis is needed in both halves. If the $\mathbf{v}_i$ do not span $V$, the values on them do not fix $T$. If they are dependent, the values cannot be chosen freely: for $\mathbf{v}_2 = 2\mathbf{v}_1$ a linear map must have $T\mathbf{v}_2 = 2\,T\mathbf{v}_1$.

::: example ex:map-from-basis (A map defined on a basis)
On $\mathcal{P}_2$ with the basis $1, x, x^2$, ask for the linear map $T \colon \mathcal{P}_2 \to \mathbb{R}^2$ with $T1 = (1, 0)$, $Tx = (1, 1)$ and $Tx^2 = (0, 2)$. By @prop:map-from-basis there is exactly one, and $T(a + bx + cx^2) = a(1, 0) + b(1, 1) + c(0, 2) = (a + b,\ b + 2c)$. For example $T(3 - x + x^2) = (2, 1)$.
:::

The Lean library of this book defines a linear map as a function with the two properties of @def:linear-map, and proves that this is Mathlib's `IsLinearMap`. Mathlib works with the type `V →ₗ[K] W` of the maps that come with a proof of linearity, over any field `K`, and the library uses that type from @sec:kernel-and-image on.

::: lean def:linear-map
:::

::: check chk:linear-maps
1. Which of these maps of $\mathbb{R}^2$ to $\mathbb{R}^2$ are linear: $(x, y) \mapsto (y, x)$, $(x, y) \mapsto (x + 1, y)$, $(x, y) \mapsto (|x|, y)$, $(x, y) \mapsto (2x - y, 0)$?
2. A linear map $T$ of $\mathbb{R}^2$ to $\mathbb{R}^2$ has $T(1, 1) = (3, 1)$ and $T(1, -1) = (1, -1)$. Find $T(2, 0)$ and $T(0, 1)$.
3. Show that $p \mapsto xp$ is a linear map of $\mathcal{P}_2$ to $\mathcal{P}_3$.
:::
