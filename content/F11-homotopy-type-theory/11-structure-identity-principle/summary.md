---
title: Summary
---

- A precategory has a type of objects, sets of morphisms, identities and composites with the usual laws (@def:sipr-precategory). The composite $g \circ f$ applies $f$ first. To be an isomorphism is a proposition, and $a \cong b$ is a set (@prop:sipr-isomorphism-property).
- Path induction gives $\mathrm{idtoiso} : (a = b) \to (a \cong b)$, with $\mathrm{idtoiso}(p \bullet q) = \mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$ and the transport laws of @lem:sipr-idtoiso-laws. The precategory is a univalent category when $\mathrm{idtoiso}$ is an equivalence (@def:sipr-univalent-category). Its objects then form a $1$-type, and to be univalent is a proposition (@prop:sipr-objects-level).
- The sets of $\mathcal{U}_i$ form a univalent category, by the univalence axiom for $\mathcal{U}_i$ (@thm:sipr-sets-univalent). The precategory $\mathbf{B}G$ of a nontrivial group and the precategory $\mathcal{F}$ of finite sets by size are not univalent (@ex:sipr-univalent-examples).
- A standard notion of structure gives a set $P(x)$ of structures on each object and a proposition $H_{\alpha\beta}(f)$ that $f$ preserves them, and asks that $H_{\alpha\beta}(1_x)$ and $H_{\beta\alpha}(1_x)$ give $\alpha = \beta$ (@def:sipr-notion-of-structure). Structure identity principle: over a univalent category the structured objects form a univalent category (@thm:sipr-principle). The standard condition cannot be dropped.
- Isomorphic groups are equal, and $(G = G') \simeq (G \cong G')$ (@cor:sipr-groups). The same holds for magmas, monoids, posets and topological spaces (@ex:sipr-more-structures). Groups of order $4$ form a $1$-type with two components, with $2$ and $6$ loops (@ex:sipr-order-four).
- If $\mathcal{B}$ is univalent, then so is $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ (@thm:sipr-functors-univalent). A fully faithful and essentially surjective functor out of a univalent category is an equivalence, with no axiom of choice (@thm:sipr-fully-faithful). For $\mathcal{F} \to \mathsf{FinSet}$ the inverse cannot be built (@prop:sipr-skeleton).
- The Yoneda lemma holds for precategories (@lem:sipr-yoneda). The presheaves that are merely isomorphic to representable ones form a Rezk completion $\widehat{\mathcal{A}}$, one universe higher (@prop:sipr-rezk). Ahrens, North, Shulman and Tsementzis extend the principle to higher structures (@sec:sipr-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{A}_0$ | the type of objects of a precategory $\mathcal{A}$ | @sec:sipr-precategories |
| $\mathrm{hom}(a, b)$ | the set of morphisms from $a$ to $b$ in a precategory | @sec:sipr-precategories |
| $\mathrm{isIso}(f)$ | the type of inverses of a morphism $f$ with the two paths, a proposition | @sec:sipr-precategories |
| $\mathsf{Set}_i$ | the precategory of the sets in $\mathcal{U}_i$ and the maps between them | @sec:sipr-precategories |
| $\mathbf{B}G$ | the precategory with one object and the elements of a group $G$ as morphisms | @sec:sipr-precategories |
| $\mathcal{F}$ | the precategory with objects $\mathbb{N}$ and maps $\mathrm{Fin}(m) \to \mathrm{Fin}(n)$ as morphisms | @sec:sipr-precategories |
| $\mathrm{idtoiso}$ | the map $(a = b) \to (a \cong b)$ that sends $\mathrm{refl}_a$ to $1_a$ | @sec:sipr-univalent |
| $\mathrm{isotoid}$ | the inverse $(a \cong b) \to (a = b)$ of $\mathrm{idtoiso}$ in a univalent category | @sec:sipr-univalent |
| $\mathrm{isUnivalent}(\mathcal{A})$ | the proposition that $\mathrm{idtoiso}$ is an equivalence for all objects of $\mathcal{A}$ | @sec:sipr-univalent |
| $H_{\alpha\beta}(f)$ | the proposition that $f$ preserves the structure from $\alpha$ to $\beta$ | @sec:sipr-principle |
| $\mathsf{Str}_{(P, H)}(\mathcal{A})$ | the precategory of the objects of $\mathcal{A}$ with structures of the notion $(P, H)$ | @sec:sipr-principle |
| $\mathrm{Group}_4$ | the type of groups in $\mathcal{U}_0$ whose carrier is merely equivalent to $\mathrm{Fin}(4)$ | @sec:sipr-algebra |
| $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ | the precategory of functors from $\mathcal{A}$ to $\mathcal{B}$ and natural transformations | @sec:sipr-functors |
| $\mathsf{FinSet}$ | the precategory of the finite sets in $\mathcal{U}_0$ and all maps between them | @sec:sipr-equivalences |
| $\mathrm{PSh}(\mathcal{A})$ | the precategory $\mathrm{Fun}(\mathcal{A}^{\mathrm{op}}, \mathsf{Set}_i)$ of presheaves on $\mathcal{A}$ | @sec:sipr-rezk |
| $\mathsf{y}$ | the Yoneda embedding $\mathcal{A} \to \mathrm{PSh}(\mathcal{A})$ | @sec:sipr-rezk |
| $\widehat{\mathcal{A}}$ | the Rezk completion of $\mathcal{A}$, made of presheaves merely isomorphic to representable ones | @sec:sipr-rezk |
