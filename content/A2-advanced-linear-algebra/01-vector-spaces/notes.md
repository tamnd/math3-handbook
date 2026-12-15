---
title: Notes
---

## History

Finite fields came first as arithmetic. Fermat, Euler and Gauss computed with remainders modulo a prime, and in 1830 Évariste Galois added "imaginary" roots to them and found the fields with $p^n$ elements. The word field, Körper in German, is due to Richard Dedekind, who used it for sets of numbers closed under the four operations. Ernst Steinitz wrote the first abstract theory of fields in 1910 [@steinitz1910]. He defined the characteristic and the prime field of @sec:fld-fields, and he used the degree of an extension, which Dedekind had already seen as the dimension of a vector space, as in @sec:fld-change-of-field.

The basis of $\mathbb{R}$ over $\mathbb{Q}$ appeared in 1905, when Georg Hamel used it to find the solutions of $f(x + y) = f(x) + f(y)$ that are not continuous [@hamel1905]. Hamel used Zermelo's well-ordering theorem of 1904, then hotly disputed; Gregory Moore tells how the axiom of choice became a normal tool [@moore1982]. Max Zorn proposed his maximum principle in 1935, in a four-page note whose aim was to replace well-orderings in algebra with a simpler tool [@zorn1935]. Kazimierz Kuratowski had published a similar principle in 1922, and Felix Hausdorff a related one in 1914 [@hausdorff1914], but Zorn's form, with its many uses in algebra, gave the lemma its name.

## Where it goes

Chapter 2 builds the quotient $V/W$ of a space by a subspace, the substitute for a complement that does not need a choice. Chapter 3 studies the space $\operatorname{Hom}(V, F)$, the dual space. There the infinite-dimensional examples of this chapter matter: $F[x]$ has countable dimension, and its dual, a copy of $F^{\mathbb{N}}$, does not. Part II works in $\operatorname{End}(V)$ over a general field, and the rational canonical form of Chapter 7 holds over any field, $\mathbb{F}_p$ included. The tower law and the finite fields are the starting point of A5 Galois Theory, and finite fields carry the codes of A1, Section 4.7 and of later volumes on coding and cryptography. Modules, the subject of A6, are vector spaces whose scalars come from a ring, not a field. Many results of this chapter then fail, and A6 explains which ones survive.

## Other books

[@roman2008, Chapter 1] works over any field from the start and proves the existence and invariance of bases with Zorn's lemma, as we do. [@halmos1958, Chapter 1] is the classic short treatment of spaces over a general field. [@axler2024, Chapter 3] treats the space of linear maps and the matrices in the same way as @sec:fld-hom, over $\mathbb{R}$ and $\mathbb{C}$. [@lidl1997, Chapter 2] is the standard reference for finite fields. [@stanley2012, Section 1.7] counts the subspaces of $\mathbb{F}_q^n$ and shows the Gaussian binomials as $q$-analogues of the binomial coefficients. [@aigner2018, Chapter 10] gives the full solution of Hilbert's third problem with the Dehn invariant of @exr:fld-dehn.
