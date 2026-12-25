---
title: Three moves
---

Schnorr's protocol of Section 8.4 has three moves: a commitment, a challenge and an answer. Two facts made it useful. Anybody can make accepting transcripts if the challenge is known first, and two answers to one commitment give the secret. This section names this shape, proves that the second fact makes it a proof of knowledge, and joins two such protocols into a proof of one of two statements.

## Sigma protocols

Let $R$ be a relation whose pairs $(x, w)$ can be checked in polynomial time in $\lvert x \rvert$. We call $x$ the statement and $w$ a witness for it.

::: definition def:zkpf-sigma (Sigma protocol)
A **Sigma protocol** for $R$ with a finite challenge set $\mathcal{C}$ is a pair of efficient algorithms, a prover $\mathcal{P}$ that gets $(x, w)$ and a verifier $\mathcal{V}$ that gets $x$. A run has three moves.

1. $\mathcal{P}$ draws coins and sends a first message $a$.
2. $\mathcal{V}$ sends a challenge $e$, drawn uniformly from $\mathcal{C}$.
3. $\mathcal{P}$ sends an answer $z$.

Then $\mathcal{V}$ accepts or rejects by a deterministic check of $(x, a, e, z)$. The triple $(a, e, z)$ is a transcript, and it is accepting if the check passes. The protocol has three properties.

1. Completeness: for $(x, w) \in R$, every honest run is accepted.
2. Special soundness: an efficient algorithm $\mathcal{E}$ gets $x$ and two accepting transcripts $(a, e, z)$ and $(a, e', z')$ with $e \ne e'$, and outputs $w$ with $(x, w) \in R$.
3. Special honest-verifier zero knowledge: an efficient algorithm $\mathcal{S}$ gets $x$ and $e \in \mathcal{C}$, and outputs $(a, z)$. For each $(x, w) \in R$ and each $e \in \mathcal{C}$, the triple $(a, e, z)$ has the law of an honest run with the challenge $e$.
:::

The name comes from the three arrows of a run, which zigzag like the letter $\Sigma$. Schnorr's protocol (@def:dsig-identification) is the model. The statement is $x = y$ in a group of prime order $q$ with generator $g$, and a witness is $w$ with $y = g^w$. The prover sends $a = g^k$ for a uniform $k$, and answers $z = k + e w \bmod q$. The check is $g^z = a \, y^e$, as in @eq:dsig-schnorr-check. Special soundness is @eq:dsig-extract: from $g^z y^{-e} = g^{z'} y^{-e'}$ we get $w = (z - z')(e - e')^{-1} \bmod q$. For the simulator, draw a uniform $z$ and put $a = g^z y^{-e}$, as in @eq:dsig-simulate. Section 8.4 proves that $(a, e, z)$ then has the law of an honest run.

::: example ex:zkpf-schnorr-simulated (A simulated transcript)
Take the running group, with $P = 2039$, $q = 1019$, $g = 4$, and the key $y = 4^{123} \bmod 2039 = 572$ of @ex:dsig-two-runs. The simulator gets $e = 5$, draws $z = 500$ and computes $a = 4^{500} \cdot 572^{-5} \bmod 2039 = 1626$. The check holds: $4^{500} \bmod 2039 = 277$, and $1626 \cdot 572^5 \bmod 2039 = 277$.

An honest prover sends the same transcript when its nonce is $k = \log_4 1626 = 904$, since $904 + 5 \cdot 123 = 1519 \equiv 500 \pmod{1019}$. Each $z$ belongs to exactly one nonce in this way. So the simulator and the honest prover give each transcript $(a, 5, z)$ the probability $1/1019$.
:::

The third property speaks only about the honest verifier, who draws $e$ independently of $a$. A verifier who computes $e$ from $a$ is harder to simulate. The method of Section 9.2 guesses the challenge, and a guess is right only with probability $1/\lvert\mathcal{C}\rvert$. With $\mathcal{C} = \{0, 1\}$ the guess is right half of the time, and the proof of graph isomorphism of Section 9.2 is a Sigma protocol of this kind. Section 9.6 makes use of the weak point: when $e$ is a hash of $a$, the verifier is not needed at all.

## Proofs of knowledge

Soundness says that a false statement is rarely accepted. For Schnorr's protocol this says nothing, since every $y$ in the group has a logarithm. The claim of the prover is stronger: it knows a witness. We make this exact by an algorithm that gets the witness out of every prover that convinces the verifier.

Let $\mathcal{P}^*$ be any prover, with no bound on its time. Fix its coins $\rho$. Then its first message $a$ is a function of $\rho$, and its answer $z$ is a function of $\rho$ and $e$. An algorithm has rewinding access to $\mathcal{P}^*$ if it can choose $\rho$, ask for $a$, and ask for the answer to each challenge of its choice, with the same $\rho$. Each such call counts as one step.

::: definition def:zkpf-knowledge (Proof of knowledge)
Let $(\mathcal{P}, \mathcal{V})$ be a protocol for $R$, and let $\kappa \in [0, 1)$. It is a **proof of knowledge** with knowledge error $\kappa$ if there is an algorithm $\mathcal{K}$ with the following property. For every prover $\mathcal{P}^*$ and every $x$, let $\varepsilon$ be the probability that $\mathcal{P}^*$ makes $\mathcal{V}$ accept on $x$. If $\varepsilon > \kappa$, then $\mathcal{K}$ with rewinding access to $\mathcal{P}^*$ outputs $w$ with $(x, w) \in R$ with probability at least $(\varepsilon - \kappa)^2$, in time polynomial in $\lvert x \rvert$. The algorithm $\mathcal{K}$ is a **knowledge extractor**.
:::

If $x$ has no witness, then the extractor cannot succeed. So no prover passes with probability above $\kappa$, and a proof of knowledge has soundness error at most $\kappa$. An extractor that succeeds with probability $\delta$ can be run again with new coins. After about $1/\delta$ runs it succeeds with probability above $1/2$.

::: theorem thm:zkpf-knowledge (Special soundness gives knowledge)
A Sigma protocol for $R$ with a challenge set of $N$ elements is a proof of knowledge with knowledge error $1/N$.
:::

::: proof
The extractor $\mathcal{K}$ draws coins $\rho$ for $\mathcal{P}^*$ and two challenges $e, e'$, uniformly and independently from $\mathcal{C}$. It asks for $a$, for the answer $z$ to $e$ and for the answer $z'$ to $e'$. If both transcripts $(a, e, z)$ and $(a, e', z')$ are accepting and $e \ne e'$, it outputs $\mathcal{E}(x, (a, e, z), (a, e', z'))$. Else it outputs "fail". It makes three calls to $\mathcal{P}^*$, so it runs in polynomial time. When it does not fail, its output is a witness, by special soundness.

For fixed coins $\rho$, let $p(\rho)$ be the fraction of the challenges $e \in \mathcal{C}$ for which the transcript of $\mathcal{P}^*$ is accepting. Then $\varepsilon = \mathbf{E}[p(\rho)]$. Given $\rho$, the challenges $e$ and $e'$ are independent, so both transcripts are accepting with probability $p(\rho)^2$. The event $e = e'$ with an accepting transcript has probability $p(\rho)/N$ given $\rho$. So
$$ \Pr[\mathcal{K} \text{ succeeds}] = \mathbf{E}\Bigl[p(\rho)^2 - \frac{p(\rho)}{N}\Bigr] \ge \varepsilon^2 - \frac{\varepsilon}{N} , $$ {#eq:zkpf-rewind}
where the step uses $\mathbf{E}[p(\rho)^2] \ge \mathbf{E}[p(\rho)]^2$, Jensen's inequality (@thm:jensen) for the convex function $t \mapsto t^2$. For $\varepsilon \ge 1/N$,
$$ \varepsilon^2 - \frac{\varepsilon}{N} - \Bigl(\varepsilon - \frac{1}{N}\Bigr)^2 = \frac{1}{N}\Bigl(\varepsilon - \frac{1}{N}\Bigr) \ge 0 . $$
So $\mathcal{K}$ succeeds with probability at least $(\varepsilon - 1/N)^2$.
:::

The bound $\varepsilon(\varepsilon - 1/N)$ of @eq:zkpf-rewind is the forking lemma (@lem:dsig-forking) with one hash query. The extractor is not a possible verifier, since a verifier cannot start the prover again from a saved state. In this way the extractor is like the simulator of Section 9.2: both get their power from rewinding. @fig:zkpf-extractor shows the two runs and the averaging step.

::: figure fig:zkpf-extractor {fig=c9-zkpf-extractor width=0.95}
(a) The extractor for Schnorr's protocol with the numbers of @ex:dsig-two-runs. One first message $a = 360$ gets two challenges, the answers $692$ and $165$ pass, and $w = (692 - 165)/(5 - 9) \bmod 1019 = 123$. (b) A table for a cheating prover with 16 values of its coins (rows) and $N = 8$ challenges (columns). A filled cell is an accepting transcript, and 75 of the 128 cells are filled, so $\varepsilon = 75/128 \approx 0.59$. The extractor picks a row and two columns. It succeeds when they are distinct and both filled, with probability $99/256 \approx 0.39$. The bound @eq:zkpf-rewind gives $\varepsilon(\varepsilon - 1/8) = 4425/16384 \approx 0.27$.
:::

## Equal logarithms and one of two statements

Sigma protocols exist for many relations of the group. The protocol of Chaum and Pedersen [@chaumpedersen1993] proves that two logarithms are equal. The statement is $(h, A, B)$ with $h \in G$, and a witness is $w$ with $A = g^w$ and $B = h^w$.

1. The prover draws a uniform $k \in \mathbb{Z}/q\mathbb{Z}$ and sends $a = (a_1, a_2) = (g^k, h^k)$.
2. The verifier sends a uniform $e \in \mathbb{Z}/q\mathbb{Z}$.
3. The prover sends $z = k + e w \bmod q$.

The verifier accepts if
$$ g^z = a_1 A^e \quad \text{and} \quad h^z = a_2 B^e . $$ {#eq:zkpf-dleq}
It is Schnorr's protocol run twice with one nonce and one challenge. @exr:zkpf-dleq proves the three properties. For example, the box $(C_1, C_2) = (g^r, g^m h^r)$ of @eq:zkpf-elgamal-commitment holds $m = 0$ exactly when $(h, C_1, C_2)$ is a true statement with the witness $r$. So the prover shows that $m = 0$ and does not show $r$.

Now let $R_0$ and $R_1$ be relations with Sigma protocols that share the challenge set $\mathbb{Z}/q\mathbb{Z}$. The statement $(x_0, x_1)$ holds if $x_0$ has a witness for $R_0$ or $x_1$ has a witness for $R_1$. The prover knows a witness $w$ for one side $b$. It runs that side honestly and simulates the other side, with a challenge that it chooses first.

::: algorithm alg:zkpf-or (A proof of one of two statements)
1. input: statements $x_0, x_1$; for the prover, a side $b \in \{0, 1\}$ and a witness $w$ for $x_b$
2. $\mathcal{P}$: draw a uniform $e_{1-b} \in \mathbb{Z}/q\mathbb{Z}$ and run the simulator of side $1 - b$ on it to get $(a_{1-b}, z_{1-b})$
3. $\mathcal{P}$: run the first move of side $b$ with $w$ to get $a_b$, and send $(a_0, a_1)$
4. $\mathcal{V}$: send a uniform $e \in \mathbb{Z}/q\mathbb{Z}$
5. $\mathcal{P}$: put $e_b := e - e_{1-b}$, answer $e_b$ on side $b$ to get $z_b$, and send $(e_0, z_0, e_1, z_1)$
6. $\mathcal{V}$: accept if $e_0 + e_1 = e$ and $(a_i, e_i, z_i)$ is accepting for side $i$, for $i = 0$ and $i = 1$
:::

::: proposition prop:zkpf-or (Proofs of one of two statements)
@alg:zkpf-or is a Sigma protocol for the relation of pairs $(x_0, x_1)$ with a witness for $x_0$ or for $x_1$. Its transcripts have the same law for $b = 0$ and for $b = 1$, when both sides have witnesses.
:::

The proof is @exr:zkpf-or. This construction is due to Cramer, Damgård and Schoenmakers [@cramer1994]. The check $e_0 + e_1 = e$ is the heart of it. The prover can choose one of the two challenges, but not both, so it must answer one side honestly. The second claim says that the verifier cannot tell which side the prover knows. @fig:zkpf-or shows the split for the vote of Section 9.6, where each side is a proof of equal logarithms.

::: figure fig:zkpf-or {fig=c9-zkpf-or width=0.95}
The split challenge in the vote of Section 9.6. The vote is $(C_1, C_2) = (522, 701) = (4^{300}, 4 \cdot 1777^{300})$ under the key $h = 1777$. Side 0 claims $\log_g C_1 = \log_h C_2$ and is false. Side 1 claims $\log_g C_1 = \log_h (C_2/g)$ and is true. The prover chose $e_0 = 128$ and $z_0 = 344$ and computed $a_0$. The challenge $e = 840$ then fixes $e_1 = 712$, and the true side answers $z_1 = 51$. The program checks both sides by @eq:zkpf-dleq.
:::

::: check chk:zkpf-sigma
1. In Schnorr's protocol with $y = 572$ in the running group, the simulator gets $e = 2$ and draws $z = 10$. Compute $a$, and the nonce for which an honest prover sends the same transcript.
2. A cheating prover passes Schnorr's protocol with $N = 8$ challenges with probability $1/2$. Bound from below the probability that the extractor of @thm:zkpf-knowledge succeeds.
3. In @alg:zkpf-or, suppose that the verifier does not check $e_0 + e_1 = e$. How does a prover with no witness pass?
:::
