---
title: Notes
---

## History

Riemann stated the mapping theorem in his doctoral dissertation of 1851 [@riemann1851]. His proof found the map from the solution of a boundary value problem, and he took the existence of that solution from a minimum principle for the Dirichlet integral. Weierstrass objected that a minimum need not be attained, and for fifty years the theorem was proved only for special regions, for example regions with smooth or polygonal boundaries.

William Fogg Osgood gave the first proof for an arbitrary simply connected region in 1900 [@osgood1900]. He constructed Green's function of the region by exhausting it with polygonal regions. Paul Koebe and Henri Poincaré proved the uniformization theorem in 1907, which contains the mapping theorem as a special case [@koebe1907]. In 1912 Koebe described a method that builds the map by repeated square roots and disc maps [@koebe1912], the iteration of @alg:rmt-koebe.

Paul Montel proved in his thesis of 1907 that a locally bounded sequence of holomorphic functions has a locally uniformly convergent subsequence [@montel1907]. Lipót Fejér and Frigyes Riesz saw that this compactness gives the map directly as the solution of an extremal problem. Tibor Radó published their proof in 1923 [@rado1923], and @sec:rmt-proof follows it, with Koebe's square root map for the last step. Constantin Carathéodory proved in 1913 that the map of a Jordan region extends to a homeomorphism of the closures [@caratheodory1913].

Koebe proved that the image of a normalized univalent map of the disc contains a disc about $0$ of a fixed radius. Ludwig Bieberbach found the best radius $\frac14$ in 1916, from the bound $|a_2| \le 2$ of @exr:rmt-quarter [@bieberbach1916]. In the same paper he asked whether $|a_n| \le n$ for all $n$, with the Koebe function as the extreme case. Louis de Branges proved this in 1985 [@debranges1985].

William Thurston proposed in 1985 to approximate the Riemann map by maps between packings of circles. Burt Rodin and Dennis Sullivan proved that the method converges [@rodinsullivan1987]. Jeremy Gray tells the history of the theorem from Riemann to the proof of Fejér and Riesz [@gray1994].

## Where it goes

Chapter 9 gave explicit maps between many pairs of regions; this chapter shows that a map exists for all simply connected regions other than $\mathbb{C}$. Chapter 11 uses Montel's theorem and @exr:rmt-vitali for sequences of entire functions. The uniformization theorem extends the mapping theorem to Riemann surfaces: every simply connected Riemann surface is conformally equivalent to the sphere, the plane or the disc.

## Other books

[@ahlfors1979, Chapters 5 and 6] treats normal families in Chapter 5, and in Chapter 6 proves the mapping theorem by the extremal method and maps polygons. [@steinshakarchi2003, Chapter 8] proves Montel's theorem and the mapping theorem, and maps polygons with the Schwarz-Christoffel integral.

In Mathlib [@mathlib2026], locally uniform convergence is `TendstoLocallyUniformlyOn`, and `TendstoLocallyUniformlyOn.differentiableOn` says that the limit of holomorphic functions is holomorphic. The Arzelà-Ascoli theorem is `BoundedContinuousFunction.arzela_ascoli`, as in @exr:rmt-lean. The Schwarz lemma is `Complex.dist_le_div_mul_dist_of_mapsTo_ball`. The file `Mathlib/Analysis/Complex/RiemannMapping.lean` holds the first steps of the proof of the mapping theorem as private lemmas. Montel's theorem, the mapping theorem, Carathéodory's theorem and the quarter theorem are not in Mathlib yet.

## Links

N3, Chapter 10 proves the Arzelà-Ascoli theorem used in Montel's theorem. N2, Chapter 13 states the Jordan curve theorem, which @thm:rmt-caratheodory uses, and G5, Section 7.6 proves it. G1 treats simply connected spaces in topology. G6 treats Riemann surfaces and the uniformization theorem. N7 treats $H(U)$ as a Fréchet space, a complete metric space with a metric like @eq:rmt-metric.
