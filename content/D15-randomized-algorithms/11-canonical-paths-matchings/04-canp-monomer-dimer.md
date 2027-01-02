---
title: The matching chain
---

In this section $G = (V, E)$ is a graph with $n$ vertices and $m \ge 1$ edges, and $\mathcal{M}(G)$ is the set of all its matchings, the empty one among them. We number the vertices $0, 1, \dots, n - 1$, and we use this order below. A matching has at most $n/2$ edges, since its edges have $2|M|$ different ends. @exr:canp-lean-matching proves this in Lean.

::: definition def:canp-monomer-dimer (Monomer-dimer model) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a PMF on the matchings of a SimpleGraph"}
Let $\lambda > 0$. The **monomer-dimer model** on $G$ with the *activity* $\lambda$ is the law
$$
\pi_\lambda(M) = \frac{\lambda^{|M|}}{Z(\lambda)} \quad (M \in \mathcal{M}(G)) , \qquad
    Z(\lambda) = \sum_{M \in \mathcal{M}(G)} \lambda^{|M|} = \sum_{k \ge 0} m_k \lambda^k ,
$$
where $m_k$ is the number of matchings with $k$ edges. The polynomial $Z$ is the *partition function* of the model.
:::

The names come from physics: an edge of $M$ is a dimer, a molecule on two sites, and a vertex not covered by $M$ is a monomer. For $\lambda = 1$ the law is uniform on $\mathcal{M}(G)$ and $Z(1) = |\mathcal{M}(G)|$. A large $\lambda$ favours large matchings, and $m_k \lambda^k / Z(\lambda)$ is the probability that a random matching has $k$ edges. We write $\pi$ for $\pi_\lambda$ when $\lambda$ is fixed, and
$$
\bar\lambda = \max\{1, \lambda\} .
$$

::: definition def:canp-js-chain (Jerrum-Sinclair chain) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Matrix.rowStochastic matrix indexed by the finite set of matchings"}
The **Jerrum-Sinclair chain** on $\mathcal{M}(G)$ with the activity $\lambda$ moves from $M$ as follows. With probability $\frac12$ it stays at $M$. Else it chooses an edge $e = uv$ of $G$ uniformly at random and proposes the matching $M'$ below:

1. if $e \in M$, then $M' = M - e$ (a *down move*);
2. if $u$ and $v$ are both not covered by $M$, then $M' = M + e$ (an *up move*);
3. if one of $u, v$ is not covered by $M$ and the other is covered by an edge $e' \in M$, then $M' = M + e - e'$ (a *slide*);
4. else $M' = M$.

It moves to $M'$ with probability $\min\{1, \pi(M') / \pi(M)\} = \min\{1, \lambda^{|M'| - |M|}\}$, and else it stays at $M$.
:::

@fig:canp-moves shows the three moves. Each proposal $M'$ is again a matching. The chain is a lazy [[metropolis-chain|Metropolis chain]] for the law $\pi_\lambda$, with the proposals above.

::: figure fig:canp-moves {fig=d15-canp-moves width=0.95}
The three moves of the Jerrum-Sinclair chain. Thick edges are in the matching, and the chosen edge $e$ is dashed before the move. A down move deletes $e$, an up move adds $e$ between two free vertices, and a slide adds $e$ and deletes the edge $e'$ that covers one end of $e$.
:::

::: proposition prop:canp-js-reversible (The chain is reversible) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with detailed balance over the finite set of matchings"}
The Jerrum-Sinclair chain is lazy, irreducible and aperiodic, and it is reversible with respect to $\pi_\lambda$. For $M \ne M'$ with $P(M, M') > 0$ its flow is
$$
Q(M, M') = \frac{1}{2m} \min\{\pi(M), \pi(M')\} .
$$
:::

::: proof
Let $M' \ne M$ be a proposal from $M$. Exactly one edge gives it: the edge $M - M'$ for a down move, and the edge $M' - M$ for an up move or a slide. So $P(M, M') = \frac{1}{2m} \min\{1, \pi(M') / \pi(M)\}$, and $\pi(M) P(M, M') = \frac{1}{2m} \min\{\pi(M), \pi(M')\}$.

Each move has a reverse move. The reverse of a down move with $e$ is the up move with $e$, and conversely. For a slide, let $e = uv$, where $u$ is free and $v$ is covered by $e' = vx$. In $M' = M + e - e'$ the vertex $v$ is covered by $e$, and $x$ is free, since $e'$ was the only edge of $M$ at $x$. So the edge $e'$ proposes the slide from $M'$ to $M' + e' - e = M$. Thus $P(M', M) > 0$ exactly when $P(M, M') > 0$, and the flow above is symmetric in $M$ and $M'$. This is detailed balance, and $\pi$ is stationary by @prop:detailed-balance-stationary.

Down moves lead from every matching to $\emptyset$, and up moves lead from $\emptyset$ to every matching, all with positive probability. So the chain is irreducible. It is lazy by the first step, so it is aperiodic.
:::

## The canonical paths

Let $I, F$ be two matchings, the *initial* and the *final* one. In the symmetric difference $I \oplus F$, each vertex has at most one edge of $I$ and at most one edge of $F$. So each component of the graph $(V, I \oplus F)$ is a path or a cycle whose edges alternate between $I$ and $F$, and each cycle has an even length, at least $4$. @fig:canp-symmetric-difference shows an example.

::: figure fig:canp-symmetric-difference {fig=d15-canp-symmetric-difference width=0.95}
Two matchings $I$ (solid) and $F$ (dashed) on $12$ vertices. Their symmetric difference has three components. In the order of their smallest vertices, they are a path that starts with an edge of $I$, a cycle of length $4$, and a path that starts with an edge of $F$. The shared edge $\{10, 11\}$ is in $I \cap F$ and stays in place.
:::

The canonical path $\Gamma_{IF}$ treats the components of $I \oplus F$ one after the other, in the order of their smallest vertices. It *unwinds* each component $C$ as follows.

1. If $C$ is a path, list its edges $e_1, e_2, \dots, e_r$ from its smaller end. If $e_1 \in I$, first make the down move that deletes $e_1$. Then, for each edge $e_j \in F$ in turn, add $e_j$: by a slide that deletes $e_{j+1}$ if $j < r$, and by an up move if $j = r$.
2. If $C$ is a cycle, start at its smallest vertex $v_0$, and list its edges $e_1, e_2, \dots, e_{2k}$ so that $e_1 \in I$. First delete $e_1$ by a down move. Then make the slides that add $e_{2i}$ and delete $e_{2i + 1}$ for $i = 1, \dots, k - 1$. Last, add $e_{2k}$ by an up move.

We check that each step is a move of the chain. During the work on $C$, the current matching $M$ equals $F$ on the components before $C$, equals $I$ on the components after $C$, and contains $I \cap F$. An edge of $I \cap F$ meets no edge of $I \oplus F$, since its ends have no other edge of $I$ or of $F$. So only the edges of $C$ matter. Consider a slide that adds $e_j = \{a, b\}$, where $a$ is the end that $e_j$ shares with $e_{j-1}$. Then the vertex $a$ is free: its edge $e_{j-1}$ was deleted before, or $a$ is the smaller end of the path and has no edge of $I$. The other end $b$ is covered by $e_{j+1} \in I$, which is still in $M$. So adding $e_j$ and deleting $e_{j+1}$ is a slide. The final up move adds $e_r$ or $e_{2k}$ between two free vertices in the same way. On a cycle, the first down move frees $v_0$, and the last up move covers it again.

Each step adds or deletes an edge of $C$ that no step touched before, and the current matching is fixed by the set of the edges already treated. So the states of $\Gamma_{IF}$ are distinct, as @def:canp-canonical-path asks. A path with $r$ edges takes at most $\lceil r/2 \rceil + 1 \le r + 1$ steps, and a cycle with $2k$ edges takes $k + 1 \le 2k$ steps. In both cases a component with $j$ vertices takes at most $j$ steps. The components are disjoint, so
$$
\ell \le n .
$$

```go file=examples/D15/matchings/paths.go region=canonical-path
// CanonicalPath returns the transitions of the canonical path from I to F.
// The components of I xor F are taken in the order of their smallest
// vertices, with all the paths first if pathsFirst holds. Each is unwound
// by a down move if its first edge is in I, then slides, then an up move
// if its last edge is in F and no slide has used it. At each transition
// (M, M') the encoding is I xor F xor (M or M'), without the first edge of
// the cycle when the transition is a slide on a cycle.
func (g *Graph) CanonicalPath(i, f uint64, pathsFirst bool) []Step {
    d := i ^ f
    m := i
    var steps []Step
    emit := func(to uint64, cyc bool, first int) {
        eta := d ^ (m | to)
        tau := cyc && Size(m) == Size(to)
        if tau {
            eta &^= 1 << uint(first)
        }
        steps = append(steps, Step{From: m, To: to, Eta: eta, Tau: tau})
        m = to
    }
    for _, c := range g.components(d, pathsFirst) {
        w := g.orient(c, i)
        j := 0
        if i>>uint(w[0])&1 == 1 {
            emit(m&^(1<<uint(w[0])), c.cycle, w[0])
            j = 1
        }
        for ; j < len(w); j += 2 {
            add := m | 1<<uint(w[j])
            if j+1 < len(w) {
                emit(add&^(1<<uint(w[j+1])), c.cycle, w[0])
            } else {
                emit(add, c.cycle, w[0])
            }
        }
    }
    return steps
}
```

The flag `pathsFirst` is for @sec:canp-broder, where the path components come first. Here it is false.

## The encoding

Now we bound the congestion. Fix a transition $t = (M, M')$. The pairs $(I, F)$ whose path uses $t$ can be many, and their weights $\pi(I) \pi(F)$ can be large. The idea of Jerrum and Sinclair is to name each such pair by one matching $\eta_t(I, F)$, in such a way that the pair can be found again from $t$ and its name. Then the sum over the pairs is at most a sum over the matchings, and this sum is at most $1$ after we divide by $Z(\lambda)$.

We say that $t$ is a *slide on a cycle* for $(I, F)$ if $t$ is a slide and the current component of $\Gamma_{IF}$ at $t$ is a cycle. We put $\tau = 1$ in this case and $\tau = 0$ else. For a cycle, $e_1$ denotes its first edge, the edge of $I$ at its smallest vertex.

::: lemma lem:canp-encoding (The encoding) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Finset.card_le_card_of_injOn for the injective encoding"}
Let $t = (M, M')$ be a transition of the Jerrum-Sinclair chain, and let $(I, F)$ be a pair whose canonical path uses $t$. Put
$$
\eta = \eta_t(I, F) = I \oplus F \oplus (M \cup M') , \quad \text{minus the edge } e_1 \text{ if } \tau = 1 .
$$
Then the following hold.

1. $\eta$ is a matching of $G$.
2. $|I| + |F| = |M \cup M'| + |\eta| + \tau$.
3. $\pi(I) \, \pi(F) \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} \, \pi(\eta)$.
4. The pair $(I, F)$ is fixed by $t$ and $\eta$: the map $(I, F) \mapsto \eta_t(I, F)$ is injective on the pairs whose path uses $t$.
:::

::: proof
Every state of $\Gamma_{IF}$ lies in $I \cup F$ and contains $I \cap F$, so $I \cap F \subseteq M \cup M' \subseteq I \cup F$. Hence
$$
\eta_0 := I \oplus F \oplus (M \cup M') = \big((I \cup F) - (M \cup M')\big) \cup (I \cap F) ,
$$
and $\eta = \eta_0$ or $\eta = \eta_0 - e_1$.

Part 1. On a component before the current one $C$, both $M$ and $M'$ agree with $F$, so $\eta$ contains the edges of $I$ there. On a component after $C$, $\eta$ contains the edges of $F$. On $C$ itself, list the edges as in the construction of the path. At a down move at the start, $\eta \cap C$ is the set of the edges of $F$ in $C$, and at the last up move, it is the set of the edges of $I$ in $C$. At a slide that adds $e_j$ and deletes $e_{j+1}$ on a path, $\eta \cap C$ consists of the edges $e_i \in I$ with $i < j$ and the edges $e_i \in F$ with $i > j + 1$. No two of them share a vertex, since the two edges $e_j, e_{j+1}$ lie between the two groups. At the slide on a cycle that adds $e_{2i}$ and deletes $e_{2i+1}$, the set $M \cup M'$ contains the edges $e_2, e_4, \dots, e_{2i}$ and $e_{2i+1}, e_{2i+3}, \dots, e_{2k-1}$. So $\eta_0 \cap C$ consists of the edges $e_1, e_3, \dots, e_{2i-1}$ and $e_{2i+2}, e_{2i+4}, \dots, e_{2k}$. As on a path, no two of them share a vertex, except $e_1$ and $e_{2k}$, which meet at $v_0$. This is why we delete $e_1$. So $\eta \cap C$ is a matching in each case. The components and the edges of $I \cap F$ have no common vertices, so $\eta$ is a matching.

Part 2. The sets $M \cup M'$, $(I \cup F) - (M \cup M')$ and $I \cap F$ give
$$
|I| + |F| = |I \cup F| + |I \cap F| = |M \cup M'| + |\eta_0| ,
$$
and $|\eta_0| = |\eta| + \tau$.

Part 3. By part 2, $\pi(I) \pi(F) = \lambda^{|M \cup M'| + \tau} \, \pi(\eta) / Z(\lambda)$. We compare $\lambda^{|M \cup M'| + \tau}$ with $Z(\lambda) \min\{\pi(M), \pi(M')\} = \min\{\lambda^{|M|}, \lambda^{|M'|}\}$. For an up or a down move, the two matchings have $k$ and $k + 1$ edges, $|M \cup M'| = k + 1$ and $\tau = 0$. The ratio is $\lambda^{k+1} / \min\{\lambda^k, \lambda^{k+1}\} = \max\{\lambda, 1\}$. For a slide, both have $k$ edges and $|M \cup M'| = k + 1$, so the ratio is $\lambda^{1 + \tau} \le \bar\lambda^2$.

Part 4. We find $(I, F)$ from $t$ and $\eta$. Let $X = \eta \oplus (M \cup M')$. Then $\eta \cap (M \cup M') = I \cap F$, and $X = I \oplus F$, or $X = (I \oplus F) - e_1$ if $\tau = 1$. First we find $\tau$ and $e_1$. If $t$ is an up or a down move, then $\tau = 0$. If $t$ is a slide, let $e$ be the added edge and $e'$ the deleted one. Both lie in one component of $X$, and this component is a path: the path $C$, or the cycle $C$ without $e_1$. Follow this path from $e$ through $e'$ to its end $w$.

- If $C$ is a path, the slides run from the smaller end of $C$, and $e$ comes before $e'$. So $w$ is the larger end of $C$.
- If $C$ is a cycle, then $e = e_{2i}$ and $e' = e_{2i+1}$, and we reach the end $v_0$ of the path $e_2, \dots, e_{2k}$. This is the smallest vertex of $C$.

So $\tau = 1$ exactly when $w$ is the smaller end of the path, and then $e_1$ is the edge between the two ends. Now we know $I \oplus F$ and $I \cap F$. We order the components of $I \oplus F$ by their smallest vertices, and let $C$ be the one that contains the edges of $M \oplus M'$. On the components before $C$, the edges of $F$ are those in $M$. On the components after $C$, the edges of $I$ are those in $M$. On $C$, the edges alternate between $I$ and $F$, and one edge is known: a deleted edge is in $I$, and an added edge is in $F$. So $I$ and $F$ are fixed.
:::

The program checks all four parts for every pair and every transition on several small graphs (the function `TestJSChain`). It decodes each name with the function `Decode`, and it checks that no two pairs through a transition get the same name.

::: theorem thm:canp-monomer-dimer (The matching chain mixes fast) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-canonical-paths and lem:canp-encoding"}
Let $G$ have $n$ vertices and $m \ge 1$ edges, and let $\lambda > 0$. The canonical paths above for the Jerrum-Sinclair chain have
$$
\rho \le 2 m \bar\lambda^2 \qquad \text{and} \qquad \ell \le n .
$$
So the chain has the spectral gap $\gamma \ge 1/(2 n m \bar\lambda^2)$, and for $0 < \varepsilon < \frac12$
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil 2 n m \bar\lambda^2 \Big( \ln \frac{1}{\varepsilon} + m \ln 2 + \frac{n}{2} \, |\ln \lambda| \Big) \Big\rceil .
$$
:::

The plan of the proof is short. Part 3 of @lem:canp-encoding bounds the weight of each pair by the weight of its name, and part 4 says that different pairs have different names. So the load on $t$ is at most $\bar\lambda^2 \min\{\pi(M), \pi(M')\}$ times a sum of $\pi$ over distinct matchings, which is at most $1$. @thm:canp-canonical-paths and @eq:canp-paths-mixing then finish the proof.

::: proof
Fix a transition $t = (M, M')$. By parts 3 and 4 of @lem:canp-encoding,
$$
\sum_{(I, F) \, : \, t \in \Gamma_{IF}} \pi(I) \pi(F)
    \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} \sum_{(I, F) \, : \, t \in \Gamma_{IF}} \pi\big(\eta_t(I, F)\big)
    \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} ,
$$
since the names $\eta_t(I, F)$ are distinct matchings and $\pi$ is a probability law. We divide by $Q(t) = \frac{1}{2m} \min\{\pi(M), \pi(M')\}$ from @prop:canp-js-reversible, and get $\rho \le 2 m \bar\lambda^2$. We showed $\ell \le n$ above. So @thm:canp-canonical-paths gives $1/\gamma \le 2 n m \bar\lambda^2$.

For the mixing time we need $\pi_{\min}$. A matching has at most $n/2$ edges, and $G$ has at most $2^m$ matchings. So $Z(\lambda) \le 2^m \max\{1, \lambda\}^{n/2}$ and $\lambda^{|M|} \ge \min\{1, \lambda\}^{n/2}$. Their quotient gives
$$
\frac{1}{\pi_{\min}} \le 2^m \Big(\frac{\max\{1, \lambda\}}{\min\{1, \lambda\}}\Big)^{n/2} = 2^m e^{(n/2) |\ln \lambda|} .
$$
The chain is lazy, irreducible and reversible by @prop:canp-js-reversible, so @eq:canp-paths-mixing applies and gives the bound.
:::

For fixed $\lambda$ the bound is $O(n m (m + n + \ln(1/\varepsilon)))$ steps, and each step takes time polynomial in $n$. So the chain gives an almost uniform sampler (@def:cntg-fpaus) for the monomer-dimer model, and for $\lambda = 1$ for the matchings themselves. It is a [[monte-carlo-algorithm|Monte Carlo algorithm]]: it always stops after the stated number of steps. The law of its output is within a small distance in total variation of the target law, but in general it is not equal to it. In 1989 Jerrum and Sinclair proved a polynomial bound through the conductance for a heat-bath form of the chain [@jerrumsinclair1989, Theorem 4.2], and Jerrum's book gives the proof with the encoding [@jerrum2003, Proposition 5.16].

The bound is far from the truth on small graphs. For $K_{3, 3}$ and $\lambda = 1$, the $34$ matchings give $\rho \approx 10.06$ against the bound $18$, and $\ell = 4$ against the bound $6$. The exact gap is $0.1176$, while the theorem promises $1/108 \approx 0.0093$. The function `TestJSChain` computes these numbers, and the same comparison for $\lambda = \frac13$ and $\lambda = \frac52$ and for several other small graphs.

::: example ex:canp-c8 (Unwinding a cycle)
Take the cycle $C_8$ with the vertices $0, \dots, 7$ and the edges $01, 12, \dots, 67, 70$. Let $I = \{01, 23, 45, 67\}$ and $F = \{12, 34, 56, 70\}$. Then $I \oplus F$ is the whole cycle, $v_0 = 0$, $e_1 = 01$, and the path has the $k + 1 = 5$ steps
$$
\text{down } 01, \quad +12 - 23, \quad +34 - 45, \quad +56 - 67, \quad \text{up } 70 .
$$
At the third step, $t = (M, M')$ with $M = \{12, 45, 67\}$ and $M' = \{12, 34, 67\}$. Here $M \cup M' = \{12, 34, 45, 67\}$, so $\eta_0 = \{01, 23, 56, 70\}$. The edges $01$ and $70$ meet at $0$. This is a slide on a cycle, so $\tau = 1$ and
$$
\eta = \{23, 56, 70\} .
$$
Part 2 of the lemma reads $4 + 4 = 4 + 3 + 1$. For the decoding, $X = \eta \oplus (M \cup M')$ is the path $1, 2, \dots, 7, 0$. From the added edge $34$ through the deleted edge $45$ we walk to the end $0$, the smaller end. So the component was a cycle, and we add back the edge $01$. @fig:canp-encoding shows this step.
:::

::: figure fig:canp-encoding {fig=d15-canp-encoding width=0.95}
The third step of the path in @ex:canp-c8. From left to right: the matching $M$ before the slide, the matching $M'$ after it, and the name $\eta = \{23, 56, 70\}$ of the pair $(I, F)$. The edge $01$ of $I$ is left out of the name, because it would meet the edge $70$ at the vertex $0$.
:::

::: check chk:canp-monomer-dimer

1. On the path with the vertices $0, 1, 2$ and the edges $01, 12$, list all matchings and all moves of the Jerrum-Sinclair chain with $\lambda = 1$.
2. In @ex:canp-c8, find $\eta$ at the first step, the down move of $01$.
:::
