---
title: A fixed point in every game
---

Chapter 1 stated Nash's theorem: every finite game has an equilibrium in mixed strategies (@thm:sgam-nash). This chapter proves it. The proof does not solve any equations. It builds a continuous map of the set of mixed profiles to itself, and it shows that the fixed points of this map are exactly the equilibria. Then a theorem about all continuous maps does the rest.

Let $G$ be a finite game with the players $N = \{ 1, \dots, n \}$ and the pure strategies $S_i$ (@def:sgam-strategic-game). We write
$$ \Sigma = \Delta(S_1) \times \dots \times \Delta(S_n) $$
for the set of mixed profiles, with the payoffs $u_i(\sigma)$ of @eq:sgam-mixed-payoff. For a profile $\sigma$, a player $i$ and a pure strategy $t \in S_i$, the number
$$ g_{i t}(\sigma) = \max \bigl( 0 , \ u_i(t, \sigma_{-i}) - u_i(\sigma) \bigr) $$ {#eq:nfix-gain}
is the gain of player $i$ if she changes from $\sigma_i$ to $t$ while the others keep $\sigma_{-i}$, or $0$ if there is no gain.

::: definition def:nfix-nash-map (Nash map) {lean="none: no Lean tie is planned"}
The **Nash map** of $G$ is the map $\varphi \colon \Sigma \to \Sigma$ with
$$ \varphi(\sigma)_i(t) = \frac{\sigma_i(t) + g_{i t}(\sigma)}{1 + \sum_{t' \in S_i} g_{i t'}(\sigma)} \qquad (i \in N , \ t \in S_i) . $$ {#eq:nfix-nash-map}
:::

Each player moves weight to the pure strategies that do better than her present mixture, in proportion to the gain. The numbers $\varphi(\sigma)_i(t)$ are nonnegative, and for each $i$ they add up to $1$, so $\varphi(\sigma)_i$ is again a mixed strategy. If $\sigma$ is an equilibrium, then all gains are $0$ and $\varphi(\sigma) = \sigma$. @sec:nfix-nash proves the converse: every fixed point of $\varphi$ is an equilibrium.

## Matching pennies

In matching pennies (@sec:sgam-opening) let the row player show heads with the probability $p$, and the column player with the probability $q$. Then $u_1(H, q) = 2 q - 1$, $u_1(T, q) = 1 - 2 q$ and $u_1 = (2 p - 1)(2 q - 1)$. So
$$ g_{1 H} = 2 (1 - p) \max(0, 2 q - 1) , \qquad g_{1 T} = 2 p \max(0, 1 - 2 q) . $$
For $q > \frac12$ only $g_{1 H}$ is positive, and the new probability of heads is
$$ p' = \frac{p + 2 (1 - p)(2 q - 1)}{1 + 2 (1 - p)(2 q - 1)} , $$
which is larger than $p$ unless $p = 1$. For $q < \frac12$ the new value $p' = p / (1 + 2 p (1 - 2 q))$ is smaller than $p$ unless $p = 0$. The column player wins when the coins differ, so for her the roles of heads and tails change: $q$ goes up when $p < \frac12$ and down when $p > \frac12$, unless $q$ is already at the end.

So $p' = p$ only if $q = \frac12$, or $q > \frac12$ and $p = 1$, or $q < \frac12$ and $p = 0$. In the same way $q' = q$ only if $p = \frac12$, or $p < \frac12$ and $q = 1$, or $p > \frac12$ and $q = 0$. If $q = \frac12$, the second list forces $p = \frac12$. If $q > \frac12$ and $p = 1$, the second list asks for $q = 0$, which is false; the case $q < \frac12$ and $p = 0$ fails in the same way. So the only fixed point is $(\frac12, \frac12)$, the equilibrium of matching pennies. @fig:nfix-opening shows the map.

::: figure fig:nfix-opening {fig=c21-nfix-opening width=0.6}
The Nash map of matching pennies. The point $(p, q)$ gives the probabilities of heads of the two players. Each arrow goes from $(p, q)$ toward its image, at half its length. The arrows turn clockwise around the only fixed point $(\frac12, \frac12)$.
:::

## The question

The arrows turn around the fixed point and do not point to it. So the iteration $\sigma, \varphi(\sigma), \varphi(\varphi(\sigma)), \dots$ need not converge, and we cannot find the fixed point by iteration. Two questions remain. Does every continuous map of a simplex, or of a product of simplices, to itself have a fixed point? And can a program find one, or a point near one? Sperner's lemma, a statement about labels on a grid, answers both questions. @sec:nfix-sperner proves it, @sec:nfix-brouwer derives Brouwer's fixed point theorem from it, and @sec:nfix-nash proves Nash's theorem. @sec:nfix-complexity turns the proof into a search.

::: check chk:nfix-opening
1. Show that $\sum_{t \in S_i} \varphi(\sigma)_i(t) = 1$.
2. In matching pennies, compute $\varphi(\sigma)$ at $p = q = 1$.
:::
