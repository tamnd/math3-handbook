---
title: What an equivalence keeps
---

An equivalence is the right notion of "the same category". A property that one category has and an equivalent one lacks is a property of how the objects are presented, not of the structure. This section shows which properties pass across an equivalence, and which do not.

## Properties that pass across

Chapter 1 defined monomorphisms and epimorphisms by the morphisms of the category (@def:cat-mono-epi). An object $I$ is *initial* when it has exactly one morphism to each object, and *terminal* when each object has exactly one morphism to it. In $\mathsf{Set}$ the empty set is initial and each set with one element is terminal. Chapter 5 studies these objects as limits.

::: proposition prop:eqv-preserves (Equivalences keep the categorical properties)
Let $F \colon \mathcal{C} \to \mathcal{D}$ be part of an equivalence, and let $f \colon X \to Y$ be a morphism of $\mathcal{C}$.

1. $f$ is an isomorphism exactly when $F(f)$ is one.
2. $f$ is a monomorphism exactly when $F(f)$ is one, and the same holds for epimorphisms.
3. $X$ is initial in $\mathcal{C}$ exactly when $F(X)$ is initial in $\mathcal{D}$, and the same holds for terminal objects.
:::

::: proof
By @thm:eqv-criterion, $F$ is fully faithful and each object of $\mathcal{D}$ is isomorphic to some $F(W)$.

1. Every functor keeps isomorphisms (@prop:fnt-preserves-iso), and $F$ reflects them by @lem:eqv-reflect.
2. Let $F(f)$ be a monomorphism, and let $f \circ g = f \circ h$. Then $F(f) \circ F(g) = F(f) \circ F(h)$, so $F(g) = F(h)$, and $g = h$ since $F$ is faithful. Next, let $f$ be a monomorphism, and let $u, v \colon Z \to F(X)$ satisfy $F(f) \circ u = F(f) \circ v$. Take an isomorphism $\varphi \colon F(W) \to Z$. Since $F$ is full, $u \circ \varphi = F(g)$ and $v \circ \varphi = F(h)$ for some $g, h \colon W \to X$. Then $F(f \circ g) = F(f \circ h)$, so $f \circ g = f \circ h$ and $g = h$. So $u \circ \varphi = v \circ \varphi$, and $u = v$ since $\varphi$ is an isomorphism. Epimorphisms follow by the duality principle (@thm:cat-duality), since $F$ is also an equivalence $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ (@exr:eqv-opposite-equivalence).
3. For each $W$, the map $\mathcal{C}(X, W) \to \mathcal{D}(F(X), F(W))$ is a bijection. For each object $Z$ of $\mathcal{D}$ and isomorphism $\varphi \colon F(W) \to Z$, composing with $\varphi$ is a bijection $\mathcal{D}(F(X), F(W)) \to \mathcal{D}(F(X), Z)$. So all these hom-sets have one element when all the sets $\mathcal{C}(X, W)$ have one element, and the converse holds as well. Terminal objects follow by duality.
:::

::: lean prop:eqv-preserves
:::

The proof of part 2 used each half of the criterion: faithfulness for one direction, and fullness with the isomorphisms $\varphi$, together with faithfulness, for the other.

The same proof works for every property that is defined by morphisms and composition and does not mention equality of objects. The principle of invariance below makes this precise. Products, limits and adjoints in later chapters are of this kind, and an equivalence keeps them all.

## Properties that do not pass across

The number of objects is not kept. $\mathrm{Mat}_K$ has a countable set of objects, and $\mathsf{FinVect}_K$ has a proper class of them. The preorder of the integers $-2, \dots, 2$ with $x \le y$ when $|x| \le |y|$ has $5$ objects, and it is equivalent to the chain $0 < 1 < 2$ with $3$. So being skeletal is not kept, and being small is not kept either.

Equality of objects is not kept. In $\mathrm{Mat}_K$ two isomorphic objects are equal. In $\mathsf{FinVect}_K$ the plane $K^2$ and the space of the polynomials of degree less than $2$ are isomorphic and different. So the statement "isomorphic objects are equal" holds in the first category and fails in the second. What passes across is a statement about the objects up to isomorphism.

This gives a working rule, often called the principle of invariance. A statement about a category that does not change when an object is replaced by an isomorphic one holds in a category exactly when it holds in each equivalent category. Good definitions in category theory are statements of this kind.

::: check chk:eqv-invariance
1. Is the empty set initial in $\mathsf{FinSet}$? What corresponds to it in the skeleton of $\mathsf{FinSet}$, and in $\mathsf{FinBool}$ under @thm:eqv-boolean?
2. The category $\mathsf{FinSet}$ has a proper class of objects. Is it equivalent to a small category?
3. Give a property of a category that is kept by an isomorphism of categories but not by an equivalence.
:::

## The Galois correspondence {#sec:eqv-link-a5 link=A5}

This section links the chapter to A5, and the rest of the book does not depend on it. A poset is a category, and an isomorphism of posets $P^{\mathrm{op}} \cong Q$ is a bijection $f$ with $x \le y$ exactly when $f(y) \le f(x)$. So such a bijection is a dual equivalence of posets.

Galois theory gives such a bijection. Let $L/K$ be a finite extension and $G = \operatorname{Aut}(L/K)$ its group of [[extension-automorphism|automorphisms]] (A5, @def:splf-automorphism). An [[intermediate-field|intermediate field]] $E$ gives the subgroup $\operatorname{Aut}(L/E)$ of the elements that fix $E$, and a subgroup $H$ gives its fixed field $L^H$. Both maps reverse the inclusions. The fundamental theorem of Galois theory says that for a Galois extension they are inverse bijections. So for a Galois extension the [[intermediate-field-lattice|lattice of intermediate fields]] is dually equivalent to the poset of the subgroups of $G$. @fig:eqv-galois shows the case $L = \mathbb{Q}(\sqrt{2}, \sqrt{3})$ over $\mathbb{Q}$.

::: figure fig:eqv-galois {fig=f6-eqv-galois width=0.85}
The Galois correspondence for $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ and $G = V_4 = \{1, \sigma, \tau, \sigma\tau\}$, where $\sigma$ changes the sign of $\sqrt 2$ and $\tau$ changes the sign of $\sqrt 3$. Left: the five intermediate fields, with the inclusions going up. Right: the five subgroups, drawn upside down, with the inclusions going down, so that each subgroup has the place of the field that it fixes. Here $\langle \sigma \rangle = \{1, \sigma\}$. The program computes the fixed field of each subgroup on the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$, and checks that the map reverses the order and that the degree $[L : L^H]$ is the order of $H$.
:::

For $\mathbb{Q}(\sqrt 2, \sqrt 3)$ the automorphisms are the four sign changes of A5 (@ex:splf-v4). On the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$ the subgroup $\{1, \sigma\}$ fixes the coordinates of $1$ and $\sqrt 3$, so its fixed field is $\mathbb{Q}(\sqrt 3)$. In the same way $\{1, \tau\}$ fixes $\mathbb{Q}(\sqrt 2)$ and $\{1, \sigma\tau\}$ fixes $\mathbb{Q}(\sqrt 6)$. The whole group fixes $\mathbb{Q}$ and the trivial group fixes $L$. The bigger the group, the smaller the field.

## Finite Boolean algebras {#sec:eqv-link-f2 link=F2}

This section links the chapter to F2, and the rest of the book does not depend on it. F2 studied [[boolean-algebra|Boolean algebras]] by their axioms. There, every finite Boolean algebra $B$ is isomorphic to the power set of its atoms (F2, @thm:bool-finite-representation). @thm:eqv-boolean adds the morphisms to this statement: the homomorphisms between power sets are exactly the inverse images, so the finite Boolean algebras form a category dually equivalent to $\mathsf{FinSet}$.

For an infinite Boolean algebra the atoms are not enough, and the [[stone-representation|Stone representation]] uses the ultrafilters instead (F2, @thm:bool-stone). The finite sets become the compact Hausdorff spaces with a base of closed and open sets, and the inverse image of a continuous map is again a homomorphism. This is the Stone duality of @sec:eqv-duality, and for a finite algebra the ultrafilters correspond to the atoms.
