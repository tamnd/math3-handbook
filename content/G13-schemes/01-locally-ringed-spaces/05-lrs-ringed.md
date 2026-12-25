---
title: Ringed spaces
---

## The definition

::: definition def:lrs-ringed (Ringed space)
A **ringed space** is a pair $(X, \mathcal{O}_X)$ of a topological space $X$ and a sheaf of rings $\mathcal{O}_X$ on $X$. The sheaf $\mathcal{O}_X$ is the **structure sheaf** of $X$. Its sections over $U$ are called *functions* on $U$, and its stalk at $x$ is written $\mathcal{O}_{X,x}$.

A *morphism of ringed spaces* $(X, \mathcal{O}_X) \to (Y, \mathcal{O}_Y)$ is a pair $(f, f^\flat)$ of a continuous map $f : X \to Y$ and a morphism of sheaves of rings on $Y$
$$ f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X . $$
:::

::: lean def:lrs-ringed
:::

So for each open $V \subseteq Y$ there is a ring homomorphism $f^\flat_V : \mathcal{O}_Y(V) \to \mathcal{O}_X(f^{-1}(V))$, and these commute with restrictions. We think of $f^\flat(h)$ as the pullback of $h$ along $f$. When functions are maps, it is often $h \circ f$. In general $f$ does not determine $f^\flat$.

By @eq:lrs-stalk-map the morphism $f^\flat$ gives a ring homomorphism on stalks for each $x \in X$,
$$ f^\flat_x : \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x} , \qquad h_{f(x)} \mapsto f^\flat(h)_x . $$ {#eq:lrs-stalk-ring}

The composite of $f : X \to Y$ and $g : Y \to Z$ has the map $g \circ f$ and the homomorphisms $\mathcal{O}_Z(V) \to \mathcal{O}_Y(g^{-1}(V)) \to \mathcal{O}_X(f^{-1}(g^{-1}(V)))$. On stalks this is $(g \circ f)^\flat_x = f^\flat_x \circ g^\flat_{f(x)}$. So ringed spaces form a category. A morphism is an isomorphism exactly when $f$ is a homeomorphism and $f^\flat$ is an isomorphism of sheaves. We usually write $X$ for $(X, \mathcal{O}_X)$ and $f$ for $(f, f^\flat)$.

## Examples

::: example ex:lrs-ringed (Five ringed spaces)
1. *Continuous functions.* Let $\mathcal{C}_X(U)$ be the ring of the continuous functions $U \to \mathbb{R}$ on a topological space $X$. Then $(X, \mathcal{C}_X)$ is a ringed space. A continuous map $f : X \to Y$ gives a morphism with $f^\flat(h) = h \circ f$.
2. *Regular functions.* Each space with functions of G7 (@def:vspc-space), and so each prevariety, is a ringed space with its sheaf of regular functions.
3. *A finite set.* Let $X$ have $n$ points, each of them open, and let $\mathcal{O}_X(U)$ be the ring of all functions $U \to k$. They are locally constant, so $\mathcal{O}_X = \underline{k}$, and $\Gamma(X, \mathcal{O}_X) = k^n$. For $n = 2$ and $1 + 1 \ne 0$ this is the intersection of the parabola with $y = 1$.
4. *One point.* A sheaf of rings on a point is a ring $A$. We get a ringed space $(\{\ast\}, A)$ for each ring $A$. For $A = k[\varepsilon]$ it is the double point.
5. *Two points.* The space of @ex:lrs-two-point with a ring homomorphism $R \to K$.
:::

The ring $k \times k$ belongs to two points in the third example, but it also gives a ringed space with one point. The next section excludes the second one.

::: example ex:lrs-map-from-point (Morphisms from a point)
Let $P = (\{\ast\}, A)$ and let $Y$ be a ringed space. A morphism $P \to Y$ consists of a point $y \in Y$, the image, and compatible ring homomorphisms $\mathcal{O}_Y(V) \to A$ for all open $V$ that contain $y$. (For $V$ without $y$ the target is the zero ring.) These are the same as one homomorphism from the colimit. So a morphism $P \to Y$ is a point $y$ with a ring homomorphism $\mathcal{O}_{Y,y} \to A$. For a point $Y = (\{\ast\}, B)$ the morphisms $P \to Y$ are the ring homomorphisms $B \to A$, in the opposite direction.
:::

## Spaces with functions

In a space with functions $X$ over $k$, a germ $h_x$ has the value $h(x) \in k$, and this gives a ring homomorphism $\mathcal{O}_{X,x} \to k$. It is onto, because of the constants. If $h(x) \ne 0$, then by the third condition of @def:vspc-space $1/h$ is a regular function on the open set $D(h)$ around $x$, so $h_x$ is a unit. If $h(x) = 0$, then $h_x$ is not a unit, since $h_x g_x = 1$ would give $0 \cdot g(x) = 1$. So the germs with value $0$ are exactly the non-units.

In G7 a morphism is a map with a property: the composites $h \circ \varphi$ are regular. For ringed spaces the homomorphism $f^\flat$ is an additional datum. The two notions agree if $f^\flat$ is linear over $k$.

::: proposition prop:lrs-functions (Spaces with functions are ringed spaces) {lean="none: the proof is long and is left to a later pass"}
Let $k$ be an algebraically closed field, and let $X$ and $Y$ be spaces with functions over $k$ in the sense of G7.

1. $X$ with its regular functions is a ringed space. A section of $\mathcal{O}_X$ over $U$ is a function $U \to k$, and it is determined by its values.
2. The rule $\varphi \mapsto (\varphi, \varphi^*)$, with $\varphi^*(h) = h \circ \varphi$, is a bijection from the morphisms $X \to Y$ of spaces with functions to the morphisms $(f, f^\flat) : X \to Y$ of ringed spaces for which all homomorphisms $f^\flat_V$ are $k$-linear.
:::

The proof is @exr:lrs-functions.

::: remark rem:lrs-linear (Why linearity is needed)
Complex conjugation is an automorphism of the field $\mathbb{C}$. With the identity map it is a morphism of ringed spaces from the point $(\{\ast\}, \mathbb{C})$ to itself. It is not of the form $(\varphi, \varphi^*)$, and it is not $\mathbb{C}$-linear. In Chapter 4 the field $k$ is a base, and linearity becomes the condition that a morphism respects the base.
:::

::: check chk:lrs-ringed
1. What are the morphisms from $(\{\ast\}, \mathbb{Z})$ to $(\{\ast\}, \mathbb{Q})$, and what are the morphisms in the other direction?
2. Let $X$ be a finite set with the discrete topology and $\mathcal{O}_X = \underline{k}$. What is $\mathcal{O}_{X,x}$?
3. Give two different morphisms of ringed spaces with the same continuous map.
:::
