---
title: Notes
---

## History

Kleene classified predicates by the prefix of quantifiers in front of a recursive predicate in 1943, and proved that each level is larger than the one below [@kleene1943]. Mostowski found it independently [@mostowski1947]. Turing introduced oracle machines in 1939 [@turing1939]. Post defined the degrees and the jump in 1948 and stated their link to Kleene's classes [@post1948]. Shoenfield proved the limit lemma relative to an oracle in 1959 [@shoenfield1959]. Putnam and Gold studied guesses that change their mind finitely often in 1965, under the names trial and error predicates and limiting recursion [@putnam1965; @gold1965]. Kleene's ordinal notations date from 1938 [@kleene1938]; in 1955 he showed that the hyperarithmetical sets are the $\Delta^1_1$ sets [@kleene1955].

## Where it goes

Chapter 11 studies the Turing degrees inside $\Sigma_1$ and Post's problem. Chapter 12 meets a $\Pi_1$ set of incompressible strings. Chapter 13 turns a $\Sigma_1$ definition into one polynomial equation. F13 measures the strength of theories by computable ordinals.

## Other books

[@rogers1967] treats the hierarchy and the hyperarithmetical sets informally. [@soare2016] proves the completeness of $\mathrm{Cof}$ and develops the Turing degrees. [@mathlib2026] has oracle computability as `TuringReducible`, written `≤ᵀ`, with `TuringReducible.refl` and `TuringReducible.trans`, and the halting problem as `ComputablePred.halting_problem`.
