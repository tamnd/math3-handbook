---
title: Isomorphisms of categories
---

The strict notion of sameness comes first. It is the notion of isomorphism of Chapter 1, applied in $\mathsf{Cat}$.

## The definition

::: definition def:eqv-isomorphism (Isomorphism of categories)
A functor $F \colon \mathcal{C} \to \mathcal{D}$ is an **isomorphism of categories** when there is a functor $G \colon \mathcal{D} \to \mathcal{C}$ with $G \circ F = 1_{\mathcal{C}}$ and $F \circ G = 1_{\mathcal{D}}$. Then $\mathcal{C}$ and $\mathcal{D}$ are isomorphic, and we write $\mathcal{C} \cong \mathcal{D}$.
:::

::: lean def:eqv-isomorphism
:::

The definition makes sense for large categories too, such as $\mathsf{Ab}$, although $\mathsf{Cat}$ holds only the small ones. The equations are equations of functors: $G(F(X)) = X$ for each object and $G(F(f)) = f$ for each morphism.

::: proposition prop:eqv-iso-bijective (Isomorphisms are bijective)
A functor $F \colon \mathcal{C} \to \mathcal{D}$ is an isomorphism of categories exactly when it is a bijection on objects and fully faithful.
:::

::: proof
If $G$ is an inverse, then $G$ is an inverse map of $F$ on objects, and $f \mapsto F(f)$ has the inverse $g \mapsto G(g)$ on each hom-set. Conversely, let $F$ be a bijection on objects and fully faithful. Let $G$ be the inverse map on objects. For $g \colon Y \to Y'$ in $\mathcal{D}$, let $G(g)$ be the one morphism $f \colon G(Y) \to G(Y')$ with $F(f) = g$. Then $F(G(g' \circ g)) = g' \circ g = F(G(g') \circ G(g))$, and $F$ is faithful, so $G(g' \circ g) = G(g') \circ G(g)$. In the same way $G(1_Y) = 1_{G(Y)}$. So $G$ is a functor, and both composites are identities by construction.
:::

::: lean prop:eqv-iso-bijective
:::

## Examples

::: proposition prop:eqv-ab-zmod (Abelian groups are Z-modules)
The categories $\mathsf{Ab}$ and $\mathsf{Mod}_{\mathbb{Z}}$ are isomorphic.
:::

::: proof
An abelian group $A$ is a $\mathbb{Z}$-module for exactly one scalar multiplication: $n a = a + \dots + a$ with $n$ terms for $n > 0$, $0 a = 0$, and $(-n) a = -(n a)$. Indeed, the axioms of a module force $1 a = a$ and $(m + n) a = m a + n a$, and these fix $n a$ for all $n$ by induction. Conversely, this multiplication satisfies the axioms; for example $n(a + b) = n a + n b$ holds because $A$ is commutative. So the rule that sends $A$ to this module is a bijection from the abelian groups to the $\mathbb{Z}$-modules, with inverse the forgetful map. A homomorphism of groups $f$ satisfies $f(n a) = n f(a)$, by induction on $n$, so it is $\mathbb{Z}$-linear. A $\mathbb{Z}$-linear map is a homomorphism. So the hom-sets are equal, and @prop:eqv-iso-bijective applies.
:::

::: lean prop:eqv-ab-zmod
:::

::: example ex:eqv-isomorphisms (More isomorphisms of categories)
1. *Actions.* For a group $G$, the functor category $[\mathsf{B}G, \mathsf{Set}]$ is isomorphic to the category of $G$-sets and equivariant maps. A functor is an action (@prop:fnt-actions), and a natural transformation is an equivariant map (@ex:fnt-functor-categories). Both passages are bijections, and they keep composites.
2. *Orders.* Let $P$ and $Q$ be posets. A functor between their categories is a monotone map. It is an isomorphism of categories exactly when it is an order isomorphism, a bijection $f$ with $x \le y \iff f(x) \le f(y)$. The condition $\iff$ is full faithfulness: a morphism $f(x) \to f(y)$ exists only if $x \to y$ exists.
3. *Opposites.* For every category, $(\mathcal{C}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{C}$: reversing the arrows twice gives the same objects, morphisms, sources, targets and composites. Here the isomorphism is the identity.
4. *Discrete spaces.* The full subcategory of $\mathsf{Top}$ on the discrete spaces is isomorphic to $\mathsf{Set}$. A set has exactly one discrete topology, and every map between discrete spaces is continuous.
:::

## What an isomorphism cannot do

An isomorphism of categories is a bijection on objects. So it counts objects, and it counts the objects in each class of isomorphic objects. Two isomorphic objects $X \ne X'$ go to two isomorphic objects $F(X) \ne F(X')$.

::: proposition prop:eqv-mat-not-iso (Matrices and spaces are not isomorphic) {lean="none: this library has only the first two steps of the proof, not the claim that the two categories are not isomorphic"}
The categories $\mathrm{Mat}_K$ and $\mathsf{FinVect}_K$ are not isomorphic.
:::

::: proof
In $\mathrm{Mat}_K$, two isomorphic objects are equal, since an invertible matrix is square. In $\mathsf{FinVect}_K$, the spaces $K$ and $\{(x, x) : x \in K\} \subseteq K^2$ are different and isomorphic. An isomorphism of categories $F \colon \mathsf{FinVect}_K \to \mathrm{Mat}_K$ would send them to two different objects of $\mathrm{Mat}_K$, which are isomorphic by @prop:fnt-preserves-iso. That is impossible.
:::

The same argument shows that $\mathsf{FinSet}$ is not isomorphic to its full subcategory on the sets $\{0, \dots, n - 1\}$. In both cases the difference is a matter of copies: one category keeps many isomorphic copies of an object, and the other keeps one. The next section gives a notion of sameness that ignores this difference.

::: check chk:eqv-isomorphism
1. Is the identity functor of a category an isomorphism of categories? Is the composite of two isomorphisms of categories an isomorphism?
2. Let $P$ be the poset $\{0, 1\}$ with $0 < 1$, and $Q$ the poset $\{0, 1\}$ with $1 < 0$. Are their categories isomorphic?
3. Why is the inclusion of $\mathsf{Ab}$ in $\mathsf{Grp}$ not an isomorphism of categories, although it is fully faithful?
:::
