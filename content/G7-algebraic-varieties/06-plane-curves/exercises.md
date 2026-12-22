---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:pcrv-folium {level=1}
Find the multiplicity and the tangent lines of $x^3 + y^3 = 3xy$ at the origin. What is this curve in characteristic $3$?
:::

::: exercise exr:pcrv-singular-points {level=1}
Find all singular points of the projective curve given by $y^2 = x^2(x - 1)$, in every characteristic. How many tangent lines are there at each of them?
:::

::: exercise exr:pcrv-quartics {level=1}
Find the dimension of the projective space of all quartics. What is the dimension of the linear system of the quartics that contain a given line $L$ as a component?
:::

::: exercise exr:pcrv-infinity {level=1}
Find the points at infinity of $y^2 = x^5$, with their multiplicities and tangent lines.
:::

::: exercise exr:pcrv-one-tangent {level=2}
Let $\operatorname{char} k \ne 2$, and let $p$ be a double point of $F$ with only one tangent line $L$.

1. Show that $p$ is a cusp if and only if $F|_L \ne 0$ has a zero of order exactly $3$ at $p$.
2. Find an irreducible quartic with a double point that has only one tangent line and is not a cusp.
:::

::: exercise exr:pcrv-product {level=2}
1. Let $F$ and $G$ be nonzero forms. Prove that $m_p(FG) = m_p(F) + m_p(G)$, and find the tangent lines of $FG$ at $p$.
2. Prove that every smooth curve is irreducible.
:::

::: exercise exr:pcrv-invariant {level=2}
Prove the third part of @prop:pcrv-invariant.
:::

::: exercise exr:pcrv-hyperflex {level=2}
Let $\operatorname{char} k = 0$ and let $F$ be the curve of $y = x^4$. Find all flexes. Compare the orders of $h_F$ and of the tangent line at the origin.
:::

::: exercise exr:pcrv-node-parameter {level=2}
Let $\operatorname{char} k \ne 2$. Use the lines through the node of $y^2z = x^3 + x^2z$ to find a surjective morphism from $\mathbb{P}^1$ to this curve. Which points are hit more than once? How many points $[a : b : c]$ with $a, b, c \in \mathbb{F}_q$ does the curve have, if $q$ is odd?
:::

::: exercise exr:pcrv-parabola {level=3}
Let $\operatorname{char} k \ne 2$.

1. Find the type of the origin on $(y - x^2)^2 = x^5$ and on $(y - x^2)^2 = x^6$.
2. Find a quartic with a point of type $A_6$.
:::

::: exercise exr:pcrv-several {level=3}
Let $p_1, \dots, p_r$ be different points and $m_1, \dots, m_r \ge 1$. Prove that the codimension in @prop:pcrv-conditions is equal to $\sum_i \frac{1}{2}m_i(m_i + 1)$ if $d \ge m_1 + \cdots + m_r - 1$. Show by an example that this bound for $d$ cannot be made smaller in general.
:::

::: exercise exr:pcrv-hesse {level=3}
Let $\operatorname{char} k \ne 3$. Show that $x^3 + y^3 + z^3 + 3\lambda xyz$ is smooth if and only if $\lambda^3 \ne -1$. What are the singular curves of the pencil spanned by $x^3 + y^3 + z^3$ and $xyz$?
:::

::: exercise exr:pcrv-hermitian {level=3}
Let $\operatorname{char} k = p > 0$ and $F = x^{p + 1} + y^{p + 1} + z^{p + 1}$. Show that $F$ is smooth and $h_F = 0$. Then show that for $p \ge 3$ every point of $F$ is a flex.
:::

::: exercise exr:pcrv-fourfold {level=3}
For $\lambda \in k \setminus \{0, 1\}$ let $f_\lambda = xy(x - y)(x - \lambda y)$. Prove that for given $\lambda$ there are at most $24$ values $\mu$ such that the origins on $f_\lambda$ and $f_\mu$ are formally equivalent. So there are infinitely many types of ordinary fourfold points. Why does this argument not work for triple points?
:::

::: exercise exr:pcrv-bitangents {level=4 source=plucker1839}
A *bitangent* of a smooth quartic $F$ is a line $L$ such that $F|_L$ is the square of a quadratic form. So $L$ is tangent at two points, or it has contact of order $4$ at one point. In characteristic $0$ every smooth quartic has exactly $28$ bitangents. Prove this for $x^4 + y^4 + z^4$ if $\operatorname{char} k \ne 2, 3$. How many of them have only one point of contact?
:::

::: exercise exr:pcrv-harnack {level=4 source=harnack1876}
Let $F$ be a form of degree $d \ge 3$ with real coefficients that defines a smooth curve over $\mathbb{C}$. Prove that the set of its real points in $\mathbb{P}^2(\mathbb{R})$ has at most $\frac{1}{2}(d - 1)(d - 2) + 1$ connected components.

You may use two facts from topology. Each component is the image of a circle under an injective continuous map. Two closed curves in $\mathbb{P}^2(\mathbb{R})$ always meet if neither of them lifts to a closed curve on the sphere $S^2$. *Hint:* first prove $\sum_p \operatorname{ord}_p(G) \le de$ for a form $G$ of degree $e$ that $F$ does not divide. Then choose $G$ of degree $d - 2$ through many real points.
:::

::: exercise exr:pcrv-compute {level=2 compute=true}
Take all monic polynomials $f$ of degree $6$ over $\mathbb{F}_7$. For each $n$ count the pairs of such an $f$ and a double point of type $A_n$ on $y^2 = f(x)$ with coordinates in $\mathbb{F}_7$. Use @alg:pcrv-double-type. Then find a formula for these numbers and prove it.
:::

::: exercise exr:pcrv-lean {level=2 lean=true}
Prove in Lean that $y^2 - x^3$ is irreducible over every field. Here it is a polynomial in $y$ with coefficients in $k[x]$.

```lean
import Mathlib.Algebra.Polynomial.SpecificDegree

open Polynomial

example {k : Type*} [Field k] :
    Irreducible (X ^ 2 - C (X ^ 3) : k[X][X]) := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the lowest terms of an equation give the tangent lines at the origin, and why no limit is needed.
- Discuss with your group: which features of a real picture can you trust, and which ones need the complex points?
- Teach the main idea in your own words: how does completing a square with power series sort all double points into one list?
- Project: draw the real curves $y^2 = x^3 + ax + b$ for many pairs $(a, b)$, mark the curve $4a^3 + 27b^2 = 0$ in the $(a, b)$-plane, and describe how the shape changes when you cross it. What kind of singular point does this curve have itself?
