---
title: Pictures for functors
---

The functors $\mathcal{C} \to \mathcal{C}$ form a strict monoidal category with $F \otimes G = F \circ G$, so we can draw them. Can we also draw functors between different categories, such as those of an adjunction?

## Regions

Yes, if each region of the picture is a category. A *region* between the strands is a category. A *strand* is a functor, from the category on its right to the category on its left. A *box* is a natural transformation. A word of strands $F_1 \, F_2 \cdots F_n$ means the composite $F_1 \circ F_2 \circ \dots \circ F_n$, so the category at the far right is the source. The empty word in a region $\mathcal{C}$ means the identity functor $1_{\mathcal{C}}$.

A layer $(U, \theta, V)$ with $\theta \colon F \Rightarrow F'$ is the natural transformation $U \theta V \colon U F V \Rightarrow U F' V$, with the components $U(\theta_{V(X)})$. A diagram is the composite of its layers. For the move, let $\psi \colon G \Rightarrow G'$ stand to the right of $\theta$, with a functor $V$ in the middle. Then $(F' V \psi) \circ (\theta V G) = (\theta V G') \circ (F V \psi)$, since both are the horizontal composite of $\theta$ and $V \psi$ (@thm:fnt-interchange). So an interchange move does not change the natural transformation.

An object $X$ of $\mathcal{C}$ is a functor from the category with one morphism to $\mathcal{C}$. We draw it as a strand at the right end of the picture. A morphism $X \to X'$ is then a box on this strand.

## Adjunctions

Let $L \colon \mathcal{C} \to \mathcal{D}$ and $R \colon \mathcal{D} \to \mathcal{C}$ be functors. A natural transformation $\eta \colon 1_{\mathcal{C}} \Rightarrow R L$ has no strand above it and two strands below. We draw it as one bent strand that comes from below as $R$, turns at the top, and goes down as $L$. The region inside the arc is $\mathcal{D}$. In the same way $\varepsilon \colon L R \Rightarrow 1_{\mathcal{D}}$ is a strand that goes down as $L$, turns, and goes up as $R$, with $\mathcal{C}$ inside. @fig:strd-zigzag shows both.

::: figure fig:strd-zigzag {fig=f14-strd-zigzag width=0.95}
The two zigzag equations. The shaded region is the category $\mathcal{D}$ and the white region is $\mathcal{C}$. Left: the strand $L$ turns up at $\varepsilon$ and down again at $\eta$, and it can be pulled straight. Right: the same for $R$, with $\varepsilon$ on the right and $\eta$ on the left.
:::

::: proposition prop:strd-adjunction (An adjunction is a pair of bent strands)
Let $\mathcal{C}$ and $\mathcal{D}$ be locally small categories with functors $L \colon \mathcal{C} \to \mathcal{D}$ and $R \colon \mathcal{D} \to \mathcal{C}$.

1. Let $\eta \colon 1_{\mathcal{C}} \Rightarrow R L$ and $\varepsilon \colon L R \Rightarrow 1_{\mathcal{D}}$ be natural transformations with
$$ (\varepsilon L) \circ (L \eta) = 1_L , \qquad (R \varepsilon) \circ (\eta R) = 1_R . $$ {#eq:strd-zigzag}
Then the maps $\varphi(h) = R(h) \circ \eta_X$, for $h \colon L(X) \to Y$, form an adjunction $L \dashv R$. The inverse is $\varphi^{-1}(k) = \varepsilon_Y \circ L(k)$, for $k \colon X \to R(Y)$.
2. Each adjunction $L \dashv R$ comes from exactly one such pair, and this pair is its unit and counit.
:::

::: proof
*Part 1.* In the picture, $h$ is a box with the strands $L$ and $X$ above it and the strand $Y$ below. To form $\varphi(h)$ we bend the strand $L$ with $\eta$, and to form $\varphi^{-1}(k)$ we bend the strand $R$ back with $\varepsilon$. If we do both to $h$, then the strand $L$ has two turns. A move brings $h$ below the turn $\varepsilon$. Then the strand is as on the left in @fig:strd-zigzag, and we pull it straight. In formulas,
$$ \varepsilon_Y \circ L R(h) \circ L(\eta_X) = h \circ \varepsilon_{L(X)} \circ L(\eta_X) = h . $$
The first step is the move, which is the naturality of $\varepsilon$, and the second step is the first equation of @eq:strd-zigzag. For $k \colon X \to R(Y)$ the box $k$ moves above the turn $\eta$, and the second equation finishes:
$$ R(\varepsilon_Y) \circ R L(k) \circ \eta_X = R(\varepsilon_Y) \circ \eta_{R(Y)} \circ k = k . $$
So the two maps are inverse to each other. For @eq:adj-natural let $u \colon X' \to X$ and $k \colon Y \to Y'$. Then
$$ \varphi(k \circ h \circ L(u)) = R(k) \circ R(h) \circ R L(u) \circ \eta_{X'} = R(k) \circ R(h) \circ \eta_X \circ u = R(k) \circ \varphi(h) \circ u , $$
where the box $u$ moved past $\eta$. So $\varphi$ is an adjunction.

*Part 2.* Let $\varphi$ be an adjunction, and set $\eta_X = \varphi(1_{L(X)})$ and $\varepsilon_Y = \varphi^{-1}(1_{R(Y)})$. For $h \colon L(X) \to Y$, @eq:adj-natural for the composite $h \circ 1_{L(X)}$ gives $\varphi(h) = R(h) \circ \eta_X$. In the same way @eq:adj-natural-inverse gives $\varphi^{-1}(k) = \varepsilon_Y \circ L(k)$. For $u \colon X' \to X$ the morphism $\varphi(L(u))$ is $R L(u) \circ \eta_{X'}$ by the first formula, and it is $\eta_X \circ u$ by @eq:adj-natural. So $\eta$ is natural, and the same argument with $\varphi^{-1}$ shows that $\varepsilon$ is natural. Now $1_{R(Y)} = \varphi(\varepsilon_Y) = R(\varepsilon_Y) \circ \eta_{R(Y)}$ and $1_{L(X)} = \varphi^{-1}(\eta_X) = \varepsilon_{L(X)} \circ L(\eta_X)$. These are the equations @eq:strd-zigzag. The pair is unique, since $\varphi(1_{L(X)}) = \eta_X$ and $\varphi^{-1}(1_{R(Y)}) = \varepsilon_Y$ hold for each pair as in part 1.
:::

This is @thm:adj-unit-counit again, and the triangle identities are one rule: *a bent strand can be pulled straight.*

::: example ex:strd-nested (Two adjunctions)
Let $L \dashv R$ be as above, and let $L' \colon \mathcal{D} \to \mathcal{E}$ and $R' \colon \mathcal{E} \to \mathcal{D}$ be a second adjunction $L' \dashv R'$ with $\eta'$ and $\varepsilon'$. The unit of $L' L \dashv R R'$ must be a picture with the strands $R \, R' \, L' \, L$ below. We draw the arc of $\eta'$ inside the arc of $\eta$. This is $(R \eta' L) \circ \eta$, and the regions from outside to inside are $\mathcal{C}$, $\mathcal{D}$ and $\mathcal{E}$. The counit $\varepsilon' \circ (L' \varepsilon R')$ is the arc of $\varepsilon$ inside the arc of $\varepsilon'$. In the zigzag of $L' L$ two parallel strands are pulled straight one after the other (@exr:strd-composite).
:::

## The monad of an adjunction

An adjunction $L \dashv R$ gives a monad $T = R L$ on $\mathcal{C}$ with the unit $\eta$ and the product $\mu = R \varepsilon L$ (@thm:mnd-from-adjunction). In @fig:strd-monad the product $\mu$ has the four strands $R \, L \, R \, L$ above, and $\varepsilon$ joins the two strands in the middle.

::: figure fig:strd-monad {fig=f14-strd-monad width=0.95}
The monad $T = R L$ of an adjunction. The shaded region is $\mathcal{D}$. From left to right: the unit $\eta$; the product $\mu = R \varepsilon L$; and the two sides of the associative law, in which the two turns stand at different heights.
:::

The pictures prove the laws of @def:mnd-monad.

- *Associative law.* Both $\mu \circ T \mu$ and $\mu \circ \mu T$ have six strands above and two copies of $\varepsilon$, for the strands 2 and 3 and for the strands 4 and 5. The sides differ in the order of the two copies, and this is one interchange move.
- *Unit laws.* In $\mu \circ \eta T$ the strand $R$ has two turns, and the second equation of @eq:strd-zigzag gives $1_T$. In $\mu \circ T \eta$ the strand $L$ has them, and the first equation gives $1_T$.

::: check chk:strd-functors
1. Which category is the region between $R$ and $L$ in the picture of $T = R L$, and which one is outside?
2. Draw $\delta = L \eta R \colon L R \Rightarrow L R L R$. Which law does the comonad $L R$ satisfy by one interchange move?
:::
