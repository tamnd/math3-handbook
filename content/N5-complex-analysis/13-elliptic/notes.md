---
title: Notes
---

## History

Elliptic integrals came from geometry and mechanics. The length of an ellipse, the arc of the lemniscate and the period of a pendulum lead to integrals of $1/\sqrt{p(t)}$ with a cubic or quartic $p$. Euler and Legendre found many relations between them. Gauss computed the arithmetic-geometric mean of $1$ and $\sqrt2$ and saw on 30 May 1799 that it equals $\pi/\varpi$. He wrote in his diary that this would open a new field of analysis, but he published little of it. David Cox tells this story and follows the mean into the theory of modular functions [@cox1984].

Niels Henrik Abel turned the integral around in 1827 [@abel1827b]. He studied the inverse function of the integral, extended it to complex arguments, and found that it has two independent periods. He also divided the lemniscate into equal arcs with ruler and compass, as in @exr:ell-lemniscate. Carl Gustav Jacob Jacobi published his own theory of the inverse functions in 1829 [@jacobi1829], with their transformations and their expansions in theta series.

Joseph Liouville gave in 1847 a course of private lectures in which a doubly periodic function was the starting point. He proved that such a function without poles is constant, and derived the results of @sec:ell-liouville from it. Carl Wilhelm Borchardt published his notes of these lectures in 1880 [@borchardt1880], and the theorem on bounded entire functions still has Liouville's name. In the same year 1847 Gotthold Eisenstein built elliptic functions from sums over a lattice, and studied the double series that now have his name [@eisenstein1847].

Karl Weierstrass made the function $\wp$, its differential equation and the invariants $g_2$ and $g_3$ the base of his lectures, from the 1860s on. He did not publish them himself. Hermann Amandus Schwarz collected the formulas of these lectures [@schwarz1893]. The book of Henry McKean and Victor Moll treats the whole subject from the side of complex analysis, from the torus to the modular group and the lemniscate [@mckeanmoll1997].

## Where it goes

Elliptic curves over the rational numbers are a central subject of number theory. Their points form a finitely generated group, and the group law of @sec:ell-curves is the start of that theory. The modular group and the function $j$ of @sec:ell-modular are the first example of modular functions and modular forms. The series $G_k(\tau)$ are modular forms of weight $k$, and $j$ has the expansion $j(\tau) = q^{-1} + 744 + 196884 q + \cdots$ in $q = e^{2\pi i \tau}$. The torus is a compact Riemann surface of genus $1$, and the uniformization theorem treats all Riemann surfaces in a similar way.

## Other books

[@ahlfors1979, Chapter 7] treats elliptic functions with $\wp$, the differential equation and the modular function $\lambda$. [@steinshakarchi2003, Chapter 9] treats the function $\wp$ and the Eisenstein series, with their expansions in $q$. [@serre1973, Chapter VII] treats the modular group, its fundamental domain and the modular forms, and proves that $j$ is onto. [@mckeanmoll1997] treats all of this chapter, and the arithmetic-geometric mean as well.

In Mathlib [@mathlib2026], a lattice is given by a `PeriodPair`, with `PeriodPair.lattice`. The function $\wp$ is `PeriodPair.weierstrassP`, with `PeriodPair.periodic_weierstrassP` and `PeriodPair.weierstrassP_neg`, and its derivative is `PeriodPair.derivWeierstrassP`. The invariants are `PeriodPair.g₂` and `PeriodPair.g₃`, and `PeriodPair.derivWeierstrassP_sq` is @thm:ell-differential-equation. The fundamental domain is `ModularGroup.fd`, and `ModularGroup.exists_smul_mem_fd` is the first claim of @prop:ell-fundamental-domain. Cubic curves are `WeierstrassCurve`, with the condition `WeierstrassCurve.IsElliptic`, the invariant `WeierstrassCurve.j` and the group of points `WeierstrassCurve.Affine.Point`. The theorems of Liouville and Abel for elliptic functions, @thm:ell-rational-in-wp, @thm:ell-addition and @thm:ell-uniformization are not in Mathlib yet.

## Links

A3 treats lattices as groups and quotients of groups such as $\mathbb{C}/\Lambda$. T4 treats elliptic curves over the rational numbers, where the group law of @sec:ell-curves is the start. T7 treats modular forms, the subject that the functions $G_k(\tau)$ and $j$ open. G6 treats the torus as a Riemann surface of genus $1$.
