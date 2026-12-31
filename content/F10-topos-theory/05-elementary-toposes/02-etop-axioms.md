---
title: Axioms
---

This section states the axioms of a topos: finite limits and power objects. The subobject classifier of Chapter 1 is then the power object of $1$. We check the axioms for some finite categories and for each Grothendieck topos.

## Classifying maps

Let $\mathcal{E}$ be a category with finite limits, and let $X$ be an object. By @def:aft-subobject, a subobject of $X$ is a class of monos $A \to X$ up to isomorphism over $X$. $\operatorname{Sub}(X)$ is the partial order of these classes. We write $A \rightarrowtail X$ for a mono, and often we name a subobject by its domain $A$.

Let $f \colon Y \to X$ be a map, and let $m \colon A \rightarrowtail X$ be a mono. A pullback of a mono is a mono (@prop:lim-mono-pullback). So the pullback of $m$ along $f$ is a subobject $f^{-1}(A)$ of $Y$, the *inverse image* of $A$. Different choices of pullback give the same subobject, and isomorphic monos give the same inverse image. By @prop:lim-pasting, $g^{-1}(f^{-1}(A)) = (fg)^{-1}(A)$ for $g \colon Z \to Y$, and $1_X^{-1}(A) = A$. So $\operatorname{Sub}$ is a functor $\mathcal{E}^{\mathrm{op}} \to$ (partial orders), when each $\operatorname{Sub}(X)$ is a set. The map $f^{-1}$ keeps the order, since a pullback of a factorization $m = m' u$ is a factorization.

::: definition def:etop-classifier (Classifying map) {lean="none: Mathlib has this map as CategoryTheory.HasSubobjectClassifier.χ, and this chapter has no Lean ties"}
Let $\mathcal{E}$ have finite limits and a subobject classifier $\top \colon 1 \to \Omega$ (@def:pshf-classifier). For a mono $m \colon A \rightarrowtail X$, the **classifying map** of $m$ is the one map $\chi_m \colon X \to \Omega$ such that this square is a pullback:
$$ \begin{array}{ccc} A & \longrightarrow & 1 \\ {\scriptstyle m} \downarrow & & \downarrow {\scriptstyle \top} \\ X & \xrightarrow{\ \chi_m\ } & \Omega \end{array} $$
We also write $\chi_A$. For a map $\phi \colon X \to \Omega$, we write $\phi^{-1}(\top)$ for the subobject of $X$ that $\phi$ classifies.
:::

Isomorphic monos have the same classifying map, so $\chi_A$ depends only on the subobject. The map $A \mapsto \chi_A$ is a bijection $\operatorname{Sub}(X) \to \mathcal{E}(X, \Omega)$ with inverse $\phi \mapsto \phi^{-1}(\top)$. It is natural in $X$. Let $f \colon Y \to X$, and paste the pullback square of $f^{-1}(A)$ on the left of the square above. By @prop:lim-pasting the outer rectangle is a pullback, so
$$ \chi_A f = \chi_{f^{-1}(A)} . $$
So $\Omega$ represents the functor $\operatorname{Sub}$, and the subobject $\top$ of $\Omega$ is the universal element (@thm:yon-lemma). @fig:etop-classifier shows the square and one example in sets.

::: figure fig:etop-classifier {fig=f10-etop-classifier width=0.9}
Left: the pullback square that defines the classifying map $\chi_m$ of a mono $m \colon A \rightarrowtail X$. Right: in sets, $X = \{1, 2, 3, 4\}$ and $A = \{1, 3\}$. The map $\chi_A$ sends the points of $A$ to $\top$ and the other points to $\bot$, and $A$ is the inverse image of $\top$. The program checks that the inverse image of $\top$ is $A$ and that no other map $X \to \{\top, \bot\}$ has this inverse image.
:::

The first consequence holds in each category with a subobject classifier. A category is *balanced* if each map that is a mono and an epi is an isomorphism.

::: proposition prop:etop-balanced (Monos are equalizers) {lean="none: Mathlib has the first part as the instance CategoryTheory.HasSubobjectClassifier.isRegularMonoCategory, and this chapter has no Lean ties"}
Let $\mathcal{E}$ have finite limits and a subobject classifier. Then each mono $m \colon A \rightarrowtail X$ is an equalizer of $\chi_m$ and $\top \,!_X$, where $!_X \colon X \to 1$. So $\mathcal{E}$ is balanced.
:::

::: proof
First, $\chi_m m = \top \,!_A = \top \,!_X m$ by the square of @def:etop-classifier. Let $x \colon T \to X$ satisfy $\chi_m x = \top \,!_X x = \top \,!_T$. The square is a pullback, so there is exactly one $a \colon T \to A$ with $m a = x$ (and $!_A a = !_T$, which always holds). So $m$ is an equalizer of the two maps.

Now let $m$ also be an epi. From $\chi_m m = \top \,!_X m$ we get $\chi_m = \top \,!_X$. The identity $1_X$ is an equalizer of a map with itself. Two equalizers of the same pair are isomorphic over $X$, so $m$ is an isomorphism.
:::

## Power objects and the definition

In sets, a function $\rho \colon Y \to PX$ is the same as a relation $R \subseteq Y \times X$: put $R = \{ (y, x) : x \in \rho(y) \}$. The axiom of power objects asks for this in any category.

::: definition def:etop-topos (Elementary topos) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with finite limits. A *power object* of an object $X$ is an object $PX$ with a mono $\in_X \, \rightarrowtail PX \times X$, with this property. For each object $Y$ and each subobject $R \rightarrowtail Y \times X$ there is exactly one map $\rho \colon Y \to PX$ with
$$ R = (\rho \times 1_X)^{-1}(\in_X) . $$
The map $\rho$ is the *name* of $R$. An **elementary topos** is a category with finite limits in which each object has a power object.
:::

This is the form of @prop:pshf-power, and so $\mathsf{PSh}(\mathcal{C})$ is a topos for each small category $\mathcal{C}$. By the same pasting argument as for $\chi$, the bijection $\mathcal{E}(Y, PX) \cong \operatorname{Sub}(Y \times X)$ is natural in $Y$: the name of $(g \times 1_X)^{-1}(R)$ is $\rho g$. From now on, *topos* means elementary topos.

::: proposition prop:etop-p1 (The classifier is the power object of 1) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos, and put $\Omega = P1$. The subobject $\in_1$ of $P1 \times 1 \cong \Omega$ has a terminal domain, so it is a map $\top \colon 1 \to \Omega$. This map is a subobject classifier of $\mathcal{E}$.
:::

::: proof
The projection $Y \times 1 \to Y$ is an isomorphism, and it gives a bijection $\operatorname{Sub}(Y \times 1) \cong \operatorname{Sub}(Y)$. So we can read $\in_1$ as a mono $t \colon T \rightarrowtail \Omega$, and the axiom says this. For each subobject $A$ of $Y$ there is exactly one $\rho \colon Y \to \Omega$ with $A = \rho^{-1}(T)$. It remains to prove that $T$ is terminal.

Let $Y$ be an object. The largest subobject $1_Y$ of $Y$ has a name $\rho$ with $\rho^{-1}(T) = Y$, so $\rho$ factors through $t$, and there is a map $Y \to T$. Let $g, g' \colon Y \to T$ be two maps. The inverse image of $t$ along $t g$ is all of $Y$, since $t$ is a mono and $tg$ factors through $t$. The same holds for $t g'$. So $tg$ and $tg'$ are names of the same subobject, and $tg = tg'$. As $t$ is a mono, $g = g'$. Thus there is exactly one map $Y \to T$, and $T$ is terminal. Now the pullback of $t$ along $\rho$ is the pullback of $\top \colon 1 \to \Omega$, which is @def:pshf-classifier.
:::

So in a topos $\Omega = P1$ and $\top$ is the universal subobject. By @prop:etop-balanced, each topos is balanced.

## Examples

::: proposition prop:etop-examples (Three families of toposes) {lean="none: this chapter has no Lean ties"}
Each of these categories is a topos.

1. The category $\mathsf{Set}$, and for each strong limit cardinal $\kappa$ (@def:cof-strong-limit) the full subcategory $\mathsf{Set}_{<\kappa}$ of the sets of cardinality less than $\kappa$. For $\kappa = \aleph_0$ this is $\mathsf{FinSet}$.
2. For a finite category $\mathcal{C}$, the full subcategory of $\mathsf{PSh}(\mathcal{C})$ of the presheaves $X$ with each $X(c)$ finite. An example is the category of finite graphs.
3. For a group $G$, the category of finite sets with an action of $G$ and the maps that respect the action. An example, with $G = \mathbb{Z}$, is the category of finite sets with a permutation.
:::

::: proof
*1.* In $\mathsf{Set}$ a subobject of $X$ is a subset. Let $PX$ be the set of subsets of $X$ and $\in_X = \{ (S, x) : x \in S \}$. For $R \subseteq Y \times X$, the map $\rho(y) = \{ x : (y, x) \in R \}$ is the only map with $(\rho \times 1_X)^{-1}(\in_X) = R$.

Let $\kappa$ be a strong limit cardinal. It is infinite. If $|X|, |Y| < \kappa$, then $|X \times Y| < \kappa$: this is clear when one is empty or both are finite, and otherwise $|X \times Y|$ is the larger of the two by @prop:crd-max. An equalizer is a subset of $X$. So $\mathsf{Set}_{<\kappa}$ is closed in $\mathsf{Set}$ under finite limits, and its finite limits are those of $\mathsf{Set}$. Monos are injective maps: test them with maps from $1$. Finally $|PX| = 2^{|X|} < \kappa$ by @def:cof-strong-limit, and the power object of $\mathsf{Set}$ lies in $\mathsf{Set}_{<\kappa}$. As $2^n$ is finite for each finite $n$, the cardinal $\aleph_0$ is a strong limit cardinal.

*2.* Let $\mathcal{F}$ be the subcategory. Limits of presheaves are formed at each stage (@thm:lim-pointwise), and a finite limit of finite sets is finite. So $\mathcal{F}$ is closed under finite limits in $\mathsf{PSh}(\mathcal{C})$. A map $m$ is a mono exactly when the two projections of its kernel pair are equal. The kernel pair in $\mathcal{F}$ is the one in $\mathsf{PSh}(\mathcal{C})$, so the two categories have the same monos and the same subobjects. By @prop:pshf-power the power object of $X$ in $\mathsf{PSh}(\mathcal{C})$ has $PX(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times X)$. The presheaf $\mathsf{y}(c) \times X$ is finite at each of the finitely many stages, so it has finitely many subpresheaves. Thus $PX$ lies in $\mathcal{F}$, and it is a power object there.

*3.* Products, equalizers and $1$ of $G$-sets are those of sets with the action at each coordinate. So finite $G$-sets have finite limits, and as in part 2 a mono is an injective map. A subobject of $X$ is a subset $S$ with $gS = S$ for each $g$. Let $PX$ be the set of all subsets of $X$, with $g \cdot S = gS$, and let $\in_X = \{ (S, x) : x \in S \}$. This is a sub-$G$-set, since $x \in S$ gives $gx \in gS$. Let $R \subseteq Y \times X$ be a sub-$G$-set, and let $\rho(y) = \{ x : (y, x) \in R \}$. The map $\rho$ respects the action. Indeed $(gy, x) \in R$ if and only if $(y, g^{-1} x) \in R$, so $\rho(gy) = g \rho(y)$. As in part 1, $\rho$ is the only map with $(\rho \times 1_X)^{-1}(\in_X) = R$. A permutation $\sigma$ is a $\mathbb{Z}$-action, with $n$ acting by $\sigma^n$.
:::

Part 3 does not ask for $G$ finite, and so it is not a case of part 2.

::: example ex:etop-power-graph (The power object of an edge)
In finite graphs, let $X = \mathsf{y}(E)$ be the graph with two vertices $s, t$ and one edge from $s$ to $t$. A vertex of $PX$ is a subgraph of $\mathsf{y}(V) \times X$. This graph has the two vertices of $X$ and no edge, so $PX$ has $2^2 = 4$ vertices. An edge of $PX$ is a subgraph of $\mathsf{y}(E) \times X$. This graph has $4$ vertices and one edge, from $(s, s)$ to $(t, t)$. It has $2^4 = 16$ subgraphs without the edge, and $2^2 = 4$ with it, since then $(s, s)$ and $(t, t)$ must be present. So $PX$ has $4$ vertices and $20$ edges.

The global elements of $PX$ are the subgraphs of $X$. There are five of them: the empty graph, $\{s\}$, $\{t\}$, $\{s, t\}$, and $X$. For $X = 1$, the graph with one vertex and one loop, the same count gives $2$ vertices and $5$ edges, the graph $\Omega$ of @ex:pshf-omega-graph. The function `PowerSizes` of `examples/F10/finitetopos` lists all subpresheaves and prints `[4 20]` and `[2 5]`.
:::

## Grothendieck toposes

The next lemma is half of @thm:etop-ccc.

::: lemma lem:etop-ccc-power (Exponentials and a classifier give power objects) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ have finite limits, a subobject classifier $\top \colon 1 \to \Omega$, and an exponential $\Omega^X$ for each $X$ (@def:mcc-cartesian-closed). Let $\in_X$ be the subobject of $\Omega^X \times X$ classified by $\operatorname{ev} \colon \Omega^X \times X \to \Omega$. Then $(\Omega^X, \in_X)$ is a power object of $X$, and $\mathcal{E}$ is a topos.
:::

::: proof
Let $R \rightarrowtail Y \times X$. Let $\rho \colon Y \to \Omega^X$ be the transpose of $\chi_R$, so $\operatorname{ev}(\rho \times 1_X) = \chi_R$ by @eq:mcc-transpose. By naturality of classifying maps, $(\rho \times 1_X)^{-1}(\in_X)$ is classified by $\operatorname{ev}(\rho \times 1_X) = \chi_R$, so it is $R$. Let $\rho'$ be a second map with $(\rho' \times 1_X)^{-1}(\in_X) = R$. Then $\operatorname{ev}(\rho' \times 1_X)$ classifies $R$, so it is $\chi_R$. A map is determined by its transpose, so $\rho' = \rho$.
:::

::: theorem thm:etop-grothendieck (Each Grothendieck topos is a topos) {lean="none: Mathlib has the classifier of sheaves on each site but no elementary toposes, and this chapter has no Lean ties"}
Each Grothendieck topos (@def:shfs-grothendieck-topos) is an elementary topos.
:::

::: proof
Let $(\mathcal{C}, J)$ be a small site. The category $\mathsf{Sh}(\mathcal{C}, J)$ has all small limits by part 1 of @prop:shfs-limits-colimits. It has the subobject classifier $\Omega_J$ by @thm:shfs-classifier and exponentials by @prop:shfs-exponential. By @lem:etop-ccc-power it is a topos.

Let $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}, J)$ be an equivalence, with an inverse $\Psi$ (@thm:adj-adjoint-equivalence). Both preserve finite limits and monos (@thm:adj-preserves-limits), and both are bijective on sets of maps. A finite diagram $D$ in $\mathcal{E}$ is isomorphic to $\Psi \Phi D$. So $\Psi$ takes a limit of $\Phi D$ to a limit of $D$, and $\mathcal{E}$ has finite limits. So $\Psi(P \Phi X)$, with the mono $\Psi(\in_{\Phi X})$ read in $\Psi(P\Phi X) \times X$ through $\Psi \Phi X \cong X$, is a power object of $X$.
:::

So every example of Chapters 1 to 4 is a topos, and so are the finite examples of @prop:etop-examples, which are not Grothendieck toposes.

::: check chk:etop-axioms
1. In $\mathsf{Set}$, write the classifying map of the subset $\{2, 4\}$ of $\{1, 2, 3, 4\}$, and the name $\rho \colon \{a, b\} \to P\{1, 2\}$ of the relation $\{(a, 1), (a, 2)\}$.
2. Why is $\mathsf{Set}_{<\aleph_1}$, the category of countable sets, not covered by part 1 of @prop:etop-examples? Which axiom fails?
3. In finite graphs, how many vertices and edges has $P(\mathsf{y}(V))$, the power object of a single vertex?
:::
