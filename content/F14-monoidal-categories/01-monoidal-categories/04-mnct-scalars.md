---
title: Scalars
---

@sec:mnct-opening ended with a question: why do the endomorphisms of the unit commute in each example? We now have the tools. The set $\operatorname{End}(I)$ has two products. One is the composite $s \circ t$, and the other comes from $s \otimes t$. They are linked by the interchange law @eq:mnct-interchange, and that is enough.

## Two products on one set

We forget the category for a moment and keep a set with two products.

::: theorem thm:mnct-eckmann-hilton (Eckmann-Hilton argument)
Let $S$ be a set with two products $\cdot$ and $\star$. Let $e$ be a two-sided unit for $\cdot$, and $e'$ a two-sided unit for $\star$. Suppose that
$$ (a \star b) \cdot (c \star d) = (a \cdot c) \star (b \cdot d) $$ {#eq:mnct-two-products}
for all $a, b, c, d \in S$. Then $e = e'$, the two products are equal, and this product is commutative and associative.
:::

::: proof
First we compare the units:
$$ e = e \cdot e = (e \star e') \cdot (e' \star e) = (e \cdot e') \star (e' \cdot e) = e' \star e' = e' . $$
From now on $e$ is the unit of both products. For $a, b \in S$,
$$ a \cdot b = (a \star e) \cdot (e \star b) = (a \cdot e) \star (e \cdot b) = a \star b , $$
$$ a \cdot b = (e \star a) \cdot (b \star e) = (e \cdot b) \star (a \cdot e) = b \star a . $$
So $a \cdot b = a \star b = b \star a$ for all $a$ and $b$, and the product is commutative. For the associative law we use @eq:mnct-two-products with one product in both roles:
$$ (a \cdot b) \cdot c = (a \cdot b) \cdot (e \cdot c) = (a \cdot e) \cdot (b \cdot c) = a \cdot (b \cdot c) . $$
:::

This is the **Eckmann-Hilton argument**. @fig:mnct-eckmann-hilton shows it as a movement. We did not assume that the products are associative. This comes out of the proof.

::: figure fig:mnct-eckmann-hilton {fig=f14-mnct-eckmann-hilton width=0.95}
The Eckmann-Hilton argument. Boxes side by side are multiplied with $\cdot$, and boxes one above the other with $\star$. By the interchange law a square of four boxes has one value, whether we first multiply the columns or the rows. The boxes with $e$ are empty space. So $a$ can move from its place above $b$ to a place below $b$, and the five squares have the same value.
:::

## The endomorphisms of the unit

::: corollary cor:mnct-scalars (The scalars form a commutative monoid)
Let $\mathcal{C}$ be a monoidal category. For $s, t \in \operatorname{End}(I)$,
$$ s \circ t = t \circ s = \lambda_I \circ (s \otimes t) \circ \lambda_I^{-1} . $$
So $\operatorname{End}(I)$ is a commutative monoid with the composite as product.
:::

::: proof
Let $s \cdot t = s \circ t$ and $s \star t = \lambda_I \circ (s \otimes t) \circ \lambda_I^{-1}$. The unit of $\cdot$ is $1_I$. It is also a unit of $\star$: the naturality of $\lambda$ gives $1_I \star t = t$. The naturality of $\rho$ gives $\rho_I \circ (s \otimes 1_I) \circ \rho_I^{-1} = s$, and this is $s \star 1_I$ since $\rho_I = \lambda_I$ by @thm:mnct-kelly. The interchange law of $\otimes$ gives
$$ (a \star b) \circ (c \star d) = \lambda_I \circ ((a \circ c) \otimes (b \circ d)) \circ \lambda_I^{-1} = (a \circ c) \star (b \circ d) . $$
So @thm:mnct-eckmann-hilton applies.
:::

The three statements of @sec:mnct-opening are this corollary for sets, for vector spaces and for functors. An element of $\operatorname{End}(I)$ is a **scalar of a monoidal category**. For $K$-spaces, for representations and for matrices the scalars are the elements of $K$. In $\mathsf{Rel}$ there are two scalars, the empty relation and the identity, and the product is the word "and".

## Two actions

A linear map can be multiplied by a scalar. In a monoidal category there are two ways to do this. For $s \in \operatorname{End}(I)$ and $f \colon A \to B$ let
$$ s \cdot f = \lambda_B \circ (s \otimes f) \circ \lambda_A^{-1} , \qquad f \cdot s = \rho_B \circ (f \otimes s) \circ \rho_A^{-1} . $$ {#eq:mnct-actions}
Both are morphisms $A \to B$. By the interchange law and the naturality of $\lambda$, the first one is
$$ s \cdot f = (s \cdot 1_B) \circ f = f \circ (s \cdot 1_A) . $$ {#eq:mnct-left-action}
So $1_I \cdot f = f$, and $(s \circ t) \cdot f = (s \cdot 1_B) \circ (t \cdot 1_B) \circ f = s \cdot (t \cdot f)$. The monoid $\operatorname{End}(I)$ acts on $\operatorname{Hom}(A, B)$ from the left, and in the same way from the right. For sets of linear maps the two actions agree, since $cv = vc$ for the usual maps $\lambda$ and $\rho$. Is this so in general?

::: proposition prop:mnct-two-actions (The two actions differ)
There is a monoidal category with an object $A$ and a scalar $s$ such that $s \cdot 1_A \neq 1_A \cdot s$. In the category of $(\mathbb{C}, \mathbb{C})$-bimodules let $A = \overline{\mathbb{C}}$ be the group $\mathbb{C}$ with the actions
$$ c \cdot z = cz , \qquad z \cdot c = z \bar{c} \qquad (c \in \mathbb{C}, \ z \in \overline{\mathbb{C}}) . $$
Let $s$ be the scalar $z \mapsto iz$ on $I = \mathbb{C}$. Then $s \cdot 1_A$ is multiplication by $i$ and $1_A \cdot s$ is multiplication by $-i$.
:::

::: proof
The two actions on $\overline{\mathbb{C}}$ commute, so it is a bimodule. The map $s$ is a morphism of bimodules, since $i(czd) = c(iz)d$. Now follow an element $z \in \overline{\mathbb{C}}$. On the left,
$$ z \mapsto 1 \otimes z \mapsto i \otimes z \mapsto iz , $$
by $\lambda^{-1}$, $s \otimes 1$ and $\lambda$. On the right,
$$ z \mapsto z \otimes 1 \mapsto z \otimes i \mapsto z \cdot i = z \bar{\imath} = -iz . $$
These are different for $z = 1$.
:::

So a scalar cannot always pass from one side of an object to the other. In the picture calculus of Chapter 3 this means that a number beside a line may not jump over the line. For a linear monoidal category over $K$ in the sense of @def:mnct-linear, the scalars $c 1_I$ with $c \in K$ act in the same way from both sides, because $\otimes$ is bilinear: both actions send $f$ to $cf$. The category of all $(\mathbb{C}, \mathbb{C})$-bimodules is $\mathbb{C}$-linear if $c$ multiplies a map from the left. But then $\overline{\mathbb{C}} \otimes (cf) = \bar{c} \, (\overline{\mathbb{C}} \otimes f)$, so $\otimes$ is not bilinear.

## The center of a ring

The scalars can carry more than a field. For the identity functor of modules they give a known object.

::: proposition prop:mnct-center (Scalars of functors on modules)
Let $R$ be a ring and $\mathsf{Mod}_R$ the category of left $R$-modules. In the monoidal category of functors $\mathsf{Mod}_R \to \mathsf{Mod}_R$, the monoid $\operatorname{End}(I)$ is isomorphic to the center of $R$. The central element $c$ corresponds to the natural transformation with the components $M \to M$, $m \mapsto cm$.
:::

::: proof
Let $c$ be central (@def:rng-center). The map $m \mapsto cm$ is $R$-linear, since $c(rm) = r(cm)$, and it commutes with each $R$-linear map $M \to N$. So it is a natural transformation $\theta^c \colon 1 \Rightarrow 1$, and $\theta^c \circ \theta^d = \theta^{cd}$.

Conversely, let $\theta \colon 1 \Rightarrow 1$ be natural, and let $c = \theta_R(1) \in R$. For a module $M$ and $m \in M$, the map $f \colon R \to M$, $r \mapsto rm$, is $R$-linear, so
$$ \theta_M(m) = \theta_M(f(1)) = f(\theta_R(1)) = cm . $$
For $M = R$ this gives $\theta_R(r) = cr$. But $\theta_R$ is $R$-linear, so $\theta_R(r) = r \theta_R(1) = rc$. So $c$ is central and $\theta = \theta^c$. Different central elements give different values at $1 \in R$.
:::

By @cor:mnct-scalars the center of a ring is commutative, which we knew. What is new is that the center of $R$ can be seen in the category of modules, without $R$. An equivalence $\mathsf{Mod}_R \simeq \mathsf{Mod}_{R'}$ carries the natural endomorphisms of one identity functor to those of the other. So the centers of $R$ and $R'$ are then isomorphic.

::: check chk:mnct-scalars
1. Where does the proof of @cor:mnct-scalars use Kelly's theorem?
2. Find two different products on $\{0, 1\}$ that both have the unit $1$. Find elements for which @eq:mnct-two-products fails.
3. Find $\operatorname{End}(I)$ for the functors $\mathsf{Mod}_R \to \mathsf{Mod}_R$ when $R$ is the ring of the $2 \times 2$ matrices over $K$.
:::
