---
title: Summary
---

- The presheaves on finite sets classify objects: geometric morphisms into $[\mathsf{FinSet}, \mathsf{Set}]$ correspond to objects, and the generic object is the inclusion $U$ (@thm:clto-object-classifier). The point of a set $X$ has the inverse image "evaluate at $X$" for a finite $X$ (@ex:clto-three).
- A geometric formula is built from atomic formulas with finite meets, arbitrary joins and $\exists$ (@def:clto-geometric-formula). A geometric theory is a set of sequents between such formulas (@def:clto-geometric-theory). Inverse images keep the meaning of geometric formulas and send models to models (@prop:clto-inverse-image). The models in $\mathsf{Set}$ are closed under directed unions (@lem:clto-directed-unions).
- Geometric logic has seven groups of rules, and derivations may branch infinitely. The rules are sound in each topos (@thm:clto-soundness). Each formula is provably a join of formulas in regular normal form (@lem:clto-normal-form, @ex:clto-normal-form).
- The syntactic category has the formulas in context as objects and the provably functional formulas as arrows (@def:clto-syntactic-category). It has finite limits, images, unions and stable joins (@prop:clto-syntactic-structure).
- The syntactic topology covers a formula with a family whose images have the formula as join (@prop:clto-syntactic-topology). Homomorphisms keep the meaning of geometric formulas (@lem:clto-homomorphisms). Models in $\mathcal{E}$ are the continuous lex functors from the syntactic site to $\mathcal{E}$ (@thm:clto-models-functors).
- The sheaves on the syntactic site form the classifying topos, and the Yoneda functor is the generic model (@thm:clto-classifying-topos). A sequent is provable exactly when it is valid in the generic model, and so in all models in all toposes (@thm:clto-completeness).
- An algebraic theory is classified by the presheaves on its finitely presented algebras (@thm:clto-algebraic). The theory of local rings is classified by the Zariski topos (@thm:clto-local-rings), and the continuous functions on a space form a local ring in its sheaves (@ex:clto-continuous-functions). Each Grothendieck topos classifies some geometric theory (@thm:clto-every-topos).
- A coherent theory is complete for its models in $\mathsf{Set}$ (@thm:clto-coherent-completeness). A geometric theory need not be. The theory of a map from $\mathbb{N}$ onto $\mathbb{R}$ has no model in $\mathsf{Set}$. Its classifying topos is not trivial and has no points (@ex:clto-onto-reals, @prop:clto-onto-reals). Barr's theorem gives a cover by a Boolean topos (@thm:clto-barr).
- Two theories are Morita equivalent when their classifying toposes are equivalent (@def:clto-morita). The Schanuel topos is the topos of continuous actions of the group of permutations of $\mathbb{N}_{>0}$ (@prop:clto-schanuel-site), and it classifies the infinite decidable objects (@thm:clto-schanuel).
- The package `examples/F10/theories` computes the normal form of a geometric formula and the squares of finite sets with injections. It also counts the patterns of two injective tuples, which are the orbits of the permutations.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{T}$ | a geometric theory | @sec:clto-theories |
| $\{\vec{x} . \varphi\}$ | a formula in context | @sec:clto-theories |
| $[\![ \vec{x} . \varphi ]\!]_M$ | the meaning of a formula in a model $M$ | @sec:clto-theories |
| $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ | the category of models of $\mathbb{T}$ in $\mathcal{E}$ | @sec:clto-theories |
| $\varphi \vdash_{\vec{x}} \psi$ | a sequent in the context $\vec{x}$ | @sec:clto-theories |
| $\mathcal{C}_{\mathbb{T}}$ | the syntactic category of $\mathbb{T}$ | @sec:clto-syntactic |
| $J_{\mathbb{T}}$ | the syntactic topology on $\mathcal{C}_{\mathbb{T}}$ | @sec:clto-site |
| $\mathsf{Set}[\mathbb{T}]$ | the classifying topos of $\mathbb{T}$ | @sec:clto-classifying-topos |
| $G_{\mathbb{T}}$ | the generic model of $\mathbb{T}$ | @sec:clto-classifying-topos |
| $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$ | the finitely presented models of an algebraic theory | @sec:clto-examples |
| $\mathbb{T}_{\mathcal{C}, J}$ | the theory of continuous flat functors on a site | @sec:clto-examples |
| $\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}$, $J^{\mathrm{coh}}_{\mathbb{T}}$ | the coherent syntactic site | @sec:clto-points |
| $\mathbb{T}_\infty$ | the theory of infinite decidable objects | @sec:clto-bridges |
| $M^{(c)}$ | the injective $c$-tuples of a model $M$ | @sec:clto-bridges |
