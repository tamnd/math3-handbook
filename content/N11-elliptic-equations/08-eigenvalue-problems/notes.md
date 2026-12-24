---
title: Notes
---

## History

Rayleigh knew in 1877 that the lowest tone is a minimum, and that more mass or less stiffness lowers it [@rayleigh1877]. He also guessed that the disc has the lowest tone among all membranes with the same area. Courant gave the min-max formula for all eigenvalues in 1920 [@courant1920]. In a paper of four pages from 1923 he proved @thm:eei-courant [@courant1923]. The book with Hilbert made both results known [@couranthilbert1962]. Faber and Krahn proved Rayleigh's guess independently of each other [@faber1923; @krahn1925].

Perron found the positive eigenvector of a matrix with positive entries in 1907 [@perron1907]. Krein and Rutman extended his theorem in 1948 to compact operators that preserve a cone in a Banach space [@kreinrutman1948]. The proof of part 1 of @thm:eei-principal follows this idea with Schauder's fixed point theorem. Berestycki, Nirenberg and Varadhan took @eq:eei-min-max as the definition in 1994. In this way they reached bounded domains with an arbitrary boundary [@berestycki1994].

Pohozaev published his identity in 1965 [@pohozaev1965]. Allen and Cahn used @eq:eei-allen-cahn in 1979 for layers in alloys [@allencahn1979]. De Giorgi's question comes from the same time [@degiorgi1979]. Behind it stands a geometric fact: the layers of the scaled equation converge to minimal surfaces, and a minimal graph over all of $\mathbb{R}^{n-1}$ is a hyperplane for $n \le 8$. The proof in @sec:eei-stable is close to that of Ghoussoub and Gui [@ghoussoubgui1998]. For $4 \le n \le 8$ we know of no refereed proof without an additional condition as of December 2026. A preprint of OpenAI, dated September 26, 2026, claims a proof for $n = 8$ [@openai2026ad]. This would include the smaller $n$: a solution in $\mathbb{R}^n$ is also a solution in $\mathbb{R}^8$ that does not depend on the added variables. It still increases in the same direction, and if its level sets are hyperplanes in $\mathbb{R}^8$, then they are hyperplanes in $\mathbb{R}^n$ too. This chapter does not use the preprint.

## Where it goes

Chapter 9 drops the smooth coefficients. It shows that the eigenfunctions of @thm:eei-spectrum are Hölder continuous for every bounded matrix $A$. Chapter 12 looks at systems, where the maximum principle fails, and the comparisons of @sec:eei-principal fail with it.

N12 studies operators with a continuous spectrum, and Weyl's law with its second term. N20 proves the inequality of Faber and Krahn with rearrangements. The case $p = 2^*$ has a long story of its own, because it is the equation for a metric with constant curvature.

## Other books

[@evans2010, Sections 6.5, 8.4 and 9.4] has the eigenvalues of symmetric operators, the principal eigenvalue, constrained minima and Pohozaev's identity. [@gilbargtrudinger2001, Section 8.12] treats symmetric operators with bounded coefficients. [@couranthilbert1962] is still a good source for examples and for nodal lines.

Mathlib has the spectral theorem for compact self-adjoint operators [@mathlib2026]. At the time of writing we found no eigenvalues of the Laplacian on an open set there, and no theorem of Perron for positive matrices. The case of a $2 \times 2$ matrix is short, and @exr:eei-lean-perron asks for it.
