---
title: Notes
---

## History

Trygve Nagell proved in 1935 that a rational point of finite order on $y^2 = x^3 + ax + b$, with integer $a$ and $b$, has integer coordinates. He also proved that $y = 0$ or $y^2$ divides $4a^3 + 27b^2$ [@nagell1935]. Élisabeth Lutz proved the same theorem in 1937 by working over the $p$-adic numbers [@lutz1937]. Her filtration by the size of the denominators is @thm:tors-filtration, and @exr:tors-lutz follows her route.

Carl Ludwig Siegel proved in 1929 that a curve of genus at least 1 has only finitely many integer points [@siegel1929]. His proof gives no bound on their size. The integer points of $y^2 = x^3 + 17$ are a classical test case for methods that find all integer points.

Daniel Kubert wrote down, from the Tate normal form, families of curves for each of the fifteen groups of @thm:tors-mazur [@kubert1976]. Barry Mazur proved in 1977 that no other group occurs [@mazur1977]. His proof studies the rational points of the modular curves $X_1(N)$, which parametrize curves with a point of order $N$.

## Where it goes

Chapter 4 proves Mordell's theorem that $E(\mathbb{Q})$ is finitely generated, so $E(\mathbb{Q}) \cong E(\mathbb{Q})_{\mathrm{tors}} \times \mathbb{Z}^r$, and this chapter computes the first factor. The heights of Chapter 4 make precise why the denominators of $nP$ grow, as in @fig:tors-filtration.

Chapter 6 proves Hasse's bound $|\#\tilde{E}(\mathbb{F}_p) - p - 1| \leq 2\sqrt{p}$ for the groups used in @sec:tors-reduction. Chapter 8 shows that every curve over $\mathbb{C}$ comes from a lattice, which completes the count $\#E[n] = n^2$ of @sec:tors-division. Chapter 9 puts the Weil pairing on $E[n]$ and studies the Galois action on it.

## Other books

[@silvermantate2015, Chapter 2] proves the Nagell-Lutz theorem by the same filtration and gives many examples. [@silverman2009, Chapter VII] treats reduction over local fields and the filtration $E_0 \supseteq E_1$, and [@silverman2009, Section VIII.7] states Mazur's theorem and the long form of Nagell-Lutz. [@silverman2009, Chapter IX] proves Siegel's theorem.

In Mathlib [@mathlib2026], the division polynomials are `WeierstrassCurve.ψ`, `WeierstrassCurve.φ` and `WeierstrassCurve.ψ₂`, and the cubic of @prop:tors-order-two is `WeierstrassCurve.twoTorsionPolynomial`. Minimal equations and good reduction are the classes `WeierstrassCurve.IsMinimal` and `WeierstrassCurve.HasGoodReduction`. The Nagell-Lutz theorem and Mazur's theorem are not yet in Mathlib.

## Links

A3, Chapter 8 defines the torsion subgroup of an abelian group (@def:fab-torsion) and classifies finite abelian groups (@thm:fab-structure), which names the groups of @thm:tors-mazur. T1, Chapter 10 defines the $p$-adic valuation (@def:cheb-valuation) used in @sec:tors-proof. N5, Chapter 13 builds the curve over $\mathbb{C}$ from a lattice (@prop:ell-torus-curve), which gives $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$.
