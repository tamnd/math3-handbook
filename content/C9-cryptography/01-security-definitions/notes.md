---
title: Notes
---

## History

Kerckhoffs, a teacher of languages in Paris, published his two articles in a French military journal in 1883 [@kerckhoffs1883]. The index of coincidence is due to Friedman, who used it from about 1920 on. Vernam built his machine at the telephone company AT&T and described it in 1926 [@vernam1926]. Shannon defined perfect secrecy, proved @thm:secd-shannon and introduced the unicity distance [@shannon1949c]. His adversary has no bound on its time. Goldwasser and Micali defined semantic security against efficient adversaries. They proved it for encryption with random choices when no such adversary can tell two messages apart [@goldwassermicali1984].

## Where it goes

Chapter 2 builds long pads from short keys, and several of its proofs use @thm:secd-hybrid. Chapter 3 gives the adversary many ciphertexts, and Chapter 4 lets it change them. Chapter 5 gives the adversary the key of encryption. The simulator of @def:secd-semantic returns in Chapter 9, where a proof must show nothing but its claim.

## Other books

[@katzlindell2020, Chapters 1-3] covers the same ground at a slower pace. [@bonehshoup2023, Chapters 2 and 3] states each result with exact advantages and has many exercises. [@goldreich2001, Chapters 1 and 3] treats efficient algorithms, computational indistinguishability and the hybrid argument.
