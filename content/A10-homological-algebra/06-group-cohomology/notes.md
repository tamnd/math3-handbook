---
title: Notes
---

## History

The low degrees are older than the definition. Hilbert's report on algebraic number fields has Theorem 90 for cyclic extensions [@hilbert1897]. Factor sets appear in the work of Schur on projective representations [@schur1904], and Schreier gave the first systematic treatment of extensions with a given kernel, which need not be abelian [@schreier1926]. Brauer used factor sets to describe central simple algebras [@brauer1929]. Baer saw that the classes of extensions with abelian kernel can be added, without a choice of factor sets [@baer1934].

The higher degrees came from topology. Hopf showed that the fundamental group of a space determines the quotient of its second homology group by the classes of maps from a sphere, and he gave a formula for this quotient [@hopf1942a]. The search for a similar statement in all degrees led to the homology of a group. Eilenberg and Mac Lane announced the definition in 1943, and Freudenthal, Hopf and Eckmann had it independently at about the same time. The first paper of a series by Eilenberg and Mac Lane [@eilenbergmaclane1947] treats the general theory. Hochschild gave Galois cohomology its name in 1950. Shapiro's lemma was first printed in a paper of Hochschild and Nakayama in 1952. Lang and Tate wrote about profinite groups and continuous cochains in 1958. We follow [@weibel1999] for this history.

## Where it goes

Chapter 7 repeats the program for Lie algebras and for associative algebras. There the first group also consists of derivations modulo inner ones, and the second group of extensions. Chapter 10 has the spectral sequence of Hochschild and Serre, which compares a group with a normal subgroup and its quotient. In low degrees it completes the restriction maps of @sec:grco-subgroups to an exact sequence. A8 (Representations of Finite Groups) meets $H^2(G, \mathbb{C}^\times)$ in the projective representations of $G$. The planned volume T6 (Class Field Theory) proves the two results on $\operatorname{Br}(\mathbb{Q}_p)$ and $\operatorname{Br}(\mathbb{Q})$ that @sec:grco-brauer states.

Mathlib [@mathlib2026] has `groupCohomology` and the bar resolution `Rep.barComplex`. The groups of a cyclic group are `Rep.FiniteCyclicGroup.groupCohomologyIsoEven` and `groupCohomologyIsoOdd`, and Shapiro's lemma is `groupCohomology.coindIso`. Theorem 90 is `groupCohomology.isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units`, and the documentation calls it Noether's generalization. Extensions are the structure `GroupExtension`, with `GroupExtension.Splitting` for the complements. The Brauer group is defined as `BrauerGroup`.

## Other books

[@brown1982] is a book on the cohomology of groups for readers who know some topology, and its groups are often infinite. [@serre1979] treats finite groups, Galois cohomology and the Brauer group on the way to local class field theory. [@neukirchschmidtwingberg2008] works with profinite groups from the start.
