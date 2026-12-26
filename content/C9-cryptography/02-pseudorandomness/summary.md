---
title: Summary
---

- Linear generators are predictable: $2n$ terms of a linear recurrence of order $n$ give all later terms (@prop:owfn-linear-fails). A secure pseudorandom generator is one that no efficient distinguisher tells from uniform (@def:owfn-prg).
- A one-way function is easy to compute and hard to invert on random inputs (@def:owfn-one-way). Squaring permutes the squares modulo $N = pq$ with $p \equiv q \equiv 3 \pmod 4$ (@prop:owfn-squares).
- The bit $\langle x, r \rangle$ is hard-core for $(f(x), r)$ when $f$ is one-way (@thm:owfn-goldreich-levin). The decoder guesses $\ell$ products and uses $2^\ell - 1$ pairwise independent words (@alg:owfn-goldreich-levin).
- A one-way permutation with a hard-core bit gives a generator with one more bit (@thm:owfn-prg-permutation), and a chain of $\ell$ steps gives $\ell$ more bits with the loss $\ell$ (@prop:owfn-stretch).
- A generator is secure exactly when no efficient predictor finds the next bit, with the loss $\ell$ (@thm:owfn-next-bit).
- The Blum-Blum-Shub generator outputs the low bits of repeated squares modulo $N$ (@def:owfn-bbs), and a predictor would decide squares in $J_N$ (@prop:owfn-bbs).
- The GGM tree turns a generator that doubles its input into a pseudorandom function on words of $n$ bits, with the loss $qn$ (@thm:owfn-ggm). All inputs need the same length.
- A random permutation and a random function on $N$ points differ by at most $q(q-1)/(2N)$ after $q$ queries (@lem:owfn-switching).
- A Feistel round is a bijection for any round function (@prop:owfn-feistel). One and two rounds fail (@prop:owfn-two-rounds), and three rounds with independent pseudorandom functions give a pseudorandom permutation (@thm:owfn-luby-rackoff).
- One-way functions, secure generators, pseudorandom functions and pseudorandom permutations are equivalent as assumptions (@sec:owfn-luby-rackoff). One arrow, @prop:owfn-hill, is stated without proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G$ | a pseudorandom generator, which stretches a seed of $\lambda$ bits to $\ell(\lambda)$ bits | @sec:owfn-opening |
| $\ell$ | the stretch of a generator, the length of its output for a seed of $\lambda$ bits | @sec:owfn-opening |
| $\mathcal{D}$ | a distinguisher, an algorithm that sees a sample and returns one bit | @sec:owfn-opening |
| $Q_N$ | the set of the squares of the units modulo $N$ | @sec:owfn-one-way |
| $\langle x, r \rangle$ | the inner product of two words of $n$ bits modulo 2 | @sec:owfn-hard-core |
| $\mathcal{P}$ | a predictor, the adversary of the next-bit test | @sec:owfn-next-bit |
| $J_N$ | the set of the units modulo $N$ whose Jacobi symbol is 1 | @sec:owfn-next-bit |
| $F_k$ | the keyed function $F$ with the key $k$, a map from words of $n$ bits to words of $m$ bits | @sec:owfn-functions |
| $\Phi_f$ | the Feistel round $(L, R) \mapsto (R, L \oplus f(R))$ with the round function $f$ | @sec:owfn-permutations |
