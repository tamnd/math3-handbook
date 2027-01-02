---
title: Notes
---

## History

Drensky and Kostadinov report that, according to Kaplansky, Herstein told him of a result of John Thompson. Over a finite field and for every $n$, Thompson built a polynomial in one variable that sends every $n \times n$ matrix to a scalar, not always the same one [@drenskykostadinov2026, Section 1]. Latyshev and Shmelkin gave a proof without a construction that the $n \times n$ matrices over a finite field have central polynomials [@drenskykostadinov2026, Section 1]. The revised question of @sec:cpol-opening is Problem 16 of Kaplansky's revised list, and it asks about $n \geq 3$ [@drenskykostadinov2026, Problem 1.2].

Formanek's central polynomial has degree $n^2$, and Razmyslov's has degree $3n^2 - 1$. Halpin used Razmyslov's method to build a central polynomial of degree $n^2$ [@drenskykostadinov2026, Section 1]. In 1979 Kharchenko gave a proof of one page that was based on results of Amitsur. It shows that central polynomials exist, but it does not construct them [@drenskykostadinov2026, Section 1]. Braun's proof of 1982 also used results of Amitsur from the 1950s. Later proofs of Brešar use the methods of generalized polynomial identities and functional identities [@drenskykostadinov2026, Section 1]. Giambruno and Valenti built central polynomials with the invariant theory of matrices [@drenskykostadinov2026, Section 1].

Some of these proofs also work over a field of positive characteristic. Brešar and Drensky start from a multihomogeneous central polynomial of $M_n(K)$, for an infinite field $K$ of characteristic $p$. They produce a polynomial of the same degree with coefficients in $\mathbb{F}_p$ that is central for $M_n(F)$, for every field $F$ of characteristic $p$ [@drenskykostadinov2026, Section 1].

For $M_3(K)$ in characteristic $0$, Bondari found all central polynomials of degree $8$ with a computer. Three of them were known before, and one was new [@drenskykostadinov2026, Section 1]. Drensky built central polynomials of degree $(n - 1)^2 + 4$ for $M_n(K)$ with $n > 2$. For $n = 3$ and $n = 4$ this degree is the value $(n^2 + 3n - 2)/2$ of Formanek's conjecture in @sec:cpol-next [@drenskykostadinov2026, Section 1].

Brešar gives a proof of Posner's theorem that does not represent the elements of the ring as matrices or as linear operators. It replaces the ingredients of @sec:cpol-posner by one theorem on the extended centroid of a prime ring. Brešar writes that this theorem is due in its main part to Martindale [@bresar2010, Section 1]. He adds that his method also gives Rowen's theorem, with a multilinear central polynomial that has integer coefficients [@bresar2010, Remark 4.2].

Amitsur's theorem does not extend to all rings of differential polynomials. Smoktunowicz works over a subfield of the algebraic closure of a finite field. She builds an algebra $R$ that is not nil, with a derivation $D$, such that $R[x; D]$ is equal to its Jacobson radical [@smoktunowicz2017, Theorem 1]. So this $R$ has no $1$, and it is not an algebra in the sense of this chapter. Before this, Bedi and Ram had extended Amitsur's theorem to skew polynomial rings of automorphism type in 1980 [@smoktunowicz2017, Section 1].

## Where it goes

Kaplansky asked a second question on the values of polynomials, and L'vov later stated it in this form [@drenskykostadinov2026, Section 1]. Let $K$ be an infinite field and let $p$ be a multilinear polynomial. Is the set of values of $p$ on $M_n(K)$ a subspace [@drenskykostadinov2026, Conjecture 1.4]? An equal form of the question asks whether this set is $\{0\}$, the scalar matrices, the matrices of trace $0$, or all of $M_n(K)$ [@drenskykostadinov2026, Conjecture 1.5]. A multilinear central polynomial that is not an identity gives the second answer. Kanel-Belov, Malev and Rowen proved that for $n = 2$ the set is one of these four. Their field contains a root of every polynomial of degree $2$ [@drenskykostadinov2026, Theorem 1.6].

The open questions on central polynomials, and the link to Chapter 10, are in @sec:cpol-next.

## Other books

We could not open the papers of Amitsur [@amitsur1956b], Posner [@posner1960] and Rowen [@rowen1973]. What the chapter says about them comes from Smoktunowicz [@smoktunowicz2017, Section 1] and Brešar [@bresar2010, Section 1 and Remark 4.2]. The text proves the theorems of these three papers in full, in the forms that it states.

The preprint of Drensky and Kostadinov [@drenskykostadinov2026, Section 1] gives the history of central polynomials. Among the books on PI theory in its list are those by Procesi, Jacobson, Rowen, Razmyslov, Kemer, Drensky, Drensky and Formanek, Giambruno and Zaicev, and Kanel-Belov and Rowen. We did not open these books. Procesi's survey [@procesi2014b] describes the algebra of generic matrices and its place in the theory. Procesi's paper [@procesi2020] treats Cayley-Hamilton algebras and Azumaya algebras. Brešar [@bresar2010] gives a short proof of Posner's theorem with the extended centroid, and Bergman's note [@bergman1975] treats the radical of graded rings.

Mathlib has the center of an algebra, `Subalgebra.center`, and the formula `Matrix.det_fin_two` of @exr:cpol-lean. It has the Jacobson radical `Ring.jacobson`, and the theorem `Ring.jacobson_polynomial_eq_bot_of_jacobson_eq_bot` on $R[X]$ for a commutative ring $R$. It has no central polynomials and no Goldie rings [@mathlib2026].
