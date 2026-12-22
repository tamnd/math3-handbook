---
title: Notes
---

## History

Laplace studied the attraction of spheroids in a memoir that appeared in 1785 [@laplace1785]. There he used an equation for the potential in spherical coordinates, and later he wrote it as $V_{xx} + V_{yy} + V_{zz} = 0$. Newton had found the attraction of shells a century earlier [@newton1687].

Gauss proved in 1840 that the mean of a potential over a sphere without masses inside is the value at the center. He concluded that a potential cannot have a maximum or a minimum in a space without masses [@gauss1840]. Harnack's book of 1887 on the logarithmic potential contains the inequality for positive functions and the principle for monotone sequences, in the plane [@harnack1887].

Eberhard Hopf found the strong maximum principle for equations with variable coefficients in 1927. In 1952 he published the lemma on the boundary point, in a paper of three pages [@hopf1952]. Olga Oleinik proved it independently in the same year. Weyl's paper of 1940 contains the lemma of @sec:plp-weyl [@weyl1940].

## Where it goes

Chapter 4 solves the Dirichlet problem, with the Poisson formula for balls and then with Perron's method for general sets. Chapter 5 proves mean values and a maximum principle for the heat equation. Chapter 7 finds the eigenfunctions of the Laplacian in a space of integrable functions, and @thm:plp-weyl shows that they are smooth. Chapter 8 finds solutions with the least energy.

## Other books

[@evans2010, Section 2.2] has the mean value property, the estimates and Harnack's inequality in the same order, and Section 6.4.2 has Hopf's lemma for general elliptic equations. [@john1982, Chapter 4] is short and uses the fundamental solution early. [@gilbargtrudinger2001, Chapters 2 and 3] is the standard reference for the maximum principle, Perron's method and Hopf's lemma.

Mathlib defines `InnerProductSpace.HarmonicOnNhd`. It has the mean value property in the plane as `HarmonicOnNhd.circleAverage_eq`, and Liouville's theorem in the plane as `InnerProductSpace.bounded_harmonic_on_complex_plane_is_constant` [@mathlib2026]. The mean value property in $\mathbb{R}^n$, the strong maximum principle for harmonic functions in $\mathbb{R}^n$ and Weyl's lemma are not in Mathlib.
