---
title: Which objects have duals
---

Bending strands is a condition on an object, not a construction for all of them. We find the dualizable objects in four categories, and then we use duals to invert a natural transformation.

## Modules

::: theorem thm:rgpv-dualizable-modules (Dualizable modules)
Let $R$ be a commutative ring. A module $M$ has a left dual in $(\mathsf{Mod}_R, \otimes_R, R)$ exactly if it is finitely generated and projective. Then $M^* = \operatorname{Hom}_R(M, R)$ with $\operatorname{ev}(f \otimes m) = f(m)$.
:::

::: proof
*A dual gives a projective module.* Let $D$ be a left dual of $M$ with $\operatorname{ev}$ and $\operatorname{coev}$. The element $\operatorname{coev}(1)$ is a finite sum $\sum_{i=1}^n x_i \otimes d_i$ with $x_i \in M$ and $d_i \in D$. Let $\varphi_i \colon M \to R$ be the linear map $m \mapsto \operatorname{ev}(d_i \otimes m)$. The first zigzag equation, applied to $m \in M$, is
$$ m = \sum_{i=1}^n \varphi_i(m) \, x_i . $$ {#eq:rgpv-dual-basis}
So the composite $M \to R^n \to M$ of $m \mapsto (\varphi_i(m))_i$ and $(c_i)_i \mapsto \sum_i c_i x_i$ is the identity. The second map is onto, so $M$ is finitely generated, and $M$ is a direct summand of $R^n$. By @thm:proj-equivalent it is projective.

*A projective module has a dual.* Let $M$ be finitely generated and projective. By @thm:proj-equivalent there are linear maps $M \to R^n \to M$ with composite $1_M$. Let $\varphi_i \colon M \to R$ be the coordinates of the first map and $x_i \in M$ the images of the basis vectors under the second one. Then @eq:rgpv-dual-basis holds. Let $M^* = \operatorname{Hom}_R(M, R)$. The map $(f, m) \mapsto f(m)$ is bilinear, so it gives $\operatorname{ev} \colon M^* \otimes M \to R$. Let $\operatorname{coev}(1) = \sum_i x_i \otimes \varphi_i$. The first zigzag is @eq:rgpv-dual-basis. The second one sends $f \in M^*$ to $\sum_i f(x_i) \varphi_i$, and
$$ \sum_i f(x_i) \varphi_i(m) = f \Bigl( \sum_i \varphi_i(m) x_i \Bigr) = f(m) $$
for all $m \in M$. So it is the identity of $M^*$.
:::

The pairs $(x_i, \varphi_i)$ with @eq:rgpv-dual-basis are a *dual basis* of $M$, although the $x_i$ need not be a basis. By @prop:rgpv-dual-unique $\sum_i x_i \otimes \varphi_i$ does not depend on the choice.

::: example ex:rgpv-ideal (A dual without a basis)
Let $R = \mathbb{Z}[\sqrt{-5}]$ and $M = (2, 1 + \sqrt{-5})$. This ideal is projective and not free (@thm:proj-ideal-not-free). Take $x_1 = 2$, $x_2 = 1 + \sqrt{-5}$ and
$$ \varphi_1(m) = -m , \qquad \varphi_2(m) = \tfrac{1}{2} (1 - \sqrt{-5}) \, m . $$
Since $\varphi_2(x_1) = 1 - \sqrt{-5}$ and $\varphi_2(x_2) = \tfrac{6}{2} = 3$, the map $\varphi_2$ has values in $R$. For $m \in M$ we get $\varphi_1(m) x_1 + \varphi_2(m) x_2 = -2m + 3m = m$. So $M$ has a dual, and $\sum_i \varphi_i(x_i) = -2 + 3 = 1$. This is the number that a line should have.
:::

For a field $K$ the dualizable objects of $\mathsf{Vect}_K$ are the spaces of finite dimension, which confirms the end of the opening.

## Sets and relations

::: proposition prop:rgpv-sets-relations (Duals of sets)
1. In $(\mathsf{Set}, \times)$ a set has a left dual exactly if it has one element.
2. In $\mathsf{Rel}$ each set $X$ is its own left dual, with the relations
$$ \operatorname{ev} = \{ ((x, x), \ast) : x \in X \} , \qquad \operatorname{coev} = \{ (\ast, (x, x)) : x \in X \} . $$
The mate of a relation $S \subseteq X \times Y$ is the converse relation $S^* = \{ (y, x) : (x, y) \in S \}$.
:::

::: proof
*Part 1.* Let $X$ have a left dual. There is only one map to $I = \{\ast\}$, and $\operatorname{coev}(\ast) = (x_0, d_0)$ for some $x_0 \in X$. The first zigzag sends each $x \in X$ to $x_0$, so $X = \{x_0\}$. Conversely, a set with one element is isomorphic to $I$, and $I$ is its own dual.

*Part 2.* In the first zigzag $x$ is related to $(x', x', x)$ for each $x' \in X$. The relation $\operatorname{ev}$ accepts the last two entries exactly if $x' = x$, and then the result is $x$. So the composite is the identity relation. The second zigzag is the same with the order reversed. By @eq:rgpv-mate $y$ is related under $S^*$ to $x$ if there are $x' \in X$ and $y' \in Y$ with
$$ y \mapsto (y, x', x') \mapsto (y, y', x') \mapsto x' , \qquad (x', y') \in S , \quad y = y' , \quad x' = x . $$
This holds exactly if $(x, y) \in S$.
:::

::: example ex:rgpv-converse (The converse by two bends)
Let $X = \{2, 3\}$, $Y = \{4, 6\}$ and let $S$ be the relation "divides", $S = \{(2, 4), (2, 6), (3, 6)\}$. Start with $6 \in Y$ and guess $x \in X$. The box $S$ sends $x$ to each of its multiples in $Y$, and $\operatorname{ev}$ keeps the case where this multiple is $6$. So $6$ is related to $2$ and to $3$, and $4$ to $2$ only. The mate of "divides" is "is a multiple of".
:::

## Functors

::: example ex:rgpv-endofunctors (A dual functor is an adjoint)
In the category of functors $\mathcal{D} \to \mathcal{D}$ with $F \otimes G = F \circ G$ a left dual of $F$ is a functor $F^*$ with $\operatorname{ev} \colon F^* F \Rightarrow 1$ and $\operatorname{coev} \colon 1 \Rightarrow F F^*$. The zigzag equations are the triangle identities of @thm:adj-unit-counit for the functors $F^*$ and $F$. So a left dual of $F$ is a left adjoint of $F$, and a right dual of $F$ is a right adjoint.

Take the functor $F = A \times -$ on $\mathsf{Set}$. It has the right adjoint $\operatorname{Map}(A, -)$. If $A$ does not have exactly one element, then $F(\{\ast\}) \cong A$ is not a terminal set, so $F$ does not preserve limits and has no left adjoint (@thm:adj-preserves-limits). In this category an object can have a right dual without a left dual.
:::

## Transformations are invertible

Let $F$ and $G$ be monoidal functors. A natural transformation $\theta \colon F \Rightarrow G$ has no inverse in general. Duals make one, because a morphism $F(X^*) \to G(X^*)$ has a mate that goes back from $G(X)$ to $F(X)$, as in @fig:rgpv-transformation.

::: theorem thm:rgpv-transformation-iso (Duals invert a transformation)
Let $F, G \colon \mathcal{C} \to \mathcal{D}$ be strong monoidal functors and $\theta \colon F \Rightarrow G$ a monoidal natural transformation. If $X$ has a left dual in $\mathcal{C}$, then $\theta_X$ is an isomorphism with the inverse
$$ \theta_X^{-1} = (1_{F(X)} \otimes \operatorname{ev}^G_X) \circ (1_{F(X)} \otimes \theta_{X^*} \otimes 1_{G(X)}) \circ (\operatorname{coev}^F_X \otimes 1_{G(X)}) , $$ {#eq:rgpv-inverse}
where $\operatorname{ev}^G$ and $\operatorname{coev}^F$ are the morphisms of @eq:rgpv-functor-dual. So $\theta$ is an isomorphism if each object of $\mathcal{C}$ has a left dual, and also if each object has a right dual.
:::

::: figure fig:rgpv-transformation {fig=f14-rgpv-transformation width=0.95}
The inverse of $\theta_X$. Left: the picture of @eq:rgpv-inverse, a strand from $G(X)$ to $F(X)$ with the box $\theta_{X^*}$ in the middle. Right: this morphism after $\theta_X$. The boxes $\theta_{X^*}$ and $\theta_X$ stand above the turn of $G$, and by @eq:rgpv-theta-duals they disappear and leave the turn of $F$.
:::

::: proof
First we show that $\theta$ respects the turns:
$$ \operatorname{ev}^G_X \circ (\theta_{X^*} \otimes \theta_X) = \operatorname{ev}^F_X , \qquad (\theta_X \otimes \theta_{X^*}) \circ \operatorname{coev}^F_X = \operatorname{coev}^G_X . $$ {#eq:rgpv-theta-duals}
Let $\varphi$ and $\gamma$ be the structure maps of $F$ and $G$. By @eq:mnct-transformation $\gamma_{X^*, X} \circ (\theta_{X^*} \otimes \theta_X) = \theta_{X^* \otimes X} \circ \varphi_{X^*, X}$. By naturality $G(\operatorname{ev}_X) \circ \theta_{X^* \otimes X} = \theta_I \circ F(\operatorname{ev}_X)$. By the second equation of @eq:mnct-transformation $\gamma_0^{-1} \circ \theta_I = \varphi_0^{-1}$. Together these three give the first claim. The second one follows in the same way from the naturality square of $\operatorname{coev}_X$.

Let $\kappa$ be the right side of @eq:rgpv-inverse. In $\kappa \circ \theta_X$ the box $\theta_X$ moves down past $\operatorname{coev}^F_X$ and stands beside $\theta_{X^*}$. By the first claim,
$$ \kappa \circ \theta_X = (1 \otimes \operatorname{ev}^G_X (\theta_{X^*} \otimes \theta_X)) \circ (\operatorname{coev}^F_X \otimes 1) = (1 \otimes \operatorname{ev}^F_X) \circ (\operatorname{coev}^F_X \otimes 1) = 1_{F(X)} . $$
In $\theta_X \circ \kappa$ the box $\theta_X$ moves up on the left strand and stands beside $\theta_{X^*}$. By the second claim $\theta_X \circ \kappa = (1 \otimes \operatorname{ev}^G_X) \circ (\operatorname{coev}^G_X \otimes 1) = 1_{G(X)}$. For right duals we use the mirror image.
:::

So each monoidal endomorphism of a strong monoidal functor on a rigid category is an automorphism, and these form a group. Chapter 10 finds a finite group again in this way.

::: example ex:rgpv-no-inverse (Without duals)
Replace the group $G$ in @def:mnct-graded by the monoid $(\mathbb{N}, +)$. Let $F$ be the functor to $\mathsf{Vect}_K$ that forgets the grading, and let $\theta_V \colon V \to V$ be the projection to $V_0$. A tensor $v \otimes w$ has degree 0 exactly if $v$ and $w$ have degree 0, so $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. So $\theta$ is a monoidal natural transformation $F \Rightarrow F$, and $\theta_V = 0$ for a line $V$ in degree 1. This line has no dual: for each $W$ the space $V \otimes W$ has no part of degree 0, so each morphism $K \to V \otimes W$ is $0$, and the first equation of @eq:rgpv-zigzag fails.
:::

::: check chk:rgpv-dualizable
1. Which finitely generated abelian groups have a dual in $(\mathsf{Mod}_{\mathbb{Z}}, \otimes)$?
2. In $\mathsf{Rel}$ let $S \colon X \to Y$ be a map of sets. When is its mate $S^*$ a map?
3. Where does the proof of @thm:rgpv-transformation-iso use that $F$ is strong and not only lax?
:::
