---
title: Notes
---

## History

The discriminant of the quadratic is as old as the quadratic formula, and the discriminants of the cubic and the quartic came with the formulas of Cardano and Ferrari. Lagrange used the resolvent cubic of the quartic in 1771, as Chapter 8 told. Galois saw that a function of the roots that takes few values under the group, such as $\delta$ or $\theta_1$, tells whether the group is small. The resolvents of @def:cgal-resolvent make that idea into an algorithm.

The link between primes and groups came later. Dedekind related the factorization of $f$ modulo $p$ to the prime ideals of the field of a root, in work on ideal theory from the 1870s. Frobenius attached to a prime the permutation of the roots in 1880, and he proved the density theorem for his divisions (@exr:cgal-frobenius-divisions). He published the paper only in 1896 [@frobenius1896], and there he credits Dedekind with finding the same permutation on his own. Frobenius conjectured the stronger form with conjugacy classes. Chebotarev proved it in the early 1920s, and the German version appeared in 1926 [@chebotarev1926]. Artin used the idea of his proof for the reciprocity law of class field theory.

Hilbert [@hilbert1892] proved his irreducibility theorem in 1892, and with it he found polynomials over $\mathbb{Q}$ with groups $S_n$ and $A_n$ for every $n$. Noether asked in 1918 whether the generic method works for every group. Shafarevich proved in 1954 that every finite solvable group occurs over $\mathbb{Q}$. In the 1980s the rigidity method of Belyi, Fried, Matzat and Thompson realized most of the sporadic simple groups, among them the Monster. The Mathieu group $M_{23}$ is still open [@malle1999]. Stauduhar gave the method of walking down the subgroup lattice with resolvents in 1973.

## Where it goes

Chapter 11 builds an algebraic closure of every field. Chapter 12 puts all finite Galois extensions of $\mathbb{Q}$ into one profinite group. In that language the Kronecker-Weber theorem says that the largest abelian quotient of $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ is $\varprojlim(\mathbb{Z}/n)^\times$. In algebraic number theory the Frobenius class of a prime is defined for every Galois extension of number fields, through the prime ideals above $p$. Chebotarev's theorem then holds in that setting, and with Artin's reciprocity law it is the basis of class field theory. The density in @thm:cgal-chebotarev comes from the zeta function of the field and its behaviour at $s = 1$, as Dirichlet's theorem does.

Computer algebra systems compute Galois groups by the methods of this chapter. They factor modulo many primes to guess the group, and then they use resolvents or Stauduhar's method to prove it. The package `galoisgroup` does the first steps for cubics and quartics. It computes discriminants with the resultant, picks the branch of @alg:cgal-quartic, and counts the patterns modulo the first primes. In Mathlib [@mathlib2026], `Cubic.discr` is the discriminant of a cubic, and `Cubic.discr_eq_prod_three_roots` writes it as the product of the squared root differences (@exr:cgal-lean-cubic-disc). `Polynomial.Gal` is the group of a polynomial, and `Polynomial.Gal.galActionHom` is its action on the roots.

## Other books

[@dummitfoote2004, Sections 14.6 and 14.8] compute the groups of cubics and quartics with the discriminant and the resolvent cubic, and state Dedekind's theorem and Chebotarev's theorem with examples. Serre [@serre1992, Chapter 3] proves Hilbert's irreducibility theorem and goes on to the rigidity method. Malle and Matzat [@malle1999] treat the rigidity method in detail, with tables of the groups that are known to occur over $\mathbb{Q}$. Neukirch [@neukirch1999, Chapter VII, Section 13] proves Chebotarev's theorem with the zeta functions and $L$-series of number fields.
