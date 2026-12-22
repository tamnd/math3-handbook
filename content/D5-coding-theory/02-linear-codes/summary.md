---
title: Summary
---

- A linear code is a subspace of $\mathbb{F}_q^n$. An $[n, k]_q$ code has $q^k$ words and the rate $k/n$, and its minimum distance is its least nonzero weight.
- A generator matrix has a basis of $C$ as its rows. After row operations and a permutation of the positions it is $[\, I_k \mid A \,]$, and then $[\, -A^{\mathsf T} \mid I_{n-k} \,]$ is a parity check matrix.
- The minimum distance is the least number of dependent columns of $H$.
- The dual code has dimension $n - k$, and the dual of the dual is $C$. A binary self-orthogonal code has only even weights.
- The syndrome $H y^{\mathsf T}$ names the coset of $y$. A table of $q^{n-k}$ coset leaders gives a nearest codeword.
- There are $\binom{n}{k}_q$ codes with the parameters $[n, k]_q$. A nonzero word lies in a random one with probability $(q^k - 1)/(q^n - 1)$, and $mG$ is uniform for a random matrix $G$ and $m \ne 0$.
- Information set decoding guesses $k$ positions without errors. For general linear codes nearest codeword decoding is NP-hard.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n, k]_q$, $[n, k, d]_q$ | a linear code of length $n$, dimension $k$ and minimum distance $d$ over $\mathbb{F}_q$ | @sec:lcod-opening |
| $G$ | a generator matrix | @sec:lcod-generator |
| $\operatorname{Aut}(C)$ | the permutations of the positions that map $C$ onto itself, $C$ binary | @sec:lcod-generator |
| $H$ | a parity check matrix | @sec:lcod-parity |
| $C^{\perp}$ | the dual code | @sec:lcod-dual |
| $s(y)$ | the syndrome $H y^{\mathsf T}$ | @sec:lcod-syndrome |
| $e(s)$ | the chosen leader of the coset with the syndrome $s$ | @sec:lcod-syndrome |
| $\binom{n}{k}_q$ | the number of $[n, k]_q$ codes | @sec:lcod-counting |
