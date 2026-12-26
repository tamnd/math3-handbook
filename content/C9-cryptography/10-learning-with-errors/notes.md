---
title: Notes
---

## History

Minkowski founded the geometry of numbers in a book whose first part appeared in 1896, with the convex body theorem as its main tool [@minkowski1896]. Blichfeldt found the principle of moving pieces into one cell in 1914 [@blichfeldt1914]. For most of the twentieth century lattices served number theory, and their algorithms were for small dimensions.

The LLL algorithm of 1982 changed this. Lenstra, Lenstra and Lovász designed it to factor polynomials with rational coefficients, and it reduces a basis in polynomial time in every dimension [@lenstralenstralovasz1982]. Babai added the nearest plane algorithm in 1986 [@babai1986]. In the following years LLL became a tool of attack, first against knapsack ciphers and later against signatures with weak nonces. Howgrave-Graham and Smart gave the attack of Section 10.3 for DSA in 2001 [@howgravegraham2001].

The turn came in 1996, when Ajtai proved that SIS on random instances is as hard as a lattice problem in the worst case [@ajtai1996]. Ajtai and Dwork built a cipher on this kind of proof, and Hoffstein, Pipher and Silverman proposed NTRU, a fast cipher on special lattices without such a proof. Peikert's survey tells both stories [@peikert2016, Sections 3.1 and 3.2]. Micciancio and Regev introduced the smoothing parameter and used it to make the reductions tighter [@micciancioregev2007].

Regev defined learning with errors in 2005 and proved its hardness by a quantum reduction; the journal version followed in 2009 [@regev2009]. His cipher is the one of Section 10.6, and his proof is the one of Section 10.8. Peikert gave a classical reduction for GapSVP in 2009, with a modulus exponential in the dimension [@peikert2009]. The search for a cipher that survives Shor's algorithm [@shor1997] then made LWE practical. In 2024 NIST published ML-KEM, a standard whose security rests on a form of LWE over modules [@fips203].

## Where it goes

Chapter 11 turns Regev's scheme into the standards. It replaces the matrix $A$ by matrices over the ring $\mathbb{Z}_q[x]/(x^{256} + 1)$, so that a key takes kilobytes and not megabytes. It encrypts 256 bits at a time, one bit in each coefficient of a polynomial, an idea close to the matrix of secrets of @exr:latw-many-bits. It also adds a transform against chosen ciphertexts, because of the changes that @pit:latw-regev-malleable describes. The signatures of Chapter 11 rest on SIS and LWE over the same rings.

Two questions were open when Peikert wrote his survey [@peikert2016, Section 7.1]. Is there a classical reduction that does all that the quantum one does? Peikert's works only for GapSVP and needs a large modulus. Does the extra structure of rings and modules open the door to new attacks? The worst-case theorems speak about a factor of order $n/\alpha$, and the parameters of the standards come from the best known attacks, stronger relatives of LLL, not from the theorems.

## Other books

[@peikert2016, Sections 2, 4 and 5] treats lattices, SIS, LWE and the constructions, with the reductions in more detail than this chapter. [@miccianciogoldwasser2002, Chapters 1 and 2] proves the basic facts on lattices and the LLL algorithm with care, and the later chapters prove the hardness results. [@katzlindell2020, Section 14.3] treats public-key encryption for a world with quantum computers, in the language of the games of Chapter 1. [@bonehshoup2023, Chapter 17] is a longer course on cryptography from lattices. [@cassels1997] is the classical text on the geometry of numbers.
