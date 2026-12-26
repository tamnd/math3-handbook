---
title: Notes
---

## History

Yao defined pseudorandomness by efficient tests in 1982, and he showed that the next-bit test is enough [@yao1982]. Blum and Micali built the first unpredictable generator, from the discrete logarithm and the bit of @exr:owfn-discrete-log [@blummicali1984]. Blum, Blum and Shub replaced the power by one squaring [@blumblumshub1986]. Goldreich, Goldwasser and Micali defined pseudorandom functions and built them with the tree of @sec:owfn-functions [@goldreichgoldwassermicali1986]. Feistel designed his rounds at IBM in the early 1970s for the cipher Lucifer, which led to DES. Luby and Rackoff proved that three rounds give a pseudorandom permutation [@lubyrackoff1988]. Goldreich and Levin found a hard-core bit for every one-way function [@goldreichlevin1989]. Håstad, Impagliazzo, Levin and Luby closed the circle with a generator from any one-way function [@hill1999].

## Where it goes

Chapter 3 encrypts many messages with a pseudorandom function and gives the adversary the power to ask for ciphertexts. Chapter 4 builds codes for authentication from the same functions. Chapter 8 starts with the signatures of Lamport, which need only a one-way function. The generators of P1, Chapter 13 serve simulation, where nobody attacks them. A later volume on pseudorandomness in computing, D16, can use the generators of this chapter.

## Other books

[@katzlindell2020, Chapter 8] proves the same chain of constructions with full details. [@bonehshoup2023, Chapters 3 and 4] treats generators, pseudorandom functions and block ciphers with exact bounds and attacks. [@goldreich2001, Chapters 2 and 3] is the standard reference for one-way functions, hard-core predicates and pseudorandom generators, with the proof of @prop:owfn-weak-strong.
