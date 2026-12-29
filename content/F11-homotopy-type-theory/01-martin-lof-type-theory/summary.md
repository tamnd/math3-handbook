---
title: Summary
---

- The type theory has two equalities. A judgement $a \equiv b : A$ is checked by computation and needs no proof. An identity type $a =_A b$ is a type, and its elements are proofs that may differ (@fig:mltt-swap, @fig:mltt-judgements).
- Each type of this chapter has constructors, an eliminator and judgmental computation rules (@def:mltt-computation-rule). The Π-types have β and η as judgements (@eq:mltt-beta-eta). The Σ-types have the projections, and their η-rule holds only up to a path (@prop:mltt-sigma-eta, @fig:mltt-sigma).
- $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$ and $A + B$ give the finite types $\mathrm{Fin}(n)$ by recursion on $n$ (@def:mltt-finite-types). Addition on $\mathbb{N}$ gives $n + 0 \equiv n$, but $0 + n = n$ needs a proof by induction (@ex:mltt-two-plus-two, @ex:mltt-zero-plus).
- The integers have three constructors, so that each integer has exactly one normal form. Successor and predecessor are inverse up to a path (@def:mltt-integers, @prop:mltt-int-successor, @fig:mltt-integers).
- The universes $\mathcal{U}_0 : \mathcal{U}_1 : \cdots$ are cumulative and closed under the type formers, and no universe contains itself (@fig:mltt-universes). A family into a universe gives a function $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$ (@prop:mltt-true-false).
- Path induction J builds a function on all triples $(x, y, p)$ from its value at $(x, x, \mathrm{refl}_x)$ (@eq:mltt-j-rule, @fig:mltt-j). Based path induction fixes one end, and follows from J with no larger universe (@thm:mltt-based-induction, @fig:mltt-based).
- A path induction for "each loop $q : x = x$ is $\mathrm{refl}_x$" fails, because the motive $p = \mathrm{refl}_x$ for $p : x = y$ is not a type. Axiom K is not a rule of this volume.
- The table of @sec:mltt-axioms fixes the type theory of the volume once. It gives the rules, the one axiom of univalence, the schemes of higher inductive types, and what is never assumed. A proof that uses no axiom computes.
- Propositions are types: $\neg A$ is $A \to \mathbf{0}$, and "there is" is a Σ-type that keeps its witness. Type-theoretic choice (@thm:mltt-choice-map) and $\neg\neg(A + \neg A)$ (@prop:mltt-double-negation) need no axiom.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \equiv b$ | $a$ and $b$ are judgmentally equal: they compute to the same term | @sec:mltt-judgements |
| $\mathcal{U}$, $\mathcal{U}_i$ | a universe, the universe at the level $i$ | @sec:mltt-universes |
| $\prod_{x : A} B(x)$, $\Pi(x : A)\, B(x)$ | the type of dependent functions with $f(x) : B(x)$ for each $x : A$ | @sec:mltt-pi-sigma |
| $\sum_{x : A} B(x)$, $\Sigma(x : A)\, B(x)$ | the type of dependent pairs $(a, b)$ with $a : A$ and $b : B(a)$ | @sec:mltt-pi-sigma |
| $\mathrm{pr}_1$, $\mathrm{pr}_2$ | the first and the second projection of a Σ-type | @sec:mltt-pi-sigma |
| $\mathrm{ind}_T$ | the eliminator of the type $T$ | @sec:mltt-pi-sigma |
| $\mathbf{0}$ | the empty type, with no constructor | @sec:mltt-data |
| $\mathbf{1}$, $\star$ | the unit type and its one constructor | @sec:mltt-data |
| $\mathbf{2}$, $0_{\mathbf{2}}$, $1_{\mathbf{2}}$ | the type of booleans and its two constructors | @sec:mltt-data |
| $A + B$, $\mathrm{inl}$, $\mathrm{inr}$ | the sum of $A$ and $B$ and its two constructors | @sec:mltt-data |
| $\mathrm{Fin}$ | the finite type $\mathrm{Fin}(n)$ with $n$ elements, by recursion on $n$ | @sec:mltt-data |
| $\mathbb{N}$, $\mathrm{succ}$ | the type of the natural numbers, with the constructors $0$ and $\mathrm{succ}$ | @sec:mltt-data |
| $\mathbb{Z}$, $\mathrm{zero}$, $\mathrm{pos}$, $\mathrm{neg}$ | the integers, with $\mathrm{pos}(n)$ for $n + 1$ and $\mathrm{neg}(n)$ for $-(n + 1)$ | @sec:mltt-data |
| $=_A$, $=$ | the identity type, as in $x =_A y$ or $x = y$, whose elements are paths | @sec:mltt-identity |
| $\mathrm{refl}_a$ | the constant path at $a$, an element of $a = a$ | @sec:mltt-identity |
| $\mathrm{J}_C$ | path induction with the motive $C$ | @sec:mltt-identity |
| $\neg A$ | the negation $A \to \mathbf{0}$ of $A$ | @sec:mltt-logic |
