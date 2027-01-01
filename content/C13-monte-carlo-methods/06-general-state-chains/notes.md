---
title: Notes
---

## History

Roberts and Rosenthal trace the common part of all the transition laws back to W. Doeblin in 1938 [@robertsrosenthal2004, Section 3.3]. The paper of 1938 treats finite state spaces; Meyn and Tweedie trace the idea of small sets to his paper of 1940 on general spaces [@meyntweedie1993, Section 5.6]. N. Jain and B. Jamison proved in 1967 that every φ-irreducible chain on a countably generated space has small sets [@jainjamison1967]. E. Nummelin [@nummelin1978] and K. B. Athreya and P. Ney [@athreyaney1978] gave the splitting of Section 6.4 in 1978 [@meyntweedie1993, Section 5.6]. For Harris recurrence and the convergence from every start, Roberts and Rosenthal refer to the lecture notes of S. Orey of 1971 [@robertsrosenthal2004, Section 3.2]. The book of Meyn and Tweedie of 1993 [@meyntweedie1993] gathers the theory.

## Where it goes

Chapter 7 builds the Metropolis and Gibbs kernels on general spaces. It shows that they leave the target invariant and, under conditions, that they are irreducible, so that this chapter applies to them. Chapter 8 replaces Doeblin's condition by a drift condition and a minorization on a level set of the drift function. It obtains geometric rates and central limit theorems for chains that, like AR(1), do not satisfy Doeblin's condition. The volume N16 on ergodic theory treats Birkhoff's theorem for stationary processes, which this chapter mentions in Section 6.7.

## Other books

[@meyntweedie1993] is the full theory: small sets in Chapter 5, the ergodic theorems in Chapter 13, and drift conditions. [@douc2018] is a modern textbook of the same theory. [@robertsrosenthal2004] is a survey for Monte Carlo methods with coupling proofs.

On 2026-12-31, Mathlib has invariant and reversible kernels as `ProbabilityTheory.Kernel.Invariant` and `ProbabilityTheory.Kernel.IsReversible`, the step `ProbabilityTheory.Kernel.IsReversible.invariant`, and irreducible kernels as `ProbabilityTheory.Kernel.IsIrreducible` [@mathlib2026]. Small sets, the split chain and the theorems of this chapter are not in Mathlib on that date.
