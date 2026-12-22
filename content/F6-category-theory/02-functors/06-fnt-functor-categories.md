---
title: Functor categories
---

Natural transformations compose, and each functor has an identity transformation. So the functors from $\mathcal{C}$ to $\mathcal{D}$ are the objects of a category. Natural transformations also compose in a second way, across two functors in a row, and the two ways agree by the interchange law.

## Vertical composition

Let $F, G, H \colon \mathcal{C} \to \mathcal{D}$ be functors, and let $\alpha \colon F \Rightarrow G$ and $\beta \colon G \Rightarrow H$ be natural transformations. Their vertical composite $\beta \circ \alpha \colon F \Rightarrow H$ has the components $(\beta \circ \alpha)_X = \beta_X \circ \alpha_X$. It is natural: for $f \colon X \to Y$,
$$ H(f) \circ \beta_X \circ \alpha_X = \beta_Y \circ G(f) \circ \alpha_X = \beta_Y \circ \alpha_Y \circ F(f) , $$
by the square of $\beta$ and then the square of $\alpha$. The identity transformation $1_F$ has the components $1_{F(X)}$.

::: definition def:fnt-functor-category (Functor category)
Let $\mathcal{C}$ be small and $\mathcal{D}$ locally small. The **functor category** $[\mathcal{C}, \mathcal{D}]$ has the functors $\mathcal{C} \to \mathcal{D}$ as objects and the natural transformations as morphisms, with vertical composition and the identity transformations.
:::

::: lean def:fnt-functor-category
:::

The laws of a category hold component by component, since they hold in $\mathcal{D}$. The conditions on size make each hom-set a set. A natural transformation is a family of morphisms indexed by the set of objects of $\mathcal{C}$, so the transformations from $F$ to $G$ form a subset of the product of the sets $\mathcal{D}(F(X), G(X))$. By @thm:fnt-componentwise-iso, the isomorphisms of $[\mathcal{C}, \mathcal{D}]$ are the natural isomorphisms.

::: example ex:fnt-functor-categories (Functor categories)
1. $[\mathsf{B}G, \mathsf{Set}]$. The objects are the actions of $G$ on sets, by @prop:fnt-actions. A natural transformation $\alpha$ between two actions on $X$ and $Y$ has one component, a map $\alpha \colon X \to Y$. Its naturality square for $g$ says $\alpha(g \cdot x) = g \cdot \alpha(x)$. So the morphisms are the equivariant maps, and $[\mathsf{B}G, \mathsf{Set}]$ is the category of $G$-sets.
2. $[\mathsf{2}, \mathsf{Set}]$. An object is a map $f \colon X_0 \to X_1$. A morphism from $f$ to $g \colon Y_0 \to Y_1$ is a pair of maps $a_0 \colon X_0 \to Y_0$ and $a_1 \colon X_1 \to Y_1$ with $g \circ a_0 = a_1 \circ f$, a commutative square. This is the category of the arrows of $\mathsf{Set}$.
3. $[\mathcal{I}, \mathcal{D}]$ for a discrete category $\mathcal{I}$. A functor is a family of objects $(D_i)_{i \in \mathcal{I}}$, and a natural transformation is any family of morphisms $D_i \to E_i$, since there are no squares to check. So $[\mathcal{I}, \mathcal{D}]$ is a product of copies of $\mathcal{D}$.
4. $[\mathsf{1}, \mathcal{D}]$ is isomorphic to $\mathcal{D}$: a functor from $\mathsf{1}$ picks one object, and a natural transformation one morphism.
:::

The function `SetNats` of the package counts the morphisms of $[\mathcal{C}, \mathsf{FinSet}]$ between two functors. For the functor $F \colon \mathsf{2} \to \mathsf{FinSet}$ that sends $0 \to 1$ to the map from a set of $3$ elements onto a set of $2$ elements that joins two points, it finds $15$ natural transformations from $F$ to $F$. @exr:fnt-count-nats asks you to find them by hand.

## Horizontal composition

Now put two functors in a row. Let $F, G \colon \mathcal{C} \to \mathcal{D}$ with $\alpha \colon F \Rightarrow G$, and $H, K \colon \mathcal{D} \to \mathcal{E}$ with $\beta \colon H \Rightarrow K$. The composites $H \circ F$ and $K \circ G$ go from $\mathcal{C}$ to $\mathcal{E}$, and there are two ways from $HF(X)$ to $KG(X)$:
$$ K(\alpha_X) \circ \beta_{F(X)} = \beta_{G(X)} \circ H(\alpha_X) . $$
The two agree, since this equation is the naturality square of $\beta$ for the morphism $\alpha_X \colon F(X) \to G(X)$.

::: definition def:fnt-horizontal (Horizontal composition)
The **horizontal composition** of $\alpha \colon F \Rightarrow G$ and $\beta \colon H \Rightarrow K$ is the natural transformation $\beta \ast \alpha \colon H \circ F \Rightarrow K \circ G$ with the components $(\beta \ast \alpha)_X = K(\alpha_X) \circ \beta_{F(X)}$.
:::

::: lean def:fnt-horizontal
:::

It is natural: for $f \colon X \to Y$, the square of $\beta \ast \alpha$ splits into the square of $\alpha$ under $K$ and the square of $\beta$ at $F(f)$. Two cases have their own names. For a functor $H$ and $\alpha \colon F \Rightarrow G$, the whiskering $H\alpha = 1_H \ast \alpha$ has the components $H(\alpha_X)$. For $\beta \colon H \Rightarrow K$ and a functor $F$, the whiskering $\beta F = \beta \ast 1_F$ has the components $\beta_{F(X)}$. The definition says $\beta \ast \alpha = K\alpha \circ \beta F$.

::: example ex:fnt-horizontal (Horizontal composites)
Let $\mathcal{D} = \mathcal{E} = \mathsf{B}G$ for a group $G$. A functor $\mathsf{B}G \to \mathsf{B}G$ is an endomorphism of $G$, and a natural transformation $c \colon \chi \Rightarrow \omega$ between two of them is an element $c$ with $\omega(g) c = c \chi(g)$ for all $g$. Let $\mathcal{C} = \mathsf{1}$. A functor $\mathsf{1} \to \mathsf{B}G$ picks the one object, and a natural transformation between two of them is any element $a \in G$. The horizontal composite of $a$ and $c$ is $\omega(a) c$, which equals $c \chi(a)$.
:::

## The interchange law

Four natural transformations in a square can be composed in two orders. @fig:fnt-interchange draws them.

::: figure fig:fnt-interchange {fig=f6-fnt-interchange width=0.85}
Three functors $F, G, H \colon \mathcal{C} \to \mathcal{D}$ with $\alpha \colon F \Rightarrow G$ and $\beta \colon G \Rightarrow H$, and three functors $I, J, K \colon \mathcal{D} \to \mathcal{E}$ with $\gamma \colon I \Rightarrow J$ and $\delta \colon J \Rightarrow K$. The program checks the interchange law in the case of @ex:fnt-horizontal for the group $S_3$, for all $\alpha$ and $\beta$, and for all $\gamma$ and $\delta$ between five endomorphisms of $S_3$: $2412$ cases.
:::

::: theorem thm:fnt-interchange (The interchange law)
In the situation of @fig:fnt-interchange,
$$ (\delta \circ \gamma) \ast (\beta \circ \alpha) = (\delta \ast \beta) \circ (\gamma \ast \alpha) . $$
:::

::: proof
Both sides go from $I \circ F$ to $K \circ H$. At an object $X$, the left side is
$$ K(\beta_X \circ \alpha_X) \circ \delta_{F(X)} \circ \gamma_{F(X)} = K(\beta_X) \circ K(\alpha_X) \circ \delta_{F(X)} \circ \gamma_{F(X)} . $$
The right side is $K(\beta_X) \circ \delta_{G(X)} \circ J(\alpha_X) \circ \gamma_{F(X)}$. The naturality square of $\delta$ for $\alpha_X$ is $K(\alpha_X) \circ \delta_{F(X)} = \delta_{G(X)} \circ J(\alpha_X)$, so the two sides are equal.
:::

::: lean thm:fnt-interchange
:::

The law says that a diagram of functors and natural transformations has one composite, whatever the order in which its pieces are composed. Categories, functors and natural transformations form a structure with three levels, a 2-category. Chapter 13 meets this structure again in Mathlib.

::: check chk:fnt-functor-categories
1. Describe the objects and the morphisms of $[\mathsf{B}(\mathbb{Z}/2), \mathsf{Set}]$.
2. In $[\mathsf{2}, \mathsf{Set}]$, when is the morphism $(a_0, a_1)$ an isomorphism?
3. Let $\alpha \colon F \Rightarrow G$ and let $H$ be a functor. Write the component of $H\alpha$ at $X$, and check that $H\alpha$ is natural.
:::
