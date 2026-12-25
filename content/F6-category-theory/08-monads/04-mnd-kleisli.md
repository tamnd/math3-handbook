---
title: The Kleisli and Eilenberg-Moore categories
---

Each adjunction gives a monad. This section goes back: each monad comes from an adjunction, and in fact from two. The Kleisli category uses only the free algebras, and the Eilenberg-Moore category uses all algebras. Among the adjunctions with a given monad, these two are the least and the greatest.

## The Kleisli category

::: definition def:mnd-kleisli (Kleisli category)
Let $(T, \eta, \mu)$ be a monad on $\mathcal{C}$. The **Kleisli category** $\mathcal{C}_T$ has the objects of $\mathcal{C}$. A morphism $X \to Y$ in $\mathcal{C}_T$ is a morphism $f \colon X \to T(Y)$ in $\mathcal{C}$. The composite of $f \colon X \to T(Y)$ and $g \colon Y \to T(Z)$ is
$$ g \circ_T f = \mu_Z \circ T(g) \circ f , $$
and the identity of $X$ is $\eta_X$.
:::

::: lean def:mnd-kleisli
:::

The laws of a category follow from the laws of the monad. For $f \colon X \to T(Y)$, naturality of $\eta$ and the left unit law give $f \circ_T \eta_X = \mu_Y \circ T(f) \circ \eta_X = \mu_Y \circ \eta_{T(Y)} \circ f = f$. The right unit law gives $\eta_Y \circ_T f = \mu_Y \circ T(\eta_Y) \circ f = f$. For $h \colon Z \to T(W)$, naturality of $\mu$ and the associative law give
$$ h \circ_T (g \circ_T f) = \mu_W \circ \mu_{T(W)} \circ T(T(h)) \circ T(g) \circ f = \mu_W \circ T(\mu_W \circ T(h) \circ g) \circ f = (h \circ_T g) \circ_T f . $$

Three instances follow. In each one a Kleisli morphism is a map with an effect: it may fail, it may have several values, or it may have a list of values.

::: proposition prop:mnd-maybe-partial (Partial functions as Kleisli morphisms)
The Kleisli category of the maybe monad is isomorphic to the category $\mathsf{Par}$ of sets and partial functions. The functor is the identity on objects, and it reads $f \colon X \to Y + 1$ as the partial function defined at the $x$ with $f(x) \ne \ast$.
:::

::: proof
Each partial function from $X$ to $Y$ comes from exactly one map $X \to Y + 1$, so the functor is a bijection on each hom-set. The identity $\eta_X$ is the inclusion $X \to X + 1$, which is defined everywhere. Let $f \colon X \to Y + 1$ and $g \colon Y \to Z + 1$. The map $T(g)$ is $g$ on $Y$ and sends $\ast$ to the outer new point, and $\mu_Z$ merges the two new points. So $(g \circ_T f)(x)$ is $g(f(x))$ when $f(x) \in Y$, and $\ast$ when $f(x) = \ast$. This is the composite of partial functions: it is defined at $x$ when $f$ is defined at $x$ and $g$ is defined at $f(x)$.
:::

::: lean prop:mnd-maybe-partial
:::

@fig:mnd-kleisli computes one composite of partial functions in this way.

::: figure fig:mnd-kleisli {fig=f6-mnd-kleisli width=0.95}
The Kleisli composite of two partial maps, for the maybe monad on $X = \{0, 1, 2, 3\}$. Left: $f \colon X \to X + 1$ sends $0, 1, 3$ to $1, 3, 0$ and $2$ to the new point $\star$, and $g \colon X \to X + 1$ sends $0, 2, 3$ to $2, 3, 1$ and $1$ to $\star$. The map $T(g)$ extends $g$ by $\star \mapsto \star$, and $\mu$ merges the two new points. Right: the composite $\mu \circ T(g) \circ f$ is the composite of the partial maps. It is defined at $2$ of the $4$ points, with $1 \mapsto 1$ and $3 \mapsto 2$. The program computes the composite both ways and checks that they agree. It checks the identity laws of the Kleisli category on all $625$ maps from $X$ to $X + 1$, and the associative law for $f$ between any two of them.
:::

The other two instances are these.

1. *Relations.* A map $f \colon X \to \mathcal{P}(Y)$ is a [[relation]] $R_f = \{(x, y) : y \in f(x)\}$ from $X$ to $Y$. The Kleisli composite sends $x$ to $\bigcup_{y \in f(x)} g(y)$. So $z \in (g \circ_T f)(x)$ when some $y$ has $(x, y) \in R_f$ and $(y, z) \in R_g$. This is the composite of relations, so the Kleisli category of the power set monad is the category $\mathsf{Rel}$ of sets and relations.
2. *Lists.* A map $f \colon X \to Y^\ast$ gives a list of values for each input. The composite applies $g$ to each entry of $f(x)$ and concatenates the lists. For $f(1) = [2, 3]$, $g(2) = [5]$ and $g(3) = [6, 7]$, the composite sends $1$ to $[5, 6, 7]$.

The package `monad` composes Kleisli morphisms by @alg:mnd-kleisli.

::: algorithm alg:mnd-kleisli (Kleisli composite on finite sets)
1. compute the table of $T(g) \colon T(Y) \to T(T(Z))$ and the table of $\mu_Z$
2. for each $x \in X$
3. | let $h(x) = \mu_Z(T(g)(f(x)))$
4. return $h$
:::

::: lean alg:mnd-kleisli
:::

The cost is $O(|X|)$ steps after the tables of step 1, which cost $O(|T(Y)| + |T(T(Z))|)$. Here is the loop.

```go file=examples/F6/monad/monad.go region=kleisli
Tg := T.Map(g, T.Size(k)) // T(g): T(Y) → T(T(Z))
mu := T.Mult(k)           // μ: T(T(Z)) → T(Z)
h := make([]int, len(f))
for x, y := range f {
    h[x] = mu[Tg[y]]
}
```

## The Eilenberg-Moore category

::: definition def:mnd-eilenberg-moore (Eilenberg-Moore category)
Let $T$ be a monad on $\mathcal{C}$. The **Eilenberg-Moore category** $\mathcal{C}^T$ has the algebras for $T$ as its objects and the morphisms of algebras as its morphisms. The forgetful functor $U^T \colon \mathcal{C}^T \to \mathcal{C}$ sends $(X, a)$ to $X$.
:::

::: lean def:mnd-eilenberg-moore
:::

By @sec:mnd-algebras, the Eilenberg-Moore category of the list monad is $\mathsf{Mon}$, and that of the maybe monad is the category of pointed sets. That of the power set monad is the category of complete lattices and maps that preserve least upper bounds.

::: theorem thm:mnd-eilenberg-moore (Every monad comes from an adjunction)
Let $T$ be a monad on $\mathcal{C}$.

1. The functor $F^T \colon \mathcal{C} \to \mathcal{C}^T$ with $F^T(X) = (T(X), \mu_X)$ and $F^T(f) = T(f)$ is left adjoint to $U^T$. The unit is $\eta$, the counit at $(Y, b)$ is $b$, and the monad of $F^T \dashv U^T$ is $T$.
2. The functor $F_T \colon \mathcal{C} \to \mathcal{C}_T$ with $F_T(X) = X$ and $F_T(f) = \eta_Y \circ f$ is left adjoint to $G_T \colon \mathcal{C}_T \to \mathcal{C}$, with $G_T(Y) = T(Y)$ and $G_T(g) = \mu_Z \circ T(g)$. The monad of $F_T \dashv G_T$ is $T$.
:::

::: proof
1. The pair $(T(X), \mu_X)$ is the free algebra of @sec:mnd-algebras, and $T(f)$ is a morphism of algebras. The associative law $b \circ \mu_Y = b \circ T(b)$ says that $b \colon (T(Y), \mu_Y) \to (Y, b)$ is a morphism of algebras. For a morphism of algebras $h \colon (Y, b) \to (Y', b')$, naturality of the counit is $h \circ b = b' \circ T(h)$, which is the definition. The triangle identities are $\mu_X \circ T(\eta_X) = 1$ and $b \circ \eta_Y = 1$, the right unit law and the unit law of the algebra. By @thm:adj-unit-counit this is an adjunction. Its monad is $U^T F^T = T$, with unit $\eta$ and multiplication $U^T(\mu_X) = \mu_X$.
2. The functor $F_T$ preserves composites, since $F_T(g) \circ_T F_T(f) = \mu \circ T(\eta) \circ T(g) \circ \eta \circ f = \eta \circ g \circ f$ by the unit law and the naturality of $\eta$. The functor $G_T$ preserves composites, since $G_T(g \circ_T f) = \mu \circ T(\mu) \circ T(T(g)) \circ T(f) = \mu \circ T(g) \circ \mu \circ T(f)$ by the associative law and the naturality of $\mu$. Both preserve identities, since $F_T(1_X) = \eta_X$ and $G_T(\eta_X) = \mu_X \circ T(\eta_X) = 1$. The hom-sets $\mathcal{C}_T(F_T(X), Y)$ and $\mathcal{C}(X, G_T(Y))$ are both the set of morphisms $X \to T(Y)$. In terms of unit and counit, the unit is $\eta_X$ and the counit at $Y$ is $1_{T(Y)}$, read as a Kleisli morphism $T(Y) \to Y$. The triangle identities are $1_{T(X)} \circ_T (\eta_{T(X)} \circ \eta_X) = \eta_X$ and $\mu_Y \circ \eta_{T(Y)} = 1$. For $g \colon Y \to T(Y')$, naturality of the counit says $\mu_{Y'} \circ T(g) = \mu_{Y'} \circ \eta_{T(Y')} \circ \mu_{Y'} \circ T(g)$, which is the left unit law. Last, $G_T F_T(f) = \mu_Y \circ T(\eta_Y) \circ T(f) = T(f)$ and $G_T(1_{T(X)}) = \mu_X$.
:::

::: lean thm:mnd-eilenberg-moore
:::

## Kleisli is initial, Eilenberg-Moore is terminal

Fix a monad $T$ on $\mathcal{C}$. Consider all the adjunctions $F \dashv G$, with $F \colon \mathcal{C} \to \mathcal{D}$, whose monad is $T$. @thm:mnd-eilenberg-moore gives two of them, and @fig:mnd-adjunctions shows how they compare with any other.

::: figure fig:mnd-adjunctions {fig=f6-mnd-adjunctions width=0.85}
The Kleisli adjunction, the Eilenberg-Moore adjunction and an adjunction $F \dashv G$ with the same monad $T$, joined by the two comparison functors. The three adjunctions $F_T \dashv G_T$, $F \dashv G$ and $F^T \dashv U^T$ all have the monad $T$ on $\mathcal{C}$. The comparison functor $L$ goes from the Kleisli category $\mathcal{C}_T$ to $\mathcal{D}$, and the comparison functor $K$ goes from $\mathcal{D}$ to the Eilenberg-Moore category $\mathcal{C}^T$. They satisfy $L \circ F_T = F$, $G \circ L = G_T$, $K \circ F = F^T$ and $U^T \circ K = G$. The program checks these four equations for the maybe monad, with $\mathcal{D}$ the category of pointed sets, on all objects and morphisms between sets with at most $3$ points.
:::

::: theorem thm:mnd-initial-terminal (Kleisli is initial and Eilenberg-Moore is terminal) {lean="none: this library has the comparison functor, but not its uniqueness and not the functor from the Kleisli category"}
Let $F \dashv G$ be an adjunction with unit $\eta$, counit $\varepsilon$ and monad $T$, where $F \colon \mathcal{C} \to \mathcal{D}$.

1. There is exactly one functor $K \colon \mathcal{D} \to \mathcal{C}^T$ with $U^T \circ K = G$ and $K \circ F = F^T$. It is $K(Y) = (G(Y), G(\varepsilon_Y))$ and $K(h) = G(h)$.
2. There is exactly one functor $L \colon \mathcal{C}_T \to \mathcal{D}$ with $G \circ L = G_T$ and $L \circ F_T = F$. It is $L(X) = F(X)$ and $L(f) = \varepsilon_{F(Y)} \circ F(f)$ for $f \colon X \to T(Y)$.
:::

The functor $K$ is the **comparison functor** of the adjunction.

::: proof
We prove part 1, and part 2 is @exr:mnd-initial-terminal. First, $K(Y)$ is an algebra. The unit law $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ is a triangle identity. Naturality of $\varepsilon$ at the morphism $\varepsilon_Y$ gives $\varepsilon_Y \circ \varepsilon_{F G(Y)} = \varepsilon_Y \circ F G(\varepsilon_Y)$. Applying $G$ gives the associative law
$$ G(\varepsilon_Y) \circ \mu_{G(Y)} = G(\varepsilon_Y) \circ T(G(\varepsilon_Y)) . $$
For $h \colon Y \to Y'$, naturality of $\varepsilon$ at $h$ gives $G(h) \circ G(\varepsilon_Y) = G(\varepsilon_{Y'}) \circ T(G(h))$, so $G(h)$ is a morphism of algebras. So $K$ is a functor, and $U^T \circ K = G$. Also $K(F(X)) = (T(X), G(\varepsilon_{F(X)})) = (T(X), \mu_X) = F^T(X)$, and $K(F(f)) = T(f)$.

For uniqueness, let $K'$ be a functor with the two properties. Then $K'(h) = G(h)$, and $K'(Y) = (G(Y), b)$ for some structure map $b$. The functor $K'$ sends $\varepsilon_Y \colon F(G(Y)) \to Y$ to a morphism of algebras $G(\varepsilon_Y) \colon (T(G(Y)), \mu_{G(Y)}) \to (G(Y), b)$, since $K' F = F^T$. So $G(\varepsilon_Y) \circ \mu_{G(Y)} = b \circ T(G(\varepsilon_Y))$. Compose both sides with $T(\eta_{G(Y)})$ on the right. The left side becomes $G(\varepsilon_Y)$ by the right unit law. The right side becomes $b \circ T(G(\varepsilon_Y) \circ \eta_{G(Y)}) = b$ by a triangle identity. So $b = G(\varepsilon_Y)$ and $K' = K$.
:::

Three instances follow.

1. For the free monoid adjunction, $K(M)$ is the set of $M$ with the map that multiplies out a list. By @thm:mnd-list-monoids, $K \colon \mathsf{Mon} \to \mathsf{Set}^T$ is an isomorphism of categories.
2. For the pointed sets of @sec:mnd-definition, $K(Y, y_0)$ is the maybe algebra with $a(\ast) = y_0$. Again $K$ is an isomorphism. Here $L$ sends a partial function $X \to Y$ to the map $X + 1 \to Y + 1$ that sends $\ast$ and the points where it is undefined to $\ast$.
3. For $D \dashv U$ on $\mathsf{Top}$, the monad is the identity. Its only algebra on a set $X$ is $(X, 1_X)$, so $\mathsf{Set}^T = \mathsf{Set}$ and $K = U$. This $K$ is not full: the identity map from the indiscrete space on $\{0, 1\}$ to the discrete one is not continuous. So $K$ is not an equivalence (@thm:eqv-criterion).

::: check chk:mnd-kleisli
1. In the Kleisli category of the power set monad, what is the identity morphism of $X$ as a relation?
2. For the list monad, let $f(x) = [x, x]$ and $g(x) = [x, x + 1]$ on $\mathbb{N}$. Compute $(g \circ_T f)(0)$ and $(f \circ_T g)(0)$.
3. For the free group adjunction, what is the algebra $K(G)$ for a group $G$?
:::
