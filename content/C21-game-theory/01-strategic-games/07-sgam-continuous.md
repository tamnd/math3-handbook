---
title: Games with continuous strategies
---

In many models of economics a strategy is a number: a quantity, a price or a position. @def:sgam-strategic-game allows infinite sets $S_i$, and @def:sgam-nash-equilibrium makes sense for pure profiles: $s$ is an equilibrium if $u_i(s) \ge u_i(t, s_{-i})$ for each $i$ and each $t \in S_i$. In this section all equilibria are pure.

## Cournot competition

In **Cournot competition**, $n$ firms produce the same good. Firm $i$ chooses a quantity $q_i \ge 0$, the total is $Q = q_1 + \dots + q_n$, and the market price is $P(Q) = \max(a - b Q, 0)$, with $a, b > 0$. Each unit costs $c$ to produce, with $0 < c < a$. The payoff of firm $i$ is its profit $u_i(q) = q_i \bigl( P(Q) - c \bigr)$. We write $Q_{-i} = Q - q_i$.

::: proposition prop:sgam-cournot (Cournot equilibrium) {lean="none: no Lean tie is planned"}
1. The best response of firm $i$ to $Q_{-i}$ is unique: $\mathrm{BR}_i(Q_{-i}) = \max \bigl( (a - c - b Q_{-i})/(2b), 0 \bigr)$.
2. The game has exactly one equilibrium. In it each firm produces $q^* = (a - c)/((n + 1) b)$, and the price is $(a + n c)/(n + 1)$.
:::

::: proof
Part 1. Let $D = a - c - b Q_{-i}$. If $a - b Q \ge 0$, then $P(Q) - c = D - b q_i$; otherwise $P(Q) - c = -c < 0$. If $D \le 0$, every $q_i > 0$ gives a negative profit, so $0$ is the unique best response. If $D > 0$, a $q_i$ with $a - b Q < 0$ gives a negative profit, and on the other $q_i$ the profit $q_i (D - b q_i)$ is a concave parabola with its unique maximum at $q_i = D/(2b)$ and the value $D^2/(4b) > 0$. At this point $a - b Q = c + D/2 > 0$, so it is admissible.

Part 2. Let $q$ be an equilibrium. If $q_i > 0$, then by part 1, $2 b q_i = a - c - b Q_{-i}$, that is $b q_i = a - c - b Q$. If all $q_i$ are positive, they are all equal to $(a - c - b Q)/b$, and $Q = n q_i$ gives $q_i = q^*$. If some $q_j = 0$, then by part 1, $b Q_{-j} \ge a - c$, so $b Q \ge a - c$. A firm with $q_i > 0$ would have $b q_i = a - c - b Q \le 0$, which is impossible; so all $q_i = 0$, and then $Q_{-j} = 0$ and $\mathrm{BR}_j(0) > 0$, a contradiction. Conversely $q_i = q^*$ for all $i$ satisfies part 1, and the price is $a - b n q^* = (a + n c)/(n + 1)$.
:::

For one firm, a monopoly, the price is $(a + c)/2$. As $n$ grows the price falls to the cost $c$, and the total quantity rises to $(a - c)/b$, where the price equals the cost. @fig:sgam-cournot draws the two best responses for $a = 10$, $b = 1$ and $c = 1$. They meet at $q_1 = q_2 = 3$, with the price $4$ and the profit $9$ for each firm. If both firms produced $\frac94$ instead, each would earn $\frac94 \cdot \frac92 = \frac{81}{8} > 9$; but the best response to $\frac94$ is $\frac{27}{8}$, so this agreement does not last, as in the prisoner's dilemma.

::: figure fig:sgam-cournot {fig=c21-sgam-cournot width=0.6}
The best responses $q_1 = (9 - q_2)/2$ (ink) and $q_2 = (9 - q_1)/2$ (accent) of two Cournot firms with $a = 10$, $b = 1$ and $c = 1$. They meet at the equilibrium $(3, 3)$.
:::

## Prices and positions

In Bertrand competition two firms with the unit cost $c$ choose prices $p_1, p_2 \ge 0$, and the demand at the price $p$ is $\max(a - p, 0)$, with $a > c$. The firm with the lower price sells the whole demand, and at equal prices the firms share it equally. The profile $(c, c)$ is the only equilibrium, with the profit $0$ for each firm. At $(c, c)$ a firm that raises its price sells nothing, and a firm that cuts it sells at a loss. At any other profile some firm gains by a change. If the lowest price is below $c$, a firm with this price loses money and gains by a move to $c$. If the lowest price $p$ is above $c$ and below $a$, a firm that does not sell everything at $p$ gains by a price a little below $p$. If both prices are at least $a$, nobody sells, and a price between $c$ and $a$ earns a profit. If $p_1 = c < p_2$, firm $1$ earns $0$ and gains by a price between $c$ and $\min(p_2, a)$; the case $p_2 = c < p_1$ is the same. So two firms suffice to drive the price down to the cost.

In Hotelling's model two candidates choose positions $x_1, x_2 \in [0, 1]$. The voters are spread uniformly on $[0, 1]$, each votes for the nearer candidate, a voter at equal distance splits the vote, and the payoff of a candidate is the share of the vote. If $x_1 < x_2$, candidate $1$ gets $(x_1 + x_2)/2$, and a move toward $x_2$ raises the share; so in an equilibrium $x_1 = x_2 = x$, with the shares $\frac12$. If $x < \frac12$, a candidate who moves a little to the right of $x$ gets almost $1 - x > \frac12$, and $x > \frac12$ is the same. At $x = \frac12$ a candidate who moves to $y \ne \frac12$ gets $\frac12 - \frac12 \lvert y - \frac12 \rvert < \frac12$. So $(\frac12, \frac12)$ is the only equilibrium: both candidates take the position of the median voter.

## When best responses fail

A best response need not exist when strategy sets are infinite. Let one player choose $x \in [0, 1]$ with the payoff $x$ for $x < 1$ and the payoff $0$ at $x = 1$. The supremum $1$ is not attained, so the player has no best response, and the game has no equilibrium. Two conditions remove this problem. If each $S_i$ is a [[compact-set]] in $\mathbb{R}^{d_i}$ and each $u_i$ is a [[continuous-function]], then each profile $s_{-i}$ of the others has a best response, by @thm:extreme-value-rn. If moreover each $S_i$ is convex and each $u_i$ is concave in $s_i$, or only quasiconcave, that is $-u_i(\cdot, s_{-i})$ is a [[quasiconvex-function]], then the best responses form convex sets. Chapter 3 proves that these conditions give an equilibrium, with a [[fixed-point]] theorem of Kakutani.

::: check chk:sgam-continuous
1. Find the Cournot equilibrium for $n = 3$, $a = 10$, $b = 1$ and $c = 1$, and the price.
2. In Bertrand competition with $c = 2$ and $a = 10$, find a profitable change for firm $2$ at the profile $(5, 5)$.
3. Is $(\frac14, \frac34)$ an equilibrium of Hotelling's model? Which candidate gains by a change?
:::
