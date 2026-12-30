---
title: Exercises
---

::: exercise exr:sgam-chicken {level=1}
In the game of chicken two drivers drive at each other, and each can swerve, $S$, or go on, $G$. The payoffs are $(6, 6)$ at $(S, S)$, $(2, 7)$ at $(S, G)$, $(7, 2)$ at $(G, S)$ and $(0, 0)$ at $(G, G)$. Find all equilibria and the payoffs at each of them.
:::

::: exercise exr:sgam-majority {level=1}
Three players each choose $0$ or $1$. A player gets $1$ if her choice agrees with the choice of the majority, and $0$ otherwise. Find all pure equilibria among the $8$ pure profiles.
:::

::: exercise exr:sgam-mixed-dominator {level=1}
The row player has the rows $T$, $M$ and $B$ with the payoffs $(5, 0)$, $(2, 2)$ and $(0, 5)$ against the columns $L$ and $R$. For which $p$ does $p T + (1 - p) B$ strictly dominate $M$?
:::

::: exercise exr:sgam-pd-general {level=1}
A symmetric game has the payoffs $(\beta, \beta)$ at $(C, C)$, $(\delta, \alpha)$ at $(C, D)$, $(\alpha, \delta)$ at $(D, C)$ and $(\gamma, \gamma)$ at $(D, D)$, with $\alpha > \beta > \gamma > \delta$. Show that $D$ strictly dominates $C$, that $(D, D)$ is the only equilibrium, and that both players prefer $(C, C)$ to it.
:::

::: exercise exr:sgam-support-three {level=2}
Let
$$ A = \begin{pmatrix} 0 & -1 & 2 \\ 2 & 0 & -1 \\ -1 & 2 & 0 \end{pmatrix} . $$
Show that the uniform strategies $x = y = \frac13 \mathbf 1$ form an equilibrium of the zero-sum game $(A, -A)$, and find the payoff of the row player. Show that the game has no pure equilibrium.
:::

::: exercise exr:sgam-weak-removes {level=2}
In the game with the payoffs $(1, 1)$ at $(T, L)$ and $(0, 0)$ at the other three cells, show that $(B, R)$ is an equilibrium, and that the iterated removal of weakly dominated strategies removes it.
:::

::: exercise exr:sgam-three-player-belief {level=2 source=osborne1994}
Players $1$ and $2$ choose $U$ or $D$ and $L$ or $R$, and their payoffs are $0$. Player $3$ chooses one of $M_1$, $M_2$, $M_3$ and $M_4$, with the payoffs
$$ M_1 = \begin{pmatrix} 8 & 0 \\ 0 & 0 \end{pmatrix} , \quad M_2 = \begin{pmatrix} 4 & 0 \\ 0 & 4 \end{pmatrix} , \quad M_3 = \begin{pmatrix} 0 & 0 \\ 0 & 8 \end{pmatrix} , \quad M_4 = \begin{pmatrix} 3 & 3 \\ 3 & 3 \end{pmatrix} , $$
where the rows are $U$ and $D$ and the columns are $L$ and $R$. Show that $M_2$ is a best response to the correlated belief $\frac12 (U, L) + \frac12 (D, R)$, so that it is not strictly dominated. Show that $M_2$ is a best response to no belief under which players $1$ and $2$ choose independently.
:::

::: exercise exr:sgam-potential-decomposition {level=2}
Show that $\Phi$ is an exact potential of a game $G$ if and only if for each player $i$ there is a function $d_i : S_{-i} \to \mathbb{R}$ with $u_i(s) = \Phi(s) + d_i(s_{-i})$ for all $s$.
:::

::: exercise exr:sgam-braess-six {level=2}
Six drivers go from $s$ to $t$. The roads $s \to A$ and $B \to t$ take $10 k$ minutes when $k$ drivers use them, and the roads $A \to t$ and $s \to B$ take $k + 50$ minutes. Show that three drivers on each route is an equilibrium, and find the time of each driver. Then add a road $A \to B$ that takes $k + 10$ minutes. Show that two drivers on each of the three routes is an equilibrium, and compare the times.
:::

::: exercise exr:sgam-cournot-costs {level=2}
In Cournot competition let firm $i$ have the unit cost $c_i$. Assume that the equilibrium has all $q_i > 0$. Show that
$$ q_i = \frac{a - (n + 1) c_i + \sum_j c_j}{(n + 1) b} . $$
:::

::: exercise exr:sgam-lp-elimination {level=2 compute=true}
Use `Eliminate` on random $10 \times 10$ bimatrix games with entries from $0$ to $9$, once with the rows first and once with the columns first. Check that both orders leave the same strategies, and that each pure equilibrium found by `PureEquilibria` survives. Which results of the chapter predict this?
:::

::: exercise exr:sgam-lean-potential {level=2 lean=true}
In Lean with Mathlib, let `ι` be a finite type of players and `S i` a finite nonempty type of strategies for each `i`. Let `u : ι → (∀ i, S i) → ℝ` and `Φ : (∀ i, S i) → ℝ` satisfy @eq:sgam-potential, with `Function.update s i t` for $(t, s_{-i})$. Prove that some profile is a pure equilibrium, with `Finset.exists_max_image`.
:::

::: exercise exr:sgam-bertrand-costs {level=3}
Two firms have the unit costs $c_1 = 2$ and $c_2 = 4$, and the demand at the price $p$ is $10 - p$ for $0 \le p \le 10$. The firm with the lower price sells the whole demand, and at equal prices the firms share it. First let the prices be integers from $0$ to $10$; find all pure equilibria. Then let the prices be real numbers in $[0, 10]$; show that there is no pure equilibrium.
:::

::: exercise exr:sgam-infinite-elimination {level=3}
A game has one player with the strategies $1, 2, 3, \dots$ and one more strategy $\omega$, with $u(k) = 1 - 1/k$ and $u(\omega) = 0$.

1. Show that every strategy is strictly dominated, and that the game has no equilibrium.
2. Show that one step may remove all the strategies $1, 2, 3, \dots$ at once, and that it leaves $\{ \omega \}$, where no strategy is dominated.
3. Show that a sequence of steps that removes $\omega$ first and then finitely many strategies at each step never reaches a set without dominated strategies.

Which hypothesis of @thm:sgam-iterated-elimination fails?
:::

::: exercise exr:sgam-improvement-cycles {level=3 source=monderershapley1996}
Let $G_1$ be the bimatrix game with $A = \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Show that every improvement path of $G_1$ is finite, but $G_1$ has no exact potential. Show moreover that no $P : S \to \mathbb{R}$ has the property that $u_i(t, s_{-i}) - u_i(s)$ and $P(t, s_{-i}) - P(s)$ always have the same sign.
:::

::: exercise exr:sgam-full-support-belief {level=4 source=osborne1994}
In a finite game of two players, let $s_1$ be a strategy of player $1$ that no mixed strategy weakly dominates. Show that $s_1$ is a best response to a belief $\mu \in \Delta(S_2)$ with $\mu(c) > 0$ for every $c \in S_2$.
:::

## Talk about it

- The prisoner's dilemma and Braess's network both have a unique equilibrium that is worse for everybody than another profile. What would the players need to reach the better profile?
- @thm:sgam-iterated-elimination says that the order of removal does not matter. Discuss what this means for a player who does not know how far the others think.
- Which of the four readings of an equilibrium in @sec:sgam-interpretations fits the Cournot model best, and which fits Braess's network best?
