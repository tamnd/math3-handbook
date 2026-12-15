---
title: Summary
---

- A Peano system is a set with a start $z$ and an injective step $s$, such that $z$ is not a value of $s$ and the induction axiom holds (@def:peano-system). Each axiom is needed: dropping any one of them allows the systems of @ex:nq-not-peano.
- The recursion theorem (@thm:recursion-theorem) says that for each $a \in X$ and each $g \colon X \to X$ there is exactly one $f \colon \mathbb{N} \to X$ with $f(0) = a$ and $f(s(n)) = g(f(n))$. Its proof takes the smallest set of pairs that the two rules force, and shows that it is the graph of a function.
- Addition and multiplication on $\mathbb{N}$ come from the recursion theorem: $m + s(n) = s(m + n)$ and $m \cdot s(n) = mn + m$ (@eq:nq-add, @eq:nq-mul). Their rules, such as commutativity and cancellation, follow by induction (@prop:nat-add-comm, @prop:nq-add-cancel, @prop:nq-mul-rules). The order $m \leq n$, which means $n = m + k$, is a total order with no number between $m$ and $s(m)$ (@prop:nq-nat-order).
- The integers are the classes of pairs $(a, b)$ of natural numbers under $a + d = b + c$. The product $[(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)]$ is well defined (@prop:nq-int-mul), and $\mathbb{Z}$ is a commutative ring with no zero divisors and a total order (@prop:nq-int-rules). Minus times minus is plus by this definition.
- The rational numbers are the classes of pairs in $\mathbb{Z} \times \mathbb{Z}^{*}$ under $ad = bc$ (@def:rat-pair). The rules for fractions are well defined, and $\mathbb{Q}$ is an ordered field (@prop:rat-pair-field-ops). Each rational has exactly one pair in lowest terms (@prop:nq-lowest-terms), and its decimal expansion repeats, by the pigeonhole principle (@prop:nq-decimal-repeats).
- The set of the rationals with square less than 2 is bounded above. It has no greatest element, and its upper bounds have no least element, so it has no least upper bound in $\mathbb{Q}$ (@prop:rationals-gap). The map $N(b) = \frac{b^2 + 2}{2b}$ gives rational upper bounds that close in on $\sqrt2$.
- The real numbers must form a complete ordered field that contains $\mathbb{Q}$. N1 takes this as its axiom, and it can be built from $\mathbb{Q}$ by Dedekind cuts or by classes of Cauchy sequences. Each step of the chain $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ gains an operation or a property and loses another.
- In Lean, an inductive type with the constructors `zero` and `succ` is a Peano system, a recursive definition is a function by pattern matching, and a proof by induction is the tactic `induction`. Mathlib's `ℚ` stores each rational in lowest terms.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{N}$ | the set of the natural numbers 0, 1, 2, and so on | @sec:peano-axioms |
| $\mathbb{Z}$ | the set of the integers ..., -2, -1, 0, 1, 2, and so on | @sec:integer-pairs |
| $\mathbb{Z}^{*}$ | the set of the integers other than 0 | @sec:rationals |
| $\mathbb{Q}$ | the field of the rational numbers | @sec:rationals |
