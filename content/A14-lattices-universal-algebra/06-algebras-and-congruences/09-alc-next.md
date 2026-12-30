---
title: Where congruences go
---

This section states results and links without proofs.

Chapter 7 asks which classes of algebras a set of identities defines. It builds free algebras and proves Birkhoff's theorem on classes closed under homomorphic images, subalgebras and products. Subdirect products and @thm:alc-birkhoff-subdirect are among its tools.

Hobby and McKenzie developed tame congruence theory, a structure theory of finite algebras [@kiss1997, Section 2]. It sorts the local structure of a finite simple algebra into five types [@kiss1997, p. 3]. Commutator theory defines a commutator of two congruences, on the model of the commutator of two normal subgroups. Smith created it for varieties with permuting congruences in 1976. Hagemann and Herrmann extended it to congruence modular varieties in 1979. Freese and McKenzie gave another definition in 1987 [@burrissankappanavar1981, Recent Developments and Open Problems, Section 1, p. 249].

Kearnes and Kiss study which lattice identities hold in all congruence lattices of a variety. They prove this. A variety satisfies a nontrivial congruence identity exactly when it satisfies an idempotent Mal'cev condition that fails in the variety of semilattices [@kearneskiss2013, Abstract].

The finite lattice representation problem of @rem:alc-flrp remains open in the refereed literature, as far as this book found on 2026-12-29. DeMeo surveys the reduction of the problem to finite groups [@demeo2012, Section 1.3, pp. 8-9]. Volume A15 treats finite groups, and Volume D13 also records the status of the problem.

At commit fc4f59e577f, Mathlib has `Con` for a type with a multiplication, with `Con.ker`, `Con.quotientKerEquivRange` and `Con.correspondence`. For a general structure it has the setoid class `FirstOrder.Language.Prestructure` and the quotient `FirstOrder.Language.quotientStructure`. On 2026-12-29 this book found no lattice of congruences and no isomorphism theorem for a general structure in Mathlib [@mathlib2026].

::: check chk:alc-next

1. Which Mathlib object gives the quotient of a general structure by a congruence?
2. What does @thm:alc-palfy-pudlak let one study in place of finite algebras?
:::
