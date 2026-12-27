---
title: Notes
---

## History

R. P. Feynman's paper on the simulation of physics with computers is from 1982 [@feynman1982]. The no-cloning theorem is from the same year [@wootterszurek1982]. D. Deutsch described a universal quantum computer in 1985 [@deutsch1985]. L. K. Grover's algorithm is from 1996 [@grover1996].

One issue of the SIAM Journal on Computing from 1997 contains five papers behind this chapter: E. Bernstein and U. Vazirani on quantum complexity theory [@bernsteinvazirani1997], Simon [@simon1997], Shor [@shor1997], C. H. Bennett, Bernstein, G. Brassard and Vazirani [@bennett1997a], and Adleman, DeMarrais and Huang [@adlemandemarrais1997]. Bernstein and Vazirani proved $\mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{P}^{\mathrm{\#P}}$. L. Fortnow and J. Rogers proved in 1999 that an oracle in $\mathrm{BQP}$ does not enlarge $\mathrm{PP}$, and that with a certain oracle $\mathrm{P} = \mathrm{BQP}$ although the polynomial hierarchy is infinite [@fortnowrogers1999].

In a preprint of 24 September 2026 that is not refereed, OpenAI claims a lower bound for quantum circuits of constant depth [@openai2026at]. The circuits have polynomially many qubits, all gates on one qubit, and Toffoli gates with any number of inputs. The claim is that they cannot compute the parity, with any fixed positive advantage. No proof in this book uses it.

## Where it goes

Chapter 9 asks which proofs hold with every oracle. The two oracles of @cor:bqpc-simon-oracle and @cor:bqpc-np-oracle and the paths of @thm:bqpc-pp are examples for it. The algorithms of Shor and Grover, and circuits that correct errors, belong to C38 Quantum Computation.

## Other books

[@arora2009, Chapter 10] is about quantum computation. In [@nielsenchuang2010] Chapter 4 treats quantum circuits with the measurement in Section 4.4, and Chapter 6 treats search and its lower bound. The book [@kitaev2002] treats classical and quantum computation together. All three use complex amplitudes.
