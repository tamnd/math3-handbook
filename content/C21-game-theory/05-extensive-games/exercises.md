---
title: Exercises
---

::: exercise exr:exgm-strategic-form-two {level=1}
Player 1 chooses $U$ or $D$. After $U$, player 2 chooses $l$, with the payoffs $(3, 1)$, or $r$, with $(0, 0)$. After $D$, player 2 chooses $l'$, with $(1, 2)$, or $r'$, with $(2, 1)$. Write the strategic form, find all pure Nash equilibria, and find the subgame perfect equilibrium.
:::

::: exercise exr:exgm-three-players {level=1}
Three players move once each, in the order 1, 2, 3, and each sees the earlier moves. Player 1 chooses $L$ or $R$, player 2 chooses $l$ or $r$, and player 3 chooses $u$ or $d$. The payoffs are
$$ \begin{aligned} & L l u \colon (1, 2, 0) , \quad L l d \colon (0, 0, 1) , \quad L r u \colon (2, 1, 1) , \quad L r d \colon (3, 0, 0) , \\ & R l u \colon (0, 3, 2) , \quad R l d \colon (1, 1, 1) , \quad R r u \colon (2, 2, 0) , \quad R r d \colon (0, 1, 3) . \end{aligned} $$
Count the pure strategies of each player, and find the subgame perfect equilibrium by backward induction.
:::

::: exercise exr:exgm-count-depth-four {level=1}
In a tree of depth four, every history of length less than four has two moves, and the players move in the order 1, 2, 1, 2. Count the pure strategies of each player. If player 2 fixes a strategy, how many different terminal histories can player 1 reach?
:::

::: exercise exr:exgm-ultimatum-cents {level=1}
In the ultimatum game of @ex:exgm-ultimatum, let the offers be the whole numbers of cents $y \in \{ 0, 1, \dots, 100 \}$. Find all subgame perfect equilibria in pure strategies.
:::

::: exercise exr:exgm-depth-three-nash {level=2}
Find all pure Nash equilibria of the game of @ex:exgm-depth-three. For each one that is not subgame perfect, name the move that a player would not make if the play came to it.
:::

::: exercise exr:exgm-nim {level=2}
In Nim, two players take turns. A move removes one or more objects from one heap, and the player who takes the last object wins. Start with heaps of $1$, $2$ and $3$ objects. By backward induction, show that the second player can force a win. Hint: first show that two equal heaps are a loss for the player who moves.
:::

::: exercise exr:exgm-forgetful {level=2}
One player chooses $L$ or $R$. Then she chooses $l$ or $r$, but she has forgotten her first move, so the histories $(L)$ and $(R)$ form one information set. She gets $1$ after $(L, l)$ and after $(R, r)$, and $0$ otherwise. Show that the mixed strategy that plays $L l$ and $R r$ with the probability $\frac12$ each is equivalent to no behavior strategy. Which hypothesis of @thm:exgm-kuhn fails?
:::

::: exercise exr:exgm-driver {level=2}
Take the absent-minded driver of @ex:exgm-absent-minded, who plans to continue with the probability $p$ at each junction.

1. She is at a junction. Show that the conditional probability that it is the first junction is $\alpha = 1/(1 + p)$, if she weighs the two junctions by how often the plan visits them.
2. Let $p = \frac23$. At the junction, with this belief, she can choose a new probability $q$ of continuing, here and at the next junction if she comes to it. Show that her expected payoff is $(8 + 6 q - 9 q^2)/5$, so that she wants $q = \frac13$ and not $\frac23$.
3. Find the $p$ for which the new choice $q = p$ is best when the belief is $\alpha = 1/(1 + p)$.
4. If she can change her move only at the junction where she is, and expects to follow $p$ at the other one, show that $p = \frac23$ is best for her.
:::

::: exercise exr:exgm-finite-horizon {level=2}
In the bargaining game of @sec:exgm-bargaining, let $\delta_1 = \delta_2 = \delta$, and let both players get $0$ if there is no agreement in the periods $0, 1, \dots, T - 1$. Show that the game has exactly one subgame perfect equilibrium, in which player 1 gets
$$ x(T) = \frac{1 - (-\delta)^T}{1 + \delta} , $$
and find the limit of $x(T)$ as $T \to \infty$.
:::

::: exercise exr:exgm-breakdown {level=2}
Change the bargaining game: there is no discounting, but after each rejection the talks break down with the probability $q \in (0, 1)$, drawn by chance, and then both players get $0$. This game is infinite and has chance moves, so it is outside @def:exgm-extensive-game. Take @eq:exgm-expected-payoff as its expected payoffs: for each pure profile, at most countably many terms of the sum are not $0$. Show that this game has the same subgame perfect equilibrium as the game of @thm:exgm-rubinstein with $\delta_1 = \delta_2 = 1 - q$, and that player 1 gets $1/(2 - q)$.
:::

::: exercise exr:exgm-kuhn-compute {level=2 compute=true}
With the package `examples/C21/extensive`, build Kuhn's poker with `KuhnPoker`, solve it with `Solve`, and print the value and the behavior strategies. Then check the value with the strategic form, by `StrategicForm` and the matrix game solver of `examples/C21/zerosum`, and check with `BestResponse` that each computed strategy guarantees the value.
:::

::: exercise exr:exgm-never-stop {level=3}
One player chooses, at each of the times $t = 0, 1, 2, \dots$, to stop or to continue, until she stops. She gets $1$ if she never stops and $0$ if she stops at some time. Show that the strategy "stop at every time" passes the test of @prop:exgm-one-shot at every history, but that it is not subgame perfect. Which hypothesis of the proposition fails?
:::

::: exercise exr:exgm-undominated {level=3}
In a game of three players, players 2 and 3 always get $0$. Player 1 chooses $T$ or $B$, player 2 chooses $L$ or $R$, and player 3 chooses $l$ or $r$. Player 1 gets $0$ after $B$, and after $T$ she gets $0$, $1$, $1$ and $-1$ against $(L, l)$, $(L, r)$, $(R, l)$ and $(R, r)$. Show that $(B, L, l)$ is a Nash equilibrium in which no player uses a weakly dominated strategy, but that it is not perfect. So the converse of part 2 of @thm:exgm-perfect-exists fails.
:::

::: exercise exr:exgm-signal {level=3}
The entrant chooses $\mathrm{Out}$, with the payoffs $(0, 2)$, or comes in by $\mathrm{In}_1$ or $\mathrm{In}_2$. The incumbent sees that the entrant came in but not which way, and chooses $F$ or $A$. The payoffs are $(-1, -1)$ after $(\mathrm{In}_1, F)$, $(2, 1)$ after $(\mathrm{In}_1, A)$, $(-1, 1)$ after $(\mathrm{In}_2, F)$ and $(1, 0)$ after $(\mathrm{In}_2, A)$. Let $\mu$ be the belief of the incumbent that the entrant came by $\mathrm{In}_1$, and let $\varphi$ be the probability of $F$. Find all sequential equilibria.
:::

::: exercise exr:exgm-agent-signal {level=3}
For the game of @exr:exgm-signal, find all perfect equilibria of the agent form, and the limits of the beliefs $\mathbb{P}_{\beta^k}(\mathrm{In}_1) / \mathbb{P}_{\beta^k}(\{ \mathrm{In}_1, \mathrm{In}_2 \})$ along their trembles. Check that they give exactly the sequential equilibria.
:::

::: exercise exr:exgm-lean-zermelo {level=2 lean=true}
In Lean with Mathlib, define an inductive type of finite trees of win and loss with two players. A leaf names the winner, and a node names the player who moves and has the children `Fin n → GTree`. Define inductively when player `p` can force a win in a tree, and prove that in every tree exactly one of the two players can force a win.
:::
