---
title: Every statement with an efficient check
---

Graph isomorphism has a special shape: a random copy of $G_0$ looks the same whatever the witness is. A 3-coloring of a graph has no such copy. Still, with the boxes of Section 9.3 the prover can show that it knows a coloring, one edge at a time, and the verifier learns nothing but the fact.

## The proof for a 3-coloring

A [[coloring|3-coloring]] of a graph $(V, E)$ is a map $\chi : V \to \{1, 2, 3\}$ with $\chi(u) \ne \chi(v)$ for each edge $uv$ (@def:coloring). The common input is the graph, and the witness is a 3-coloring. The boxes are the commitment
$$ \mathrm{Com}_h(m; r) = (g^r, g^m h^r) $$ {#eq:zkpf-elgamal-commitment}
in a group of prime order $q$ from $\mathrm{Gen}(1^{\lvert x \rvert})$, where $x$ is the graph. The key is the group with $g$ and a uniform element $h$. A box $(A, B)$ fixes $r$ through $A = g^r$ and then $g^m = B h^{-r}$, so it binds perfectly, for every $h$. It hides if the decisional Diffie-Hellman problem is hard (@def:dlgc-ddh), since $h^r$ then looks like a uniform element. Both facts are @exr:zkpf-elgamal-commitment.

The boxes bind for every key, so the prover may draw the key itself, with $\mathrm{Setup}(1^{\lvert x \rvert})$, and send it with the boxes. The verifier only checks that $\mathrm{Setup}$ can return this key. It must not come from the verifier, since who knows $\log_g h$ can open every box. The prover draws a new key in each round, so each round is a run of the same protocol.

::: algorithm alg:zkpf-coloring (One round of the proof for a 3-coloring)
1. input: a graph $(V, E)$, and for the prover a 3-coloring $\chi$
2. $\mathcal{P}$: draw a uniform permutation $\tau$ of $\{1, 2, 3\}$ and put $m_v := \tau(\chi(v))$ for each vertex $v$
3. $\mathcal{P}$: draw a new key $pk$ with $\mathrm{Setup}(1^{\lvert x \rvert})$, for each vertex $v$ draw a uniform $r_v$, and send $pk$ and the boxes $c_v := \mathrm{Com}_{pk}(m_v; r_v)$
4. $\mathcal{V}$: send a uniform edge $uv \in E$; an answer that is not an edge is read as the first edge
5. $\mathcal{P}$: send the openings $(m_u, r_u)$ and $(m_v, r_v)$
6. $\mathcal{V}$: accept if $\mathrm{Setup}$ can return $pk$, both openings are right, $m_u, m_v \in \{1, 2, 3\}$ and $m_u \ne m_v$
:::

The renaming in step 2 is what makes the opened pair empty of meaning: for each edge, $(\tau(\chi(u)), \tau(\chi(v)))$ is a uniform pair of different colors, whatever $\chi$ is. Without it, a verifier who asks for many edges in many rounds would see the same color names again and could put the coloring together. The listing runs one round for a key $h$ that the prover has drawn, with the verifier given as a rule from the boxes to an edge. This rule does not use the key.

```go file=examples/C9/zkproofs/coloring.go region=coloring
// ColorRound runs one round of the proof that col is a 3-coloring. The
// prover has drawn the key h for this round. It renames the colors by a
// random permutation and puts the color of each vertex in a box. The
// verifier asks for an edge; the prover opens the two boxes at its ends, and
// the verifier checks the openings and that the two colors are different
// colors of {1, 2, 3}.
func ColorRound(h int64, edges [][2]int, col []int64, ask func([]Box) int, r *rand.Rand) bool {
    rename := r.Perm(3)
    m := make([]int64, len(col))
    rs := make([]int64, len(col))
    boxes := make([]Box, len(col))
    for v := range col {
        m[v] = int64(rename[col[v]-1]) + 1
        rs[v] = r.Int64N(Q)
        boxes[v] = Commit(h, m[v], rs[v])
    }
    e := edges[ask(boxes)]
    u, v := e[0], e[1]
    return boxes[u].Opens(h, m[u], rs[u]) && boxes[v].Opens(h, m[v], rs[v]) &&
        m[u] != m[v] && m[u] >= 1 && m[u] <= 3 && m[v] >= 1 && m[v] <= 3
}
```

::: theorem thm:zkpf-coloring (The proof for a 3-coloring is zero-knowledge)
Let the boxes be perfectly binding, let an efficient algorithm check that $\mathrm{Setup}$ can return a key, and let the boxes hide computationally, also from adversaries with advice. The boxes of @eq:zkpf-elgamal-commitment do this if the verifier can check the group and the decisional Diffie-Hellman assumption holds against adversaries with advice. Then @alg:zkpf-coloring is an interactive proof for the set of 3-colorable graphs, with soundness error $1 - 1/\lvert E \rvert$, and it is computational zero-knowledge.
:::

::: proof
Completeness. The honest boxes open, and $\tau(\chi(u)) \ne \tau(\chi(v))$ on each edge, since $\chi$ is a coloring and $\tau$ is one-to-one.

Soundness. Let the graph have no 3-coloring, and fix the key $pk$ and the boxes $c_v$ that a cheating prover sends. If $\mathrm{Setup}$ cannot return $pk$, the verifier rejects. Otherwise the boxes bind perfectly, so each box has at most one message that opens it. Let $\chi'(v)$ be this message if it exists and lies in $\{1, 2, 3\}$, and $\chi'(v) = 1$ otherwise. Then $\chi'$ is not a 3-coloring, so some edge $uv$ has $\chi'(u) = \chi'(v)$. For this edge every answer of the prover fails: either one of the two boxes has no opening in $\{1, 2, 3\}$, or both open, and only to the same color. The verifier asks for this edge with probability at least $1/\lvert E \rvert$.

Zero knowledge. Write $n = \lvert V \rvert$, fix an efficient verifier $\mathcal{V}^*$ and its advice $z$, and let $T = \lvert E \rvert \cdot \lvert x \rvert$. The simulator $\mathcal{S}$ draws the random choices of $\mathcal{V}^*$ and then makes at most $T$ tries. In a try it draws a new key with $\mathrm{Setup}$, a uniform edge $u'v'$ and a uniform pair of different colors for $u'$ and $v'$. It puts these colors in two boxes, and the color 1 in the boxes of all other vertices. It runs $\mathcal{V}^*$ on the key and the boxes. If $\mathcal{V}^*$ asks for $u'v'$, the simulator opens these two boxes and stops; otherwise it puts $\mathcal{V}^*$ back and tries again. After $T$ failed tries it returns "fail".

Compare $\mathcal{S}$ with a simulator $\mathcal{S}'$ that is the same, except that it knows $\chi$ and fills the boxes as the honest prover does, with a fresh $\tau$ in each try. In $\mathcal{S}'$ the key and the boxes do not depend on the guess $u'v'$. So a try succeeds with probability exactly $1/\lvert E \rvert$. In a successful try the key, the boxes and the edge have the law of the real round. Indeed, the guess is independent of the key and the boxes, so the condition that it equals the answer of $\mathcal{V}^*$ does not change their law. The opened pair is $(\tau(\chi(u')), \tau(\chi(v')))$, as in the real round. So the output of $\mathcal{S}'$ differs from the real view only when all tries fail, with probability $(1 - 1/\lvert E \rvert)^T \le \exp(-T/\lvert E \rvert) = \exp(-\lvert x \rvert)$.

In $\mathcal{S}$ and $\mathcal{S}'$ the two opened boxes hold a uniform pair of different colors, in $\mathcal{S}'$ because $\tau$ is uniform and $\chi(u') \ne \chi(v')$. The only difference is in the $N = T(n - 2)$ boxes that are never opened: color 1 in $\mathcal{S}$, the colors $\tau(\chi(w))$ in $\mathcal{S}'$. Let $\mathcal{D}$ tell the outputs of $\mathcal{S}$ and $\mathcal{S}'$ apart with advantage $\Delta$ (@def:secd-distinguisher). Build an adversary $\mathcal{B}$ that has $(x, w, z)$ as its advice and plays a hiding game with $T$ keys and $n - 2$ boxes for each key. It draws all guesses and all $\tau$, and it makes the opened boxes itself with the keys. It names the two lists of $N$ messages, gets the $N$ boxes from the challenger, runs the tries with $\mathcal{V}^*$ and returns the answer of $\mathcal{D}$. Its output is that of $\mathcal{S}$ in one world and that of $\mathcal{S}'$ in the other. The hybrid argument (@thm:secd-hybrid), which changes one box at a time, gives an adversary against one box with advantage at least $\Delta / (2N)$. This adversary draws the other keys itself, and makes the other boxes with the keys. Since $N$ is polynomial in $\lvert x \rvert$ and the boxes hide, $\Delta$ is negligible. With the bound for $\mathcal{S}'$, the output of $\mathcal{S}$ is computationally indistinguishable from the real view. The simulator runs in time $T$ times the cost of $n$ boxes and one run of $\mathcal{V}^*$, which is polynomial.
:::

The theorem speaks about one round, with error $1 - 1/\lvert E \rvert$. For $k$ rounds in sequence the error is $(1 - 1/\lvert E \rvert)^k$, by the argument of Section 9.1. The zero knowledge also survives: our definition gives each verifier an advice $z$, and with advice, zero-knowledge proofs stay zero-knowledge when they run one after another [@goldreich2001, Section 4.3.4]. The simulator for $k$ rounds runs the one-round simulator $k$ times, and the advice of round $i$ is the view of the rounds before it.

::: example ex:zkpf-petersen (A round for the Petersen graph)
The [[petersen-graph|Petersen graph]] has as vertices the 2-subsets of $\{1, 2, 3, 4, 5\}$, adjacent when disjoint (@def:graph-petersen). Write the subset $\{1, 2\}$ as 12. A 3-coloring gives color 1 to the four subsets with 1, color 2 to the three subsets with 2 but not 1, and color 3 to 34, 35 and 45. Two disjoint subsets get different colors. If both got 1, they would share the element 1, and if both got 2, they would share 2. The subsets with color 3 lie in $\{3, 4, 5\}$, which has no two disjoint 2-subsets.

In the running group, the prover draws the key $h = 4^{700} = 854$ and the renaming $\tau$ with $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 1$. It sends $h$ and ten boxes. The verifier asks for the edge from 12 to 35. The prover opens the box of 12 as $(m, r) = (2, 11)$, and the box of 35 as $(1, 22)$. Victor checks $(4^{11}, 4^2 \cdot 854^{11}) = (81, 856)$ and $(4^{22}, 4 \cdot 854^{22}) = (444, 1254)$ against the boxes, and that $2 \ne 1$. @fig:zkpf-coloring shows the round. In a group this small anyone can find logarithms, so these boxes hide nothing; the numbers show only the steps.

The graph has 15 edges, so one round has error $14/15$. Since $15/14$ is close to 1, many rounds are needed: the least $k$ with $(14/15)^k < 2^{-40}$ is $k = 402$, by exact arithmetic with integers, since $(14/15)^{401} \approx 9.65 \cdot 10^{-13}$ is still larger than $2^{-40} \approx 9.09 \cdot 10^{-13}$. @fig:zkpf-rounds compares this with the 40 rounds of the proof for graph isomorphism.
:::

::: figure fig:zkpf-coloring {fig=c9-zkpf-coloring width=0.95}
(a) The Petersen graph with the coloring of @ex:zkpf-petersen; each vertex shows its color, and its name beside it. (b) What the verifier sees in one round: ten boxes. Eight stay closed, and the two at the ends of the asked edge from 12 to 35 are open, with the renamed colors 2 and 1.
:::

::: figure fig:zkpf-rounds {fig=c9-zkpf-rounds width=0.95}
The soundness error after $k$ rounds, on a scale of powers of 2. The proof for graph isomorphism halves the error in each round and reaches $2^{-40}$ after 40 rounds. The proof for a 3-coloring of the Petersen graph multiplies it by $14/15$ and needs 402 rounds; the program checks $(14/15)^{402} < 2^{-40} \le (14/15)^{401}$ with exact fractions.
:::

## All statements with an efficient check

Take any set $L$ of strings with a relation $R$ that an efficient algorithm checks, such that $x \in L$ exactly when some $w$ of polynomial length has $(x, w) \in R$. This is the class NP of D14, in plain words. Cook showed that the satisfiability of formulas is as hard as every such problem [@cook1971], Karp reduced it to many other problems [@karp1972], and the 3-coloring of graphs is among them [@stockmeyer1973; @garey1979]. Together these give an efficient map $x \mapsto G_x$ to graphs, with $G_x$ 3-colorable exactly when $x \in L$, and an efficient map from a witness $w$ to a 3-coloring of $G_x$. The prover and the verifier both compute $G_x$, and the prover runs @alg:zkpf-coloring with the coloring that it gets from $w$.

The result is the theorem of Goldreich, Micali and Wigderson [@gmw1991]: if the boxes exist, every statement with an efficient check has a computational zero-knowledge proof. By Section 9.3 boxes can also come from a pseudorandom generator. For Naor's boxes the verifier draws a key $\rho$ in each round and sends it first. They hide for every $\rho$, and they bind except for a fraction $2^{-n}$ of the keys, which adds at most $2^{-n}$ to the soundness error of the round. The proof is general and slow. The graph $G_x$ is much larger than $x$, and the rounds are many. The rest of the chapter turns to proofs for statements about groups, which are short.

Could the rounds run at once, with all boxes in one message and one edge for each copy? The soundness error stays $(1 - 1/\lvert E \rvert)^k$. But the simulator above fails for this parallel form (@exr:zkpf-gmw-parallel). Take so many copies that the error is negligible. Goldreich and Krawczyk proved that then no simulator that only runs $\mathcal{V}^*$ as a subroutine can work, unless every problem in NP has an efficient randomized algorithm [@goldreichkrawczyk1996]. Holmgren, Lombardi and Rothblum showed in 2021 that the parallel form is in general not zero-knowledge. They assume that a problem on noisy linear equations is hard, learning with errors [@holmgren2021].

::: check chk:zkpf-coloring
1. Why does the prover draw a new renaming $\tau$ in each round? What could a verifier learn after many rounds if $\tau$ were fixed?
2. A graph has 3 edges. How many rounds bring the soundness error under $2^{-10}$?
3. In the soundness proof the boxes must bind perfectly. Where would a prover who can open a box in two ways cheat?
:::
