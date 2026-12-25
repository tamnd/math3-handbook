---
title: Summary
---

- The derived category $\mathsf{D}(\mathcal{A})$ is the Verdier quotient of $\mathsf{K}(\mathcal{A})$ by the acyclic complexes (@def:dcat-derived-category). Its morphisms are roofs $A \leftarrow W \to B$, and $Q(f) = 0$ exactly when $f$ factors through an acyclic complex (@prop:dcat-roofs).
- Every short exact sequence of complexes gives a distinguished triangle. Its third morphism is $-\delta$ on cohomology (@thm:dcat-triangulated).
- $\mathcal{A}$ is the full subcategory of the complexes with cohomology only in degree $0$ (@thm:dcat-embedding).
- $\operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n])$. The Yoneda product is composition, and the third morphism of an extension $\xi$ is $-c(\xi)$ (@thm:dcat-ext).
- No roofs are needed for morphisms into a complex of injective objects that is bounded below. So $\mathsf{D}^+(\mathcal{A})$ is $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ if there are enough injectives (@thm:dcat-injectives).
- Over a Noetherian ring a bounded complex with finitely generated cohomology is isomorphic to a bounded complex of finitely generated modules (@prop:dcat-finitely-generated).
- Every complex of modules has a K-projective and a K-injective resolution, by telescopes (@thm:dcat-unbounded). A complex with free terms need not be K-projective (@ex:dcat-not-k-projective).
- Over a hereditary ring each complex is the sum of its shifted cohomology modules, but not in a natural way (@thm:dcat-hereditary). In general a complex with cohomology in the degrees $0$ and $m$ has a class in $\operatorname{Ext}^{m+1}$, which decides this question (@prop:dcat-two-degrees).
- The heart of a t-structure is abelian (@thm:dcat-heart). One category can have several hearts (@prop:dcat-tilt).
- A complex of modules is perfect exactly when it is compact (@thm:dcat-perfect). Over a Noetherian ring of finite global dimension this means that its total cohomology is finitely generated (@prop:dcat-perfect-finite).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{D}(\mathcal{A})$ | the derived category of an abelian category | @sec:dcat-definition |
| $\mathsf{D}^b(\mathcal{A})$ | the part with bounded cohomology, in the same way with $+$ and $-$ for one bound | @sec:dcat-definition |
| $\mathsf{D}(R)$ | the derived category of the left modules over a ring $R$ | @sec:dcat-definition |
| $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ | the homotopy category of the complexes of injective objects that are bounded below | @sec:dcat-injectives |
| $\mathsf{mod}_R$ | the category of the finitely generated left $R$-modules | @sec:dcat-injectives |
| $e(X)$ | the class of a complex $X$ with two cohomology objects | @sec:dcat-hereditary |
| $\mathcal{T}^{\le 0}$ | the left half of a t-structure on a triangulated category | @sec:dcat-t-structures |
| $\mathcal{T}^{\ge 1}$ | the right half of a t-structure on a triangulated category | @sec:dcat-t-structures |
| $tG$ | the torsion subgroup of an abelian group $G$ | @sec:dcat-t-structures |
