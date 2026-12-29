---
title: The univalence axiom and function extensionality
---

This chapter adds the one axiom of the volume. The univalence axiom says that paths between two types of a universe correspond to equivalences between them. It answers the question of Chapter 1: the type $\mathbf{2} = \mathbf{2}$ has one element for each matching of $\mathbf{2}$ with itself. From the axiom we derive an induction principle for equivalences and function extensionality. With these two tools we prove that being an equivalence is a property of a map, that maps out of the type formers and into pullbacks have their universal properties, that families over a type are the same as maps into it, and that structures move along equivalences. @fig:uafe-two-loops shows the two loops of the universe at $\mathbf{2}$.

::: figure fig:uafe-two-loops {fig=f11-uafe-two-loops width=0.8}
The universe $\mathcal{U}_0$ near the point $\mathbf{2}$, with two loops at it. The loop $\mathrm{refl}_{\mathbf{2}}$ keeps each element of $\mathbf{2}$ in its place. The loop $\mathrm{ua}(\mathrm{exch})$ comes from the exchange, and transport along it sends $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ and $1_{\mathbf{2}}$ to $0_{\mathbf{2}}$, up to a path. The two loops are not equal.
:::

## Goals

After this chapter you can:

- state the univalence axiom for each universe, compute transport along $\mathrm{ua}(e)$ up to a path, and prove that the universe has a loop that is not $\mathrm{refl}$;
- prove a statement about all equivalences out of a type from its case at the identity, by equivalence induction;
- prove function extensionality from univalence, and say for each step which results it uses and which universe it needs;
- prove that the three kinds of data for an equivalence each have at most one element up to paths, and turn pointwise inverses into equivalences of function types;
- move between a family over a type and a map into it, and carry a structure such as a binary operation along an equivalence.

## Prerequisites

You need Chapter 3 in full: contractible types, retracts and singletons (@prop:eqvt-singleton, @prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible), fibers (@def:eqvt-fibre, @prop:eqvt-fibre-projection, @prop:eqvt-total-fibres), the three kinds of data for an equivalence (@lem:eqvt-biinv-inverse, @thm:eqvt-adjointify, @thm:eqvt-contractible-fibres), the rules of @sec:eqvt-calculus, the fundamental theorem of identity types (@thm:eqvt-fundamental-identity) and pullbacks (@def:eqvt-pullback). From Chapter 2 you need [[homotopy-of-functions|homotopies]] (@def:pths-homotopy), transport (@prop:pths-transport-laws, @prop:pths-transport-functions), paths in Σ-types (@thm:pths-sigma-paths) and [[loop-space-of-type|loop spaces]] (@def:pths-loops). From Chapter 1 you need cumulative universes (@sec:mltt-universes), the list of what the volume assumes (@sec:mltt-axioms) and the [[type-theoretic-choice|choice map]] (@thm:mltt-choice-map). From F7 you need the [[univalence-axiom]] (@def:idty-univalence) and the statement of [[function-extensionality]] (@thm:idty-ua-funext). For the Lean exercise you need the equivalences of Lean from F7 (@thm:idty-not-lean).
