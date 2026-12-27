---
title: Inner products
---

How far apart are the functions $f(x) = 1$ and $g(x) = x$ on the interval $[0, 1]$? They agree at $x = 1$ and differ by 1 at $x = 0$, so the largest gap does not tell the whole story. A better measure adds up the squared gap over the whole interval, $\int_0^1 (1 - x)^2 \, dx = \tfrac13$, in the same way that the length of a vector in $\mathbb{R}^n$ adds up the squares of its entries. The integral $\int_0^1 f(x) g(x) \, dx$ then plays the part of the dot product. Chapter 1 proved the facts about lengths and angles from four rules of the dot product, and the integral obeys the same four rules. So every one of those facts holds for functions too. This section names the rules and checks them in three spaces.

## The rules

::: definition def:inner-product (Inner product)
Let $V$ be a real vector space. An **inner product** on $V$ assigns to each pair of vectors $\mathbf{u}$, $\mathbf{v}$ of $V$ a real number $\langle \mathbf{u}, \mathbf{v} \rangle$ such that for all $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ in $V$ and each real number $c$:

1. $\langle \mathbf{u}, \mathbf{v} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle$ (symmetry);
2. $\langle \mathbf{u} + \mathbf{w}, \mathbf{v} \rangle = \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{w}, \mathbf{v} \rangle$ and $\langle c\mathbf{u}, \mathbf{v} \rangle = c \langle \mathbf{u}, \mathbf{v} \rangle$ (linearity);
3. $\langle \mathbf{v}, \mathbf{v} \rangle \ge 0$, and $\langle \mathbf{v}, \mathbf{v} \rangle = 0$ only for $\mathbf{v} = \mathbf{0}$ (positivity).
:::

::: lean def:inner-product
:::

Rule 2 asks for linearity in the first slot. Symmetry moves it to the second slot: $\langle \mathbf{u}, \mathbf{v} + \mathbf{w} \rangle = \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{u}, \mathbf{w} \rangle$ and $\langle \mathbf{u}, c\mathbf{v} \rangle = c \langle \mathbf{u}, \mathbf{v} \rangle$. With $c = 0$, rule 2 gives $\langle \mathbf{0}, \mathbf{v} \rangle = 0$ for every $\mathbf{v}$.

::: definition def:inner-product-space (Inner product space)
An **inner product space** is a real vector space $V$ together with an inner product on $V$. The length of a vector $\mathbf{v}$ is $\lVert \mathbf{v} \rVert = \sqrt{\langle \mathbf{v}, \mathbf{v} \rangle}$, the distance from $\mathbf{u}$ to $\mathbf{v}$ is $\lVert \mathbf{u} - \mathbf{v} \rVert$, and $\mathbf{u}$ and $\mathbf{v}$ are [[orthogonal]] when $\langle \mathbf{u}, \mathbf{v} \rangle = 0$.
:::

::: lean def:inner-product-space
:::

The length is also called the [norm]{.idx} of $\mathbf{v}$. Positivity makes the square root possible, and it makes $\mathbf{0}$ the only vector of length 0. A vector of length 1 is a [[unit-vector|unit vector]], and for $\mathbf{v} \neq \mathbf{0}$ the vector $\mathbf{v} / \lVert \mathbf{v} \rVert$ is a unit vector, because $\lVert c\mathbf{v} \rVert = \sqrt{c^2 \langle \mathbf{v}, \mathbf{v} \rangle} = |c| \, \lVert \mathbf{v} \rVert$.

## Three spaces with inner products

::: example ex:orth-dot-product (The dot product)
On $\mathbb{R}^n$ the [[dot-product|dot product]] $\langle \mathbf{u}, \mathbf{v} \rangle = \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + \dots + u_n v_n$ is an inner product. Rules 1 and 2 are @prop:dot-product-rules, and rule 3 holds because $\mathbf{v} \cdot \mathbf{v} = v_1^2 + \dots + v_n^2$ is a sum of squares, which is 0 only when every $v_i$ is 0. In matrix form, $\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^{\mathsf T}\mathbf{v}$. When this chapter works in $\mathbb{R}^n$ and names no other inner product, it uses this one.
:::

::: example ex:orth-weighted (A weighted product)
Let $w_1, \dots, w_n$ be positive numbers. Then
$$ \langle \mathbf{u}, \mathbf{v} \rangle_w = w_1 u_1 v_1 + w_2 u_2 v_2 + \dots + w_n u_n v_n $$ {#eq:orth-weighted}
is an inner product on $\mathbb{R}^n$. Rules 1 and 2 hold for the same reasons as for the dot product. For rule 3, $\langle \mathbf{v}, \mathbf{v} \rangle_w = \sum w_i v_i^2$ is a sum of terms that are not negative, and it is 0 only when every $v_i$ is 0, because every $w_i > 0$. A weighted product measures data whose entries count with different weights: in Chapter 11 a measurement that we trust more gets a larger weight.
:::

::: example ex:orth-functions (Functions on an interval)
Let $V$ be the space of the continuous functions on $[0, 1]$. Sums and multiples of continuous functions are continuous, so $V$ is a subspace of the space $\mathcal{F}([0, 1])$ of @prop:function-space. Put
$$ \langle f, g \rangle = \int_0^1 f(x) g(x) \, dx . $$ {#eq:orth-integral}
Rules 1 and 2 follow from the rules of the integral. For rule 3, $\langle f, f \rangle = \int_0^1 f(x)^2 \, dx \ge 0$. If $f$ is not the zero function, then $f(x_0) \neq 0$ at some point $x_0$. Since $f$ is continuous, $f(x)^2 > \tfrac12 f(x_0)^2$ on an interval round $x_0$ of some length $\delta > 0$, so the integral is at least $\tfrac12 \delta f(x_0)^2 > 0$.
:::

In the space of functions the inner product is an area: the area under the graph of $f g$, with the parts below the axis counted as negative. Take $f(x) = 1$ and $g(x) = x$. Then
$$ \langle f, g \rangle = \int_0^1 x \, dx = \tfrac12, \qquad \lVert f \rVert^2 = \int_0^1 1 \, dx = 1, \qquad \lVert g \rVert^2 = \int_0^1 x^2 \, dx = \tfrac13 . $$
Panel (a) of @fig:function-angle shows the area $\tfrac12$. With $g(x) = x - \tfrac12$ in place of $x$, the area above the axis cancels the area below it, as panel (b) shows, and $\langle 1, x - \tfrac12 \rangle = \tfrac12 - \tfrac12 = 0$. The two functions are orthogonal.

::: figure fig:function-angle {fig=a1-function-angle width=0.95}
The inner product of two functions on $[0, 1]$ is the signed area under their product. (a) For $f = 1$ and $g = x$ the product is $x$, and the shaded area is $\tfrac12$. (b) For $f = 1$ and $g = x - \tfrac12$ the grey area below the axis cancels the shaded area above it, so the inner product is 0 and the functions are orthogonal.
:::

::: example ex:orth-not-inner (Products that are not inner products)
1. $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1 - u_2 v_2$ on $\mathbb{R}^2$ breaks rule 3, because $\langle \mathbf{e}_2, \mathbf{e}_2 \rangle = -1$.
2. $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1$ on $\mathbb{R}^2$ breaks rule 3 too, because $\langle \mathbf{e}_2, \mathbf{e}_2 \rangle = 0$ while $\mathbf{e}_2 \neq \mathbf{0}$.
3. $\langle p, q \rangle = p(0) q(0)$ on the polynomials of degree at most 1 gives $\langle x, x \rangle = 0$, so it breaks rule 3 in the same way. It measures the polynomials at one point only, and $x$ is 0 there.
:::

## Lengths and angles

The proofs in Chapter 1 of the Cauchy-Schwarz inequality, of the triangle inequality and of Pythagoras used only the three rules. So they hold in every inner product space. We give the proofs again in the new language, because the rest of the chapter rests on them.

::: proposition prop:orth-pythagoras (Pythagoras in an inner product space)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors of an inner product space. Then $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$. In particular, if $\mathbf{u}$ and $\mathbf{v}$ are orthogonal, then $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$.
:::

::: proof
By linearity in each slot and symmetry,
$$ \langle \mathbf{u} + \mathbf{v}, \mathbf{u} + \mathbf{v} \rangle = \langle \mathbf{u}, \mathbf{u} \rangle + \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{v}, \mathbf{u} \rangle + \langle \mathbf{v}, \mathbf{v} \rangle = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2 . $$
If $\langle \mathbf{u}, \mathbf{v} \rangle = 0$, the middle term is 0.
:::

::: lean prop:orth-pythagoras
:::

::: theorem thm:orth-cauchy-schwarz (Cauchy-Schwarz in an inner product space)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors of an inner product space. Then $|\langle \mathbf{u}, \mathbf{v} \rangle| \le \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$, with equality exactly when one of the two vectors is a multiple of the other. Also $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$.
:::

::: proof
If $\mathbf{u} = \mathbf{0}$, both sides are 0 and $\mathbf{u} = 0\mathbf{v}$. Let $\mathbf{u} \neq \mathbf{0}$, and put $t = \langle \mathbf{v}, \mathbf{u} \rangle / \langle \mathbf{u}, \mathbf{u} \rangle$ and $\mathbf{r} = \mathbf{v} - t\mathbf{u}$. Then $\langle \mathbf{r}, \mathbf{u} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle - t \langle \mathbf{u}, \mathbf{u} \rangle = 0$, so $t\mathbf{u}$ and $\mathbf{r}$ are orthogonal. By @prop:orth-pythagoras,
$$ \lVert \mathbf{v} \rVert^2 = t^2 \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{r} \rVert^2 \ge t^2 \lVert \mathbf{u} \rVert^2 = \frac{\langle \mathbf{u}, \mathbf{v} \rangle^2}{\lVert \mathbf{u} \rVert^2} . $$
Multiply by $\lVert \mathbf{u} \rVert^2$ and take square roots. Equality holds exactly when $\mathbf{r} = \mathbf{0}$, that is, when $\mathbf{v} = t\mathbf{u}$. Conversely, if $\mathbf{v} = c\mathbf{u}$, then both sides equal $|c| \, \lVert \mathbf{u} \rVert^2$; and if $\mathbf{u} = c\mathbf{v}$ with $\mathbf{u} \neq \mathbf{0}$, then $c \neq 0$ and $\mathbf{v} = c^{-1}\mathbf{u}$.

For the triangle inequality, @prop:orth-pythagoras and the first part give $\lVert \mathbf{u} + \mathbf{v} \rVert^2 \le \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2$.
:::

::: lean thm:orth-cauchy-schwarz
:::

So for nonzero $\mathbf{u}$ and $\mathbf{v}$ the quotient $\langle \mathbf{u}, \mathbf{v} \rangle / (\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert)$ lies between $-1$ and $1$, and it is the cosine of exactly one [[angle]] $\theta$ in $[0, \pi]$, as in @def:angle. For $f = 1$ and $g = x$ on $[0, 1]$,
$$ \cos \theta = \frac{1/2}{1 \cdot (1/\sqrt3)} = \frac{\sqrt3}{2}, \qquad \theta = 30^\circ . $$
The angle between two functions has no picture of its own, but it obeys every law of angles in the plane, because any two vectors span a space of dimension at most 2.

::: example ex:orth-make-orthogonal (Making a polynomial orthogonal to 1)
On the polynomials of degree at most 2, use the inner product $\langle p, q \rangle = \int_{-1}^{1} p(x) q(x) \, dx$; the proof of @ex:orth-functions works on $[-1, 1]$ too. For which number $c$ is $x^2 - c$ orthogonal to the constant 1? We need
$$ \langle x^2 - c, 1 \rangle = \int_{-1}^{1} (x^2 - c) \, dx = \tfrac23 - 2c = 0, $$
so $c = \tfrac13$. Is $x^2 - \tfrac13$ also orthogonal to $x$? The product $x^3 - \tfrac13 x$ is an odd function, so its integral over $[-1, 1]$ is 0. And $\langle 1, x \rangle = \int_{-1}^1 x \, dx = 0$. So $1$, $x$ and $x^2 - \tfrac13$ are orthogonal to each other. @exr:orth-legendre continues this list.
:::

::: pitfall pit:orth-depends-on-product
Orthogonality depends on the inner product. The vectors $\mathbf{u} = (1, 1)$ and $\mathbf{v} = (3, -2)$ have $\mathbf{u} \cdot \mathbf{v} = 1$, so they are not orthogonal for the dot product. For the weighted product with $w_1 = 2$ and $w_2 = 3$, $\langle \mathbf{u}, \mathbf{v} \rangle_w = 2 \cdot 3 + 3 \cdot (-2) = 0$, and they are orthogonal. Before you say "orthogonal", say which inner product you use.
:::

::: pitfall pit:orth-length-not-additive
Lengths do not add: $\lVert \mathbf{u} + \mathbf{v} \rVert$ is at most $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$, with equality only when one vector is a nonnegative multiple of the other. It is the squares of the lengths that add, and only for orthogonal vectors.
:::

::: check chk:inner-products
1. Is $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1 + u_1 v_2 + u_2 v_1 + u_2 v_2$ an inner product on $\mathbb{R}^2$? Try $\mathbf{u} = \mathbf{v} = (1, -1)$.
2. With the inner product @eq:orth-integral on $[0, 1]$, find the length of $x^2$.
3. Find a nonzero vector that is orthogonal to $(1, 1)$ for the weighted product with $w_1 = 2$ and $w_2 = 3$.
:::
