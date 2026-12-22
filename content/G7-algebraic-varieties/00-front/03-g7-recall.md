---
title: What G7 recalls from A7 and the earlier volumes
---

This book does not prove again what A7, G1 and the rest of its closure have proved. This page lists what it recalls, one short paragraph for each group of ideas, in the order in which the chapters first use them. Each paragraph names the labels of the earlier volumes, so you can open the definition or the theorem itself. The varieties that come back in many chapters are in @sec:g7-how-to-use.

## Used from Chapter 1 on

**Zeros and ideals.** A4 defined the zero set $V(S)$ of a set $S$ of polynomials, the affine varieties and the ideal $I(X)$ of a set of points (@def:noeth-variety). Finite unions and intersections of affine varieties are affine varieties (@prop:noeth-variety-operations). A polynomial ring over a field is Noetherian (@cor:noeth-polynomials). So finitely many equations are always enough, and a descending chain of affine varieties stops (@prop:noeth-varieties-stop).

**The Nullstellensatz.** Let $k$ be algebraically closed. If a polynomial $f$ vanishes at every common zero of an ideal $J$, then a power of $f$ lies in $J$ (@thm:nlst-strong). So affine varieties correspond to radical ideals, the irreducible ones to prime ideals, and points to maximal ideals (@prop:nlst-varieties). The coordinate ring of $X$ is $k[x_1, \dots, x_n]/I(X)$ (@def:nlst-coordinate-ring). Every chapter uses this dictionary.

**Irreducible spaces.** A space is irreducible when it is not empty and is not the union of two smaller closed subsets (@def:prsp-irreducible). A Noetherian space is a union of finitely many irreducible components (@thm:prsp-components). A7 applied this to the prime spectrum of a Noetherian ring (@def:prsp-spectrum), and Chapter 1 uses it for sets of points in $k^n$.

**Unique factorization and ideals.** A polynomial ring over a field in any number of variables is a UFD (@cor:pring-z-ufd), and Gauss's lemma relates factors over a ring and over its field of fractions (@thm:pring-gauss-lemma, @lem:pring-divides-primitive). For pairwise coprime ideals the Chinese remainder theorem writes a quotient ring as a product (@thm:rcrt-crt). Chapters 1 and 7 use the factors for plane curves, and Chapters 8 and 12 use the product of rings.

**Localization.** The ring $A_f$ holds the fractions $a/f^n$ (@def:lclz-away), and $A_{\mathfrak{p}}$ holds the fractions $a/s$ with $s \notin \mathfrak{p}$ (@def:lclz-at-prime). A map from $A$ that sends the denominators to units extends in one way to the fractions (@thm:lclz-universal). Chapter 1 reads $A_f$ as the functions on the open set where $f \neq 0$, and Chapter 3 reads $A_{\mathfrak{p}}$ as the functions near a point. To test that a module is $0$ or that a sequence is exact, it is enough to look at the maximal ideals (@prop:lclz-exact-local).

**Tensor products of algebras.** The tensors $e_i \otimes f_j$ of two bases form a basis of the tensor product (@thm:tnsm-free), and the tensor product of two algebras is an algebra (@thm:tnsm-algebra). Chapter 1 uses this ring for the product of two varieties.

**The resultant.** The resultant of two polynomials in one variable is $0$ exactly when they have a common root in a larger field (@def:splf-resultant). Chapters 1, 3 and 7 use it to remove an unknown from two equations.

## Used from Chapter 2 on

**Quadratic forms.** When $2 \neq 0$ in the field, a quadratic form is the same thing as a symmetric bilinear form (@thm:form-polarization), and it is a sum of multiples of squares in a suitable basis (@thm:form-orthogonal-basis). Chapter 2 sorts the quadrics of projective space with it.

## Used from Chapter 3 on

**Lüroth's theorem.** Each field between $K$ and $K(t)$ that is larger than $K$ is $K(u)$ for one element $u$ (@thm:aclo-luroth). Chapter 3 reads it as a statement on curves that are given by a parameter.

## Used from Chapter 4 on

**Integral extensions.** Integral elements form a ring, and an integral extension of an integral extension is integral (@prop:intx-tower). Lying over says that each prime $\mathfrak{p}$ of $A$ is $\mathfrak{q} \cap A$ for a prime $\mathfrak{q}$ of an integral extension $B$ (@thm:intx-lying-over), and $A$ and $B$ have the same dimension (@cor:intx-dimension). Chapter 4 reads this as the geometry of finite morphisms.

**Dimension.** Over an infinite field, Noether normalization makes a nonzero affine algebra finite over a polynomial ring (@thm:nlst-noether-normalization). The Krull dimension of an affine domain is the transcendence degree of its field of fractions (@thm:nlst-dimension), and this degree does not depend on the transcendence basis (@thm:aclo-degree-invariant). In an affine domain the height of a prime and the dimension of its quotient ring add up to the dimension of the ring (@prop:nlst-catenary). By Krull's theorem, in a Noetherian ring a prime minimal over $n$ elements has height at most $n$ (@thm:kpit-height).

**Separable extensions.** Every field of characteristic 0 and every finite field is perfect (@thm:sepn-perfect-fields), and an algebraically closed field is perfect too. A finite separable extension has a primitive element (@thm:sepn-primitive-element). Chapter 4 finds with it a hypersurface that is birational to a given variety, and Chapter 8 uses it for curves. An element that is separable over a finite separable extension of $K$ is separable over $K$ (@cor:sepn-separable-tower), which Chapters 4 and 12 use.

**Nakayama's lemma.** Let $M$ be a finitely generated module over a local ring with maximal ideal $\mathfrak{m}$. If $\mathfrak{m}M = M$, then $M = 0$ (@thm:jrad-nakayama). Chapters 4 to 8 and 12 use it.

## Used from Chapter 5 on

**Regular local rings.** The embedding dimension of a Noetherian local ring is $\dim_k \mathfrak{m}/\mathfrak{m}^2$ (@def:rlr-edim), and it is at least the dimension of the ring (@prop:rlr-dim-edim). The ring is regular when the two are equal (@def:rlr-regular-local). Then it is a domain (@thm:rlr-domain), and $\mathfrak{m}$ has a regular system of parameters (@def:rlr-regular-parameters). The quotient by one element $f \neq 0$ of $\mathfrak{m}$ is again regular exactly when $f \notin \mathfrak{m}^2$ (@cor:rlr-hypersurface). Chapter 5 shows that these are the local rings at smooth points. It also uses that the intersection of all powers of $\mathfrak{m}$ is $0$ (@thm:acmp-krull-intersection).

## Used from Chapter 6 on

**Discrete valuation rings.** A Noetherian local ring of dimension 1 is regular exactly when it is a discrete valuation ring (@prop:rlr-dimension-one). Its maximal ideal has one generator $\pi$, a uniformizer (@def:dede-uniformizer), and each nonzero element is $u\pi^n$ with a unit $u$ (@lem:dede-powers). Chapter 6 orders the zeros and poles on a curve with it, and Chapter 8 builds divisors from these orders.

**Power series.** The completion of a polynomial ring at the origin is the ring of formal power series (@prop:acmp-power-series). Hensel's lemma lifts a simple root from the residue field to a complete local ring (@prop:acmp-hensel). Chapter 6 uses both to bring a double point of a curve to a simple form.

## Used from Chapter 7 on

**Length and Artinian rings.** The length of a module is the length of a composition series (@def:flen-length), and it is additive on short exact sequences (@thm:flen-length-additive). An algebra of finite dimension over a field is Artinian (@prop:nart-finite-algebra), and an Artinian ring is a product of Artinian local rings (@thm:nart-structure). Chapter 7 measures the intersection of two curves at a point by such a dimension.

**Hilbert polynomials.** For a finitely generated graded module over a polynomial ring, the dimensions of the parts of large degree are the values of a polynomial (@thm:hsam-hilbert). Chapter 7 reads the degree of a projective variety from it.

## Used from Chapter 8 on

**Dedekind domains.** A Noetherian domain is a Dedekind domain exactly when its localization at each nonzero prime is a discrete valuation ring (@prop:dede-local). Each nonzero ideal is a product of primes in one way (@thm:dede-factorization). In a finite separable extension of the field of fractions, the integral closure is again a Dedekind domain (@prop:dede-closure). A finitely generated torsion-free module over a principal ideal domain is free (@cor:snf-torsion-free). Chapter 8 uses these facts for the functions on a smooth curve.

**Integral closure.** The integral closure of a domain in its field of fractions commutes with localization (@prop:intx-normal-local). The integral closure of an integrally closed Noetherian domain in a finite separable extension of its field of fractions is a finite module (@thm:intx-finite-closure). A unique factorization domain is integrally closed (@prop:intx-ufd-normal). A Noetherian local domain of dimension 1 is integrally closed exactly when it is a discrete valuation ring (@thm:dede-dvr). Chapter 8 builds the smooth model of a curve with the integral closure, Chapter 9 compares it with the blowing up of singular points, and Chapter 12 makes it a variety.

## Used from Chapter 10 on

**Exterior powers and Plücker coordinates.** A subspace of dimension $r$ gives a decomposable $r$-vector, up to a nonzero factor (@prop:wedge-subspace). Its coordinates are the Plücker coordinates (@def:wedge-decomposable), and for $r = 2$ the Plücker relations decide which 2-vectors are decomposable (@thm:wedge-decomposable). Chapter 10 builds the Grassmannian from them and finds lines on surfaces with it, and Chapter 11 starts from these lines.
