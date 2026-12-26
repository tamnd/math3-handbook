---
title: Enriched categories
---

For $K$-vector spaces, $\operatorname{Hom}(V, W)$ is itself a vector space, and composition is bilinear. So it is a linear map $\operatorname{Hom}(V, W) \otimes \operatorname{Hom}(U, V) \to \operatorname{Hom}(U, W)$, a morphism of $\mathsf{Vect}_K$ with $\otimes$ in place of $\times$. What do we need to say this in any monoidal category?

## Categories

::: definition def:enrc-category (Enriched category)
Let $(\mathcal{V}, \otimes, I)$ be a monoidal category. An **enriched category** over $\mathcal{V}$, or $\mathcal{V}$-category, $\mathcal{A}$ consists of a collection of objects, an object $\mathcal{A}(a, b)$ of $\mathcal{V}$ for each pair of objects, and morphisms of $\mathcal{V}$
$$ M_{a, b, c} \colon \mathcal{A}(b, c) \otimes \mathcal{A}(a, b) \to \mathcal{A}(a, c) , \qquad j_a \colon I \to \mathcal{A}(a, a) $$
such that for all objects $a$, $b$, $c$, $d$
$$ M \circ (M \otimes 1) = M \circ (1 \otimes M) \circ \alpha , \qquad M \circ (j_b \otimes 1) = \lambda , \qquad M \circ (1 \otimes j_a) = \rho . $$ {#eq:enrc-axioms}
Here $\alpha$ belongs to $\mathcal{A}(c, d)$, $\mathcal{A}(b, c)$, $\mathcal{A}(a, b)$, and $\lambda$ and $\rho$ to $\mathcal{A}(a, b)$ (@fig:enrc-composition). It is small if its objects form a set.
:::

::: figure fig:enrc-composition {fig=f14-enrc-composition width=0.95}
The associative law of an enriched category, with $cd$ for $\mathcal{A}(c, d)$ and so on. The two routes from three hom objects to $\mathcal{A}(a, d)$ agree. For $\mathcal{V} = [0, \infty]$ all arrows are signs $\ge$, and there is nothing to check.
:::

There are no elements in $\mathcal{A}(a, b)$, but there are morphisms into it. For $f \colon X \to \mathcal{A}(b, c)$ and $g \colon Y \to \mathcal{A}(a, b)$ in $\mathcal{V}$ we write
$$ f \cdot g = M \circ (f \otimes g) \colon X \otimes Y \to \mathcal{A}(a, c) . $$ {#eq:enrc-dot}
By the coherence theorem (@thm:mcc-coherence) we leave out $\alpha$, $\lambda$ and $\rho$ in equations from here on, so $I \otimes X$ and $X$ count as one object. Then @eq:enrc-axioms says
$$ (f \cdot g) \cdot h = f \cdot (g \cdot h) , \qquad j_b \cdot g = g = g \cdot j_a . $$ {#eq:enrc-dot-laws}
These are the laws of a category. From @eq:enrc-dot-laws we get back @eq:enrc-axioms with identities for $f$, $g$ and $h$. Moreover, $(f \cdot g) \circ (u \otimes v) = (f \circ u) \cdot (g \circ v)$, because $\otimes$ is a functor.

::: example ex:enrc-bases (Five bases)
1. $\mathcal{V} = \mathsf{Set}$ with $\times$: a $\mathcal{V}$-category is a category (@def:cat-category) with a set of morphisms between any two objects.
2. $\mathcal{V} = \mathsf{Ab}$ with $\otimes$: a preadditive category (@def:abc-preadditive).
3. $\mathcal{V} = \mathsf{Vect}_K$: a $K$-linear category, as in @def:mnct-linear without the product.
4. $\mathcal{V}$ is the order $0 \le 1$ of truth values, with $\otimes$ the word "and", and $I = 1$. Write $a \le b$ if $\mathcal{A}(a, b) = 1$. The unit says $a \le a$. The composition says that $b \le c$ and $a \le b$ give $a \le c$. So a $\mathcal{V}$-category is a preorder (@def:cat-preorder).
5. $\mathcal{A}$ has one object $\ast$. Then $A = \mathcal{A}(\ast, \ast)$ with $M \colon A \otimes A \to A$ and $j \colon I \to A$ is a monoid object (@def:mcc-monoid-object), and @eq:enrc-axioms are its axioms. For $\mathcal{V} = \mathsf{Vect}_K$ this is an algebra $A$, seen as the $K$-linear category $\mathsf{B}A$ with one object.
:::

## Functors and transformations

::: definition def:enrc-functor (Enriched functor)
Let $\mathcal{A}$ and $\mathcal{B}$ be $\mathcal{V}$-categories. An **enriched functor**, or $\mathcal{V}$-functor, $F \colon \mathcal{A} \to \mathcal{B}$ is an object $F(a)$ of $\mathcal{B}$ for each object $a$ of $\mathcal{A}$, and morphisms $F_{a, b} \colon \mathcal{A}(a, b) \to \mathcal{B}(F(a), F(b))$ of $\mathcal{V}$ with
$$ F_{a, c} \circ M = M \circ (F_{b, c} \otimes F_{a, b}) , \qquad F_{a, a} \circ j_a = j_{F(a)} . $$
:::

For $f \colon X \to \mathcal{A}(a, b)$ we write $F(f) = F_{a, b} \circ f$. The two equations say $F(f \cdot g) = F(f) \cdot F(g)$ and $F(j_a) = j_{F(a)}$.

A natural transformation has a morphism $\theta_a \colon F(a) \to G(a)$ for each object. A morphism of $\mathcal{B}$ is now a morphism $I \to \mathcal{B}(F(a), G(a))$.

::: definition def:enrc-transformation (Enriched natural transformation)
Let $F, G \colon \mathcal{A} \to \mathcal{B}$ be $\mathcal{V}$-functors. An **enriched natural transformation**, or $\mathcal{V}$-natural transformation, $\theta \colon F \Rightarrow G$ is a family of morphisms $\theta_a \colon I \to \mathcal{B}(F(a), G(a))$ with
$$ \theta_b \cdot F_{a, b} = G_{a, b} \cdot \theta_a \colon \mathcal{A}(a, b) \to \mathcal{B}(F(a), G(b)) $$ {#eq:enrc-natural}
for all objects $a$ and $b$. The left side starts at $I \otimes \mathcal{A}(a, b)$ and the right side at $\mathcal{A}(a, b) \otimes I$.
:::

For $\mathcal{V} = \mathsf{Set}$ this is the square $\theta_b \circ F(f) = G(f) \circ \theta_a$ for each $f$. None of the three definitions needs a braiding, since no two hom objects change places.

::: proposition prop:enrc-two-category (The 2-category of enriched categories)
Let $\mathcal{V}$ be a monoidal category. The $\mathcal{V}$-functors $\mathcal{A} \to \mathcal{B}$ and the $\mathcal{V}$-natural transformations form a category, with $(\kappa \circ \theta)_a = \kappa_a \cdot \theta_a$ and the identities $j_{F(a)}$. $\mathcal{V}$-functors compose. For $\theta \colon F \Rightarrow G$ from $\mathcal{A}$ to $\mathcal{B}$ and $\theta' \colon F' \Rightarrow G'$ from $\mathcal{B}$ to $\mathcal{C}$, the horizontal composite $(\theta' * \theta)_a = \theta'_{G(a)} \cdot F'(\theta_a)$ is $\mathcal{V}$-natural from $F' \circ F$ to $G' \circ G$, and $(\kappa' \circ \theta') * (\kappa \circ \theta) = (\kappa' * \kappa) \circ (\theta' * \theta)$. So $\mathcal{V}$-categories, $\mathcal{V}$-functors and $\mathcal{V}$-natural transformations form a 2-category, as in @sec:fnt-functor-categories.
:::

::: proof
We use @eq:enrc-dot-laws and @eq:enrc-natural. For $\theta \colon F \Rightarrow G$ and $\kappa \colon G \Rightarrow H$,
$$ (\kappa_b \cdot \theta_b) \cdot F_{a, b} = \kappa_b \cdot (G_{a, b} \cdot \theta_a) = (\kappa_b \cdot G_{a, b}) \cdot \theta_a = H_{a, b} \cdot (\kappa_a \cdot \theta_a) , $$
so $\kappa \circ \theta$ is $\mathcal{V}$-natural. It is associative with the units $j_{F(a)}$. The composite of $F$ and $F'$ on $f$ is $F'(F(f))$, and it keeps the dot and $j$.

We compose @eq:enrc-natural for $\theta'$ with $f = \theta_a$ and get a second form of the horizontal composite,
$$ \theta'_{G(a)} \cdot F'(\theta_a) = G'(\theta_a) \cdot \theta'_{F(a)} . $$ {#eq:enrc-horizontal}
The family $\theta'_{G(a)}$ is $\mathcal{V}$-natural by @eq:enrc-natural for $\theta'$ composed with $G_{a, b}$, and the family $F'(\theta_a)$ by $F'$ applied to @eq:enrc-natural. So $\theta' * \theta$ is a composite of two $\mathcal{V}$-natural transformations. The left side of the last rule at $a$ is $\kappa'_{H(a)} \cdot \theta'_{H(a)} \cdot F'(\kappa_a) \cdot F'(\theta_a)$. By @eq:enrc-horizontal the two middle factors are $G'(\kappa_a) \cdot \theta'_{G(a)}$, and this gives the right side. Both ways to compose three horizontally give $\theta''_{G'G(a)} \cdot F''(\theta'_{G(a)}) \cdot F''F'(\theta_a)$.
:::

## Opposites and products

The opposite category has $\mathcal{A}^{\mathrm{op}}(a, b) = \mathcal{A}(b, a)$. To compose, $\mathcal{A}(c, b) \otimes \mathcal{A}(b, a)$ must go to $\mathcal{A}(c, a)$, and here the factors stand in the wrong order. So we need a braiding $\sigma$ (@def:mcc-braided). With units left out, $\sigma_{X, I} = 1_X$: for $B = C = I$ the first hexagon @eq:mcc-hexagon says $\sigma_{X, I} = \sigma_{X, I} \circ \sigma_{X, I}$, and $\sigma_{X, I}$ is invertible. The second gives $\sigma_{I, X} = 1_X$.

::: proposition prop:enrc-opposite (Opposite and tensor product)
Let $\mathcal{V}$ be braided, and let $\mathcal{A}$ and $\mathcal{B}$ be $\mathcal{V}$-categories.

1. The objects of $\mathcal{A}$ with $\mathcal{A}^{\mathrm{op}}(a, b) = \mathcal{A}(b, a)$, the same $j_a$ and the composition $M \circ \sigma_{\mathcal{A}(c, b), \mathcal{A}(b, a)}$ form a $\mathcal{V}$-category $\mathcal{A}^{\mathrm{op}}$.
2. The pairs $(a, a')$ with the hom objects $\mathcal{A}(a, b) \otimes \mathcal{B}(a', b')$, the units $j_a \otimes j_{a'}$ and the composition $(M \otimes M) \circ (1 \otimes \sigma \otimes 1)$ form a $\mathcal{V}$-category $\mathcal{A} \otimes \mathcal{B}$.
3. If $\mathcal{V}$ is symmetric, then $(\mathcal{A}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{A}$, and $(a, a') \mapsto (a', a)$ with $\sigma$ on hom objects is an isomorphism $\mathcal{A} \otimes \mathcal{B} \cong \mathcal{B} \otimes \mathcal{A}$ of $\mathcal{V}$-categories.
:::

::: proof
*Part 1.* For $f \colon X \to \mathcal{A}^{\mathrm{op}}(c, d)$, $g \colon Y \to \mathcal{A}^{\mathrm{op}}(b, c)$ and $h \colon Z \to \mathcal{A}^{\mathrm{op}}(a, b)$, the dot of $\mathcal{A}^{\mathrm{op}}$ is $f \star g = (g \cdot f) \circ \sigma_{X, Y}$, because $\sigma$ is natural. We leave out the subscripts of identities and get
$$ (f \star g) \star h = (h \cdot g \cdot f) \circ (1 \otimes \sigma_{X, Y}) \circ \sigma_{X \otimes Y, Z} , \qquad f \star (g \star h) = (h \cdot g \cdot f) \circ (\sigma_{Y, Z} \otimes 1) \circ \sigma_{X, Y \otimes Z} . $$
The second hexagon, the first hexagon for $X$, $Z$, $Y$ and the naturality of $\sigma$ for $\sigma_{Y, Z}$ give
$$ (1 \otimes \sigma_{X, Y}) \circ (\sigma_{X, Z} \otimes 1) \circ (1 \otimes \sigma_{Y, Z}) = \sigma_{X, Z \otimes Y} \circ (1 \otimes \sigma_{Y, Z}) = (\sigma_{Y, Z} \otimes 1) \circ \sigma_{X, Y \otimes Z} . $$
The first term is $(1 \otimes \sigma_{X, Y}) \circ \sigma_{X \otimes Y, Z}$, so the two composites agree. The units hold because $\sigma_{X, I}$ and $\sigma_{I, X}$ are identities.

*Part 2.* Take three hom objects $A_i$ of $\mathcal{A}$ and three $B_i$ of $\mathcal{B}$. Both triple composites go from $A_3 B_3 A_2 B_2 A_1 B_1$ to $A_3 A_2 A_1 B_3 B_2 B_1$ and then compose in $\mathcal{A}$ and in $\mathcal{B}$. By the hexagons and naturality, one moves $A_2$ past $B_3$, then $A_1$ past $B_2$, then $A_1$ past $B_3$. The other starts with $A_1$ past $B_2$ and then $A_2$ past $B_3$. These two moves act on different factors, so their order does not matter.

*Part 3.* The composition of $(\mathcal{A}^{\mathrm{op}})^{\mathrm{op}}$ is $M \circ \sigma \circ \sigma = M$. For $\sigma \colon \mathcal{A} \otimes \mathcal{B} \to \mathcal{B} \otimes \mathcal{A}$, both sides of the condition on a composite are $M \otimes M$ after a morphism $A_2 B_2 A_1 B_1 \to B_2 B_1 A_2 A_1$ made of $\sigma$. By the hexagons each of these exchanges $A_2$ with $B_2$, $A_1$ with $B_1$ and $A_2$ with $B_1$ once. One of them starts with two more moves, $B_2$ past $A_1$ and back, and these cancel by symmetry.
:::

If the braiding is not a symmetry, the inverse braiding gives a second opposite category, and only one after the other leads back to $\mathcal{A}$. We always use $\sigma_{\mathcal{A}(c, b), \mathcal{A}(b, a)}$.

::: check chk:enrc-categories
1. Let $A$ and $B$ be algebras over $K$. What is a $\mathsf{Vect}_K$-functor $\mathsf{B}A \to \mathsf{B}B$, and what is a transformation between two of them?
2. Which algebras are $(\mathsf{B}A)^{\mathrm{op}}$ and $\mathsf{B}A \otimes \mathsf{B}B$?
:::
