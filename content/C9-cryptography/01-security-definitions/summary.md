---
title: Summary
---

- A symmetric cipher is a triple $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ (@def:secd-cipher), and only its key is secret (@def:secd-kerckhoffs). Letter counts break the substitution cipher with its $26!$ keys, and the index of coincidence finds the period of a Vigenère text (@alg:secd-coincidence).
- Perfect secrecy says that message and ciphertext are independent, or that the ciphertexts of any two messages have one law (@prop:secd-perfect-forms).
- The one-time pad on a finite group is perfectly secret (@thm:secd-one-time-pad). Every perfectly secret cipher has at least as many keys as messages (@thm:secd-shannon).
- A security game fixes what the adversary may do, what it sees and when it wins (@def:secd-game). The advantage of a guess is half the difference of the two worlds (@prop:secd-two-forms).
- The best distinguisher of two laws has the total variation distance as advantage (@prop:secd-tv-optimal), and no map raises it (@prop:secd-tv-map).
- In a hybrid argument with $k$ steps some step has at least $1/k$ of the advantage, and a random step has exactly this mean (@thm:secd-hybrid).
- Efficient means polynomial time in $\lambda$, and negligible means below each $\lambda^{-c}$ in the end (@def:secd-efficient, @def:secd-negligible). Sums need one common bound (@prop:secd-negligible-rules).
- A reduction turns an adversary into a solver of another problem, with a cost and a loss (@def:secd-reduction). Security for one message gives semantic security with loss 2 (@thm:secd-semantic).
- Two games that agree outside $F$ differ by at most $\Pr[F]$ (@lem:secd-difference).
- A majority of $\log(1/\delta)/(2\varepsilon^2)$ runs makes a guess right except with probability at most $\delta$ (@thm:secd-amplify).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ | a cipher, with its algorithms for keys, encryption and decryption | @sec:secd-opening |
| $x \leftarrow S$ | a random choice, uniform from a finite set $S$ | @sec:secd-opening |
| $m \oplus k$ | the xor of two words of the same length, their sum modulo 2 bit by bit | @sec:secd-perfect |
| $\Pr[A]$ | the probability of an event in a security game | @sec:secd-games |
| $\mathsf{G}$ | a security game | @sec:secd-reductions |
| $\mathcal{A}$, $\mathcal{C}$ | an adversary and the challenger of a security game | @sec:secd-games |
| $\mathrm{Adv}(\mathcal{A})$ | the advantage of an adversary or of a distinguisher | @sec:secd-games |
| $\Delta(X, Y)$ | the total variation distance of two laws | @sec:secd-distinguish |
| $H_i$ | the hybrids $H_0, \ldots, H_k$ of a hybrid argument | @sec:secd-distinguish |
| $\lambda$, $1^\lambda$ | the security parameter, and the word of $\lambda$ ones that every algorithm gets | @sec:secd-efficient |
| $\mathcal{B}$ | a reduction, an adversary that runs another adversary | @sec:secd-reductions |
