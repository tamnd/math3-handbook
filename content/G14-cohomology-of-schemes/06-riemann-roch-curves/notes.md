---
title: Notes
---

## History

Riemann proved the inequality $h^0(D) \geq \deg D + 1 - g$ for functions on a surface in 1857 [@riemann1857]. His student Roch found the missing term in 1865, as the number of independent integrands that vanish at the poles [@roch1865]. Brill and Noether gave the theorem the names of both men in 1874 [@brillnoether1874]. For them it was a theorem on plane curves and their adjoint curves. Gray tells this story, and in his account Kraus was the first, in 1880, who saw the canonical map as a map to a projective space [@gray1998].

The two parts of @thm:rrcv-petri have their names from Noether [@noether1880] and from Petri [@petri1923], who was Max Noether's last student [@berkeschschreyer2015].

Rosenlicht introduced the sheaf of @eq:rrcv-rosenlicht for singular curves in 1952 [@rosenlicht1952]. His paper goes back to his thesis of 1950 with Zariski, and it also has Clifford's theorem for such curves [@kleimanmartins2009]. He found when the sheaf is free at a point $P$. The condition is $\dim_k\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P} = \dim_k\mathcal{O}_{C, P}/\mathfrak{c}$, where $\mathfrak{c}$ is the largest ideal of $\widetilde{\mathcal{O}}_P$ that lies in $\mathcal{O}_{C, P}$ [@huneke1999, pp. 3-4].

Atiyah studied the vector bundles on a curve of genus $1$ in 1957 [@atiyah1957]. The bundle $\mathcal{F}_2$ is the second of a series, with one indecomposable bundle of degree $0$ with nonzero sections for each rank [@biswasschaffhauser2016, Section 3.1]. @exr:rrcv-atiyah gives all bundles of rank $2$ and degree $0$.

## Where it goes

Chapter 7 defines the intersection numbers on a surface by Euler characteristics, and the rules for the degree in Section 6.2 make them computable. G23 builds spaces whose points are line bundles or semistable vector bundles on a curve.

Mathlib [@mathlib2026] has the Picard group of a ring as `CommRing.Pic`. The homomorphism `WeierstrassCurve.Affine.Point.toClass` goes from the points of a Weierstrass curve to the class group of its coordinate ring. In the version of November 2026 we did not find the genus of a curve, dualizing sheaves or a theorem of Riemann and Roch there.

## Other books

Hartshorne [@hartshorne1977] treats smooth curves over an algebraically closed field in his fourth chapter. The Stacks project [@stacksproject2026] has a chapter on algebraic curves.
