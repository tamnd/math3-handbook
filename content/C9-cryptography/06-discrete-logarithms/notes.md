---
title: Notes
---

## History

Diffie and Hellman published the exchange in 1976, in the paper that also proposed public keys [@diffie1976]. ElGamal turned it into encryption and signatures in 1985 [@elgamal1985]. Pollard gave the rho and kangaroo methods for indices in 1978 [@pollard1978], and Adleman proved a subexponential bound for index calculus in 1979 [@adleman1979]. Shoup proved the generic lower bound in 1997 [@shoup1997]. Cramer and Shoup gave the first practical scheme that is secure under chosen ciphertexts without random oracles in 1998 [@cramershoup1998]. Shor found the quantum algorithm in 1994; the journal version appeared in 1997 [@shor1997]. The Logjam study of 2015 showed how much one precomputation for a shared prime is worth [@adrian2015].

## Where it goes

Chapter 7 puts these ideas on elliptic curves, where for curves over prime fields no analogue of index calculus is known, and the groups can be small. Chapter 8 signs the messages of the exchange, which answers @prop:dlgc-man-in-the-middle, and the Schnorr signature there rests on the discrete logarithm. Chapter 9 builds commitments and proofs of knowledge on the discrete logarithm, with Schnorr's exchange as the model. Part IV of the volume builds schemes for which no quantum attack is known as of 2026.

## Other books

[@katzlindell2020, Chapters 9 to 12] covers this material at a slower pace. [@bonehshoup2023, Chapters 10, 11, 12 and 16] states the results with exact advantages and has many exercises.
