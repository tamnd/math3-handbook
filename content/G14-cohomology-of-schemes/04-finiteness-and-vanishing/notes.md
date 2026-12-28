---
title: Notes
---

## History

Serre proved both parts of @thm:sfin-serre in 1955, for projective varieties over an algebraically closed field [@serre1955]. They are Theorems 1 and 2 in No. 66 of his paper. He adds there that it is natural to conjecture the finiteness for all complete varieties. In No. 79 and No. 80 he introduces the Euler characteristic of a coherent sheaf, and he calls $\chi(V, \mathcal{O}_V)$ the arithmetic genus of $V$. He notes that the classical number $p_a$ is different, with $\chi(V, \mathcal{O}_V) = 1 + (-1)^pp_a(V)$ for a variety $V$ of dimension $p$. @def:sfin-arithmetic-genus is the classical one.

Grothendieck proved the finiteness for proper morphisms in 1961. In [@grothendieck1961] dévissage is Theorem 3.1.2, and @thm:sfin-proper is Theorem 3.2.1. Corollary 3.1.3 there is a version for classes that are closed under direct summands. The criterion for ample sheaves is Proposition 2.6.1.

Mumford introduced regularity in Lectures 14 and 15 of his book on curves on a surface [@mumford1966]. With it he gave a simple direct proof that the subvarieties of given degree in a projective space form a bounded family. Kleiman tells this in his article on the Picard scheme [@kleiman2005]. Nitsure writes that the lemma behind @thm:sfin-mumford is due to Castelnuovo, according to Mumford [@nitsure2005].

The bound $d - 1$ of @exr:sfin-low-degree holds for all integral curves of degree $d$ in $\mathbb{P}^3$ that are not in a plane, over an algebraically closed field. Gruson, Lazarsfeld and Peskine proved it [@grusonlazarsfeldpeskine1983]. Giaimo extended their result to connected reduced curves [@giaimo2006].

## Where it goes

Chapter 5 uses @thm:sfin-serre to begin the proof of duality, and Chapter 6 starts from the Euler characteristic of a line bundle on a curve. Chapter 8 shows that $\chi$ is constant in flat families. Chapter 9 proves that $\chi(\mathcal{F}(m))$ is a polynomial in $m$, and it bounds the regularity of an ideal sheaf by this polynomial. On compact complex manifolds there are analytic theorems of Cartan and Serre with the same shape. They belong to N15.

Mathlib [@mathlib2026] proves in `AlgebraicGeometry.finite_appTop_of_universallyClosed` that the global functions on an integral proper scheme over a field form a finite extension of the field. This is part of @cor:sfin-functions, and the proof there uses no cohomology. It also has the Euler characteristic of a complex, `HomologicalComplex.eulerChar`. In the version of November 2026 we did not find coherent sheaves on schemes, ample sheaves or the theorems of this chapter.

## Other books

The Stacks project treats regularity in Section 33.35 over every field [@stacksproject2026]. It passes to an infinite field and uses hyperplanes, in place of the Koszul complex. For other approaches to the theorems of Serre read Hartshorne [@hartshorne1977] and Vakil [@vakil2025]. For regularity of graded modules read Eisenbud [@eisenbud1995].
