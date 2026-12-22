---
title: Notes
---

## History

Inequalities between a function with mean $0$ and its gradient go back to Poincaré's work on eigenvalues in the 1890s. The inequality for periodic functions carries the name of Wirtinger. Payne and Weinberger found the constant $\frac d\pi$ for convex sets [@payneweinberger1960]. Their proof has a gap for $n \ge 3$, which Bebendorf closed in 2003 [@bebendorf2003].

Rellich proved in 1930 that on a bounded domain with a good boundary a bounded sequence in $H^1$ has a subsequence that converges in $L^2$ [@rellich1930]. Sobolev found the exponent $p^*$ in 1938 [@sobolev1938]. He wrote $u$ as a potential of its gradient, and this method works for $p > 1$. Kondrachov extended the compactness to all exponents below $p^*$ in 1945 [@kondrachov1945]. In 1938 Morrey showed that solutions of nonlinear elliptic equations in the plane are Hölder continuous [@morrey1938].

The proof by integration along lines came twenty years later. Gagliardo and Nirenberg found it independently, and it includes $p = 1$ [@gagliardo1958; @nirenberg1959]. The geometric lemma behind it is from a paper of two pages by Loomis and Whitney [@loomiswhitney1949].

Trudinger proved the inequality for $p = n$ in 1967 with the series of the exponential function [@trudinger1967]. Yudovich had published an inequality of this type in 1961 [@yudovich1961]. Moser found the best constant in the exponent [@moser1971]. The best constants for $1 < p < n$ are due to Aubin and Talenti [@aubin1976; @talenti1976].

## Where it goes

Chapter 3 uses the Poincaré inequalities to solve equations in $H_0^1(U)$ and the Sobolev exponent to find the right sides that are allowed. Chapter 4 bounds many derivatives in $L^2$, and @thm:esm-embedding turns them into continuous ones. Hölder spaces are the setting of Chapter 6. In Chapter 8 compactness gives the eigenvalues, and the loss of compactness at $p^*$ gives equations without solutions. Chapter 9 uses @thm:esm-sobolev on small balls again and again. N20 proves the isoperimetric inequality for sets of finite perimeter.

## Other books

[@evans2010, Sections 5.6 to 5.8] has the inequalities, the compactness theorem and the differentiability almost everywhere, on domains with a boundary of class $C^1$. [@gilbargtrudinger2001, Sections 7.7 to 7.12] goes through potentials, as we do for $p \ge n$, and also proves Trudinger's inequality. [@brezis2011, Section 9.3] is short and clear, with many remarks on the limit cases.

Mathlib contains the inequality of @lem:esm-loomis-whitney in the form that the proof needs, and @thm:esm-sobolev for functions of class $C^1$ with compact support on a real normed space of finite dimension [@mathlib2026]. The main statements are `eLpNorm_le_eLpNorm_fderiv_one` for $p = 1$ and `eLpNorm_le_eLpNorm_fderiv_of_eq` for $p < n$, both in the namespace `MeasureTheory`. For bounded supports `eLpNorm_le_eLpNorm_fderiv_of_le` has the smaller exponents. The Mathlib version that we use has no Sobolev spaces on domains, and so no theorem of Rellich and Kondrachov.
