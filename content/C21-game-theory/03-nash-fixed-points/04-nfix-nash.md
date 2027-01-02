---
title: Nash's theorem
---

We now prove **Nash's theorem**, which Chapter 1 stated as @thm:sgam-nash. The proof applies @thm:nfix-brouwer to the Nash map of @def:nfix-nash-map.

::: theorem thm:nfix-nash (Nash's theorem) {lean="none: Mathlib has no Brouwer fixed point theorem"}
Let $G$ be a finite game. A mixed profile $\sigma$ is a fixed point of the Nash map $\varphi$ if and only if it is a [[nash-equilibrium|Nash equilibrium]]. In particular, $G$ has a Nash equilibrium.
:::

::: proof
Let $m = |S_1| + \dots + |S_n|$, so that $\Sigma \subseteq \mathbb{R}^m$. Each $\Delta(S_i)$ is given by finitely many equations and weak inequalities, and it lies in $[0, 1]^{S_i}$. So $\Sigma$ is closed and bounded, and by @thm:heine-borel it is compact. It is convex, since each factor is convex, and it is not empty.

The map $\varphi$ is continuous. By @prop:sgam-multilinear, part 3, the payoff $u_i$ is continuous on $\Sigma$. The profile $(t, \sigma_{-i})$, in which player $i$ plays the point mass on $t$, depends continuously on $\sigma$, so $u_i(t, \sigma_{-i})$ is continuous in $\sigma$. The function $r \mapsto \max(0, r)$ is continuous, so each gain $g_{i t}$ of @eq:nfix-gain is continuous. The denominators in @eq:nfix-nash-map are at least $1$. So each coordinate of $\varphi$ is continuous. By @sec:nfix-opening, $\varphi$ maps $\Sigma$ into $\Sigma$, and @thm:nfix-brouwer gives a fixed point.

If $\sigma$ is an equilibrium, then $u_i(t, \sigma_{-i}) \le u_i(\sigma)$ for all $i$ and $t$, all gains are $0$, and $\varphi(\sigma) = \sigma$. Conversely, let $\varphi(\sigma) = \sigma$, fix a player $i$, and write $G_i = \sum_{t'} g_{i t'}(\sigma)$. By @prop:sgam-multilinear, part 2,
$$ u_i(\sigma) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \sigma_{-i}) $$
is a weighted mean of the numbers $u_i(t, \sigma_{-i})$ with $\sigma_i(t) > 0$. A weighted mean is not smaller than all the numbers. So there is an $s \in S_i$ with $\sigma_i(s) > 0$ and $u_i(s, \sigma_{-i}) \le u_i(\sigma)$, that is, with $g_{i s}(\sigma) = 0$. The fixed point equation at $s$ reads
$$ \sigma_i(s) = \frac{\sigma_i(s) + 0}{1 + G_i} . $$
Since $\sigma_i(s) > 0$, this gives $G_i = 0$. So $u_i(t, \sigma_{-i}) \le u_i(\sigma)$ for every $t \in S_i$. Each $\tau_i \in \Delta(S_i)$ then has $u_i(\tau_i, \sigma_{-i}) = \sum_t \tau_i(t) \, u_i(t, \sigma_{-i}) \le u_i(\sigma)$, again by part 2. This holds for every player, so $\sigma$ is a Nash equilibrium.
:::

The proof shows that an equilibrium exists. It does not say how to find one. @sec:nfix-complexity returns to this question.

::: example ex:nfix-bos (The battle of the sexes)
In the battle of the sexes of Chapter 1, the payoffs are $(2, 1)$ at $(O, O)$, $(1, 2)$ at $(F, F)$, and $(0, 0)$ otherwise. Let $p$ and $q$ be the probabilities of $O$ for the row player and the column player. Then $u_1(O, q) = 2 q$, $u_1(F, q) = 1 - q$, and $u_1 = 2 p q + (1 - p)(1 - q)$. A short computation gives the gains
$$ g_{1 O} = (1 - p) \max(0, 3 q - 1) , \qquad g_{1 F} = p \max(0, 1 - 3 q) $$
of the row player, and the gains
$$ g_{2 O} = (1 - q) \max(0, 3 p - 2) , \qquad g_{2 F} = q \max(0, 2 - 3 p) $$
of the column player. As in matching pennies, $p$ does not change if and only if $q = \frac13$, or $q > \frac13$ and $p = 1$, or $q < \frac13$ and $p = 0$. And $q$ does not change if and only if $p = \frac23$, or $p > \frac23$ and $q = 1$, or $p < \frac23$ and $q = 0$. If $q = \frac13$, then $q \ne 0, 1$, so $p = \frac23$. If $p = 1$, then $q = 1$; if $p = 0$, then $q = 0$. So $\varphi$ has the three fixed points $(1, 1)$, $(0, 0)$ and $(\frac23, \frac13)$. These are the three equilibria of @ex:sgam-bos-support, as the theorem says.
:::

## Symmetric games

Many games treat the players in the same way. A finite game is a **symmetric game** if all players have the same set $S_i = T$ of pure strategies, and
$$ u_{p(i)}(s \circ p^{-1}) = u_i(s) $$ {#eq:nfix-symmetric}
for every [[permutation]] $p$ of the players, every player $i$ and every pure profile $s$. Here $s \circ p^{-1}$ is the profile in which player $p(i)$ plays $s_i$. So if the players change places, then the payoffs change places with them. For two players with the payoff matrices $A$ and $B$, the game is symmetric if and only if $B = A^{\mathsf T}$. A zero-sum game has $B = -A$, so it is symmetric if and only if $A^{\mathsf T} = -A$, the case of @prop:zsum-symmetric.

::: proposition prop:nfix-symmetric (Symmetric equilibria) {lean="none: no Lean tie is planned"}
A symmetric finite game has a Nash equilibrium in which all players use the same mixed strategy.
:::

::: proof
First, @eq:nfix-symmetric holds for mixed profiles, with $(\sigma \circ p^{-1})_{p(j)} = \sigma_j$. By @eq:sgam-mixed-payoff,
$$ u_{p(i)}(\sigma \circ p^{-1}) = \sum_{s'} \prod_{j} (\sigma \circ p^{-1})_{j}(s'_{j}) \, u_{p(i)}(s') . $$
Put $s' = s \circ p^{-1}$. As $s$ runs through all pure profiles, so does $s'$. The product becomes $\prod_l \sigma_l(s_l)$, and $u_{p(i)}(s') = u_i(s)$. So the sum is $u_i(\sigma)$.

Let $D \subseteq \Sigma$ be the set of profiles with $\sigma_1 = \dots = \sigma_n$. It is the intersection of $\Sigma$ with a linear subspace, so it is compact, convex and not empty. Let $\sigma \in D$, let $i \ne j$ be players, and let $p$ exchange $i$ and $j$. Then $\sigma \circ p^{-1} = \sigma$, so $u_j(\sigma) = u_i(\sigma)$. The profile $(t, \sigma_{-i})$ goes to $(t, \sigma_{-j})$, so $u_j(t, \sigma_{-j}) = u_i(t, \sigma_{-i})$ for every $t \in T$. Thus $g_{j t}(\sigma) = g_{i t}(\sigma)$, and @eq:nfix-nash-map gives $\varphi(\sigma)_j = \varphi(\sigma)_i$. So $\varphi$ maps $D$ into $D$. By @thm:nfix-brouwer the restriction of $\varphi$ to $D$ has a fixed point, and by @thm:nfix-nash it is an equilibrium.
:::

A symmetric game can also have equilibria that are not symmetric. In the game with $T = \{ a, b \}$ and the payoffs $(0, 0)$ at $(a, a)$ and $(b, b)$ and $(1, 1)$ at $(a, b)$ and $(b, a)$, the pure equilibria are $(a, b)$ and $(b, a)$. The symmetric equilibrium is the mixed profile in which both players choose $a$ with the probability $\frac12$.

::: check chk:nfix-nash
1. In the proof of @thm:nfix-nash, why do we need a pure strategy $s$ with $\sigma_i(s) > 0$, and not any $s$ with $g_{i s}(\sigma) = 0$?
2. Check the gain $g_{1 O}$ of @ex:nfix-bos.
:::
