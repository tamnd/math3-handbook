---
title: Summary
---

- A functor that preserves limits need not have a left adjoint. The functor from $\mathsf{Ord}^{\mathrm{op}}$ to the category with one object and the forgetful functor of complete Boolean algebras fail for reasons of size (@sec:aft-question, @thm:aft-gaifman-hales).
- A complete category with a weakly initial set has an initial object, by a product and a joint equalizer (@thm:aft-initial). A small complete category is a preorder (@thm:aft-freyd-preorder).
- A left adjoint at $X$ is an initial object of the comma category $(X \downarrow G)$ (@lem:aft-comma-initial), which is complete when $G$ preserves limits (@lem:aft-comma-complete).
- The general adjoint functor theorem: a functor from a complete category has a left adjoint exactly when it preserves limits and satisfies the solution set condition (@thm:aft-general). For posets this is the formula of @alg:aft-poset.
- A bound on the size of generated objects gives the solution sets. This yields free groups, abelianizations and free modules (@prop:aft-free-group, @prop:aft-abelianization), and the Stone-Čech compactification through the bound $2^{2^{|D|}}$ on a Hausdorff space with a dense set $D$ (@prop:aft-stone-cech).
- A complete, well-powered category with a coseparating set has an initial object (@lem:aft-special-initial). The special adjoint functor theorem follows: a functor from such a category has a left adjoint exactly when it preserves limits (@thm:aft-special). The interval $[0, 1]$ is a coseparator of compact Hausdorff spaces, and groups have no coseparating set (@prop:aft-grp-no-coseparator).
- A functor to $\mathsf{Set}$ on a complete category is representable exactly when it preserves limits and has a solution set at one point (@thm:aft-representable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(X \downarrow G)$ | the comma category of the morphisms from $X$ to the values of a functor $G$ | @sec:aft-general |
| $\operatorname{Sub}(X)$ | the subobjects of an object $X$ | @sec:aft-special |
