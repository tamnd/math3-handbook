---
title: Notes
---

## History

Riemann asked in 1857 how many functions on a surface have at most simple poles at given points, and he found a lower bound [@riemann1857]. His student Roch determined the number in 1865 [@roch1865]. Both worked with integrals on surfaces over $\mathbb{C}$. Brill and Noether treated the theory in 1874 by the groups of points that other curves cut out on a plane curve [@brillnoether1874]. The bound for special divisors in @exr:cdiv-clifford goes back to Clifford [@clifford1878b].

Dedekind and Weber built the theory in 1882 from the field of functions, without surfaces, with the ideals of its rings of integral elements [@dedekindweber1882]. Section 8.2 follows their idea that the points of a curve can be found again in its field. Hurwitz studied the coverings of the sphere with given branch points in 1891 [@hurwitz1891a]. Weil published an algebraic proof of the Riemann-Roch theorem in 1938, in a letter to Hasse [@weil1938]. The linear forms on repartitions of Section 8.6, and the proof that they have dimension $1$ over the field of functions, belong to this line. In 1968 Tate defined the residue by the trace of a commutator. His proof of the residue theorem works in every characteristic [@tate1968], and you give it in @exr:cdiv-tate.

## Where it goes

Chapter 9 finds the genus of a singular plane curve. It compares the differentials of @prop:cdiv-plane-differentials on the curve with those on its smooth model. Chapter 12 describes the classes of divisors by line bundles, and it shows that a complete smooth curve is projective. Volume T4 studies the curves of genus $1$ and the group on their points, which @exr:cdiv-cubic-classes finds in the class group. For a curve of any genus the group $\operatorname{Cl}^0(C)$ is the group of points of a projective variety, the Jacobian of the curve. Volume T10 is about such varieties with a group law.

In the language of schemes, $L(D)$ is the space of global sections of a line bundle $\mathcal{O}(D)$. The space $\mathcal{R}/(\mathcal{R}(D) + k(C))$ is its first cohomology group, and @eq:cdiv-serre-duality is the duality theorem of Serre for a curve.

In Mathlib [@mathlib2026] the order of an element of a discrete valuation ring is `IsDiscreteValuationRing.addVal`, and `IsIntegralClosure.finite` says that an integral closure in a separable extension is finite. The equation of @thm:cdiv-degree has the relative `Ideal.sum_ramification_inertia_eq_finrank` for finite flat algebras. We found no Riemann-Roch theorem for curves in it.

## Other books

Fulton treats plane curves over an algebraically closed field up to the Riemann-Roch theorem [@fulton1969]. Shafarevich proves the theorem in Chapter 3, Section 7 of the third edition, with residues and a duality theorem [@shafarevich2013]. Serre has the proof with repartitions in Chapter II, and there he proves the residue formula too [@serre1959]. Stichtenoth works with the field of functions from the start. His Chapter 1 has the proof with adeles, another word for repartitions [@stichtenoth2009]. Hartshorne deduces the theorem from the duality theorem for sheaves in Chapter IV, Section 1 [@hartshorne1977].
