---
title: Notes
---

## History

The case of real quadratic fields is Pell's equation, and T1 tells its long history. Lenstra explains how the equation is solved for large numbers today [@lenstra2002]. In 1846 Dirichlet determined the units of the ring $\mathbb{Z}[\vartheta]$ for an algebraic integer $\vartheta$ [@dirichlet1846]. He had treated the cubic case before. His communication was a sketch, and his student Bachmann gave the details later. Elstrodt tells this story, and also a remark of Kummer: Dirichlet found the idea of the proof while he listened to the Easter music in the Sistine Chapel in Rome [@elstrodt2007]. Jacobi called the theorem one of the most important of number theory, but also one of the thorniest. Dirichlet used the box principle to produce the units. The way through a convex body rests on Minkowski's theorem [@minkowski1896], as in Chapter 5.

Kronecker's theorem on integers with all conjugates in the unit disc is from 1857 [@kronecker1857]. In this chapter it gives the kernel of the logarithms, and the quotient $u/\bar u$ in a CM field.

The bound of @lem:unth-artin is from lectures of Emil Artin in 1956 and 1957 [@artin1959, pages 169-170].

Remak asked for which fields the regulator controls the discriminant [@remak1952]. He found that exactly the CM fields must be excluded. His paper was submitted in 1938 and printed in 1952, after his death.

The equation $x + y = 1$ in units goes back to Siegel [@siegel1921a] and, for finitely many primes in $\mathbb{Q}$, to Mahler [@mahler1933]. Parry's theorem of 1950 contains the case of $S$-units of a number field [@parry1950]. Evertse and Győry describe the later history, up to finitely generated domains and bounds that can be computed [@evertsegyory2013].

## Where it goes

Chapter 8 returns to real quadratic fields. There the fundamental unit is one turn around a cycle of reduced forms. Chapter 9 describes many units of $\mathbb{Q}(\zeta_p)$ and uses that each unit is a root of unity times a real one. In Chapter 10 the regulator stands beside the class number in the formula for the residue of the zeta function of $K$. For descent on elliptic curves, T4 needs two facts of this volume: the class group is finite, and the $S$-units form a finitely generated group.

In Mathlib [@mathlib2026] the logarithmic embedding of the units is `NumberField.Units.logEmbedding`. It leaves out one embedding, so its values fill a space $\mathbb{R}^r$ and not a hyperplane. The unit lattice is `NumberField.Units.unitLattice`, and `NumberField.Units.unitLattice_rank` is its rank. The form $u = \zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ is `NumberField.Units.exist_unique_eq_mul_prod`, and the regulator is `NumberField.Units.regulator`. For CM fields the index is $1$ or $2$ by `NumberField.IsCMField.indexRealUnits_eq_one_or_two`.

## Other books

[@marcus2018] and [@stewarttall2015] prove the unit theorem at a similar level, with many exercises. [@neukirch1999, Chapter I] gives a proof in which the class group and the units appear together. [@cohen1993] explains how both are computed for fields of higher degree.
