---
title: Braidings
---

A braiding is a natural isomorphism $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ with the two hexagons of @def:mcc-braided. How much freedom do the hexagons leave?

## The hexagons as pictures

By the convention of @sec:mlch-coherence we leave out $\alpha$, $\lambda$ and $\rho$. The hexagons are then
$$ \sigma_{A, B \otimes C} = (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) , \qquad \sigma_{A \otimes B, C} = (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) . $$ {#eq:brcr-hexagons}
The first one says that crossing over $B \otimes C$ is the same as crossing over $B$ and then over $C$. In a picture we draw $B \otimes C$ as two strands side by side, and @fig:brcr-hexagon shows the equation. Naturality says that a box on a strand slides through a crossing, for the strand in front and for the strand behind:
$$ \sigma_{A', B'} \circ (f \otimes g) = (g \otimes f) \circ \sigma_{A, B} \qquad (f \colon A \to A', \ g \colon B \to B') . $$ {#eq:brcr-natural}

::: figure fig:brcr-hexagon {fig=f14-brcr-hexagon width=0.9}
The first hexagon as an equation between two pictures. Left: the strand $A$ crosses over the object $B \otimes C$ in one step. Right: it crosses over $B$ and then over $C$. The hexagon also has three associators, which a picture does not show.
:::

For example, let $u$, $v$, $w$ have degree 1 and take the sign rule. The vector $v \otimes w$ has degree $1 + 1 = 0$, so $u$ passes it without a sign. In two steps we get $(-1)(-1) = 1$. Both sides agree.

## Three rules

What does a braiding do with the unit object?

::: proposition prop:brcr-unit (Crossing the unit object)
In a braided monoidal category $\lambda_A \circ \sigma_{A, I} = \rho_A$ and $\rho_A \circ \sigma_{I, A} = \lambda_A$ for each object $A$.
:::

::: proof
Let $s = \lambda_A \circ \sigma_{A, I} \circ \rho_A^{-1} \colon A \to A$. With the convention of leaving out units, $s$ is $\sigma_{A, I}$. Take the first hexagon for $A$, $I$, $I$. By naturality for $\lambda_I \colon I \otimes I \to I$, the map $\sigma_{A, I \otimes I}$ is also $s$. On the right-hand side, $\sigma_{A, I} \otimes 1_I$ is $s$ by the naturality of $\rho$, and $1_I \otimes \sigma_{A, I}$ is $s$ by the naturality of $\lambda$. So $s = s \circ s$. Since $s$ is an isomorphism, $s = 1_A$. The second hexagon for $I$, $I$, $A$ gives the other equation.
:::

The next rule answers the question of the three people in every braided category.

::: theorem thm:brcr-yang-baxter (The Yang-Baxter equation)
For all objects $A$, $B$, $C$ of a braided monoidal category
$$ (\sigma_{B, C} \otimes 1_A) \circ (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) = (1_C \otimes \sigma_{A, B}) \circ (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) $$ {#eq:brcr-yang-baxter}
as morphisms $A \otimes B \otimes C \to C \otimes B \otimes A$.
:::

::: proof
By the first hexagon for $A$, $B$, $C$, the first two steps on the left are $\sigma_{A, B \otimes C}$. So the left-hand side is
$$ (\sigma_{B, C} \otimes 1_A) \circ \sigma_{A, B \otimes C} = \sigma_{A, C \otimes B} \circ (1_A \otimes \sigma_{B, C}) , $$
by the naturality @eq:brcr-natural for $f = 1_A$ and $g = \sigma_{B, C}$. The first hexagon for $A$, $C$, $B$ turns $\sigma_{A, C \otimes B}$ into $(1_C \otimes \sigma_{A, B}) \circ (\sigma_{A, C} \otimes 1_B)$. This is the right-hand side.
:::

::: figure fig:brcr-yang-baxter {fig=f14-brcr-yang-baxter width=0.8}
The Yang-Baxter equation. Left: $A$ first crosses over $B$ and then over $C$, and at the end $B$ crosses over $C$. Right: $B$ crosses over $C$ first. In both pictures $A$ lies in front, $B$ in the middle and $C$ behind. The proof slides the crossing of $B$ and $C$ along behind the strand of $A$.
:::

We call @eq:brcr-yang-baxter the **Yang-Baxter equation**. For one object $V$ and $c = \sigma_{V, V}$ it reads $c_1 c_2 c_1 = c_2 c_1 c_2$, where $c_1 = c \otimes 1$ and $c_2 = 1 \otimes c$. This is an equation for one matrix, and one can look for its solutions without a category (@exr:brcr-weighted-flip).

The third rule is about scalars. By @prop:mnct-two-actions a scalar on the left of $A$ and the same scalar on the right can act differently.

::: proposition prop:brcr-scalars (Scalars pass through)
Let $\mathcal{C}$ be a braided monoidal category, $s \in \operatorname{End}(I)$ and $f \colon A \to B$. Then $s \cdot f = f \cdot s$.
:::

::: proof
By @eq:mnct-actions, $s \cdot f = f \circ (s \cdot 1_A)$ and $f \cdot s = f \circ (1_A \cdot s)$. So we take $f = 1_A$. With units left out these are $s \otimes 1_A$ and $1_A \otimes s$. Naturality gives $\sigma_{A, I} \circ (1_A \otimes s) = (s \otimes 1_A) \circ \sigma_{A, I}$, and $\sigma_{A, I}$ is an identity by @prop:brcr-unit.
:::

So the category of $(\mathbb{C}, \mathbb{C})$-bimodules has no braiding. The bimodule $\overline{\mathbb{C}}$ of @prop:mnct-two-actions forbids it.

## Functors that respect the braiding

::: definition def:brcr-braided-functor (Braided monoidal functor)
Let $\mathcal{C}$ and $\mathcal{D}$ be braided monoidal categories. A **braided monoidal functor** is a strong monoidal functor $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ such that for all objects $A$ and $B$
$$ F(\sigma_{A, B}) \circ \varphi_{A, B} = \varphi_{B, A} \circ \sigma_{F(A), F(B)} . $$ {#eq:brcr-braided-functor}
It is a *braided equivalence* if $F$ is an equivalence.
:::

This is one more equation and no new data. It can fail: on $\mathsf{Vect}_K(\mathbb{Z}/2)$ the identity functor with $\varphi = 1$ is monoidal, but it is not braided from the swap to the sign rule if the characteristic of $K$ is not 2.

## All braidings on graded spaces

Let $G$ be a group, written as a product. On $\mathsf{Vect}_K(G)$ with the usual associator the swap is a morphism only if $V_a \otimes W_b$ and $W_b \otimes V_a$ have the same degree, so only if $ab = ba$. Which factors may we put in front of the swap?

A **bicharacter** of an abelian group $G$ with values in $K^\times$ is a map $\chi \colon G \times G \to K^\times$ with
$$ \chi(ab, c) = \chi(a, c) \, \chi(b, c) , \qquad \chi(a, bc) = \chi(a, b) \, \chi(a, c) . $$ {#eq:brcr-bicharacter}

::: proposition prop:brcr-bicharacters (Braidings are bicharacters)
Let $G$ be a group and $K$ a field, and let $\mathsf{Vect}_K(G)$ have the usual associator.

1. If $\mathsf{Vect}_K(G)$ has a braiding, then $G$ is abelian.
2. If $G$ is abelian, then each bicharacter $\chi$ gives a braiding with
$$ \sigma(v \otimes w) = \chi(a, b) \, w \otimes v \qquad (v \in V_a, \ w \in W_b) , $$ {#eq:brcr-chi}
and each braiding comes from exactly one bicharacter.
3. The braiding of $\chi$ is a symmetry exactly if $\chi(a, b) \, \chi(b, a) = 1$ for all $a, b \in G$.
:::

::: proof
1. A braiding gives an isomorphism from $K_a \otimes K_b \cong K_{ab}$ to $K_b \otimes K_a \cong K_{ba}$. A nonzero morphism keeps the degree, so $ab = ba$.

2. Let $\sigma$ be a braiding. The spaces $K_a \otimes K_b$ and $K_b \otimes K_a$ have dimension 1. So $\sigma(1 \otimes 1) = \chi(a, b) \, 1 \otimes 1$ on them, with a number $\chi(a, b) \neq 0$. For $v \in V_a$ and $w \in W_b$ the maps $K_a \to V$, $1 \mapsto v$, and $K_b \to W$, $1 \mapsto w$, are morphisms. By naturality for these two maps we get @eq:brcr-chi. Such vectors $v \otimes w$ span $V \otimes W$. So the numbers $\chi(a, b)$ determine $\sigma$.

Conversely, let $G$ be abelian and take any map $\chi \colon G \times G \to K^\times$. Then @eq:brcr-chi defines an isomorphism that keeps the degree. It is natural, because morphisms keep degrees. We compare the hexagons @eq:brcr-hexagons on $u \otimes v \otimes w$ with the degrees $a$, $b$, $c$. In the first one, $\sigma_{A, B \otimes C}$ gives the factor $\chi(a, bc)$, since $v \otimes w$ has degree $bc$. The two steps give $\chi(a, b) \, \chi(a, c)$. In the second hexagon the factors are $\chi(ab, c)$ and $\chi(b, c) \, \chi(a, c)$. So the two hexagons hold exactly if $\chi$ is a bicharacter.

3. The composite $\sigma \circ \sigma$ multiplies $v \otimes w$ by $\chi(a, b) \, \chi(b, a)$.
:::

::: example ex:brcr-z3 (Three braidings for the group with three elements)
Let $G = \mathbb{Z}/3$, written with addition, and $K = \mathbb{C}$. By @eq:brcr-bicharacter a bicharacter satisfies $\chi(a, b) = \chi(1, 1)^{ab}$, and $\chi(1, 1)^3 = \chi(1, 3) = \chi(1, 0) = 1$. So $\chi(a, b) = \zeta^{k a b}$ with $\zeta = e^{2 \pi i / 3}$ and $k \in \{0, 1, 2\}$. For $k = 0$ we get the swap. For $k = 1$ and $k = 2$ we have $\chi(1, 1)^2 = \zeta^{2k} \neq 1$. These two braidings are not symmetries. Over $\mathbb{R}$ there is only the swap, since 1 is the only third root of unity.
:::

What happens with a cocycle in the associator? Take $\omega(1, 1, 1) = -1$ on $\mathbb{Z}/2$.

::: proposition prop:brcr-semion (A braiding that needs a root)
Let $\omega$ be the normalized 3-cocycle of $\mathbb{Z}/2$ with $\omega(1, 1, 1) = -1$ of @prop:mnct-z2. The category $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ has a braiding exactly if there is $i \in K$ with $i^2 = -1$. For each such $i$ there is one braiding, with $\sigma(v \otimes w) = i \, w \otimes v$ for $v$ and $w$ of degree 1 and $\sigma(v \otimes w) = w \otimes v$ if one of them has degree 0.
:::

::: proof
As in the last proof, a natural isomorphism $\sigma$ has the form $\sigma(v \otimes w) = \theta(a, b) \, w \otimes v$ with four numbers $\theta(a, b) \in K^\times$. Now the associators are part of the hexagons, so we use the full form in @def:mcc-braided. The first hexagon for the degrees $a$, $b$, $c$ is
$$ \omega(b, c, a) \; \theta(a, b + c) \; \omega(a, b, c) = \theta(a, c) \; \omega(b, a, c) \; \theta(a, b) . $$
All three values of $\omega$ are $(-1)^{abc}$, so this says
$$ (-1)^{abc} \, \theta(a, b + c) = \theta(a, b) \, \theta(a, c) . $$ {#eq:brcr-semion}
In the same way the second hexagon says $(-1)^{abc} \, \theta(a + b, c) = \theta(a, c) \, \theta(b, c)$.

Let $\sigma$ be a braiding. The unit maps are the usual ones, so @prop:brcr-unit gives $\theta(a, 0) = \theta(0, a) = 1$. For $a = b = c = 1$ equation @eq:brcr-semion reads $-\theta(1, 0) = \theta(1, 1)^2$. So $\theta(1, 1)^2 = -1$.

Conversely, let $\theta(1, 1) = i$ with $i^2 = -1$ and let the other three values be 1. For $a = b = c = 1$ both equations say $-1 = i^2$. If one of the degrees is 0, then the sign is 1. If $a = 0$, all values in @eq:brcr-semion are 1. If $b = 0$ or $c = 0$, one factor on the right is 1 and the other one is the left-hand side. The second equation is similar.
:::

So there is no braiding over $\mathbb{Q}$ or $\mathbb{R}$. Over $\mathbb{C}$ there are two, and neither is a symmetry, since $\sigma \circ \sigma$ multiplies vectors of degree $(1, 1)$ by $-1$. So a braiding is a choice, and there may be none.

::: check chk:brcr-braidings
1. What is $\sigma_{I, I}$?
2. How many braidings does $\mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/2)$ have, with the usual associator? Which are symmetries?
3. Show that $\mathsf{Vect}_K(S_3)$ has no braiding.
:::
