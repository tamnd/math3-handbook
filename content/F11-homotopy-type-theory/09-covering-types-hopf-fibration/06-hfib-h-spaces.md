---
title: H-spaces
---

The construction of Hopf in @sec:hfib-hopf-construction needs a product on the fiber. The product need not be associative, and it need not have inverses. It needs a unit on both sides and translations that are equivalences. This section defines such a product and shows that the circle has one.

::: definition def:hfib-h-space (H-space) {lean="none: Mathlib has HSpace for topological spaces, with a continuous product and homotopies; a type with paths as here has no counterpart in Lean, where Eq is a Prop"}
An **H-space** is a pointed type $(A, e)$ with a map $\mu : A \times A \to A$ and two homotopies
$$ l : \prod_{a : A} \mu(e, a) = a, \qquad r : \prod_{a : A} \mu(a, e) = a . $$
We call $\mu$ the product and $e$ the unit. For $a : A$ the left translation is $\mu(a, -) : A \to A$ and the right translation is $\mu(-, a) : A \to A$.
:::

This is the definition in Section 8.5 of the book of 2013 [@hottbook2013]. There are no laws for associativity or inverses, and no condition that links $l(e)$ with $r(e)$. Three examples follow.

1. The type $\mathbf{2}$ with the exclusive or and the unit $0_{\mathbf{2}}$ is an H-space. Each translation is the identity or the exchange, so it is an equivalence.
2. The type $\mathbf{2}$ with the operation "and" and the unit $1_{\mathbf{2}}$ is an H-space. The translation by $0_{\mathbf{2}}$ is constant, so it is not an equivalence (@exr:hfib-and).
3. For each pointed type $A$, the loop space $\Omega(A)$ with concatenation is an H-space (@exr:hfib-loop-h-space).

In the first two examples $\mathbf{2}$ is not $0$-connected. The next proposition shows that the problem of the second example cannot occur for a $0$-connected type.

::: proposition prop:hfib-translations (Translations are equivalences) {lean="none: univalence is false in Lean, and the proof needs connected types and propositions with paths as data"}
Let $(A, e, \mu, l, r)$ be an H-space, and let $A$ be $0$-connected. Then for each $a : A$ the maps $\mu(a, -)$ and $\mu(-, a)$ are equivalences. The proof uses the univalence axioms for the universe $\mathcal{U}_i$ of $A$ and for $\mathcal{U}_{i+1}$.
:::

::: proof
We prove the claim for $\mu(a, -)$. The proof for $\mu(-, a)$ is the same with $r$ in place of $l$.

Let $P(a) := \mathrm{biinv}(\mu(a, -))$. Each $P(a)$ is a proposition: if $x, y : P(a)$, then $P(a)$ is contractible by part 2 of @thm:uafe-equivalence-property, so $x = y$. The map $\hat e : \mathbf{1} \to A$ is $(-1)$-connected by @prop:trnc-point-connected with $n = 0$. Part 1 of @thm:trnc-connected-induction with $n = -1$ makes the restriction
$$ \prod_{a : A} P(a) \to \prod_{t : \mathbf{1}} P(\hat e(t)) $$
an equivalence. So it is enough to give an element of $P(\hat e(\star)) \equiv P(e)$. The homotopy $l$ goes from $\mu(e, -)$ to the identity map, which is an equivalence. So $\mu(e, -)$ is an equivalence by @lem:eqvt-homotopic-equivalence.
:::

The proof uses only the fact that $P(e)$ has an element. So the conclusion holds for each family of propositions over a $0$-connected type that has an element over the base point. Step 5 of @thm:hfib-coverings used this pattern, and @exr:hfib-two-torsors uses it again.

::: proposition prop:hfib-circle-h-space (The circle is an H-space) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
There is a map $\mu : S^1 \times S^1 \to S^1$ with $\mu(\mathrm{base}, y) \equiv y$ and a homotopy $r : \prod_x \mu(x, \mathrm{base}) = x$. So $(S^1, \mathrm{base}, \mu, \lambda y.\, \mathrm{refl}_y, r)$ is an H-space, and its translations are equivalences. The construction of $\mu$ and $r$ uses function extensionality from the axiom for $\mathcal{U}_0$. The last claim uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$.
:::

::: proof
The plan has three steps. First we build a loop $\ell(x) : x = x$ at each point $x$ of the circle, with $\ell(\mathrm{base}) \equiv \mathrm{loop}$. Then we let $\mathrm{loop}$ act on the second variable by $\ell$. Last we check $r$ over $\mathrm{loop}$.

Step 1 (circle induction). Let $Q(x) := (x = x)$. Part 4 of @thm:pths-transport-paths gives $\mathrm{transport}^Q(\mathrm{loop}, \mathrm{loop}) = (\mathrm{loop}^{-1} \bullet \mathrm{loop}) \bullet \mathrm{loop}$. The groupoid laws give a path from the right side to $\mathrm{loop}$. So we have $w : \mathrm{loop} =^Q_{\mathrm{loop}} \mathrm{loop}$, and we put $\ell := \mathrm{ind}_{S^1}(\mathrm{loop}, w)$ by @def:hits-circle. Then $\ell(\mathrm{base}) \equiv \mathrm{loop}$.

Step 2 (circle recursion). By @thm:uafe-funext there is a path $\mathrm{funext}(\ell) : \mathrm{id}_{S^1} = \mathrm{id}_{S^1}$ with $\mathrm{happly}(\mathrm{funext}(\ell)) = \ell$. Put $m := \mathrm{rec}_{S^1}(\mathrm{id}_{S^1}, \mathrm{funext}(\ell)) : S^1 \to (S^1 \to S^1)$ by @lem:hits-circle-rec, and $\mu(x, y) := m(x)(y)$. Then $m(\mathrm{base}) \equiv \mathrm{id}_{S^1}$, so $\mu(\mathrm{base}, y) \equiv y$.

Step 3 (circle induction). Let $R(x) := (\mu(x, \mathrm{base}) = x)$. Put $r(\mathrm{base}) := \mathrm{refl}_{\mathrm{base}}$. Over $\mathrm{loop}$ we need a path $\mathrm{transport}^R(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. Let $g(x) := \mu(x, \mathrm{base})$, so $g = \mathrm{ev}_{\mathrm{base}} \circ m$. Part 1 of @thm:pths-transport-paths gives
$$ \mathrm{transport}^R(\mathrm{loop}, \mathrm{refl}) = \mathrm{ap}_g(\mathrm{loop})^{-1} \bullet \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) . $$
By @prop:pths-ap-laws, $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ and $\mathrm{ap}_g(\mathrm{loop}) = \mathrm{ap}_{\mathrm{ev}_{\mathrm{base}}}(\mathrm{ap}_m(\mathrm{loop}))$. The path $\beta'_{S^1}$ of @lem:hits-circle-rec turns the second one into $\mathrm{ap}_{\mathrm{ev}_{\mathrm{base}}}(\mathrm{funext}(\ell))$. This is $\mathrm{happly}(\mathrm{funext}(\ell))(\mathrm{base})$ by the definition of $\mathrm{happly}$, so it equals $\ell(\mathrm{base}) \equiv \mathrm{loop}$. The right side is now $\mathrm{loop}^{-1} \bullet \mathrm{refl} \bullet \mathrm{loop}$, which equals $\mathrm{refl}$ by the groupoid laws. Circle induction gives $r$.

The circle is $0$-connected by @cor:trnc-spheres. So its translations are equivalences by @prop:hfib-translations.
:::

::: example ex:hfib-circle-product (The product on base and loop)
On points, $\mu(\mathrm{base}, \mathrm{base}) \equiv \mathrm{base}$. The map $\mu(\mathrm{base}, -)$ is the identity by a judgement, so it sends $\mathrm{loop}$ to $\mathrm{loop}$ up to a path. Step 3 above shows $\mathrm{ap}_{\mu(-, \mathrm{base})}(\mathrm{loop}) = \mathrm{loop}$. Now let both variables move, and put $s(x) := \mu(x, x)$. For $t : x = y$, path induction gives
$$ \mathrm{ap}_s(t) = \mathrm{ap}_{\mu(-, x)}(t) \bullet \mathrm{ap}_{\mu(y, -)}(t) , $$
since both sides are $\mathrm{refl}$ for $t \equiv \mathrm{refl}$. For $t \equiv \mathrm{loop}$ this is $\mathrm{ap}_s(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. So $s$ winds the circle twice around itself, like $z \mapsto z^2$ on the unit complex numbers.
:::

Compare the topological circle, the unit complex numbers with their product: there $\mu(x, -)$ turns the circle by the angle of $x$. In the type, $\ell$ plays the part of a full turn at each point, and $\mu(x, -)$ is built from it by circle recursion.

::: check chk:hfib-h-spaces

1. In the H-space $(\mathbf{2}, \text{and}, 1_{\mathbf{2}})$, what is the map $\mu(0_{\mathbf{2}}, -)$?
2. Why must $P(a)$ be a family of propositions in the proof of @prop:hfib-translations?
3. What is $\mu(\mathrm{base}, \mathrm{base})$ for the product of @prop:hfib-circle-h-space, and by which rule?
:::
