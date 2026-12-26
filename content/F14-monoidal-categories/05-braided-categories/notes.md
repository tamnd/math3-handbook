---
title: Notes
---

## History

In 1897 Moore gave a presentation of $S_n$ by $n - 1$ generators [@moore1897]. Artin defined braids in 1925, by threads between two parallel lines, and found the generators and relations of $B_n$ [@artin1925]. He returned to them in 1947 [@artin1947]. Yang met the equation @eq:brcr-yang-baxter in 1967 for particles on a line [@yang1967], and Baxter met it in 1972 for a model on a lattice [@baxter1972]. Symmetric monoidal categories are older than braided ones. Mac Lane treated coherence for them in 1963 [@maclane1963natural]. Joyal and Street introduced braided categories and connected them with the braid groups [@joyalstreet1993]. The center is due to Drinfeld, who did not publish it. It appears in a paper of Joyal and Street of 1991 [@joyalstreet1991c].

## Where it goes

Section 6.7 uses duals to build representations of the braid group. In Section 9.7 a braiding on the modules of a Hopf algebra comes from one element, an R-matrix. The braid group is also the fundamental group of a space of $n$ points in the plane (@prop:covr-braids).

## Mathlib

Mathlib [@mathlib2026] has the classes `BraidedCategory`, `SymmetricCategory` and `Functor.Braided`, and @thm:brcr-yang-baxter is `BraidedCategory.yang_baxter`. It also has `HalfBraiding`, `Center`, `CommMon` and `MarkovCategory`. A search for the braid group, for its category and for Fox's theorem found nothing.

## Other books

Chapter 1 of [@kasselturaev2008] treats braids in space. Chapter 8 of [@etingof2015] treats braided categories and the center. Fritz [@fritz2020] builds a part of probability theory in Markov categories.
