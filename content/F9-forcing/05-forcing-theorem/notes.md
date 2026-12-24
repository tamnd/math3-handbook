---
title: Notes
---

## History

In Cohen's first form of forcing the new sets were given by the terms of a special language, with quantifiers for each stage of a hierarchy like that of Gödel's constructible sets [@cohen1963; @cohen1966]. The forcing relation was defined in $M$ for this language. Dana Scott proposed the sign $\Vdash$ in 1963, and also the separate clause for negation: $p$ forces $\neg \varphi$ if no stronger condition forces $\varphi$. Solomon Feferman introduced the form in which a condition forces what is true in all its generic extensions, up to double negation [@kanamori2008]. This is the relation of @def:fnam-forces.

In September 1965 Robert Solovay told Scott of his idea to give each formula a value in a complete Boolean algebra. The two then developed Boolean-valued models, each on his own [@kanamori2008; @scott1967]. Here the special language was not needed, and the recursion went along the rank of the names. Petr Vopěnka had a similar approach in Prague. Joseph Shoenfield gave simple names for partial orders with generic filters in his lectures at Los Angeles in 1967 [@shoenfield1971]. The proofs in this chapter are of this kind.

## Where it goes

Chapter 6 adds many reals with $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. It counts nice names to find the continuum, and it uses the possible values of a name (@lem:fnam-decide) to show that cardinals stay cardinals. It also lets automorphisms of the poset act on names, and gets a model in which choice fails. In Chapter 7 the poset itself has a name, and forcing is repeated. Section 12.4 makes the Boolean values of Section 5.8 into a model whose elements are all names.

If $M$ is $L_\alpha$ for a countable $\alpha$ and $c \notin M$, then $M[c]$ has a set that is not constructible in $M[c]$, since it has the same ordinals as $M$. So the axiom of constructibility fails there.

## Other books

[@kunen2011, Sections IV.2 and IV.5] is the closest to this chapter. The relation $\Vdash^*$ there has other clauses for equality and membership, and it gives the same result. [@jech2003, Chapter 14] starts with Boolean-valued models and forces over $\mathbf{V}$. Timothy Chow explains the ideas for readers who know no set theory [@chow2009]. Justin Moore shows how to use forcing to prove theorems of ZFC [@moore2026].

Mathlib does not contain forcing or generic extensions of models of set theory. It has the types `PSet` and `ZFSet` for sets, and the solution of @exr:fnam-lean uses the second [@mathlib2026]. Jesse Han and Floris van Doorn proved in Lean 3 that the continuum hypothesis is independent of ZFC, with Boolean-valued models [@han2020].
