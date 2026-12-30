---
title: Games and mixed strategies
---

This section gives the definitions of the chapter: games in strategic form, mixed strategies and expected payoffs.

## Games in strategic form

::: definition def:sgam-strategic-game (Game in strategic form) {lean="none: Mathlib has no games in strategic form"}
A **game in strategic form** consists of a finite set $N = \{1, \dots, n\}$ of players and, for each player $i$, a nonempty set $S_i$ of **pure strategies** and a payoff function $u_i : S \to \mathbb{R}$, where $S = S_1 \times \dots \times S_n$. An element $s = (s_1, \dots, s_n)$ of $S$ is a **strategy profile**. The game is finite if each $S_i$ is finite.
:::

The players choose at the same time, and no player sees the choice of another. Each player knows the sets $S_j$ and the functions $u_j$ of all players. A game in strategic form is also called a game in normal form. The three games of @sec:sgam-opening are finite, with $n = 2$ and two strategies for each player.

::: definition def:sgam-bimatrix-game (Bimatrix game) {lean="none: Mathlib has no bimatrix games"}
A **bimatrix game** is a finite game of two players with $S_1 = \{1, \dots, m\}$ and $S_2 = \{1, \dots, n\}$. Its payoffs are given by two real $m \times n$ matrices $A$ and $B$, with $u_1(i, j) = a_{ij}$ and $u_2(i, j) = b_{ij}$. We write the game as $(A, B)$.
:::

The game $(A, B)$ is zero-sum if $B = -A$: the gain of one player is the loss of the other. Then $(A, -A)$ is the [[matrix-game]] of C4 with the matrix $P = A$. Matching pennies is zero-sum; the prisoner's dilemma and the battle of the sexes are not.

## Mixed strategies

A [[matrix-game|mixed strategy]] of player $i$ in a finite game is a probability vector $\sigma_i \in \Delta(S_i)$: a function $\sigma_i : S_i \to [0, 1]$ with $\sum_{t \in S_i} \sigma_i(t) = 1$. For $S_i = \{1, \dots, m\}$ this is the simplex $\Delta_m$ of @eq:cvxs-simplex. The pure strategy $t$ is the vertex $e_t$ of $\Delta(S_i)$, the point mass at $t$. A mixed profile is $\sigma = (\sigma_1, \dots, \sigma_n)$, and the players randomize independently.

::: definition def:sgam-mixed-extension (Mixed extension) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game. The **mixed extension** of $G$ is the game with the strategy sets $\Delta(S_i)$ and the payoffs
$$ u_i(\sigma) = \sum_{s \in S} \sigma_1(s_1) \cdots \sigma_n(s_n) \, u_i(s) . $$ {#eq:sgam-mixed-payoff}
:::

So $u_i(\sigma)$ is the [[expectation]] of $u_i(s)$ when the coordinates $s_j$ of $s$ are drawn independently, with the laws $\sigma_j$. We use the same letter $u_i$, since at the point masses @eq:sgam-mixed-payoff gives back $u_i$ on $S$. In a bimatrix game, for $x \in \Delta_m$ and $y \in \Delta_n$,
$$ u_1(x, y) = x^{\mathsf T} A y , \qquad u_2(x, y) = x^{\mathsf T} B y . $$

::: proposition prop:sgam-multilinear (Mixed payoffs) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game, and let $i$ and $j$ be players.

1. For fixed $\sigma_{-j}$, the map $\sigma_j \mapsto u_i(\sigma_j, \sigma_{-j})$ is affine on $\Delta(S_j)$.
2. $u_i(\sigma) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \sigma_{-i})$.
3. The function $u_i$ is continuous on $\Delta(S_1) \times \dots \times \Delta(S_n)$.
4. A mixed strategy $\sigma_i$ maximizes $u_i(\cdot, \sigma_{-i})$ on $\Delta(S_i)$ if and only if each $t$ with $\sigma_i(t) > 0$ maximizes $u_i(\cdot, \sigma_{-i})$ on $S_i$.
:::

::: proof
Group the terms of @eq:sgam-mixed-payoff by the value $t$ of $s_j$:
$$ u_i(\sigma) = \sum_{t \in S_j} \sigma_j(t) \sum_{s_{-j} \in S_{-j}} \prod_{k \ne j} \sigma_k(s_k) \, u_i(t, s_{-j}) = \sum_{t \in S_j} \sigma_j(t) \, u_i(t, \sigma_{-j}) , $$
since the inner sum is @eq:sgam-mixed-payoff for the profile $(e_t, \sigma_{-j})$. For $j = i$ this is part 2. The right side is linear in the numbers $\sigma_j(t)$, which gives part 1. The function $u_i$ is a polynomial in the coordinates of $\sigma$, so it is continuous. For part 4, let $M = \max_{t \in S_i} u_i(t, \sigma_{-i})$. By part 2, $u_i(\sigma_i, \sigma_{-i})$ is a weighted mean of the numbers $u_i(t, \sigma_{-i})$, so it is at most $M$, with equality if and only if each $t$ with $\sigma_i(t) > 0$ has $u_i(t, \sigma_{-i}) = M$. A pure strategy attains $M$, so $M$ is the maximum on $\Delta(S_i)$.
:::

::: example ex:sgam-bos-payoffs (Mixed payoffs in the battle of the sexes)
In the battle of the sexes let the row player choose $O$ with probability $p$ and the column player with probability $q$. Then
$$ u_1 = 2 p q + (1 - p)(1 - q) = p (3 q - 1) + 1 - q . $$
For fixed $q$ this is affine in $p$, as part 1 says. If $q > \frac13$ the row player gets most with $p = 1$, if $q < \frac13$ with $p = 0$, and if $q = \frac13$ every $p$ gives $\frac23$, as part 4 predicts.
:::

## Payoffs are utilities

The mixed extension assumes that a player compares random outcomes by the expected payoff. The theorem of von Neumann and Morgenstern says when this is possible. Let $Z$ be a finite set of outcomes, and let a player have a preference $\succsim$ on the lotteries $\Delta(Z)$, with strict part $\succ$ and indifference $\sim$.

::: proposition prop:sgam-expected-utility (Expected utility, stated) {lean="none: stated without proof"}
Let $\succsim$ be complete and transitive on $\Delta(Z)$, and assume two axioms. Independence: for $p, q, r \in \Delta(Z)$ and $0 < \alpha \le 1$, we have $p \succsim q$ if and only if $\alpha p + (1 - \alpha) r \succsim \alpha q + (1 - \alpha) r$. Continuity: if $p \succ q \succ r$, then some $\alpha, \beta \in (0, 1)$ have $\alpha p + (1 - \alpha) r \succ q \succ \beta p + (1 - \beta) r$. Then there is a function $v : Z \to \mathbb{R}$ with
$$ p \succsim q \iff \sum_{z \in Z} p(z) v(z) \ge \sum_{z \in Z} q(z) v(z) , $$
and $v$ is unique up to a map $v \mapsto a v + b$ with $a > 0$.
:::

We state this result without proof. The theorem goes back to [@vonneumannmorgenstern2007], and [@vonstengel2021, Section 5.8] proves a form of it. The payoffs of a game are utilities of this kind, and this has two consequences. A map $u_i \mapsto a u_i + b$ with $a > 0$ changes no comparison of player $i$, so it changes nothing in the game. And the payoffs of two players have no common unit, so a sum $u_1 + u_2$ has no meaning for the players. We add payoffs of different players only in @sec:sgam-potential, where the costs are travel times, and in Chapter 9.

::: check chk:sgam-games
1. In the prisoner's dilemma, let $x = (p, 1 - p)$ and $y = (q, 1 - q)$, with $C$ first. Compute $u_2(x, y)$.
2. A game has three players with $2$, $3$ and $4$ pure strategies. How many pure profiles does it have, and what is the dimension of the set of mixed profiles?
3. In the battle of the sexes the column player plays $O$ with probability $\frac13$. Show that every mixed strategy of the row player is a best answer.
:::
