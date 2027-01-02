---
title: Concave games
---

In a finite game a player mixes, and the mixed payoff is linear in her own mixture. In many games the strategies are numbers or vectors from the start, such as quantities, prices or locations, and no mixing is needed. Kakutani's theorem gives an equilibrium in pure strategies when each payoff has one peak in the player's own strategy, in the sense of @def:zsum-semicontinuous.

A game with the players $1, \dots, n$ is a **concave game** if it has these three properties:

- each set $S_i$ of strategies is a nonempty compact convex subset of some $\mathbb{R}^{d_i}$;
- each payoff $u_i$ is continuous on $S = S_1 \times \dots \times S_n$;
- for each $i$ and each $s_{-i}$ the function $u_i(\cdot, s_{-i})$ is quasiconcave on $S_i$.

A concave $u_i(\cdot, s_{-i})$ is quasiconcave, which gives the name. A profile $s \in S$ is a pure equilibrium if $u_i(s) \ge u_i(t, s_{-i})$ for each $i$ and each $t \in S_i$.

::: theorem thm:nfix-concave-games (Existence for concave games) {lean="none: Mathlib has no Kakutani fixed point theorem"}
Every concave game has a pure equilibrium.
:::

::: proof
Fix a player $i$, and let $S_{-i}$ be the product of the sets $S_j$ with $j \ne i$. Apply @prop:nfix-maximum with $\Theta = S_{-i}$, the constant correspondence $C(s_{-i}) = S_i$ and $f = u_i$. It shows that the correspondence
$$ B_i(s_{-i}) = \{ t \in S_i : u_i(t, s_{-i}) = m_i(s_{-i}) \} , \qquad m_i(s_{-i}) = \max_{t' \in S_i} u_i(t', s_{-i}) , $$
is upper hemicontinuous with nonempty compact values. By @prop:nfix-closed-graph it has a closed graph. Its value is the set $\{ t \in S_i : u_i(t, s_{-i}) \ge m_i(s_{-i}) \}$, which is convex since $u_i(\cdot, s_{-i})$ is quasiconcave.

Put $B(s) = B_1(s_{-1}) \times \dots \times B_n(s_{-n})$. The set $S$ is a nonempty compact convex subset of $\mathbb{R}^{d_1 + \dots + d_n}$, and $B \colon S \rightrightarrows S$ has nonempty convex values and a closed graph. By @thm:nfix-kakutani there is an $s \in B(s)$. Then each $s_i$ maximizes $u_i(\cdot, s_{-i})$, so $s$ is a pure equilibrium.
:::

The mixed extension of a finite game is a concave game: $\Delta(S_i)$ is compact and convex, and $u_i$ is continuous and affine in $\sigma_i$ by @prop:sgam-multilinear. So @thm:nfix-concave-games contains @thm:nfix-nash. The hypothesis on the shape of $u_i$ is needed. On the square $[0, 1]^2$, the payoffs $u_1(x, y) = -(x - y)^2$ and $u_2(x, y) = (x - y)^2$ are continuous, and the first player wants to match while the second wants to differ. For $0 < x < 1$ the function $u_2(x, \cdot)$ is convex and not quasiconcave, and the game has no pure equilibrium (@exr:nfix-continuum).

::: example ex:nfix-cournot-capacity (Cournot competition with capacities)
Take the [[cournot-competition|Cournot competition]] of @prop:sgam-cournot with two firms, but let firm $i$ choose $q_i \in [0, K_i]$, where $K_i > 0$ is its capacity. The sets $[0, K_i]$ are compact, and the profit $u_i(q) = q_i (P(Q) - c)$ is continuous. Fix $Q_{-i}$, put $D = a - c - b Q_{-i}$ and $r = (a - b Q_{-i}) / b$. For $q_i \le r$ the profit is $q_i (D - b q_i)$, and for $q_i \ge r$ the price is $0$ and the profit is $-c q_i$. The profit increases up to $\max(0, D/(2b))$ and then decreases, so each set $\{ u_i \ge \alpha \}$ is an interval, and $u_i$ is quasiconcave in $q_i$. It is not concave if $0 < r < K_i$: at $q_i = r$ the slope jumps from $D - 2 b r = -c - b r$ up to $-c$. So the game is concave in the sense above, and @thm:nfix-concave-games gives a pure equilibrium.

Since the profit is unimodal, the best response is the unconstrained one of @prop:sgam-cournot, cut at the capacity: $\min(K_i, \max(0, D/(2b)))$. Let $a = 10$, $b = 1$, $c = 1$, $K_1 = 2$ and $K_2 = 10$. Then $q_1 = \min(2, \max(0, (9 - q_2)/2))$ and $q_2 = \min(10, \max(0, (9 - q_1)/2))$. The profile $q = (2, \frac72)$ solves both equations: $(9 - \frac72)/2 = \frac{11}{4} > 2$. It is the only equilibrium. Every equilibrium has $q_2 = (9 - q_1)/2 \le \frac92$, and then $(9 - q_2)/2 \ge \frac94 > 2$, so $q_1 = 2$ and $q_2 = \frac72$. The price is $10 - \frac{11}{2} = \frac92$. Without capacities each firm makes $3$ at the price $4$, so the small capacity of firm 1 raises the price, and firm 2 sells more.
:::

## Mixed strategies on infinite sets

A game with compact sets of strategies and continuous payoffs need not be concave. Then a player can mix, and a mixed strategy is a probability measure on $S_i$. The existence of an equilibrium in such mixed strategies needs a fixed point theorem in a space of measures, which has infinite dimension. Fan proved Kakutani's theorem in locally convex spaces [@fan1952], and Glicksberg's paper of the same year applies such a theorem to Nash equilibrium points, as its title says [@glicksberg1952]. We state the result and do not prove it.

::: proposition prop:nfix-glicksberg (Equilibria of continuous games, stated) {lean="none: stated only"}
Let each $S_i$ be a nonempty compact subset of $\mathbb{R}^{d_i}$, and let each $u_i$ be continuous on $S$. Then the game has a Nash equilibrium in which each player uses a Borel probability measure on $S_i$, and the payoffs are the expectations of $u_i$ under the product measure.
:::

The game on the square above has such an equilibrium: the first player chooses $x = \frac12$, and the second player chooses $y = 0$ and $y = 1$ with the probability $\frac12$ each (@exr:nfix-continuum).

::: check chk:nfix-concave
1. Is $u(t) = t^3$ quasiconcave on $[-1, 1]$? Is it concave?
2. In @ex:nfix-cournot-capacity, find the equilibrium for $K_1 = K_2 = 2$.
:::
