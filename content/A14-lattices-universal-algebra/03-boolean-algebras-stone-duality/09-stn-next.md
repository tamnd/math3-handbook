---
title: Where Stone duality goes
---

This section states results and links without proofs.

The maps $A \mapsto S(A)$ and $h \mapsto h^*$ send Boolean algebras to Boolean spaces, and by @thm:stn-maps they reverse composition. The maps $X \mapsto \operatorname{Clop} X$ and $f \mapsto f^{-1}$ go back. By @thm:stn-stone-space and @thm:stn-recover each round trip returns an isomorphic object, and the isomorphisms $a \mapsto \widehat{a}$ and $\varepsilon$ fit with all maps. In the language of F6, Stone duality is a dual equivalence between the category of Boolean algebras and the category of Boolean spaces.

Mathlib has the categories `BoolAlg` of Boolean algebras and `FinBoolAlg` of finite Boolean algebras. Its functor `fintypeToFinBoolAlgOp` sends a finite type $X$ to the power set of $X$, which is the finite case of $\operatorname{Clop}$. It defines `Profinite` as the category of the compact Hausdorff spaces that are totally disconnected, which are the Boolean spaces by @prop:stn-boolean-space. Mathlib also proves, as `Profinite.asLimit`, that each such space is the limit of its finite discrete quotients. This book found no form of @thm:stn-stone-space or @thm:stn-maps in Mathlib at commit fc4f59e577f [@mathlib2026].

Stone duality also works in the theory of automata. The regular languages over a finite alphabet form a Boolean algebra. Gehrke, Grigorieff and Pin recall that its Stone space is the space of the *profinite words*, an observation of Almeida and of Pippenger. Call a set of regular languages a lattice of languages when it is closed under finite unions and finite intersections. They showed that a set of regular languages is a lattice of languages exactly when a set of profinite equations $u \to v$ defines it. They also showed that the product of profinite words is dual to the residuation operations on regular languages [@gehrkegrigorieffpin2008, p. 1].

Chapter 4 drops complements. A bounded distributive lattice also has a space of prime filters, but that space needs an order as well as a topology. The result is Priestley duality, and @thm:mdi-prime-ideal takes the part of the ultrafilter lemma.

::: check chk:stn-next

1. Which theorem of this chapter says that the map $X \mapsto \operatorname{Clop} X$ loses no information about a Boolean space?
2. A Boolean algebra has $8$ elements. Which object of Mathlib's `Profinite` is its Stone space?
:::
