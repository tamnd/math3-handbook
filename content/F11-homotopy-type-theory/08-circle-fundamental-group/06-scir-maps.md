---
title: Maps of the circle
---

In topology a map $S^1 \to S^1$ has a degree, and two maps are homotopic exactly when their degrees agree (@prop:fgrp-circle-classes). In type theory we can describe the whole type $S^1 \to S^1$, not only its classes. A map is a point $x$ with a loop at $x$, by @thm:hits-circle-universal. So we need the loops at every point $x : S^1$, not only at $\mathrm{base}$.

## Loops at every point

::: pitfall pit:scir-conjugation (No path to base can be chosen)
To move a loop at $x$ to a loop at $\mathrm{base}$, one could conjugate it with a path $\mathrm{base} = x$. But there is no family of paths $\prod_{x : S^1} (\mathrm{base} = x)$, since such a family would make $S^1$ contractible, against @prop:hits-loop-nontrivial. Each single $x$ has paths to $\mathrm{base}$ only merely, by @ex:trnc-circle-truncations and @thm:trnc-paths. What saves us is that the loops at $\mathrm{base}$ commute. So the result of a conjugation does not depend on the path, and this is the check over $\mathrm{loop}$ in the next proof.
:::

::: lemma lem:scir-loops-everywhere (Loops at each point) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
There is $\varphi : \prod_{x : S^1} \bigl((x = x) \to \mathbb{Z}\bigr)$ with $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$, and each $\varphi_x$ is an equivalence. The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
Let $P(x) := (x = x)$ and $R(x) := P(x) \to \mathbb{Z}$. For circle induction into $R$ we take $\mathrm{wind}$ at $\mathrm{base}$, and we need a path $\mathrm{wind} =^R_{\mathrm{loop}} \mathrm{wind}$. By part 1 of @lem:hits-over-functions with the constant type $\mathbb{Z}$, it is enough to give a path $\mathrm{wind}(u) = \mathrm{wind}(\mathrm{transport}^P(\mathrm{loop}, u))$ for each $u : \mathrm{base} = \mathrm{base}$.

Part 4 of @thm:pths-transport-paths gives $\mathrm{transport}^P(\mathrm{loop}, u) = \mathrm{loop}^{-1} \bullet u \bullet \mathrm{loop}$. Put $w := \mathrm{wind}(u)$. Then $u = \mathrm{loop}^w$ by part 1 of @prop:scir-winding, and part 3 of @lem:scir-powers gives
$$ \mathrm{loop}^{-1} \bullet \mathrm{loop}^w \bullet \mathrm{loop} = \mathrm{loop}^{-1} \bullet \mathrm{loop} \bullet \mathrm{loop}^w = \mathrm{loop}^w . $$
Apply $\mathrm{wind}$ to the composite path from $\mathrm{transport}^P(\mathrm{loop}, u)$ to $\mathrm{loop}^w$. The result ends at $\mathrm{wind}(\mathrm{loop}^w) = w \equiv \mathrm{wind}(u)$, by part 1 of @prop:scir-winding. Its inverse is the path we need. Circle induction gives $\varphi$ with $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$.

For each $x$, the type of proofs that $\varphi_x$ is an equivalence is a proposition by @thm:uafe-equivalence-property. At $\mathrm{base}$ the map $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$ is an equivalence by @thm:scir-loops. @lem:scir-prop-induction gives the claim for each $x$.
:::

## The type of maps

::: theorem thm:scir-self-maps (Maps of the circle to itself) {lean="none: Lean has no higher inductive types; the classical classes of maps are in prop:fgrp-circle-classes of Volume G5"}
For $f : S^1 \to S^1$ put $\deg(f) := \varphi_{f(\mathrm{base})}(\mathrm{ap}_f(\mathrm{loop})) : \mathbb{Z}$, the degree of $f$. The map $f \mapsto (f(\mathrm{base}), \deg(f))$ is an equivalence
$$ (S^1 \to S^1) \simeq S^1 \times \mathbb{Z} . $$
The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
By part 2 of @thm:hits-circle-universal, $f \mapsto (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ is an equivalence $(S^1 \to S^1) \simeq \sum_{x : S^1} (x = x)$. By @lem:scir-loops-everywhere each $\varphi_x$ is an equivalence. So part 1 of @thm:eqvt-total makes $(x, u) \mapsto (x, \varphi_x(u))$ an equivalence $\sum_{x : S^1} (x = x) \simeq \sum_{x : S^1} \mathbb{Z} \equiv S^1 \times \mathbb{Z}$. The composite of the two equivalences sends $f$ to $(f(\mathrm{base}), \varphi_{f(\mathrm{base})}(\mathrm{ap}_f(\mathrm{loop})))$, which is $(f(\mathrm{base}), \deg(f))$.
:::

::: example ex:scir-degrees (Some degrees)
For $n : \mathbb{Z}$ let $m_n := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{loop}^n)$. Then $m_n(\mathrm{base}) \equiv \mathrm{base}$, so $\deg(m_n) \equiv \mathrm{wind}(\mathrm{ap}_{m_n}(\mathrm{loop}))$. The path $\beta'_{S^1}$ and part 1 of @prop:scir-winding give $\deg(m_n) = \mathrm{wind}(\mathrm{loop}^n) = n$. So the map $m_n$ goes to $(\mathrm{base}, n)$ under the equivalence of @thm:scir-self-maps.

The identity has degree $1$, since $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ by part 4 of @prop:pths-ap-laws and $\mathrm{wind}(\mathrm{loop}) = \mathrm{pos}(0)$. A constant map $\lambda x.\, \mathrm{base}$ has degree $0$, since $\mathrm{ap}$ of a constant map on a path $p$ is $\mathrm{refl}$, by induction on $p$. The map $m_2$ goes twice around, and the map $m_{-1}$ goes once around backward. @fig:scir-degree shows these maps.
:::

::: figure fig:scir-degree {fig=f11-scir-degree width=0.9}
Four maps of the circle, drawn as loops in the target circle. The constant map has degree $0$, and the identity has degree $1$. The map $m_2$ winds twice around and has degree $2$. The map $m_{-1}$ winds once backward and has degree $-1$.
:::

The equivalence of @thm:scir-self-maps keeps the point $f(\mathrm{base})$. For the classes of maps we forget it. This gives the type-theoretic form of @prop:fgrp-circle-classes.

::: corollary cor:scir-classes (Classes of maps) {lean="none: Lean has no higher inductive types; the classical statement is prop:fgrp-circle-classes of Volume G5"}
The degree gives an equivalence $\lVert S^1 \to S^1 \rVert_0 \simeq \mathbb{Z}$ that sends $\lvert m_n \rvert_0$ to $n$. The proof uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$, and function extensionality.
:::

::: proof
The type $\mathbb{Z}$ is a set, so $\deg$ factors through $\lVert S^1 \to S^1 \rVert_0$ by @prop:trnc-universal. Call the result $\overline{\deg}$. A map $n \mapsto \lvert m_n \rvert_0$ goes back, and $\overline{\deg}(\lvert m_n \rvert_0) = n$ by @ex:scir-degrees. It remains to show $\lvert m_{\overline{\deg}(t)} \rvert_0 = t$ for each $t$ in the truncation. This is a path in a set, hence a proposition, so induction out of the truncation reduces it to $t \equiv \lvert f \rvert_0$.

The claim $\lvert m_{\deg(f)} \rvert_0 = \lvert f \rvert_0$ is a proposition, so we may use a path $r : f(\mathrm{base}) = \mathrm{base}$ if one merely exists. One merely exists by @ex:trnc-circle-truncations and @thm:trnc-paths at the level $-1$. Under the equivalence of @thm:scir-self-maps, $f$ goes to $(f(\mathrm{base}), \deg(f))$ and $m_{\deg(f)}$ goes to $(\mathrm{base}, \deg(f))$. The path $r$ gives a path between these pairs in $S^1 \times \mathbb{Z}$. An equivalence reflects paths by @thm:eqvt-ap-equivalence, so $f = m_{\deg(f)}$, and $\lvert \cdot \rvert_0$ of this path is the claim.
:::

The word "merely" in the proof matters. A map $f$ is equal to $m_{\deg(f)}$ only after a choice of path $f(\mathrm{base}) = \mathrm{base}$, and there are $\mathbb{Z}$ many such paths. The truncation forgets the choice.

::: check chk:scir-maps

1. What is the degree of the map $m_3 \circ m_2$? Guess first, then use @exr:scir-degree-product.
2. Why can we not define $\varphi_x$ by conjugation with a chosen path from $\mathrm{base}$ to $x$?
3. Two maps $f, g : S^1 \to S^1$ have $f(\mathrm{base}) \equiv g(\mathrm{base})$ and $\deg(f) = \deg(g)$. Are they equal?
:::
