---
title: Notes
---

## History

The story of the formula is told in [@achillesbonfiglioli2012]. Schur had a convergent series for the product in 1890, with terms found by a recursion. Campbell [@campbell1897], Baker [@baker1905] and Hausdorff (1906) showed, with more and more complete proofs, that $\log(e^x e^y)$ is a sum of brackets. The explicit series @eq:gexp-dynkin is due to Dynkin in 1947 [@dynkin1947b]. Goldberg found the coefficient of each word [@goldberg1956]. His result is @exr:gexp-goldberg.

Hilbert's fifth problem is from his lecture of 1900 [@hilbert1902b]. Von Neumann showed in 1929 that a closed group of matrices is a Lie group [@vonneumann1929], and in 1933 he solved the problem for compact groups [@vonneumann1933]. In 1952 Gleason [@gleason1952] and Montgomery and Zippin [@montgomeryzippin1952] solved it for all groups that are locally Euclidean. Gleason's paper is about groups without small subgroups. Yamabe completed the theorem for locally compact groups in 1953 [@yamabe1953].

The commutator argument of @exr:gexp-zassenhaus goes back to a paper of Zassenhaus on discrete groups of matrices [@zassenhaus1938].

## Where it goes

Chapter 3 uses the coordinates of this chapter to prove that a closed subgroup is a Lie group. Chapter 4 turns a homomorphism of Lie algebras into a homomorphism of groups, and there @cor:gexp-local-group is the local part. Chapter 6 uses @thm:gexp-continuous-smooth for representations. Chapter 11 uses @prop:gexp-nilpotent for groups whose exponential map is a diffeomorphism.

## Other books

[@hall2015, Chapter 5] proves the formula for matrix groups, first in the form of the integral. [@duistermaatkolk2000, Chapter 1] treats the derivative of $\exp$ and the product in logarithmic coordinates for all Lie groups. [@knapp2023, Appendix B] uses it on the way to Lie's third theorem. [@tao2014, Chapters 2 to 6] is the source for Section 2.7, with a complete proof of the theorem of Gleason and Yamabe. In Mathlib [@mathlib2026] the exponential of a normed algebra is `NormedSpace.exp`, and `NormedSpace.exp_add_of_commute` is @lem:gexp-commuting for such algebras.
