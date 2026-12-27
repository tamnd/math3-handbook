---
title: Notes
---

## History

Ralph Hartley wrote in 1928 that the information which a system can send is proportional to the width of its band times the time [@hartley1928]. He measured information by a logarithm of the number of possible messages, and he had no law for the noise.

Claude Shannon's paper of 1948 has the entropy of a density and the normal law as the one with the largest entropy. The formula $W \log \frac{P + N}N$ is its Theorem 17, and the entropy power inequality is its Theorem 15 [@shannon1948]. In 1949 he gave the picture of @fig:gchn-spheres, with codewords in a ball and small balls of noise [@shannon1949b]. There he calls the sampling theorem common knowledge in the communication art. He names J. M. Whittaker, Harry Nyquist, Dennis Gabor and W. R. Bennett for it. The same paper shares the power among frequencies with different noise, with a picture like @fig:gchn-water.

Shannon's argument for the entropy power inequality was not complete. A. J. Stam proved it in 1959 [@stam1959], and N. M. Blachman gave a version of this proof in 1965 [@blachman1965]. Olivier Rioul's paper compares these proofs and gives a new one [@rioul2011]. Yury Polyanskiy's thesis of 2010 treats the Gaussian channel for words of finite length. It has the theorem on the mean power behind @exr:gchn-mean-power [@polyanskiy2010b].

## Where it goes

Chapter 11 asks how many bits describe a normal variable up to a given mean square error, and the answer looks like $C$ read backwards. Chapter 12 has two senders on one channel with normal noise and uses @lem:gchn-product-bound for its converse. C4 (Optimization) finds the water level by the conditions of Karush, Kuhn and Tucker. N8 (Fourier Analysis) proves the sampling theorem.

The next term after $nC$ is $-\sqrt{nV} \, Q^{-1}(\delta)$ for an allowed error $\delta$, as in @cor:ccth-dispersion. For the power constraint of this chapter $V$ is the number of @eq:gchn-dispersion [@polyanskiy2010].

## Other books

Cover and Thomas treat differential entropy in Chapter 8, the Gaussian channel in Chapter 9 and the entropy power inequality in Chapter 17 [@coverthomas2006]. Polyanskiy and Wu have the entropy power inequality in Section 3.8, Gaussian channels in Chapter 20 and the energy for one bit in Chapter 21 [@polyanskiywu2025].

## Lean

Mathlib has the normal law as `ProbabilityTheory.gaussianReal` and the divergence of two measures as `InformationTheory.klDiv` [@mathlib2026]. Differential entropy and the Gaussian channel were not found there. The inequality `Real.log_le_sub_one_of_pos` is behind nearly every proof of this chapter. @exr:gchn-lean-water uses it for two channels.
