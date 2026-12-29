---
title: The slice of a topos
---

A family of sets indexed by a set $B$ is a map $p \colon X \to B$: the member at $b$ is the fiber $X_b = p^{-1}(b)$. So the slice $\mathsf{Set}/B$ is the category of families over $B$, and the constructions of sets work in it fiber by fiber. This section proves that each slice of a topos is a topos. Then pullback along a map $f \colon A \to B$ has adjoints on both sides. Chapters 1 and 4 proved the first fact for presheaves and sheaves with sites of elements (@thm:pshf-slice, @thm:gira-slice). Here no site is used.

## The slice topos

Let $\mathcal{E}$ be a topos and $B$ an object. An object of $\mathcal{E}/B$ is a pair $(X, p)$ with $p \colon X \to B$, and a map $(X, p) \to (Y, q)$ is a map $h \colon X \to Y$ with $q h = p$. The terminal object is $(B, 1_B)$. The product of $(X, p)$ and $(Y, q)$ is the pullback $X \times_B Y$ with its map to $B$. An equalizer of two maps over $B$ is their equalizer in $\mathcal{E}$. So $\mathcal{E}/B$ has finite limits, and a pullback in $\mathcal{E}/B$ is a pullback in $\mathcal{E}$.

A map over $B$ is a mono in $\mathcal{E}/B$ if and only if it is a mono in $\mathcal{E}$. Indeed, a map is a mono exactly when the two projections of its kernel pair are equal. The kernel pair is the same in both categories. So $\operatorname{Sub}_{\mathcal{E}/B}(X, p) = \operatorname{Sub}_{\mathcal{E}}(X)$: a subobject of $(X, p)$ is a subobject of $X$, with the restriction of $p$.

::: theorem thm:etop-slice (Slices of a topos) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos and $B$ an object of $\mathcal{E}$. Then $\mathcal{E}/B$ is a topos. The power object of $(X, p)$ is a subobject $Q$ of $PX \times B$ with the projection to $B$. In sets, the fiber of $Q$ over $b$ is $P(X_b)$.
:::

::: proof
*Plan.* In sets, $Q$ is the set of the pairs $(u, b)$ with $u \subseteq X_b$. We cut out $Q$ by an equation, and then we check that maps into $Q$ over $B$ are relations.

*The object $Q$.* In $(PX \times B) \times X$, let $E_1$ be the inverse image of $\in_X$ along $\pi_{PX} \times 1_X$. Let $E_2$ be the inverse image of the graph $(p, 1_X) \colon X \rightarrowtail B \times X$ along $\pi_B \times 1_X$. In sets, $E_1 = \{ ((u, b), x) : x \in u \}$ and $E_2 = \{ ((u, b), x) : p x = b \}$. Their meet $E_1 \cap E_2$ is their pullback. Let $\alpha, \beta \colon PX \times B \to PX$ be the names of $E_1$ and $E_1 \cap E_2$. So $\alpha = \pi_{PX}$. Let $Q$ be the equalizer of $\alpha$ and $\beta$, with the mono $j \colon Q \rightarrowtail PX \times B$ and $\pi = \pi_B j$.

*Maps into $Q$.* Let $(Y, q)$ be an object over $B$, and let $w = (u, q) \colon Y \to PX \times B$, where $u$ names a relation $U \rightarrowtail Y \times X$. By naturality of names, $\alpha w$ names $(w \times 1_X)^{-1}(E_1) = U$, and $\beta w$ names $U \cap (w \times 1_X)^{-1}(E_2)$. The subobject $(w \times 1_X)^{-1}(E_2)$ is the set of the pairs with $p x = q y$, that is, the pullback $Y \times_B X$ with its mono into $Y \times X$. So $w$ factors through $Q$ if and only if $U \leq Y \times_B X$. A map $v \colon (Y, q) \to (Q, \pi)$ over $B$ is a map with $j v = (u, q)$ for some $u$. So we get a bijection
$$ \Phi_Y \colon (\mathcal{E}/B)\bigl((Y, q), (Q, \pi)\bigr) \cong \operatorname{Sub}(Y \times_B X) , $$
since the subobjects $U \leq Y \times_B X$ of $Y \times X$ are the subobjects of $Y \times_B X$.

*Naturality.* Let $g \colon (Y', q') \to (Y, q)$ be a map over $B$. The name of $(g \times 1_X)^{-1}(U)$ is $u g$, and inside $Y' \times_B X$ this subobject is $(g \times_B 1_X)^{-1}(U)$. So $\Phi_{Y'}(v g) = (g \times_B 1_X)^{-1} \Phi_Y(v)$.

*Conclusion.* Put $\in_Q = \Phi_Q(1_Q)$, a subobject of $Q \times_B X$, which is the product of $(Q, \pi)$ and $(X, p)$ in $\mathcal{E}/B$. Naturality with $g = v$ gives $\Phi_Y(v) = (v \times_B 1_X)^{-1}(\in_Q)$. As $\Phi_Y$ is a bijection, each subobject of the product $(Y, q) \times (X, p)$ is $(v \times 1)^{-1}(\in_Q)$ for exactly one $v$. This is @def:etop-topos in $\mathcal{E}/B$. In sets, the fiber of $Q$ over $b$ is the set of the $u$ with $u \subseteq X_b$.
:::

So $\mathcal{E}/B$ is the **slice topos** of $\mathcal{E}$ over $B$. Its subobject classifier is $(\Omega \times B, \pi_2)$, with $\top_B = (\top \, !_B, 1_B) \colon (B, 1_B) \to (\Omega \times B, \pi_2)$. Indeed, a map $(X, p) \to (\Omega \times B, \pi_2)$ over $B$ is a pair $(\chi, p)$ for a map $\chi \colon X \to \Omega$, and the pullback of $\top_B$ along it is $\chi^{-1}(\top)$. These are exactly the subobjects of $(X, p)$.

::: example ex:etop-slice-three (A slice over three points)
Let $B = \{0, 1, 2\}$. Let $p \colon X \to B$ have the fibers of sizes $1, 2, 2$, and $q \colon Y \to B$ the fibers of sizes $2, 1, 3$. In $\mathsf{Set}/B$ the power object of $p$ has the fibers $P(X_b)$ of sizes $2, 4, 4$. The exponential $q^p$ has the fibers $Y_b^{X_b}$, of sizes $2^1 = 2$, $1^2 = 1$ and $3^2 = 9$. @fig:etop-slice-power draws the power object. The functions `SlicePower` and `SliceExp` in `examples/F10/finitetopos` give the two lists.
:::

::: figure fig:etop-slice-power {fig=f10-etop-slice-power width=0.9}
The power object of $p \colon X \to \{0, 1, 2\}$ in $\mathsf{Set}/B$. Below: the fibers of $p$, with $1$, $2$ and $2$ points. Above: the fibers of the power object, with the $2$, $4$ and $4$ subsets of these fibers. The program computes the subsets of each fiber and checks that their number is $2^{|X_b|}$.
:::

## Pullback and its two adjoints

Let $f \colon A \to B$ be a map. Pullback along $f$ is a functor $f^* \colon \mathcal{E}/B \to \mathcal{E}/A$, with $f^*(X, p) = (A \times_B X, \pi_1)$. Composition with $f$ is a functor $\Sigma_f \colon \mathcal{E}/A \to \mathcal{E}/B$, with $\Sigma_f(Z, r) = (Z, f r)$.

::: theorem thm:etop-pullback-functor (Pullback has two adjoints) {lean="none: Mathlib has the left adjoint as CategoryTheory.Over.mapPullbackAdj, and this chapter has no Lean ties"}
Let $f \colon A \to B$ be a map in a topos $\mathcal{E}$.

1. $\Sigma_f$ is a left adjoint of $f^*$.
2. $f^*$ has a right adjoint $\Pi_f \colon \mathcal{E}/A \to \mathcal{E}/B$.
3. The map $\theta \colon A \times_B (\Omega \times B) \to \Omega \times A$, $\theta(a, (w, b)) = (w, a)$, is an isomorphism over $A$, and $\theta \, f^*(\top_B) = \top_A$. So $f^*$ preserves the subobject classifier.
4. For objects $X, Y$ over $B$, let $\varphi \colon f^*(Y^X) \to (f^*Y)^{f^*X}$ be the transpose of $f^*(\operatorname{ev}) \colon f^*(Y^X) \times f^*X \cong f^*(Y^X \times X) \to f^*Y$. Then $\varphi$ is an isomorphism. So $f^*$ preserves exponentials.
:::

::: proof
*1.* Let $(Z, r)$ be over $A$ and $(X, p)$ over $B$. A map $Z \to A \times_B X$ over $A$ has the form $(r, h)$ with $p h = f r$. So it is the same as a map $h \colon (Z, f r) \to (X, p)$ over $B$. This bijection is natural in both objects.

*2.* An object of $(\mathcal{E}/B)/(A, f)$ is an object $(Z, s)$ over $B$ with a map $r \colon (Z, s) \to (A, f)$, so $s = f r$. It is the same as the object $(Z, r)$ of $\mathcal{E}/A$, and the maps correspond too. Under this isomorphism of categories, $f^*$ becomes the functor $Y \mapsto Y \times (A, f)$ from $\mathcal{F} = \mathcal{E}/B$ to $\mathcal{F}/(A, f)$, since products in $\mathcal{F}$ are pullbacks over $B$. The category $\mathcal{F}$ is a topos by @thm:etop-slice, and so cartesian closed by @thm:etop-ccc. So it suffices to prove this. In a cartesian closed category $\mathcal{F}$ with finite limits, for each object $A$, the functor $A^* \colon Y \mapsto (Y \times A, \pi_2)$ from $\mathcal{F}$ to $\mathcal{F}/A$ has a right adjoint.

Let $(X, p)$ be over $A$. Let $\ulcorner 1_A \urcorner \colon 1 \to A^A$ be the transpose of the projection $1 \times A \to A$, and let $p^A \colon X^A \to A^A$ be the transpose of $p \operatorname{ev}$. Let $\Pi_A(X, p)$ be the pullback of $p^A$ along $\ulcorner 1_A \urcorner$. A map $Y \to \Pi_A(X, p)$ is a map $v \colon Y \to X^A$ with $p^A v = \ulcorner 1_A \urcorner !_Y$. Take transposes, with $g = \operatorname{ev}(v \times 1_A)$. The transpose of $p^A v$ is $p g$, and the transpose of $\ulcorner 1_A \urcorner !_Y$ is $\pi_A \colon Y \times A \to A$. So $v$ corresponds to a map $g \colon Y \times A \to X$ with $p g = \pi_A$, that is, a map $(Y \times A, \pi_2) \to (X, p)$ over $A$. The bijection is natural in $Y$. So $A^* \dashv \Pi_A$.

*3.* The inverse of $\theta$ is $(w, a) \mapsto (a, (w, f a))$. In terms of maps, $\theta^{-1} = (\pi_A, (\pi_\Omega, f \pi_A))$, and the two composites are identities. The map $f^*(\top_B)$ sends $a$ to $(a, (\top, f a))$, so $\theta f^*(\top_B) = (\top \, !_A, 1_A) = \top_A$.

*4.* Write $W = Y^X$. For each $Z$ over $A$ there are bijections, natural in $Z$:
$$ \begin{aligned} (\mathcal{E}/A)(Z, f^*W) &\cong (\mathcal{E}/B)(\Sigma_f Z, W) \cong (\mathcal{E}/B)(\Sigma_f Z \times X, Y) \\ &\cong (\mathcal{E}/B)\bigl(\Sigma_f(Z \times f^*X), Y\bigr) \cong (\mathcal{E}/A)(Z \times f^*X, f^*Y) \cong (\mathcal{E}/A)\bigl(Z, (f^*Y)^{f^*X}\bigr) . \end{aligned} $$
The first and fourth steps are part 1. The second and fifth are the exponentials of the two slice toposes. The third step uses the isomorphism $\Sigma_f(Z \times f^*X) \cong \Sigma_f Z \times X$ over $B$: both are $Z \times_A (A \times_B X) \cong Z \times_B X$, by @prop:lim-pasting. By the Yoneda lemma (@thm:yon-lemma) the composite comes from an isomorphism $f^*W \cong (f^*Y)^{f^*X}$, namely the image of $1_{f^*W}$. Follow $1_{f^*W}$ through the steps. It goes to the counit $\Sigma_f f^* W \to W$, then to $\operatorname{ev}$ composed with the counit, and in the fourth step to $f^*(\operatorname{ev})$ after the isomorphism $f^*W \times f^*X \cong f^*(W \times X)$. The last step takes its transpose, which is $\varphi$.
:::

The functor $\Pi_f$ is the **dependent product** along $f$. Chapter 4 found it for Grothendieck toposes without a formula (@sec:gira-uses). Here the proof of part 2 gives it as a pullback of exponentials.

::: corollary cor:etop-stable (Colimits are stable under pullback) {lean="none: this chapter has no Lean ties"}
In a topos, let $X$ be the colimit of a finite diagram $(X_j)$, with the maps $\iota_j \colon X_j \to X$, and let $f \colon Y \to X$ be a map. Then $Y$ is the colimit of the pullbacks $Y \times_X X_j$.
:::

::: proof
A colimit in $\mathcal{E}/X$ is the colimit in $\mathcal{E}$ with the induced map to the base. Indeed, a cocone in $\mathcal{E}/X$ is a cocone in $\mathcal{E}$ whose maps respect the maps to $X$. The induced map from the colimit respects them too, since maps out of a colimit are equal when they agree on each $X_j$. So $(X, 1_X)$ is the colimit of the $(X_j, \iota_j)$ in $\mathcal{E}/X$. The functor $f^*$ is a left adjoint by @thm:etop-pullback-functor, so it preserves colimits (@thm:adj-preserves-limits). It sends $(X, 1_X)$ to $(Y, 1_Y)$ and $(X_j, \iota_j)$ to $Y \times_X X_j$. A colimit of these in $\mathcal{E}/Y$ is a colimit in $\mathcal{E}$.
:::

## Products of families

Take $f = !_I \colon I \to 1$, and identify $\mathcal{E}/1$ with $\mathcal{E}$. Then $!_I^*$ sends $Y$ to $(I \times Y, \pi_1)$, the constant family. For a family $p \colon X \to I$, the object $\Sigma_I X = X$ is its sum, and $\Pi_I(X, p)$ is its *product*. In sets, a map $1 \to \Pi_I(X, p)$ is a map $(I, 1_I) \to (X, p)$ over $I$, that is, a section of $p$. It picks one element in each fiber. So $\Pi_I(X, p) = \prod_{i \in I} X_i$. @fig:etop-products shows the four sections of a map with fibers of sizes $1, 2, 2$.

::: figure fig:etop-products {fig=f10-etop-products width=0.85}
The product of a family as its set of sections. The map $p$ sends five points onto $I = \{0, 1, 2\}$ with fibers of sizes $1, 2, 2$. Each of the four drawn paths picks one point in each fiber, and these are the four elements of $\Pi_I X$. The sum $\Sigma_I X$ has the five points. The program lists all maps $I \to X$, keeps those with $p s = 1_I$, and checks that there are $1 \cdot 2 \cdot 2 = 4$.
:::

For the family of @ex:etop-slice-three, the tests in `examples/F10/finitetopos` check both adjunctions. Let $S$ be a set with at most $3$ elements. There are $4^{|S|}$ maps over $B$ from $B \times S$ to $X$, and $|S|^5$ maps over $B$ from $X$ to $B \times S$. These are the numbers of maps $S \to \Pi_B X$ and $\Sigma_B X \to S$.

::: check chk:etop-slices
1. In $\mathsf{Set}/B$, what is the product of $(X, p)$ and $(Y, q)$, fiber by fiber?
2. Let $f \colon A \to 1$ in $\mathsf{Set}$. What are $f^*$ and $\Pi_f$ applied to a set $Y$, in terms of $Y^A$?
3. Find a family $p \colon X \to I$ of sets with $X$ nonempty and $\Pi_I(X, p)$ empty.
:::
