---
title: Notes
---

## History

Jordan studied groups of linear substitutions over $\mathbb{F}_p$ in 1870 [@jordan1870]. Dickson's book of 1901 treats the classical groups over all finite fields, with their orders and their simple quotients [@dickson1901]. Witt proved in 1937 the theorem of Section 9.3 for quadratic forms, when the characteristic is not 2 [@witt1937]. Arf studied quadratic forms in characteristic 2 in 1941 [@arf1941], and his invariant separates the two types. Dieudonné studied the classical groups over arbitrary fields [@dieudonne1948], and Artin's book of 1957 treats symplectic and orthogonal geometry [@artin1957].

Chevalley's paper of 1955 gave one construction for all types [@chevalley1955c]. Steinberg published his twisted types in 1959 [@steinberg1959a]. Tits found ${}^3D_4$ and ${}^2E_6$ independently. The groups of Suzuki and Ree followed in 1960 and 1961. Tits proved in 1964 a general theorem on simplicity [@tits1964]. His theory of buildings is in [@tits1974].

We have not read all of these works. For this chapter we opened only the typed Yale version of the notes [@steinberg2016], and the table of orders in [@konig2009]. What we say about the other works rests on library records and on what other authors write about them.

## Where it goes

In Chapter 11 the table of @thm:liet-table is a large part of the list of all finite simple groups. T5 has the theory of forms over other fields, and A9 explains where the types $A_m$ to $G_2$ come from. A26 studies the characters of these groups, and G25 their buildings.

## Other books

[@grove2002] treats the classical groups at our level, and [@aschbacher2000, Chapter 7] the spaces with forms. [@wilson2009, Chapters 3 and 4] describes all families. [@malletesterman2011, Part III] derives the finite groups from algebraic groups, and [@kleidman1990] studies the maximal subgroups.

Mathlib defines `Matrix.symplecticGroup` and `Matrix.unitaryGroup` over general rings [@mathlib2026]. We did not find the orders for finite fields there, nor the theorems on simplicity.
