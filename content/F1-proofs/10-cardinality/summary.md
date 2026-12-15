---
title: Summary
---

- Two sets are equinumerous, $A \approx B$, when there is a bijection between them (@def:equinumerous). The relation $\approx$ is reflexive, symmetric and transitive (@prop:card-equinumerous-equivalence). An infinite set can be equinumerous to a proper subset of itself, as $\mathbb{N}$ is to the even numbers and as the hotel of the opening is to its rooms after a move.
- A set is finite when it is equinumerous to some $\{1, \dots, n\}$ (@def:finite-set). There is no injection from $\{1, \dots, n + 1\}$ to $\{1, \dots, n\}$ (@thm:no-injection-succ), so the number of elements $\lvert A \rvert$ is well defined, and the pigeonhole principle holds (@cor:card-pigeonhole). A finite set is not equinumerous to a proper subset, and a set into which $\mathbb{N}$ injects is infinite.
- A set is countable when it is finite or equinumerous to $\mathbb{N}$ (@def:countable). For a nonempty set, this holds exactly when there is an injection into $\mathbb{N}$, and exactly when there is a surjection from $\mathbb{N}$ (@prop:countable-iff-injection). Subsets and images of countable sets are countable.
- The Cantor pairing $\pi(m, n) = T(m + n) + n$ is a bijection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$ (@prop:card-pairing), and @alg:pairing computes it and its inverse. The sets $\mathbb{Z}$ and $\mathbb{Q}$ are countable (@thm:rationals-countable), and the Calkin-Wilf tree lists the positive rationals with no repeats (@prop:card-calkin-wilf).
- Finite products, countable unions and the finite lists of a countable set are countable (@prop:card-product-countable, @prop:card-countable-union, @prop:card-finite-sequences). The proof for countable unions uses countable choice.
- A set is uncountable when it is not countable (@def:uncountable). The diagonal argument proves that the set $\{0, 1\}^{\mathbb{N}}$ of the sequences of 0s and 1s is uncountable (@thm:cantor-diagonal). With the indicator $\chi_S$, so is $\mathcal{P}(\mathbb{N})$, and so is $\mathbb{R}$.
- No function $A \to \mathcal{P}(A)$ is surjective (@thm:cantor-power-set), so $A \prec \mathcal{P}(A)$ for each set $A$ (@cor:card-power-larger), and there is no largest size. The proof is Russell's paradox turned into a theorem.
- If $A \preceq B$ and $B \preceq A$, then $A \approx B$ (@thm:schroeder-bernstein). Injections in both directions are often easier to find than a bijection. For example $[0, 1] \approx (0, 1)$ and $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$.
- The size of $\mathbb{N}$ is $\aleph_0$. The continuum hypothesis, that no set lies strictly in size between $\mathbb{N}$ and $\mathbb{R}$, can be neither proved nor refuted from the usual axioms of sets. The axiom of choice makes any two sets comparable.
- In Lean a bijection is an equivalence `α ≃ β`, a function with its inverse. Mathlib has `Countable`, `Nat.pair`, `Function.cantor_surjective` and `Function.Embedding.schroeder_bernstein`, and the diagonal argument and Cantor's theorem take a few lines each.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \approx B$ | $A$ is equinumerous to $B$: there is a bijection from $A$ to $B$ | @sec:same-size |
| $\lvert A \rvert$ | the number of elements of a finite set $A$ | @sec:finite-sets |
| $\chi_S$ | the indicator function of a subset $S$, with the value 1 on $S$ and 0 off $S$ | @sec:diagonal-argument |
| $A \preceq B$ | $A$ is at most as large as $B$: there is an injection from $A$ to $B$ | @sec:cantor-theorem |
| $A \prec B$ | $A$ is smaller than $B$: $A \preceq B$ and $A$ is not equinumerous to $B$ | @sec:cantor-theorem |
| $\aleph_0$ | aleph zero, the size of $\mathbb{N}$ and of each countably infinite set | @sec:continuum-choice |
