---
title: The simulator
---

The proof of Section 9.1 teaches the honest verifier nothing, since Victor knows the bit $b$ before Peggy answers. But a verifier who breaks the rules can learn. Victor may send a graph $H$ that he found somewhere else, and Peggy then tells him whether $H$ is isomorphic to $G_0$ (@exr:zkpf-leak). So a definition of "teaches nothing" must speak about every verifier, honest or not. This section gives the definition, and a proof that meets it.

## The proof for graph isomorphism

The common input is a pair of graphs $G_0, G_1$ with $n$ vertices. The prover knows a permutation $\sigma$ with $G_1 = \sigma(G_0)$. One round has four steps.

1. $\mathcal{P}$ draws a uniform permutation $\pi$ and sends $H = \pi(G_0)$.
2. $\mathcal{V}$ sends a bit $c$. The prover reads every message other than 0 as 1.
3. $\mathcal{P}$ sends $\psi = \pi$ if $c = 0$, and $\psi = \pi \circ \sigma^{-1}$ if $c = 1$.
4. $\mathcal{V}$ accepts if $\psi(G_c) = H$.

The honest prover always passes, since $(\pi \circ \sigma^{-1})(G_1) = \pi(G_0) = H$. If the graphs are not isomorphic, then $H$ is isomorphic to at most one of them, so for at least one value of $c$ no answer passes. The honest verifier draws $c$ uniformly and independently of $H$, so it accepts with probability at most $1/2$. With $k$ rounds in sequence the soundness error is $2^{-k}$, as in Section 9.1.

In each round the verifier sees $H$, a uniform copy of $G_0$, and a permutation that sends $G_0$ or $G_1$ to it. Victor could have made such a pair himself: draw $\psi$, and put $H = \psi(G_c)$. The only problem is the order. In the real round $H$ comes first and $c$ second, and a cheating Victor may choose $c$ by looking at $H$.

## Views and simulators

What a verifier has at the end of a conversation is its view: the input, its own random choices and the messages it received. Everything it computes later is a function of its view. So if an efficient machine without the witness can make views with the right law, the verifier could have run that machine itself, and the conversation taught it nothing.

::: definition def:zkpf-zero-knowledge (Zero knowledge)
Let $(\mathcal{P}, \mathcal{V})$ be an interactive proof for $L$, where $\mathcal{P}$ gets a witness $w$ with $(x, w) \in R$. Let $\mathcal{V}^*$ be any efficient algorithm that plays the verifier, with an extra input $z$, its advice. The view $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ is the list of $x$, $z$, the random choices of $\mathcal{V}^*$ and the messages that $\mathcal{V}^*$ receives from $\mathcal{P}(x, w)$. A simulator for $\mathcal{V}^*$ is an algorithm $\mathcal{S}$ that gets $(x, z)$ and runs in expected time polynomial in $\lvert x \rvert$. The proof is

1. perfect zero-knowledge if for every efficient $\mathcal{V}^*$ there is a simulator $\mathcal{S}$ such that $\mathcal{S}(x, z)$ has the same law as $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ for all $(x, w) \in R$ and all $z$;
2. statistical zero-knowledge if instead the total variation distance between the two laws is at most $\nu(\lvert x \rvert)$ for a negligible function $\nu$;
3. computational zero-knowledge if instead, for every efficient distinguisher $\mathcal{D}$, the advantage $\lvert \Pr[\mathcal{D}(x, w, z, \mathcal{S}(x, z)) = 1] - \Pr[\mathcal{D}(x, w, z, \mathrm{View}_{\mathcal{V}^*}(x, w, z)) = 1] \rvert$ is at most $\nu(\lvert x \rvert)$ for a negligible function $\nu$.

A **zero-knowledge proof** is an interactive proof with one of these three properties.
:::

The **simulator** gets neither the witness nor a conversation with the prover. It may run $\mathcal{V}^*$ as a subroutine, save its state, and start it again from a saved state. A real verifier cannot do this to the prover, and the simulator gets its power from this one difference. In the computational form the distinguisher also gets the witness $w$, so the simulated view must pass even a test that uses $w$. The words of @def:secd-indistinguishable fit with $\lvert x \rvert$ in place of $\lambda$. The definition asks for one simulator for each verifier. The verifier may run in any polynomial time, and the simulator may take longer by a polynomial factor.

The simulator for the proof above guesses the challenge before it makes the copy. If the verifier asks for the guessed bit, the simulator keeps the round. If not, it puts the verifier back to its saved state and tries again.

::: algorithm alg:zkpf-isomorphism (The simulator for the proof of graph isomorphism)
1. input: the graphs $G_0, G_1$ and a verifier $\mathcal{V}^*$ with a saved state, before the first message of a round
2. repeat:
3. $\quad$ draw a bit $c'$ and a uniform permutation $\psi$, and put $H := \psi(G_{c'})$
4. $\quad$ run $\mathcal{V}^*$ from the saved state on the message $H$, and let $c$ be its answer, read as 0 or 1
5. $\quad$ if $c = c'$, return the messages $H$ and $\psi$ and the new state of $\mathcal{V}^*$
6. $\quad$ otherwise forget the new state
:::

The listing has one real round and the simulator, for a verifier that is given as a rule from $H$ to $c$.

```go file=examples/C9/zkproofs/iso.go region=isomorphism
// Round runs one round of the proof that G1 = sigma(G0). The prover draws
// pi and sends H = pi(G0). The verifier v picks c. The prover answers psi
// with psi(G_c) = H: psi = pi for c = 0, and pi after sigma^-1 for c = 1.
func Round(g0, g1 Graph, sigma Perm, v Verifier, r *rand.Rand) (View, bool) {
    pi := RandomPerm(g0.N, r)
    h := pi.Apply(g0)
    c := v(h)
    psi := pi
    if c == 1 {
        psi = sigma.Inverse().Then(pi)
    }
    gc := []Graph{g0, g1}[c]
    return view(h, c, psi), psi.Apply(gc) == h
}

// Simulate makes a view without sigma. It guesses the challenge c', draws
// psi and sends H = psi(G_c'), and keeps the try if the verifier asks c'.
// It returns the view and the number of tries.
func Simulate(g0, g1 Graph, v Verifier, r *rand.Rand) (View, int) {
    for tries := 1; ; tries++ {
        c := r.IntN(2)
        psi := RandomPerm(g0.N, r)
        h := psi.Apply([]Graph{g0, g1}[c])
        if v(h) == c {
            return view(h, c, psi), tries
        }
    }
}
```

::: theorem thm:zkpf-graph-isomorphism (Graph isomorphism has a perfect zero-knowledge proof)
The proof for graph isomorphism with $k$ rounds in sequence is an interactive proof for the set of pairs of isomorphic graphs, with soundness error $2^{-k}$. It is perfect zero-knowledge. For a verifier that runs in time $t$, the simulator makes $2k$ tries on average, and its expected running time is $O(k(t + n^2))$.
:::

::: proof
Completeness and soundness were shown above. Fix an efficient verifier $\mathcal{V}^*$ and an advice $z$. The simulator $\mathcal{S}$ first draws the random choices $r$ of $\mathcal{V}^*$ as $\mathcal{V}^*$ would. Then it runs @alg:zkpf-isomorphism for round 1, 2, and so on up to round $k$, each time from the state that the round before left. At the end it returns $x$, $z$, $r$ and the messages $H_1, \psi_1, \ldots, H_k, \psi_k$.

Both the real view and the output of $\mathcal{S}$ start with $x$, $z$ and $r$ of the same law. By the chain rule of probability it is enough to compare one round at a time. Fix $r$ and the messages of the rounds before round $i$, and show that $(H_i, \psi_i)$ has the same law in both. With all this fixed, the answer of $\mathcal{V}^*$ in round $i$ is a function $c = f(H)$ of the copy $H$, with values 0 and 1. Let
$$ T = \{ (h, \psi) : \psi(G_{f(h)}) = h \} . $$
In the real round, $\pi$ is uniform among the $n!$ permutations, and the prover sends $h = \pi(G_0)$ and the $\psi$ of step 3. The pair $(h, \psi)$ lies in $T$. The map from $\pi$ to $(h, \psi)$ is a bijection onto $T$: from $(h, \psi) \in T$ we get $\pi = \psi$ if $f(h) = 0$ and $\pi = \psi \circ \sigma$ if $f(h) = 1$, and this $\pi$ sends $G_0$ to $h$ because $G_1 = \sigma(G_0)$. So the real pair is uniform on $T$, and $\lvert T \rvert = n!$.

In one try the simulator draws $(c', \psi)$ uniformly among $2 \cdot n!$ pairs, and it keeps the try exactly when $(\psi(G_{c'}), \psi) \in T$. Each element $(h, \psi)$ of $T$ comes from exactly one pair, the one with $c' = f(h)$. So a try is kept with probability $n!/(2 \cdot n!) = 1/2$, and the kept pair is uniform on $T$. This is the law of the real round. The number of tries in a round has a geometric law with mean 2, so $k$ rounds need $2k$ tries on average. A try costs $O(n^2)$ steps for $\psi$ and $H$, and at most $t$ for the run of $\mathcal{V}^*$, which gives the bound on the time.
:::

The simulator has an expected running time and no fixed bound. If it stops after $m$ tries in a round and outputs "fail", it runs in strict polynomial time, and its output differs from the real view only when some round fails. This has probability at most $k 2^{-m}$, so with $m = \lvert x \rvert$ the proof is statistical zero-knowledge with a strict bound. The simulator does not break soundness. It can choose $H$ after it knows $c$ only because it can start $\mathcal{V}^*$ again, and in a real conversation $c$ comes after $H$ for good.

::: example ex:zkpf-house (A simulated conversation for the house)
Take the graphs of @fig:zkpf-isomorphism: $G_0$ is the house with the edges $01, 04, 12, 13, 23, 34$, and $G_1 = \sigma(G_0)$ for $\sigma = (2, 4, 1, 0, 3)$ has the edges $01, 03, 04, 14, 23, 24$. The verifier $\mathcal{V}^*$ asks $c = 1$ exactly when $H$ contains the edge $01$. The house has exactly two automorphisms, the identity and the reflection $(4, 3, 2, 1, 0)$, so it has $5!/2 = 60$ copies, and 36 of them contain the edge $01$.

In the real round of the figure, $\pi = (2, 4, 0, 1, 3)$ gives $H$ with the edges $01, 04, 13, 14, 23, 24$. It contains $01$, so $\mathcal{V}^*$ asks $c = 1$, and the prover answers $\psi = \pi \circ \sigma^{-1} = (1, 0, 2, 3, 4)$. The simulator does not know $\sigma$. Here are its first six tries, from a run of a program like the listing, for four rounds.

| try | $c'$ | $\psi$ | $H = \psi(G_{c'})$ | $\mathcal{V}^*(H)$ | kept |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | $(3, 0, 2, 4, 1)$ | $02, 03, 04, 13, 14, 24$ | 0 | yes, round 1 |
| 2 | 0 | $(4, 1, 0, 2, 3)$ | $01, 02, 12, 14, 23, 34$ | 1 | no |
| 3 | 1 | $(1, 3, 4, 0, 2)$ | $01, 04, 12, 13, 23, 24$ | 1 | yes, round 2 |
| 4 | 0 | $(4, 0, 3, 1, 2)$ | $01, 03, 04, 12, 13, 24$ | 1 | no |
| 5 | 1 | $(3, 2, 1, 0, 4)$ | $01, 03, 14, 23, 24, 34$ | 1 | yes, round 3 |
| 6 | 0 | $(0, 3, 2, 1, 4)$ | $03, 04, 12, 13, 14, 23$ | 0 | yes, round 4 |

In each try $H$ is a uniform copy of the house, whatever $c'$ is. So $\mathcal{V}^*$ asks 1 with probability $36/60 = 3/5$, and a try is kept with probability $\frac12 \cdot \frac25 + \frac12 \cdot \frac35 = \frac12$. The kept rows are views of four rounds with the law of real ones.
:::

@fig:zkpf-simulator shows the same comparison for the smaller path on four vertices, by exact counting and by a run of 10000 rounds of each kind.

::: figure fig:zkpf-simulator {fig=c9-zkpf-simulator width=0.95}
Real and simulated rounds of the proof for $G_0$ the path $0, 1, 2, 3$ and $G_1 = \sigma(G_0)$ with $\sigma = (2, 0, 3, 1)$. The verifier asks $c = 1$ exactly when $H$ contains the edge $01$. Each pair of bars belongs to one of the 12 copies $H$, and the bars count 10000 real and 10000 simulated rounds by their copy. The program also lists all 24 real views and all 24 kept tries of the simulator and asserts that the two lists are equal. The bars differ only by chance, around the dashed line at $10000/12$.
:::

Why not run all $k$ rounds at once, with $k$ copies and a challenge of $k$ bits? The soundness error is still $2^{-k}$ (@exr:zkpf-parallel). But the simulator above must then guess all $k$ bits together, and it needs $2^k$ tries on average. Section 9.4 returns to this question.

::: check chk:zkpf-simulator
1. A verifier always sends $c = 0$. How does the simulator behave, and how many tries does it need on average for one round?
2. The simulator makes accepted conversations without $\sigma$. Why does this not contradict soundness?
3. The simulator stops after 40 tries in each round. Bound the total variation distance from the real view for $k = 100$ rounds.
:::
