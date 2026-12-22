---
title: Stable matchings
---

In the problems so far an edge is allowed or not. In many real problems both sides also have preferences. Young doctors rank hospitals, hospitals rank doctors, and a pair that prefers each other to the partners they got may leave the plan. This section finds a matching that no such pair can break.

## Preferences and blocking pairs

There are $n$ [proposers]{.idx} and $n$ [receivers]{.idx}. Each proposer has a list of all receivers in strict order of preference, best first, and each receiver has such a list of all proposers. A matching here is a perfect matching of $K_{n,n}$: each proposer gets one receiver, and each receiver one proposer.

A pair $(p, r)$ of a proposer and a receiver that are not partners is a [blocking pair]{.idx} of a matching if $p$ prefers $r$ to its partner and $r$ prefers $p$ to its partner.

::: definition def:stable-matching (Stable matching)
A perfect matching of the proposers with the receivers is a **stable matching** if it has no blocking pair.
:::

::: lean def:stable-matching
:::

We use three proposers $A$, $B$, $C$ and three receivers $1$, $2$, $3$ with these lists, best first:
$$ A\colon 1, 2, 3 \qquad B\colon 1, 3, 2 \qquad C\colon 2, 3, 1 \qquad\qquad 1\colon B, A, C \qquad 2\colon A, C, B \qquad 3\colon C, B, A . $$
@fig:stable-blocking shows the matching $\{A1, B3, C2\}$. Here $A$ and $C$ have their first choices, so they are in no blocking pair. But $B$ prefers $1$ to its partner $3$, and $1$ prefers $B$ to its partner $A$. So $(B, 1)$ is a blocking pair, and the matching is not stable.

::: figure fig:stable-blocking {fig=d1-stable-blocking width=0.5}
Three proposers with their lists on the left, three receivers with their lists on the right, and the matching $\{A1, B3, C2\}$. The dashed pair $(B, 1)$ blocks it: $B$ prefers $1$ to $3$, and $1$ prefers $B$ to $A$.
:::

There are $n!$ perfect matchings, so a check of all of them is too slow for large $n$. Gale and Shapley found in 1962 a fast algorithm, and with it a proof that a stable matching always exists [@gale1962].

## The algorithm of Gale and Shapley

::: algorithm alg:gale-shapley (Gale and Shapley, proposers propose)
1. all proposers are free, and no receiver holds a proposal
2. while some proposer $p$ is free:
3. $\quad$ $p$ proposes to the best receiver $r$ on its list to which it has not yet proposed
4. $\quad$ if $r$ holds no proposal, $r$ holds $p$
5. $\quad$ else if $r$ prefers $p$ to the proposer $q$ it holds, $r$ holds $p$ and rejects $q$, and $q$ is free again
6. $\quad$ else $r$ rejects $p$
7. return the pairs $(p, r)$ such that $r$ holds $p$
:::

::: lean alg:gale-shapley
:::

A receiver never accepts for good. It holds the best proposal so far and may drop it later. For this reason the method is also called [deferred acceptance]{.idx}. @fig:gale-shapley-rounds runs it on the lists above, with all free proposers proposing at the same time in each round. In round 1, $A$ and $B$ propose to $1$ and $C$ to $2$. Receiver $1$ prefers $B$, so it holds $B$ and rejects $A$. In round 2, $A$ proposes to $2$, and $2$ prefers $A$ to $C$, so $C$ is free again. In round 3, $C$ proposes to $3$, and all proposers are held.

::: figure fig:gale-shapley-rounds {fig=d1-gale-shapley-rounds width=1.0}
The algorithm of Gale and Shapley in three rounds. A coloured arrow is a proposal that the receiver holds, and a dashed grey arrow a proposal that it rejects. Thin lines are proposals held from earlier rounds. The result is $\{A2, B1, C3\}$.
:::

The result $\{A2, B1, C3\}$ is stable. $B$ has its first choice, so it is in no blocking pair. $A$ prefers $1$ to $2$, but $1$ prefers its partner $B$ to $A$. $C$ prefers $2$ to $3$, but $2$ prefers its partner $A$ to $C$.

::: theorem thm:gale-shapley (Gale-Shapley theorem) {lean="none: needs the bound on the number of proposals and the stability of the output of `matchGaleShapley`; the proof is long"}
For all lists of preferences, @alg:gale-shapley stops after at most $n^2$ proposals, and it returns a stable matching. So a stable matching always exists.
:::

::: proof
A proposer proposes to each receiver at most once, so there are at most $n^2$ proposals, and the algorithm stops.

Once a receiver holds a proposal, it holds one until the end, and each change gives it a proposer it prefers. Suppose that a proposer $p$ is free and has proposed to all $n$ receivers. Then all $n$ receivers hold proposals, from $n$ different proposers, and $p$ is not among them. There are only $n$ proposers, so this is impossible. So a free proposer always has a receiver left on its list, and the algorithm stops only when all proposers are held. The result is then a perfect matching.

Suppose that $(p, r)$ blocks the result, where $p$ has the partner $r'$ and $r$ has the partner $p'$. Since $p$ prefers $r$ to $r'$, it proposed to $r$ before $r'$. So $r$ rejected $p$, at once or later, for a proposer that $r$ prefers to $p$. From then on $r$ held only better proposers, so $r$ prefers $p'$ to $p$. This contradicts the choice of $(p, r)$. So the result is stable.
:::

In `examples/D1/galeshapley` the function `Match` keeps a stack `free` of free proposers. The array `rank` gives the place of each proposer in the list of each receiver, so each proposal takes constant time. The array `next` gives the place of the next proposal in the list of each proposer, `holds` the proposer that a receiver holds, and `partner` the receiver that holds a proposer:

```go file=examples/D1/galeshapley/galeshapley.go region=propose
for len(free) > 0 {
    p := free[len(free)-1]
    free = free[:len(free)-1]
    r := prop[p][next[p]]
    next[p]++
    switch q := holds[r]; {
    case q < 0: // r is free and holds p
        holds[r], partner[p] = p, r
    case rank[r][p] < rank[r][q]: // r prefers p, and q is free again
        holds[r], partner[p], partner[q] = p, r, -1
        free = append(free, q)
    default: // r rejects p
        free = append(free, p)
    }
}
```

The order in which free proposers propose does not change the result. In fact each proposer gets the best partner that it has in any stable matching, and each receiver gets the worst (@exr:match-gs-optimal). The side that proposes has the advantage.

::: pitfall pit:match-roommates (One set of people need not have a stable matching)
The proof uses two sides. When one set of people must be split into pairs, a stable matching may fail to exist. Let $a$, $b$, $c$, $d$ be four people with the lists $a\colon b, c, d$ and $b\colon c, a, d$ and $c\colon a, b, d$, and let $d$ have any list. The partner of $d$ is one of $a$, $b$, $c$, say $c$. Then $c$ prefers $b$ to $d$, and $b$ prefers $c$ to its partner $a$. The other two cases are the same up to a cyclic change of names. This is the [stable roommates problem]{.idx}.
:::

Hospitals and doctors use this method. Roth showed in 1984 that the method used since 1952 to match young doctors with hospitals in the United States gives the same matching as this algorithm with the hospitals as proposers [@roth1984]. Roth and Shapley received the Nobel Memorial Prize in Economic Sciences in 2012 for this theory and its use [@nobel2012].

::: check chk:match-stable
1. Find all blocking pairs of the matching $\{A1, B2, C3\}$ for the lists of @fig:stable-blocking.
2. Show that if all proposers have different first choices, the algorithm stops after $n$ proposals.
3. Let $p\colon r, s$ and $q\colon s, r$ be the lists of the proposers, and $r\colon q, p$ and $s\colon p, q$ the lists of the receivers. Find both stable matchings, and the one that @alg:gale-shapley returns.
:::
