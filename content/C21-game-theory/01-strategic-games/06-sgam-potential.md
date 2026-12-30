---
title: Potential games and congestion
---

Drivers choose routes, and the time on a road grows with the number of drivers on it. Games of this kind have pure equilibria, and a simple dynamic finds them: let one player at a time switch to a better strategy. The reason is a single function that measures every gain of every player.

## Exact potentials

::: definition def:sgam-exact-potential (Exact potential) {lean="none: no Lean tie is planned"}
A function $\Phi : S \to \mathbb{R}$ is an exact potential of the game $G$ if for each player $i$, each $s \in S$ and each $t \in S_i$,
$$ u_i(t, s_{-i}) - u_i(s) = \Phi(t, s_{-i}) - \Phi(s) . $$ {#eq:sgam-potential}
A game with an exact potential is a **potential game**.
:::

The prisoner's dilemma is a potential game, with $\Phi(C, C) = 0$, $\Phi(C, D) = \Phi(D, C) = 2$ and $\Phi(D, D) = 3$. For the row player, a change from $C$ to $D$ gains $5 - 3 = 2$ against $C$ and $1 - 0 = 1$ against $D$, and $\Phi$ grows by $2 - 0$ and by $3 - 2$. The column player is the same by symmetry. Matching pennies is not a potential game: around the four cells the gains of the players who change are $2$, $2$, $2$ and $2$, and a potential would grow by $8$ around a closed loop.

An improvement path is a sequence of profiles in which each profile arises from the previous one by a change of the strategy of one player, who gains strictly by the change.

::: proposition prop:sgam-potential-pure (Pure equilibria of potential games) {lean="none: a Lean form is the exercise exr:sgam-lean-potential"}
Let $G$ be a finite game with an exact potential $\Phi$. Each maximizer of $\Phi$ on $S$ is a pure equilibrium, and each improvement path is finite. In particular $G$ has a pure equilibrium.
:::

::: proof
Let $s$ maximize $\Phi$ on the finite set $S$. By @eq:sgam-potential, $u_i(t, s_{-i}) - u_i(s) = \Phi(t, s_{-i}) - \Phi(s) \le 0$ for every $i$ and $t$, so $s$ is a pure equilibrium. Along an improvement path $\Phi$ grows strictly at each step, by the gain of the player who changes. So no profile appears twice, and the path has at most $\lvert S \rvert$ profiles.
:::

## Congestion games

::: definition def:sgam-congestion-game (Congestion game) {lean="none: no Lean tie is planned"}
A **congestion game** has a finite set $R$ of resources, players $N = \{1, \dots, n\}$, and for each resource $r$ a cost function $c_r : \{1, \dots, n\} \to \mathbb{R}$. Each player $i$ has a finite nonempty set $S_i$ of nonempty subsets of $R$, her routes. For a profile $s$, the load of $r$ is $n_r(s) = \lvert \{ i : r \in s_i \} \rvert$, and the cost of player $i$ is
$$ C_i(s) = \sum_{r \in s_i} c_r(n_r(s)) . $$
The payoff of player $i$ is $u_i = -C_i$.
:::

The cost of a resource depends only on how many players use it, not on who they are. The resources may be roads, links of a network or machines.

::: theorem thm:sgam-rosenthal (Rosenthal's theorem) {lean="none: no Lean tie is planned"}
In a congestion game let
$$ P(s) = \sum_{r \in R} \sum_{k = 1}^{n_r(s)} c_r(k) . $$ {#eq:sgam-rosenthal}
Then $C_i(t, s_{-i}) - C_i(s) = P(t, s_{-i}) - P(s)$ for each $i$, $s$ and $t \in S_i$. So $-P$ is an exact potential, and the game has a pure equilibrium.
:::

::: proof
Let $s' = (t, s_{-i})$. A resource in both $s_i$ and $t$, or in neither, has the same load in $s$ and $s'$. A resource $r \in t \setminus s_i$ has $n_r(s') = n_r(s) + 1$, and a resource $r \in s_i \setminus t$ has $n_r(s') = n_r(s) - 1$. In the double sum @eq:sgam-rosenthal only the last term of each changed resource moves, so
$$ P(s') - P(s) = \sum_{r \in t \setminus s_i} c_r(n_r(s) + 1) - \sum_{r \in s_i \setminus t} c_r(n_r(s)) . $$
In $C_i(s') - C_i(s)$ the terms of the resources in $s_i \cap t$ cancel, since their loads do not change, and the other terms are the same as above. The last claim follows from @prop:sgam-potential-pure.
:::

The theorem is due to [@rosenthal1973]; see also [@monderershapley1996, Theorem 3.1]. Monderer and Shapley proved a converse, which we state without proof: every finite potential game is isomorphic to a congestion game [@monderershapley1996, Theorem 3.2]. The function `Potential` computes @eq:sgam-rosenthal from the loads, and `BetterResponse` lets the players move in turn to a strictly cheaper route until no player can gain.

```go file=examples/C21/strategic/strategic.go region=potential
n := g.Loads(s)
phi := new(big.Rat)
for r := range g.Cost {
    for k := 1; k <= n[r]; k++ {
        phi.Add(phi, g.Cost[r][k-1])
    }
}
```

```go file=examples/C21/strategic/strategic.go region=better
for idle, i := 0, 0; idle < p; i = (i + 1) % p {
    own := g.moveCost(s, n, i, s[i])
    bestA, best := s[i], own
    for a := range g.Routes[i] {
        if c := g.moveCost(s, n, i, a); c.Cmp(best) < 0 {
            bestA, best = a, c
        }
    }
    if bestA == s[i] {
        idle++ // player i cannot gain; after p idle players in a row, s is an equilibrium
        continue
    }
    for _, r := range g.Routes[i][s[i]] {
        n[r]--
    }
    for _, r := range g.Routes[i][bestA] {
        n[r]++
    }
    s[i], idle, moves = bestA, 0, moves+1
}
```

::: example ex:sgam-three-routes (Three drivers and three routes)
Three drivers choose among the routes $\{ a, b \}$, $\{ a, c \}$ and $\{ d \}$, with $c_a(k) = c_b(k) = c_c(k) = k$ and $c_d(k) = 3 + k$. Start with all drivers on $\{ a, b \}$. Each pays $3 + 3 = 6$, and $P = 2 (1 + 2 + 3) = 12$. Driver $1$ moves to $\{ a, c \}$ and pays $3 + 1 = 4$, and $P$ drops by her gain $2$ to $10$. Driver $2$ now pays $3 + 2 = 5$; she moves to $\{ d \}$ and pays $4$, and $P$ drops to $9$. Now the costs are $3$, $4$ and $3$, and no driver can gain. The drivers on $\{ a, c \}$ and $\{ a, b \}$ would pay $4$ on the other of these routes and $5$ on $\{ d \}$. Driver $2$ would pay $5$ on either other route. `BetterResponse` makes these two moves and stops.
:::

## Two networks

Times have the same unit for all drivers, so here a sum of costs has a meaning: it is the total time of all drivers. Equilibria need not make it small.

::: remark rem:sgam-pigou (Pigou's network)
Let $n$ be even. Each of $n$ drivers goes from $s$ to $t$ on one of two roads: road $U$ takes $1$ hour, and road $V$ takes $k/n$ hours when $k$ drivers use it. If all drivers take $V$, each takes $1$ hour, and a driver who moves to $U$ still takes $1$ hour, so this is an equilibrium with the mean time $1$. If half of the drivers take each road, the mean time is $\frac12 \cdot 1 + \frac12 \cdot \frac12 = \frac34$. The ratio between the cost of the worst equilibrium and the least possible cost is the price of anarchy, a subject of the volume on mechanism design.
:::

Braess found a network in which a new road makes every driver slower [@braess1968], with an English translation in [@braess2005]. Here is a version with $4000$ drivers from $s$ to $t$ (@fig:sgam-braess). The roads $s \to A$ and $B \to t$ take $T/100$ minutes when $T$ drivers use them, and the roads $A \to t$ and $s \to B$ take $45$ minutes.

::: figure fig:sgam-braess {fig=c21-sgam-braess width=0.9}
(a) The network with two routes; at the equilibrium $2000$ drivers take each route, and each driver takes $65$ minutes. (b) The new road $A \to B$ takes no time; at the equilibrium all $4000$ drivers take $s \to A \to B \to t$, and each takes $80$ minutes.
:::

Before the new road, let $2000$ drivers take each route. Each takes $20 + 45 = 65$ minutes, and a driver who changes routes takes $45 + 2001/100 > 65$, so this is an equilibrium. Now add a road $A \to B$ that takes $0$ minutes. Compare the route $s \to A \to B \to t$ with $s \to A \to t$ for one driver, with the other drivers fixed: both use $s \to A$ with the same load, and $B \to t$ takes at most $4000/100 = 40 < 45$ minutes. In the same way the new route beats $s \to B \to t$, since $s \to A$ takes at most $40 < 45$ minutes. So the new route strictly dominates the two old routes, and the only equilibrium puts all drivers on it. Each driver now takes $40 + 0 + 40 = 80$ minutes, and a driver who leaves takes $40 + 45 = 85$. This is **Braess's paradox**: the new road makes every driver slower, from $65$ to $80$ minutes, as in a prisoner's dilemma. The test of the package checks $65$, $80$ and $85$ with `Braess` and `BetterResponse`.

::: check chk:sgam-potential
1. Show that the battle of the sexes is a potential game, and find a potential.
2. In @ex:sgam-three-routes, compute $P$ at the profile in which drivers $1$, $2$ and $3$ take $\{ a, b \}$, $\{ a, c \}$ and $\{ d \}$.
3. In Braess's network without the new road, let $2100$ drivers take $s \to A \to t$. Can a driver gain by a change?
:::
