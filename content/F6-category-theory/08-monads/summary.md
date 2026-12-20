---
title: Summary
---

- The list, maybe, power set and action monads on $\mathsf{Set}$ each have a unit $\eta$ and a multiplication $\mu$ that satisfy a unit law and an associative law (@sec:mnd-examples, @def:mnd-monad). A comonad is the dual.
- A monad on a poset is a closure operator, so the Kuratowski closure of a space is a monad (@prop:mnd-closure-operator). Each adjunction $F \dashv G$ gives the monad $G F$ and the comonad $F G$ (@thm:mnd-from-adjunction).
- An algebra for $T$ is a map $a \colon T(X) \to X$ with $a \circ \eta = 1$ and $a \circ \mu = a \circ T(a)$ (@def:mnd-algebra). The list algebras are the monoids (@thm:mnd-list-monoids), and the power set algebras are the complete lattices (@prop:mnd-power-set-algebras).
- The Kleisli category has the morphisms $X \to T(Y)$ (@def:mnd-kleisli). For the maybe monad it is the category of partial functions (@prop:mnd-maybe-partial), and for the power set monad it is the category of relations.
- Every monad comes from the Eilenberg-Moore adjunction and from the Kleisli adjunction (@thm:mnd-eilenberg-moore). Among the adjunctions with monad $T$, the Kleisli one is initial and the Eilenberg-Moore one is terminal, by the comparison functors (@thm:mnd-initial-terminal).
- A split coequalizer is preserved by every functor (@def:mnd-split-coequalizer). Beck's theorem: a right adjoint is monadic exactly when it creates the coequalizers of the pairs that it sends to split coequalizers (@thm:mnd-beck). Groups, commutative rings and modules are monadic over $\mathsf{Set}$ (@prop:mnd-grp-monadic), and spaces are not (@prop:mnd-top-not-monadic).
- The ultrafilters form a monad $\beta$ on $\mathsf{Set}$, with $\beta X = X$ for finite $X$. Its algebras are the compact Hausdorff spaces (@thm:mnd-manes).
- A program with effects is a Kleisli morphism, and bind is Kleisli composition (@sec:mnd-programs). The state monad comes from the exponential adjunction.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{C}_T$ | the Kleisli category of a monad $T$ on a category $\mathcal{C}$ | @sec:mnd-kleisli |
| $\mathcal{C}^T$ | the Eilenberg-Moore category of the algebras for a monad $T$ on a category $\mathcal{C}$ | @sec:mnd-kleisli |
