---
title: Notes
---

## History

Carathéodory defined the linear measure of a set in space in 1914, with the help of small covers [@caratheodory1914]. In 1918 Hausdorff extended the construction to exponents that are not whole numbers [@hausdorff1918].

The symmetrization has its name from Steiner. His paper of 1838 gives proofs for the isoperimetric problem, the question of the largest area for a given length [@steiner1838]. Bieberbach used the diameter in the place of the length: in 1915 he proved that among the plane sets with a given diameter the disc has the largest area [@bieberbach1915].

Vitali's covering lemma of 1908 is for Lebesgue measure [@vitali1908]. Besicovitch published his covering principle in two papers of 1945 and 1946, and the title of the papers names its purpose: the relative differentiation of additive functions [@besicovitch1945; @besicovitch1946]. Füredi and Loeb studied the best constant in his theorem [@furediloeb1994].

## Where it goes

Chapter 3 computes $\mathcal{H}^m$ of curved surfaces with an integral, and Chapter 4 uses densities to recognize sets that look like surfaces. Chapter 5 asks what follows if the density exists almost everywhere. The derivative of a set of finite perimeter in Chapter 6 is a vector Radon measure, and its polar form is the normal of the set. The compactness theorems of Chapters 6, 9 and 10 all begin with @thm:hcov-weak-compactness. Chapter 11 uses @prop:hcov-content-density.

N13 takes the covering theorem in another direction, to maximal functions for general measures.

## Other books

[@evansgariepy2015, Chapter 1] has the covering theorems, the derivatives of Radon measures and weak convergence, and [@evansgariepy2015, Chapter 2] has Hausdorff measure and the isodiametric inequality. [@mattila1995, Chapter 2] treats covering and differentiation, and [@mattila1995, Chapter 6] density theorems for Hausdorff measures. The standard reference is the book of Federer, with general measure theory in [@federer1969, Chapter 2]. The lectures [@simon1983a] go on to currents, varifolds and their regularity.

Mathlib contains Hausdorff measure, the covering theorem of Besicovitch and the derivative of measures that follows from it [@mathlib2026]. @exr:hcov-lean compares its Hausdorff measure with ours.
