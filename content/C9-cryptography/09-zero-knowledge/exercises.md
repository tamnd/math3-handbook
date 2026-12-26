---
title: Exercises
---

::: exercise exr:zkpf-hand-run {level=1}
Let $G_0$ be the path $0, 1, 2, 3$, and let $G_1 = \sigma(G_0)$ with $\sigma = (2, 0, 3, 1)$, which sends vertex $i$ to the entry in place $i$. Run one round of the proof for graph isomorphism of Section 9.2 by hand, with $\pi = (3, 1, 0, 2)$. List the edges of $G_1$ and of $H = \pi(G_0)$. Give the answer of the prover for $c = 0$ and for $c = 1$, and check both.
:::

::: exercise exr:zkpf-pedersen-open {level=1}
In the running group, with $g = 4$ and $h = 9$, compute $\mathrm{Com}(3; 10)$, $\mathrm{Com}(4; 20)$ and $\mathrm{Com}(7; 30)$ of @eq:zkpf-pedersen. Check that the product of the first two is the third, and explain why.
:::

::: exercise exr:zkpf-rounds {level=1}
The proof for a 3-coloring of Section 9.4 runs on a graph with 15 edges. Find the least number of rounds that brings the soundness error below $2^{-20}$. Compare with the 402 rounds for $2^{-40}$ in @ex:zkpf-petersen.
:::

::: exercise exr:zkpf-leak {level=2}
In the proof for graphs that are not isomorphic (@prop:zkpf-non-isomorphism), a verifier $\mathcal{V}^*$ gets a graph $H$ as its advice. It sends $H$ in place of $\pi(G_b)$.

1. What does $\mathcal{V}^*$ learn from the answer of the honest prover when $H$ is isomorphic to $G_0$ or to $G_1$?
2. Suppose that a simulator for $\mathcal{V}^*$ exists in the perfect or the statistical sense of @def:zkpf-zero-knowledge. Show that it gives an algorithm with expected polynomial time that, for non-isomorphic $G_0, G_1$ and a graph $H$ isomorphic to one of them, finds which one, except with negligible probability.
:::

::: exercise exr:zkpf-parallel {level=2}
Run $k$ rounds of the proof for graph isomorphism at once: the prover sends $H_1, \dots, H_k$, the verifier sends $c \in \{0, 1\}^k$, and the prover answers each copy. Show that for graphs that are not isomorphic every prover passes with probability at most $2^{-k}$.
:::

::: exercise exr:zkpf-not-both {level=2}
Prove @prop:zkpf-not-both. For the first part, let the unbounded adversary commit to $m$ honestly and search for a second opening. Why must such an opening exist when the hiding is perfect?
:::

::: exercise exr:zkpf-elgamal-commitment {level=2}
Consider the box $\mathrm{Com}_h(m; r) = (g^r, g^m h^r)$ of @eq:zkpf-elgamal-commitment, with $h$ uniform in the group.

1. Show that it binds perfectly.
2. Turn an adversary with advantage $\delta$ in the hiding game into a distinguisher for the decisional Diffie-Hellman problem (@def:dlgc-ddh) with advantage $\delta$.
:::

::: exercise exr:zkpf-dleq {level=2}
Prove that the protocol of equal logarithms with the check @eq:zkpf-dleq is a Sigma protocol (@def:zkpf-sigma). Give the extractor and the simulator.
:::

::: exercise exr:zkpf-or {level=2}
Prove @prop:zkpf-or. Show completeness, special soundness from two transcripts with $e \ne e'$, and the simulator. Then show that the transcripts of an honest run have the same law for $b = 0$ and $b = 1$.
:::

::: exercise exr:zkpf-schwartz-zippel {level=2}
Prove @lem:zkpf-schwartz-zippel by induction on the number $m$ of variables. Write $f = \sum_{i=0}^{k} f_i X_m^i$ with $f_k \ne 0$, and split the event $f = 0$ by whether $f_k = 0$ at the first $m - 1$ coordinates.
:::

::: exercise exr:zkpf-compute {level=2}
Write a program for the simulator of @alg:zkpf-isomorphism with $G_0$ the path $0, 1, 2, 3$ and $\sigma = (2, 0, 3, 1)$. The verifier asks $c = 1$ exactly when $H$ contains the edge $01$. Make 10000 rounds and count the tries. Compare the mean number of tries in a round, and the number of rounds with each of the 12 copies $H$, with what you expect.
:::

::: exercise exr:zkpf-squares {level=3}
Let $N$ be a product of two distinct odd primes, and let the statement be a unit $x$ modulo $N$ that is a square, with a witness $w$ such that $w^2 \equiv x$. The prover sends $a = k^2$ for a uniform unit $k$. The verifier sends $c \in \{0, 1\}$, and the prover answers $z = k w^c$. The verifier checks that $x$ and $a$ are units and that $z^2 \equiv a x^c$.

1. Run the round with $N = 77$, $w = 10$, $k = 4$ and $c = 1$.
2. Show special soundness and give a simulator as in Section 9.2.
3. Show that $k$ rounds in sequence give a perfect zero-knowledge proof with soundness error $2^{-k}$.
:::

::: exercise exr:zkpf-weak-fs {level=3}
Generalize @ex:zkpf-weak-fs. Let the hash of the proof of equal logarithms take only $(a_1, a_2)$.

1. Show that for any $k_1 \ne k_2$ and $z$ with $e = H(a_1, a_2) \ne 0$, the cheater of the example finds $(A, B)$ with $\log_g A \ne \log_h B$ that passes the check.
2. Explain why the proof of soundness in @thm:zkpf-fiat-shamir needs $x$ in the input of $H$.
:::

::: exercise exr:zkpf-vote {level=3}
Three voters use the key $h = 1777 = 4^{456}$ of @ex:zkpf-vote. They vote $1, 0, 1$ with $r = 300, 17, 600$.

1. Compute the three boxes of @eq:zkpf-vote and their product.
2. The authority knows $x = 456$. Decrypt the product and find the sum of the votes.
3. The authority publishes $D = C_1^x$ of the product box. Which statement of equal logarithms shows that $D$ is right, and why does it not show $x$?
:::

::: exercise exr:zkpf-naor {level=3}
Prove @prop:zkpf-naor. For hiding, turn an adversary in the hiding game into a distinguisher for the generator $G$, by a hybrid with a uniform string in place of $G(s)$.
:::

::: exercise exr:zkpf-gmw-parallel {level=4}
Consider the proof for a 3-coloring of Section 9.4 with $k$ copies in parallel: all boxes in one message, then $k$ edges, then $k$ openings.

1. Show that the soundness error is $(1 - 1/\lvert E \rvert)^k$.
2. Let the boxes be as in @thm:zkpf-coloring. Show that the parallel form is computational zero-knowledge for the honest verifier.
3. Explain why the simulator of @thm:zkpf-coloring needs about $\lvert E \rvert^k$ tries for a verifier that computes its edges from the boxes.
:::

::: exercise exr:zkpf-bulletproofs {level=4}
A prover wants to show that a committed number $v$ lies in $[0, 2^n)$.

1. Let $\mathbf{a}$ be the vector of the $n$ binary digits of $v$. Show that $v = \langle \mathbf{a}, \mathbf{2}^n \rangle$ with $\mathbf{2}^n = (1, 2, \dots, 2^{n-1})$, and that $a_i (a_i - 1) = 0$ for each $i$.
2. Show that if some $a_i (a_i - 1) \ne 0$, then $\sum_i y^i a_i (a_i - 1) = 0$ for a uniform $y \in \mathbb{Z}/q\mathbb{Z}$ with probability at most $n/q$.
3. A range proof sends a fixed number of group elements and numbers, and then runs @alg:zkpf-inner-product on vectors of length $n$. Count the group elements, and compare with $n$ proofs that each $a_i$ is 0 or 1 by @alg:zkpf-or.
:::

::: exercise exr:zkpf-lean {level=2 lean=true}
@lem:zkpf-schwartz-zippel for one variable over a finite field says that a nonzero polynomial of degree $d$ has at most $d$ zeros. Prove it in Lean. Mathlib has `Polynomial.card_roots'`, which says that the multiset of roots has at most `p.natDegree` elements.

```lean
example {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (p : Polynomial F) (hp : p ≠ 0) :
    (Finset.univ.filter (fun x => p.eval x = 0)).card ≤ p.natDegree := by
  sorry
```
:::
