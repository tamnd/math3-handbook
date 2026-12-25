---
title: Summary
---

- Cayley's theorem says that a group is known by its left multiplications, and these are the bijections that commute with the right multiplications (@thm:yon-cayley). An element of a poset is known by its down-set (@prop:yon-down-sets). The Yoneda lemma is the same statement for every category.
- A presheaf on $\mathcal{C}$ is a functor $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:yon-presheaf), and it is representable when it is naturally isomorphic to a hom-functor $\operatorname{Hom}(-, X)$ (@def:yon-representable). Subsets are represented by $\{0, 1\}$ (@prop:yon-power-set), open sets by the Sierpiński space (@prop:yon-sierpinski), and units of commutative rings by $\mathbb{Z}[x, x^{-1}]$ (@prop:yon-ring-units).
- The Yoneda lemma: the natural transformations $\operatorname{Hom}(-, X) \Rightarrow F$ match the elements of $F(X)$, by $\alpha \mapsto \alpha_X(1_X)$, with inverse $x \mapsto (f \mapsto F(f)(x))$, and the bijection is natural in $X$ and in $F$ (@thm:yon-lemma). The covariant form holds for functors $\mathcal{C} \to \mathsf{Set}$ (@cor:yon-covariant).
- The Yoneda embedding $\mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ is fully faithful (@thm:yon-embedding). So $X \cong Y$ exactly when $\operatorname{Hom}(-, X) \cong \operatorname{Hom}(-, Y)$ (@cor:yon-iso), and every small category is equivalent to a full subcategory of a category of presheaves.
- A universal element of $F$ is a pair $(A, a)$ with $a \in F(A)$ such that each element of $F$ is $F(f)(a)$ for exactly one $f$ (@def:yon-universal-element). Universal elements are the representations (@prop:yon-universal). Free groups, polynomial rings, fields of fractions, quotient rings, tensor products, products and quotient spaces are universal elements (@ex:yon-universal), and two universal elements of one functor are isomorphic by exactly one isomorphism (@thm:yon-unique).
- The category of elements $\operatorname{el}(F)$ has the pairs $(X, x)$ with $x \in F(X)$ as objects (@def:yon-elements). Its terminal objects are the universal elements of $F$, so $F$ is representable exactly when $\operatorname{el}(F)$ has a terminal object (@thm:yon-elements). For a group action it is the action groupoid.
- On a finite category, the package `yoneda` checks presheaves, lists natural transformations by a search, and builds the category of elements, and its tests check @thm:yon-lemma and @thm:yon-elements on random graphs.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Nat}(F, G)$ | the set of the natural transformations from a functor $F$ to a functor $G$ | @sec:yon-representable |
| $\mathsf{y}$ | the Yoneda embedding of a category $\mathcal{C}$ into the presheaves on $\mathcal{C}$ | @sec:yon-embedding |
| $\mathord{\downarrow} x$ | the down-set of an element $x$ of a poset, the set of the $y$ with $y \le x$ | @sec:yon-cayley |
| $\operatorname{el}(F)$ | the category of elements of a presheaf $F$ | @sec:yon-elements |
