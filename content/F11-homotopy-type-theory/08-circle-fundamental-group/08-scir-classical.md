---
title: What is known
---

This chapter proved $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ from the rules of Chapter 1, the circle of Chapter 6 and the univalence axiom. This section compares the result with the theorem of topology and states what other work gives. We cite these results. No proof of the chapter uses them.

**Two proofs with one shape.** @thm:fgrp-circle of Volume G5 proves $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$ for the space $S^1$, and @prop:fgrp-circle-classes classifies the maps $S^1 \to S^1$ up to homotopy by their degree. The proof there lifts each loop to the real line along $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, and the degree is the distance that the lift moves. In this chapter the family $\mathrm{code}$ plays the part of the real line. Its total space is contractible by @prop:scir-cover-contractible, as $\mathbb{R}$ is. Transport in $\mathrm{code}$ plays the part of path lifting, and @thm:scir-self-maps with @cor:scir-classes plays the part of @prop:fgrp-circle-classes. The topological proof needs continuity, compactness and a grid of small squares. The proof here needs none of them, since each map of types preserves paths. In exchange it needs a universe and the univalence axiom to define $\mathrm{code}$.

**Bouquets and van Kampen.** @prop:svk-wedge of Volume G5 computes the fundamental group of a wedge of circles as a free group, as a case of @thm:svk-van-kampen. @thm:scir-bouquet does the same for $W_A$, for each type $A$ with decidable equality. Its proof uses one code family and no van Kampen theorem. Licata and Shulman report that Hou (Favonia), Kapulkin, Angiuli and Licata used the same method for a bouquet of $n$ circles [@licatashulman2013].

**The type and the space.** The two theorems are about different objects. As @sec:hits-known says, a model of spaces reads the circle type as the circle of topology [@lumsdaineshulman2020]. In such a model, with a univalent universe, @thm:scir-loops becomes a statement on the loop space of the topological circle. We state this reading and do not prove it. In the other direction, the theorem of topology does not give @thm:scir-loops. The type $S^1$ is not a space, and its rules also hold in models that are not built from spaces, such as the cubical model of [@coquandhubermortberg2018].

**The first proofs.** Shulman gave the first proof in type theory that the loops of the circle are the integers. Licata and Shulman cite it as a post of April 2011 on the blog homotopytypetheory.org, and they describe it as the proof through a contractible total space [@licatashulman2013]. That is the second proof of @thm:scir-loops. Licata found the encode-decode proof [@hottbook2013, Chapter 8, Notes], and the paper of Licata and Shulman formalizes it in Agda [@licatashulman2013]. They stress that the proof is also a program that converts a loop to its winding number and back.

**A circle without higher inductive types.** Bezem, Buchholtz, Grayson and Shulman show that the type of $\mathbb{Z}$-torsors has the dependent universal property of the circle [@bezemetal2021]. A $\mathbb{Z}$-torsor is a type with a free and transitive action of $\mathbb{Z}$ that is merely inhabited. Their construction uses univalence and propositional truncations, and no higher inductive type. @exr:scir-total-contractible is related: a pair $(X, e)$ has a contractible total space over $S^1$ exactly when it is merely equal to $(\mathbb{Z}, \mathrm{succ})$.

**The open problem.** For a set $A$ the type $\Omega \Sigma(A + \mathbf{1})$ is the free higher group on $A$ in the sense of Kraus and Altenkirch, and $\Sigma(A + \mathbf{1}) \simeq W_A$ by @exr:scir-bouquet-suspension. They prove that all its fundamental groups are trivial, and that it is a set when $A$ has decidable equality [@krausaltenkirch2018]. They ask whether it is a set for every set $A$. As of December 2026, the preprint [@warn2024], not refereed, gives a positive answer. It describes the path types of a pushout as a colimit of a sequence of approximations, and from this it proves that a pushout of sets is a $1$-type. We do not use the claim.

**What comes next.** Chapter 9 builds the Hopf fibration, whose fibers are circles, and gets $\pi_2(S^2) \simeq \mathbb{Z}$ from @thm:scir-loops. Chapter 10 proves the theorem of Freudenthal and $\pi_n(S^n) \simeq \mathbb{Z}$. Both chapters use the method of this chapter: a code family over a type, and a contractible total space or an encode and a decode map.

::: check chk:scir-classical

1. Which object of the proof of @thm:fgrp-circle matches the family $\mathrm{code}$?
2. Why does @thm:fgrp-circle not prove @thm:scir-loops?
3. Which result of this chapter would follow for every set $A$ from the claim of [@warn2024]?
:::
