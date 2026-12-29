---
title: Notes
---

## History

Hopf described his map from $S^3$ to $S^2$ in 1931, and he used the linking of its fibers to show that it is not homotopic to a constant map [@hopf1931]. The letter H in the name H-space stands for Hopf [@hatcher2002, Section 3.C]. According to the notes of [@hottbook2013, Chapter 8], Voevodsky constructed the long exact sequence of homotopy groups in type theory. The same notes say that Lumsdaine constructed the Hopf fibration, and that Brunerie proved that its total space is $S^3$, which gives $\pi_2(S^2)$. They also credit Hou with the theory of covering spaces and its formalization. Hou published a short account of covering spaces in type theory [@hou2015].

## Where it goes

Chapter 10 proves the theorem of Freudenthal. With @cor:hfib-sphere-groups it gives $\pi_3(S^2) \cong \mathbb{Z}$, and with @thm:hfib-hopf it shows that the map $\pi_1(S^1) \to \pi_2(S^2)$ of the suspension is an isomorphism. The long exact sequence of @thm:hfib-long-exact and the connected maps of @prop:hfib-connected-map are tools there as well.

Buchholtz, van Doorn and Rijke develop a theory of higher groups in which a group is the loop space of a pointed $0$-connected type [@buchholtzvandoornrijke2018]. In this view @thm:hfib-coverings says that a covering of such a type is a set with an action of its group, as in Volume A3. Buchholtz and Rijke show that the infinite real projective space is the type of types with two elements [@buchholtzrijke2017]. @exr:hfib-two-torsors computes the loop space of this type.

## Other books

[@hottbook2013, Section 8.4] gives fiber sequences and the long exact sequence, and its Section 8.5 gives H-spaces, the Hopf construction and the Hopf fibration. The book defines the fiber sequence by iterated fibers, as we do in @sec:hfib-fibres. Our proof of exactness goes through loop spaces of fibers (@lem:hfib-loops-fibre). [@hatcher2002, Section 4.2] treats the classical long exact sequence of a fibration and the Hopf bundle. Mimram and Oleon classify covering types and compute the coverings of lens spaces [@mimramoleon2026].
