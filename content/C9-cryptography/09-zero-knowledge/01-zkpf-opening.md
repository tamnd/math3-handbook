---
title: Proofs as conversations
---

A proof in a book is a text that anyone can check line by line, and it convinces everyone who reads it. Is there anything else that a proof can be? Suppose that Peggy claims that two graphs $G_0$ and $G_1$ are not isomorphic. A list of all $n!$ relabelings of the vertices, each with an edge that it does not keep, is a proof in the book sense, but it is far too long for $n = 100$. Here is another way. Victor flips a coin in secret, relabels the graph $G_0$ or $G_1$ that the coin chose at random, and shows Peggy the result. If Peggy can always say which graph it came from, the two graphs differ. If they were isomorphic, the relabeled graph would carry no trace of the coin, and Peggy could only guess.

This proof is a conversation, and it convinces only the person who asks the questions. It may fail with a small probability. In exchange it can be much shorter than any known text, and later in this chapter it can hide everything but the fact that the statement is true.

## Interactive proofs

A statement is a string $x$, and the true statements form a set $L$ of strings. Two algorithms talk about $x$. The prover $\mathcal{P}$ wants to convince the verifier $\mathcal{V}$ that $x \in L$. They send messages in turns, both with their own random choices, and at the end $\mathcal{V}$ accepts or rejects. We write $\langle \mathcal{P}, \mathcal{V} \rangle(x)$ for the output of $\mathcal{V}$, a random variable with the values accept and reject.

::: definition def:zkpf-interactive-proof (Interactive proof)
An **interactive proof** for a set $L$ of strings is a pair $(\mathcal{P}, \mathcal{V})$ of algorithms that exchange messages on a common input $x$, where $\mathcal{V}$ is probabilistic with a running time polynomial in the length $\lvert x \rvert$. It has two properties, for a function $\varepsilon$ of $\lvert x \rvert$ with values in $[0, 1)$.

1. Completeness: for every $x \in L$, $\Pr[\langle \mathcal{P}, \mathcal{V} \rangle(x) = \text{accept}] = 1$.
2. Soundness: for every $x \notin L$ and every algorithm $\mathcal{P}^*$, with no bound on its time, $\Pr[\langle \mathcal{P}^*, \mathcal{V} \rangle(x) = \text{accept}] \le \varepsilon(\lvert x \rvert)$.

The number $\varepsilon$ is the **soundness error** of the proof.
:::

The verifier must be efficient, since it stands for a person who checks. The prover has no bound, so it can stand for a person who knows more than the verifier does. Completeness speaks about the honest prover, and soundness speaks about all provers, honest or not. Some books allow a small error in completeness too. The proofs of this chapter never need it. A proof with soundness error $\varepsilon = 1/2$ is useful only after repetition, as we see below.

When the prover is efficient, it needs help: a witness $w$ for $x$, such as a relabeling for two isomorphic graphs. Then $L$ is the set of $x$ that have a witness in a fixed relation $R$, and $\mathcal{P}$ gets $(x, w)$ with $(x, w) \in R$. Soundness still speaks about every $\mathcal{P}^*$ and every $x \notin L$.

## Two graphs that are not isomorphic

Graphs here have the vertex set $\{0, 1, \ldots, n - 1\}$. A permutation $\pi$ of the vertices sends a graph $G$ to the graph $\pi(G)$ with the edges $\pi(u)\pi(v)$ for the edges $uv$ of $G$. Two graphs are isomorphic when one is $\pi$ of the other for some $\pi$ (@def:graph-isomorphism). We write a permutation as the list $(\pi(0), \ldots, \pi(n - 1))$.

The proof for non-isomorphism has one round with three steps. The common input is a pair of graphs $G_0, G_1$ with $n$ vertices.

1. $\mathcal{V}$ draws a bit $b$ and a uniform permutation $\pi$ of the vertices, and sends $H = \pi(G_b)$.
2. $\mathcal{P}$ answers the bit $b'$ for which $H$ is isomorphic to $G_{b'}$. If $H$ is isomorphic to both, it answers 0.
3. $\mathcal{V}$ accepts if $b' = b$.

::: proposition prop:zkpf-non-isomorphism (The proof for two graphs that are not isomorphic)
If $G_0$ and $G_1$ are not isomorphic, the honest prover makes $\mathcal{V}$ accept with probability 1. If they are isomorphic, every prover $\mathcal{P}^*$ makes $\mathcal{V}$ accept with probability exactly $1/2$.
:::

::: proof
Let the graphs not be isomorphic. The graph $H = \pi(G_b)$ is isomorphic to $G_b$. It is not isomorphic to $G_{1-b}$, since an isomorphism would give one from $G_b$ to $G_{1-b}$. So the honest prover answers $b' = b$.

Let $G_1 = \tau(G_0)$ for a permutation $\tau$. For $b = 1$ we have $H = \pi(\tau(G_0)) = (\pi \circ \tau)(G_0)$. The map $\pi \mapsto \pi \circ \tau$ is a bijection of the set of permutations, so $\pi \circ \tau$ is uniform when $\pi$ is. Hence $H$ has the law of $\rho(G_0)$ for a uniform $\rho$, for $b = 0$ and for $b = 1$ alike. So $H$ is independent of $b$. The answer $b'$ of $\mathcal{P}^*$ is a function of $H$ and of the random choices of $\mathcal{P}^*$, which are independent of $b$ too. Hence, with $r$ for these choices,
$$ \Pr[b' = b] = \sum_{h, r} \Pr[H = h, R = r] \, \Pr[b = b'(h, r) \mid H = h, R = r] = \sum_{h, r} \Pr[H = h, R = r] \cdot \tfrac12 = \tfrac12 . $$
:::

So the proof of this section is an interactive proof for the set of pairs of graphs that are not isomorphic, with soundness error $1/2$. The honest prover needs to decide isomorphism, and the definition puts no bound on its time.

::: example ex:zkpf-path-star (One round with a path and a star)
Let $G_0$ be the path with the edges $01, 12, 23$ and $G_1$ the star with the edges $01, 02, 03$. Victor draws $b = 1$ and $\pi = (2, 0, 3, 1)$, and sends $H = \pi(G_1)$ with the edges $\pi(0)\pi(1) = 20$, $\pi(0)\pi(2) = 23$ and $\pi(0)\pi(3) = 21$, that is, $02, 12, 23$. Peggy sees the vertex 2 with three neighbors. The path has no vertex of degree 3, so she answers $b' = 1$, and Victor accepts. Here the degrees are enough. For other pairs Peggy may need much more work, and the proof allows it.
:::

## Repetition

Run the round $k$ times, one after the other, with a new $b$ and a new $\pi$ each time, and let $\mathcal{V}$ accept if $b' = b$ in all $k$ rounds. The honest prover still wins every round. For isomorphic graphs, fix any prover $\mathcal{P}^*$ and any messages of the first $i - 1$ rounds. Then the proof of @prop:zkpf-non-isomorphism applies to round $i$ with this history: the bit $b_i$ is new and uniform, and $H_i$ is independent of it. So round $i$ is won with probability exactly $1/2$ given the earlier rounds, and all $k$ rounds with probability $2^{-k}$. Forty rounds bring the error below $10^{-12}$.

The same argument works for every interactive proof with soundness error $\varepsilon$. In round $i$, the cheating prover with a fixed history is one more prover for the same $x \notin L$, so it wins with probability at most $\varepsilon$. Sequential repetition $k$ times gives soundness error $\varepsilon^k$. Repetition in parallel, with all $k$ rounds at once, saves time. For the proof of graph isomorphism in the next section it keeps the error $2^{-k}$ (@exr:zkpf-parallel), but Section 9.4 shows that it can lose another property.

::: check chk:zkpf-opening
1. In the proof for non-isomorphism, $G_0$ and $G_1$ are the same graph. Which answer does the honest prover give, and how often does $\mathcal{V}$ accept?
2. How many rounds bring the soundness error of the proof below $10^{-6}$?
3. A verifier forgets to keep $b$ secret and sends it with $H$. Which property of @def:zkpf-interactive-proof fails?
:::
