---
title: Notes
---

## History

Karl Georg Christian von Staudt wrote his *Geometrie der Lage* in 1847 [@staudt1847]. In paragraph 103 he calls two figures of one dimension projective when each harmonic figure of one corresponds to a harmonic figure of the other. In paragraph 106 he shows that two projective figures with three common corresponding elements have all elements in common. His argument uses the order of the real line. @thm:fprj-von-staudt replaces the order by the algebra of the field, and then the automorphisms of the field appear.

Garrett Birkhoff and John von Neumann wrote *The logic of quantum mechanics* in 1936 [@birkhoffvonneumann1936]. In their Section 14 and their Appendix they take $\mathbf{P}^{n-1}(F)$ with $n \ge 4$ over a division ring $F$, and an operation $a \mapsto a'$ on its subspaces with $a'' = a$, with $a \cap a' = 0$ and $a \cup a' = 1$, that reverses inclusion. They show that such an operation comes from an involutory anti-automorphism $w$ of $F$ and a definite diagonal Hermitian form $\sum_i w(x_i)\gamma_iy_i$ with $w(\gamma_i) = \gamma_i$. So they treat the polarities without absolute points. A footnote names a paper of R. Brauer for the opposite case, in which the points lie on their polars. @thm:fprj-birkhoff-von-neumann puts the two cases together.

## Where it goes

The group $\mathrm{P}\Gamma\mathrm{L}_{n+1}(D)$ is now the full group of symmetries of $\mathbf{P}^n(D)$ for $n \ge 2$. Chapters 5 and 6 turn to planes that need not come from a division ring, and for them no theorem of this kind is available. The absolute points of a polarity, and the subspaces $U$ with $U \subseteq U^{\perp}$, are the start of the polar spaces of Chapter 7. The theorem of @sec:fprj-polarities is the step from a polarity to a form there. In Chapter 11 the groups of this chapter act on buildings.

Mathlib has the map of points of an injective semilinear map as `Projectivization.map`, and the lemma `Projectivization.map_injective` [@mathlib2026]. Its annihilator `Submodule.dualAnnihilator` needs a commutative ring. It has no fundamental theorem of projective geometry and no theorem of von Staudt on harmonic quadruples.

## Other books

Cameron's notes [@cameronpps] state the fundamental theorem for left vector spaces in their Theorem 1.5, and they give the argument for the collineations of a plane. Their Corollary 1.7 describes the kernel of $\Gamma\mathrm{L} \to \mathrm{P}\Gamma\mathrm{L}$ by scalars. Their Proposition 4.21 gives the harmonic form of von Staudt's theorem for characteristic other than $2$. Their Section 6.1 gets the correlations from sesquilinear forms by the fundamental theorem, and states the theorem on reflexive forms over a commutative field. They prove $\sigma^2 = 1$ and the bilinear case, and leave the rest as an exercise. Chapter 9 of Volume G2 states the theorem for the real plane.
