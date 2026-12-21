---
title: Notes
---

## History

Hartmanis and Stearns proved the time hierarchy theorem in 1965 [@hartmanis1965]. In the same year Cobham proposed the class of polynomial time [@cobham1965], and Edmonds called polynomial algorithms good [@edmonds1965]. Cook proved in 1971 that satisfiability is complete [@cook1971], Karp reduced it to many combinatorial problems in 1972 [@karp1972], and Levin found the theorem independently [@levin1973]. Fischer and Rabin proved their bound for Presburger arithmetic in 1974 [@fischer1974], and Baker, Gill and Solovay found the oracles of @thm:pnp-baker-gill-solovay in 1975 [@baker1975].

## Where it goes

This is the last chapter of the volume. D12, Chapters 11 and 12, use P and NP as tools for algorithms. D14 proves the time hierarchy theorem and treats space, randomness and the polynomial hierarchy, the bounded form of the arithmetical hierarchy of Chapter 10.

## Other books

[@sipser2013, Chapters 7 and 9] proves the Cook-Levin theorem with a tableau. [@arora2009, Chapters 1 to 3] treats simulations, hierarchies and relativization at a higher level. [@mathlib2026] has machines with several stacks in the namespace `Turing`, the structure `Turing.FinTM2`, the predicate `Turing.TM2OutputsInTime` for a run within a time bound, and `Turing.TM2ComputableInPolyTime` for polynomial time, in the module `Mathlib.Computability.TuringMachine.Computable` (@exr:pnp-lean).
