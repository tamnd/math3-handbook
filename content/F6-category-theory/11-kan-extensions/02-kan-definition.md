---
title: Left and right Kan extensions
---

This section defines Kan extensions by their universal properties. It shows that they are the adjoints of a restriction, and that colimits, limits and the $G$-sets of @sec:kan-induced are Kan extensions.

## The definition

Let $K \colon \mathcal{C} \to \mathcal{D}$ and $F \colon \mathcal{C} \to \mathcal{E}$ be functors. The restriction along $K$ sends a functor $S \colon \mathcal{D} \to \mathcal{E}$ to $K^\ast S = S \circ K$, and a natural transformation $\beta \colon S \Rightarrow S'$ to the whiskering $K^\ast \beta = \beta K$ of @def:fnt-horizontal, with the components $\beta_{K(c)}$. We look for a functor $L \colon \mathcal{D} \to \mathcal{E}$ such that $L \circ K$ is near to $F$.

::: definition def:kan-left (Left Kan extension)
A **left Kan extension** of $F$ along $K$ is a functor $L \colon \mathcal{D} \to \mathcal{E}$ with a natural transformation $\eta \colon F \Rightarrow L \circ K$ that has the following property. For each functor $S \colon \mathcal{D} \to \mathcal{E}$ and each $\alpha \colon F \Rightarrow S \circ K$ there is exactly one $\beta \colon L \Rightarrow S$ with
$$ \alpha = \beta K \circ \eta . $$ {#eq:kan-left}
We write $\operatorname{Lan}_K F$ for $L$, and we call $\eta$ the unit.
:::

::: lean def:kan-left
:::

::: definition def:kan-right (Right Kan extension)
A **right Kan extension** of $F$ along $K$ is a functor $R \colon \mathcal{D} \to \mathcal{E}$ with a natural transformation $\varepsilon \colon R \circ K \Rightarrow F$ such that for each functor $S \colon \mathcal{D} \to \mathcal{E}$ and each $\alpha \colon S \circ K \Rightarrow F$ there is exactly one $\beta \colon S \Rightarrow R$ with $\alpha = \varepsilon \circ \beta K$. We write $\operatorname{Ran}_K F$ for $R$, and we call $\varepsilon$ the counit.
:::

::: lean def:kan-right
:::

@fig:kan-left draws the triangle of a left Kan extension, and an instance where $\mathcal{D}$ is the category $\mathsf{2}$ with one morphism $0 \to 1$ that is not an identity.

::: figure fig:kan-left {fig=f6-kan-left width=0.95}
The left Kan extension of $F$ along $K$, and an instance with $\mathcal{C} = \mathsf{1}$ and $\mathcal{D} = \mathsf{2}$. Left: the functor $F \colon \mathcal{C} \to \mathcal{E}$ extends along $K \colon \mathcal{C} \to \mathcal{D}$ to $\operatorname{Lan}_K F \colon \mathcal{D} \to \mathcal{E}$, with the transformation $\eta \colon F \Rightarrow (\operatorname{Lan}_K F) K$, and each $\alpha \colon F \Rightarrow S K$ is $(\beta K) \eta$ for exactly one $\beta$. Right: for $K \colon \mathsf{1} \to \mathsf{2}$ that picks the object $0$, and $F$ with the value $A = \{a_1, a_2, a_3\}$, the left Kan extension is the identity map of $A$ on the morphism $0 \to 1$. The program checks the universal property against all $60$ functors $S \colon \mathsf{2} \to \mathsf{Set}$ with sets of at most $3$ elements. In each case both sides have $|S(0)|^3$ transformations.
:::

The pair $(L, \eta)$ is a universal arrow from $F$ to the functor $K^\ast$ (@def:adj-universal-arrow). So two left Kan extensions $(L, \eta)$ and $(L', \eta')$ of $F$ along $K$ are related by exactly one isomorphism $\beta \colon L \Rightarrow L'$ with $\beta K \circ \eta = \eta'$, and the same holds for right Kan extensions. The unit $\eta$ need not be an isomorphism, so $L$ is only the best approximation to an extension. @sec:kan-pointwise shows that $\eta$ is an isomorphism when $K$ is fully faithful and the extension is pointwise.

The right Kan extension in the instance of @fig:kan-right has a one-point set at $1$. A left and a right Kan extension of one functor can differ, even along a fully faithful $K$.

::: figure fig:kan-right {fig=f6-kan-right width=0.95}
The right Kan extension of $F$ along $K$, and the same instance with $\mathcal{C} = \mathsf{1}$ and $\mathcal{D} = \mathsf{2}$. Left: the functor $\operatorname{Ran}_K F \colon \mathcal{D} \to \mathcal{E}$ comes with the transformation $\varepsilon \colon (\operatorname{Ran}_K F) K \Rightarrow F$, and each $\alpha \colon S K \Rightarrow F$ is $\varepsilon (\beta K)$ for exactly one $\beta$. Right: for $K \colon \mathsf{1} \to \mathsf{2}$ that picks the object $0$, and $F$ with the value $A = \{a_1, a_2, a_3\}$, the right Kan extension is the map from $A$ to a set with one element. The program checks the universal property against the same $60$ functors $S$, and in each case both sides have $3^{|S(0)|}$ transformations.
:::

## Kan extensions as adjoints

When all the left Kan extensions along $K$ exist, they form a functor.

::: theorem thm:kan-adjoint (Kan extensions are adjoint to restriction)
Let $K \colon \mathcal{C} \to \mathcal{D}$ be a functor between small categories, and let $\mathcal{E}$ be a category such that each $F \colon \mathcal{C} \to \mathcal{E}$ has a left Kan extension $(\operatorname{Lan}_K F, \eta_F)$ along $K$. Then there is exactly one way to make $F \mapsto \operatorname{Lan}_K F$ a functor $\operatorname{Lan}_K \colon [\mathcal{C}, \mathcal{E}] \to [\mathcal{D}, \mathcal{E}]$ such that $\eta$ is natural in $F$. With this functor,
$$ \operatorname{Lan}_K \dashv K^\ast , $$ {#eq:kan-adjoint}
with the unit $\eta$. Dually, if each $F$ has a right Kan extension along $K$, then $K^\ast \dashv \operatorname{Ran}_K$, with the counit $\varepsilon$.
:::

::: proof
For a transformation $\alpha \colon F \Rightarrow K^\ast S$, a transformation $\beta \colon \operatorname{Lan}_K F \Rightarrow S$ with $K^\ast \beta \circ \eta_F = \alpha$ is exactly the $\beta$ of @eq:kan-left. So $(\operatorname{Lan}_K F, \eta_F)$ is a universal arrow from $F$ to $K^\ast$ (@def:adj-universal-arrow), and @thm:adj-universal-arrows gives the functor and the adjunction. The statement on right Kan extensions is the dual statement.
:::

::: lean thm:kan-adjoint
:::

Conversely, the unit of an adjunction is a universal arrow. So if $K^\ast$ has a left adjoint $L$ with the unit $\eta$, then each $(L(F), \eta_F)$ is a left Kan extension of $F$ along $K$.

For the inclusion $i \colon \mathsf{B}H \to \mathsf{B}G$, @thm:kan-induced gives both adjoints of $i^\ast$. So $\operatorname{Lan}_i X = G \times_H X$, with the unit $x \mapsto [e, x]$, and $\operatorname{Ran}_i X = \operatorname{Hom}_H(G, X)$, with the counit $\varphi \mapsto \varphi(e)$.

## Colimits and limits

Let $\mathsf{1}$ be the category with one object and one morphism, and let $! \colon \mathcal{C} \to \mathsf{1}$ be the only functor. A functor $\mathsf{1} \to \mathcal{E}$ is an object $T$ of $\mathcal{E}$, and the restriction $!^\ast T$ is the constant functor $\Delta T$ with the value $T$.

::: proposition prop:kan-limits (Colimits and limits as Kan extensions)
Let $F \colon \mathcal{C} \to \mathcal{E}$ be a functor. A pair $(T, \eta)$ of an object $T$ and a transformation $\eta \colon F \Rightarrow \Delta T$ is a left Kan extension of $F$ along $! \colon \mathcal{C} \to \mathsf{1}$ exactly when the morphisms $\eta_c \colon F(c) \to T$ form a colimit of $F$. Dually, the right Kan extensions of $F$ along $!$ are the limits of $F$.
:::

::: proof
A transformation $\alpha \colon F \Rightarrow \Delta S$ is a cocone with the apex $S$ (@def:lim-cone). A transformation $T \Rightarrow S$ of functors $\mathsf{1} \to \mathcal{E}$ is one morphism $\beta \colon T \to S$, and $\beta ! \circ \eta$ has the components $\beta \circ \eta_c$. So @eq:kan-left says that each cocone factors through $\eta$ by exactly one $\beta$, which is the definition of a colimit (@def:lim-limit). The dual argument gives the limits.
:::

::: lean prop:kan-limits
:::

With @thm:kan-adjoint, the proposition says that $\operatorname{colim} \dashv \Delta \dashv \lim$ when all colimits and limits of shape $\mathcal{C}$ exist. This is the description of limits by Kan in @exr:lim-kan. Three shapes give three instances.

1. *Two objects.* For the discrete category with two objects, $\operatorname{Lan}_! F$ is the coproduct $F(0) \sqcup F(1)$ and $\operatorname{Ran}_! F$ is the product $F(0) \times F(1)$.
2. *A parallel pair.* For the category with two morphisms $u, v \colon 0 \to 1$, $\operatorname{Lan}_! F$ is the coequalizer of $F(u)$ and $F(v)$, and $\operatorname{Ran}_! F$ is the equalizer.
3. *No objects.* For the empty category, $\operatorname{Lan}_! F$ is an initial object of $\mathcal{E}$, and $\operatorname{Ran}_! F$ is a terminal object.

::: check chk:kan-definition
1. Let $K \colon \mathcal{C} \to \mathcal{D}$ be an isomorphism of categories. Show that $F \circ K^{-1}$, with the identity transformation, is a left and a right Kan extension of $F$ along $K$.
2. Let $\mathcal{C}$ be the empty category, and let $\mathcal{E}$ have an initial object $0$. Show that the constant functor with the value $0$ is a left Kan extension of the empty functor along each $K \colon \mathcal{C} \to \mathcal{D}$.
3. Let $\mathcal{E}$ be the chain $0 < 1 < 2$ as a category, and let $K \colon \mathsf{1} \to \mathsf{2}$ pick the object $0$. Find $\operatorname{Ran}_K F$ for the functor $F$ with the value $1$.
:::
