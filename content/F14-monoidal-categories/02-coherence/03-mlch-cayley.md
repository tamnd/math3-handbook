---
title: A category that acts on itself
---

Functors compose without brackets: $(F \circ G) \circ H$ and $F \circ (G \circ H)$ are the same functor. Can we replace the objects of a monoidal category by functors, in such a way that $\otimes$ becomes composition?

## Cayley's theorem for monoids

For monoids this is an old trick. Let $M$ be a monoid. Each $a \in M$ gives the map $L_a \colon M \to M$, $L_a(x) = ax$. Then $L_a \circ L_b = L_{ab}$, and $L_a(1) = a$, so different elements give different maps. Which maps $f \colon M \to M$ have the form $L_a$? Exactly those with
$$ f(xy) = f(x) \, y \qquad \text{for all } x, y \in M . $$ {#eq:mlch-equivariant}
The maps $L_a$ satisfy this because $a(xy) = (ax)y$. Conversely, put $x = 1$ in @eq:mlch-equivariant. Then $f(y) = f(1) \, y$, so $f = L_a$ with $a = f(1)$. So $M$ is isomorphic to the monoid of the maps that commute with the multiplication from the right. In that monoid the product is composition.

For $M = \mathbb{Z}/3$ with addition the maps are the three rotations $x \mapsto a + x$, and they are 3 of the 27 maps $M \to M$.

Now we do the same for a monoidal category $\mathcal{C}$. The maps $f$ become functors $F \colon \mathcal{C} \to \mathcal{C}$. The equation @eq:mlch-equivariant becomes an isomorphism $F(X) \otimes Y \to F(X \otimes Y)$, and it is part of the data. An isomorphism that replaces an equation needs rules of its own.

## Module endofunctors

::: definition def:mlch-module-endofunctor (Module endofunctor)
Let $\mathcal{C}$ be a monoidal category. A *module endofunctor* of $\mathcal{C}$ is a pair $(F, \gamma)$ of a functor $F \colon \mathcal{C} \to \mathcal{C}$ and a natural isomorphism $\gamma_{X, Y} \colon F(X) \otimes Y \to F(X \otimes Y)$ such that
$$ F(\alpha_{X, Y, Z}) \circ \gamma_{X \otimes Y, Z} \circ (\gamma_{X, Y} \otimes 1_Z) = \gamma_{X, Y \otimes Z} \circ \alpha_{F(X), Y, Z} , $$ {#eq:mlch-module-pentagon}
$$ F(\rho_X) \circ \gamma_{X, I} = \rho_{F(X)} $$ {#eq:mlch-module-unit}
for all objects $X$, $Y$ and $Z$. A morphism $\theta \colon (F, \gamma) \to (F', \gamma')$ is a natural transformation $\theta \colon F \Rightarrow F'$ with
$$ \theta_{X \otimes Y} \circ \gamma_{X, Y} = \gamma'_{X, Y} \circ (\theta_X \otimes 1_Y) $$ {#eq:mlch-module-morphism}
for all objects $X$ and $Y$. The category of module endofunctors is $\mathcal{E}(\mathcal{C})$.
:::

::: figure fig:mlch-module-functor {fig=f14-mlch-module-functor width=0.95}
The two rules for $\gamma$, written $FX$ for $F(X)$ and $XY$ for $X \otimes Y$. Left: two ways from $((FX) Y) Z$ to $F(X(YZ))$. The upper way takes in $Y$ and then $Z$, and moves the brackets inside $F$. The lower way moves the brackets first and takes in $YZ$ at once. Right: taking in the unit and removing it inside $F$ is the same as removing it outside.
:::

@fig:mlch-module-functor shows the two rules. The first compares two ways to take $Y$ and $Z$ into $F$, and it has five arrows like the pentagon. The word "module" comes from algebra: a map $f$ of right modules satisfies $f(xy) = f(x) y$, and here $\mathcal{C}$ acts on itself from the right. The composite of two morphisms is a morphism, by @eq:mlch-module-morphism for both, so $\mathcal{E}(\mathcal{C})$ is a category.

The main example is multiplication from the left. For an object $A$ take $F = A \otimes -$. Then $\gamma$ must be a map $(A \otimes X) \otimes Y \to A \otimes (X \otimes Y)$, and $\alpha_{A, X, Y}$ is one. @sec:mlch-strictification checks the rules.

*Sets of morphisms.* The functor category of F6 (@def:fnt-functor-category) starts from a small category, so that the natural transformations between two functors form a set. Here $\mathcal{C}$ can be large, for example the category of all vector spaces. The next lemma shows that this makes no trouble in $\mathcal{E}(\mathcal{C})$. A morphism is fixed by one morphism of $\mathcal{C}$, as a map $f$ with @eq:mlch-equivariant is fixed by $f(1)$.

::: lemma lem:mlch-value (The value at the unit)
Let $\theta \colon (F, \gamma) \to (F', \gamma')$ be a morphism of $\mathcal{E}(\mathcal{C})$. Then for each object $Y$
$$ \theta_Y \circ F(\lambda_Y) \circ \gamma_{I, Y} = F'(\lambda_Y) \circ \gamma'_{I, Y} \circ (\theta_I \otimes 1_Y) . $$ {#eq:mlch-value}
So two morphisms from $(F, \gamma)$ to $(F', \gamma')$ with the same value at $I$ are equal. If $\mathcal{C}$ is locally small, then so is $\mathcal{E}(\mathcal{C})$.
:::

::: proof
The naturality of $\theta$ for $\lambda_Y \colon I \otimes Y \to Y$ says $\theta_Y \circ F(\lambda_Y) = F'(\lambda_Y) \circ \theta_{I \otimes Y}$. Compose with $\gamma_{I, Y}$ and use @eq:mlch-module-morphism for $X = I$. This is @eq:mlch-value. The maps $F(\lambda_Y)$ and $\gamma_{I, Y}$ are isomorphisms, so $\theta_I$ determines $\theta_Y$. The map $\theta \mapsto \theta_I$ from the morphisms $(F, \gamma) \to (F', \gamma')$ to the set $\mathcal{C}(F(I), F'(I))$ is then injective.
:::

## Composition is a strict tensor product

::: proposition prop:mlch-endofunctors-strict (Module endofunctors form a strict monoidal category)
Let $\mathcal{C}$ be a monoidal category. For module endofunctors $(F, \gamma)$ and $(G, \delta)$ let
$$ (F, \gamma) \otimes (G, \delta) = (F \circ G, \varepsilon) , \qquad \varepsilon_{X, Y} = F(\delta_{X, Y}) \circ \gamma_{G(X), Y} , $$ {#eq:mlch-module-product}
and for morphisms $\theta \colon (F, \gamma) \to (F', \gamma')$ and $\kappa \colon (G, \delta) \to (G', \delta')$ let $(\theta \otimes \kappa)_X = F'(\kappa_X) \circ \theta_{G(X)}$. With the identity functor and $\gamma = 1$ as the unit object, $\mathcal{E}(\mathcal{C})$ is a strict monoidal category.
:::

::: proof
*The product of objects.* The map $\varepsilon_{X, Y} \colon F(G(X)) \otimes Y \to F(G(X) \otimes Y) \to F(G(X \otimes Y))$ is a natural isomorphism. The naturality of $\gamma$ for $\delta_{X, Y}$ says $\gamma_{G(X \otimes Y), Z} \circ (F(\delta_{X, Y}) \otimes 1) = F(\delta_{X, Y} \otimes 1) \circ \gamma_{G(X) \otimes Y, Z}$. So
$$ \begin{aligned} FG(\alpha) \circ \varepsilon_{X \otimes Y, Z} \circ (\varepsilon_{X, Y} \otimes 1) &= F\bigl( G(\alpha) \circ \delta_{X \otimes Y, Z} \circ (\delta_{X, Y} \otimes 1) \bigr) \circ \gamma_{G(X) \otimes Y, Z} \circ (\gamma_{G(X), Y} \otimes 1) \\ &= F(\delta_{X, Y \otimes Z}) \circ F(\alpha_{G(X), Y, Z}) \circ \gamma_{G(X) \otimes Y, Z} \circ (\gamma_{G(X), Y} \otimes 1) \\ &= F(\delta_{X, Y \otimes Z}) \circ \gamma_{G(X), Y \otimes Z} \circ \alpha_{FG(X), Y, Z} = \varepsilon_{X, Y \otimes Z} \circ \alpha_{FG(X), Y, Z} . \end{aligned} $$
The second step is @eq:mlch-module-pentagon for $(G, \delta)$, and the third is the same rule for $(F, \gamma)$ at the objects $G(X)$, $Y$ and $Z$. For the unit, $FG(\rho_X) \circ F(\delta_{X, I}) \circ \gamma_{G(X), I} = F(\rho_{G(X)}) \circ \gamma_{G(X), I} = \rho_{FG(X)}$ by @eq:mlch-module-unit for $G$ and for $F$.

*The product of morphisms.* The transformation $\theta \otimes \kappa$ is the horizontal composite of @def:fnt-horizontal. It satisfies @eq:mlch-module-morphism, since
$$ \begin{aligned} F'(\kappa_{X \otimes Y}) \circ \theta_{G(X \otimes Y)} \circ F(\delta_{X, Y}) \circ \gamma_{G(X), Y} &= F'(\kappa_{X \otimes Y} \circ \delta_{X, Y}) \circ \theta_{G(X) \otimes Y} \circ \gamma_{G(X), Y} \\ &= F'(\delta'_{X, Y}) \circ F'(\kappa_X \otimes 1) \circ \gamma'_{G(X), Y} \circ (\theta_{G(X)} \otimes 1) \\ &= F'(\delta'_{X, Y}) \circ \gamma'_{G'(X), Y} \circ \bigl( (F'(\kappa_X) \circ \theta_{G(X)}) \otimes 1 \bigr) . \end{aligned} $$
The steps use the naturality of $\theta$ for $\delta_{X, Y}$, then @eq:mlch-module-morphism for $\kappa$ and for $\theta$, and then the naturality of $\gamma'$ for $\kappa_X$. That $\otimes$ is a functor is the interchange law of @thm:fnt-interchange.

*Strictness.* Composition of functors is associative with the identity functor as unit, and so is the horizontal composition of transformations. For a third pair $(H, \zeta)$, both ways to form the triple product give $F(G(\zeta_{X, Y})) \circ F(\delta_{H(X), Y}) \circ \gamma_{GH(X), Y}$. So the product of $\mathcal{E}(\mathcal{C})$ is strictly associative, and the unit object is a strict unit.
:::

The category $\mathcal{E}(\mathcal{C})$ is strict whatever $\mathcal{C}$ is. The associator of $\mathcal{C}$ is not lost. It has moved into the data $\gamma$ of the objects.

::: check chk:mlch-cayley
1. For $M = \mathbb{Z}/3$ write the table of a map $M \to M$ that does not satisfy @eq:mlch-equivariant, and give $x$ and $y$ where it fails.
2. In the monoid of the strings over $\{0, 1\}$, which maps $f$ satisfy $f(xy) = f(x) y$?
3. Which axiom of a monoidal category does @eq:mlch-module-pentagon become for $F = A \otimes -$ and $\gamma = \alpha$?
4. Let $\mathcal{C}$ be strict and $F = A \otimes -$ with $\gamma = 1$. What is the product of $A \otimes -$ and $B \otimes -$ in $\mathcal{E}(\mathcal{C})$?
:::
