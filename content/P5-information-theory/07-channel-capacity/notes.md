---
title: Notes
---

## History

Claude Shannon defined the capacity of a channel in 1948 [@shannon1948]. In 1956 he asked for the capacity without any error [@shannon1956]. He gave the code of five words for the pentagon, and László Lovász proved in 1979 that it is optimal [@lovasz1979a]. Suguru Arimoto [@arimoto1972] and Richard Blahut [@blahut1972] published the algorithm in 1972.

Neri Merhav and Meir Feder report that Robert Gallager first saw that the price for an unknown source is a capacity. L. Davisson and A. Leon-Garcia, B. Ryabko and others found it independently [@merhavfeder1998]. The same survey describes the result of @exr:cpty-most-sources.

## Where it goes

Chapter 8 proves that no code can beat the capacity, and it treats feedback. Chapter 9 proves that codes reach it. Chapter 10 replaces the finite alphabets by real numbers with a bound for the power. D5 already proves Shannon's theorem for the binary symmetric channel with random codes, and it calls $1 - h(p)$ the capacity of this channel. This chapter gives the reason for the name. The bound of Lovász belongs to optimization, because it is the value of a semidefinite program.

## Other books

Thomas Cover and Joy Thomas treat capacity in Chapter 7 [@coverthomas2006]. Yury Polyanskiy and Yihong Wu treat it in Chapter 19. They have the picture of the radius in Section 5.3, the algorithm in Section 5.6, the redundancy in Chapter 13 and codes without errors in Section 23.3 [@polyanskiywu2025]. Imre Csiszár and János Körner treat channels with finite alphabets and the method of types [@csiszarkorner2011].

## Lean

Mathlib has the binary entropy as `Real.binEntropy`, with theorems on where it increases and where it reaches $\ln 2$ [@mathlib2026]. Channels with a finite input appear there as Markov kernels, `ProbabilityTheory.Kernel`. The capacity of a channel, the test for a best law and the algorithm of this chapter were not found there. @exr:cpty-lean-half proves a small part. The preprint of July 2026 on the cycle of length 7 has a proof of its bound in Lean outside of Mathlib [@buys2026].
