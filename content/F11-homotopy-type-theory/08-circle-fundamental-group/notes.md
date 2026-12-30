---
title: Notes
---

## History

According to [@hottbook2013, Chapter 8, Notes], Shulman gave the homotopy-theoretic calculation of $\pi_1(S^1)$. Licata later found the encode-decode proof and the encode-decode method. The same notes say that the first proof followed a classical argument. A type-theoretic analysis of that proof led to the encode-decode method. In this chapter the first proof is the second proof of @thm:scir-loops, through the contractible total space of @prop:scir-cover-contractible. Licata and Shulman date it to a post of April 2011 on the blog homotopytypetheory.org [@licatashulman2013].

Licata and Shulman published the encode-decode proof with a formalization in Agda [@licatashulman2013]. Their paper also reports that Hou (Favonia), Kapulkin, Angiuli and Licata used the method for a bouquet of $n$ circles. This is the case $A \equiv \mathrm{Fin}(n)$ of @thm:scir-bouquet. Exercise 8.2 of [@hottbook2013] asks for a proof that $\Sigma A$ is a $1$-type for a set $A$ with decidable equality. It calls the case without decidable equality an open question. Wärn reports that Brunerie formalized the case with decidable equality in 2012 [@warn2024, Section 5]. Kraus and Altenkirch put this question in the frame of free higher groups [@krausaltenkirch2018].

The cubical type theory of Coquand, Huber and Mörtberg makes the rules of the circle compute by a judgement [@coquandhubermortberg2018]. Cubical Agda brings these rules to a proof assistant [@vezzosimortbergabel2021]. In such a system the winding number of a closed term can be computed by the machine. We did not run such a computation, so we do not report one.

## Where it goes

Chapter 9 builds the Hopf fibration over $S^2$ with fiber $S^1$. With the loops of the circle from this chapter it gives $\pi_2(S^2) \simeq \mathbb{Z}$. Chapter 10 proves the theorem of Freudenthal, and from it $\pi_n(S^n) \simeq \mathbb{Z}$ for $n \ge 1$. The encode-decode method of this chapter appears in both proofs, each time with a family of codes defined by univalence.

The bouquet of @sec:scir-bouquet links to Volume A3. The free group of @def:pres-free-group is the fundamental group of a bouquet on a type with decidable equality, by part 3 of @thm:scir-bouquet. In Volume G5 the same group appears as the fundamental group of a wedge of circles, by the theorem of van Kampen (@prop:svk-wedge).

## Other books

[@hottbook2013, Section 8.1] gives four views of $\pi_1(S^1)$: the classical proof, the universal cover in type theory, the encode-decode proof and the homotopy-theoretic proof. It ends with the universal cover as an identity system. Its Section 8.7 proves a van Kampen theorem in type theory, and its Section 8.9 states the encode-decode method in general. The arXiv draft of [@rijke2025] has a chapter on the universal cover of the circle. It works with descent data and with a universal property of the integers, and ends with the fundamental group of the circle. [@bezemetal2021] builds the circle as the type of $\mathbb{Z}$-torsors and computes its loops with no higher inductive types.
