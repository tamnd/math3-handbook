---
title: Summary
---

- An interactive proof is complete, and every prover, with no bound on its time, makes a false statement pass with probability at most the soundness error (@def:zkpf-interactive-proof). With $k$ rounds in sequence the error is $\varepsilon^k$.
- For two graphs that are not isomorphic, the verifier hides a bit in a copy, and the prover finds it (@prop:zkpf-non-isomorphism).
- A proof is zero-knowledge if a simulator, which has no witness, makes the view of each efficient verifier, in the perfect, the statistical or the computational sense (@def:zkpf-zero-knowledge).
- The proof for graph isomorphism is perfect zero-knowledge. Its simulator guesses the challenge and tries again when the guess is wrong, 2 tries a round on average (@alg:zkpf-isomorphism, @thm:zkpf-graph-isomorphism).
- A commitment scheme hides the message and binds the committer to it (@def:zkpf-commitment). Pedersen's box $g^m h^r$ hides perfectly and binds if discrete logarithms are hard (@thm:zkpf-pedersen). Naor's box from a generator binds statistically and hides computationally (@prop:zkpf-naor). No scheme does both perfectly (@prop:zkpf-not-both).
- With binding boxes, a proof for a 3-coloring has soundness error $1 - 1/\lvert E \rvert$ in a round, and it is computational zero-knowledge (@alg:zkpf-coloring, @thm:zkpf-coloring). Every statement with an efficient check reduces to a 3-coloring.
- A Sigma protocol has three moves, an extractor from two answers to one first message, and a simulator for the honest verifier (@def:zkpf-sigma). Schnorr's protocol is the model.
- With $N$ challenges, a prover that passes with probability $\varepsilon$ lets a rewinding extractor find the witness with probability at least $\varepsilon^2 - \varepsilon/N$ (@def:zkpf-knowledge, @thm:zkpf-knowledge).
- One nonce and one challenge for two bases prove equal logarithms (@eq:zkpf-dleq). Splitting the challenge as $e_0 + e_1 = e$ proves one of two statements and hides which (@alg:zkpf-or, @prop:zkpf-or).
- The Fiat-Shamir transform puts $e = H(x, a)$ (@eq:zkpf-fiat-shamir). In the random oracle model it gives a non-interactive proof with soundness error $(Q + 1)/2^\ell$ (@def:zkpf-nizk, @thm:zkpf-fiat-shamir). The hash must take the statement and all public data, or a false statement passes (@ex:zkpf-weak-fs).
- An ElGamal box of a vote, with a proof that the vote is 0 or 1, can be checked by anyone, and the product of the boxes holds the sum (@eq:zkpf-vote, @prop:zkpf-vote).
- A nonzero polynomial of degree $d$ vanishes at a uniform point of $S^m$ with probability at most $d/\lvert S \rvert$ (@lem:zkpf-schwartz-zippel).
- The inner-product argument folds two vectors of length $n$ in $\log_2 n$ rounds and sends $2 \log_2 n$ group elements (@eq:zkpf-fold, @alg:zkpf-inner-product, @thm:zkpf-inner-product).
- A pairing moves a product into the exponent (@eq:zkpf-pairing). The commitment of Kate, Zaverucha and Goldberg is one point $f(s)P$, and an opening at $z$ is one point $q(s)P$ with $f - f(z) = (X - z) q$ (@eq:zkpf-kzg). It binds under the $d$-strong Diffie-Hellman assumption (@prop:zkpf-kzg).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{P}$, $\mathcal{V}$ | the honest prover and the honest verifier | @sec:zkpf-opening |
| $\mathcal{P}^*$, $\mathcal{V}^*$ | a prover or a verifier that may cheat | @sec:zkpf-opening |
| $\langle \mathcal{P}, \mathcal{V} \rangle(x)$ | the output of $\mathcal{V}$ after a run with $\mathcal{P}$ on the input $x$ | @sec:zkpf-opening |
| $L$, $R$ | a set of true statements, and a relation of statements and witnesses | @sec:zkpf-opening |
| $\varepsilon$ | the soundness error | @sec:zkpf-opening |
| $\pi(G)$ | the graph with the vertices of $G$ renamed by the permutation $\pi$ | @sec:zkpf-opening |
| $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ | the input, advice, random choices and received messages of $\mathcal{V}^*$ | @sec:zkpf-simulator |
| $\mathcal{S}$ | a simulator | @sec:zkpf-simulator |
| $\mathrm{Com}_{pk}(m; r)$ | the box of the message $m$ with the random string $r$ | @sec:zkpf-commitments |
| $G : \{0, 1\}^n \to \{0, 1\}^{3n}$ | a pseudorandom generator | @sec:zkpf-commitments |
| $\chi$ | a 3-coloring of a graph | @sec:zkpf-coloring |
| $\tau$ | a renaming of the three colors | @sec:zkpf-coloring |
| $(a, e, z)$ | a transcript of a Sigma protocol: first message, challenge, answer | @sec:zkpf-sigma |
| $\mathcal{E}$, $\mathcal{K}$ | the extractor from two transcripts, and the knowledge extractor | @sec:zkpf-sigma |
| $H(x, a)$ | the hash that replaces the challenge | @sec:zkpf-fiat-shamir |
| $Q$ | the number of queries to $H$ | @sec:zkpf-fiat-shamir |
| $Q_P$ | the number of requested proofs | @sec:zkpf-fiat-shamir |
| $\langle \mathbf{a}, \mathbf{b} \rangle$ | the inner product $\sum_i a_i b_i$ of two vectors | @sec:zkpf-short |
| $\mathbf{g}^{\mathbf{a}}$ | the product $g_1^{a_1} \cdots g_n^{a_n}$ | @sec:zkpf-short |
| $\hat{e}$ | a pairing with $\hat{e}(aP, bP) = \hat{e}(P, P)^{ab}$ | @sec:zkpf-kzg |
| $s$ | the secret point of the setup, which must be destroyed | @sec:zkpf-kzg |
