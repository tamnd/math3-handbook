---
title: The sequence form
---

A zero-sum game in a tree can be solved through its strategic form and the minimax theorem. But by @prop:exgm-strategic-form the strategic form can be huge, and Kuhn's poker below already gives each player $64$ pure strategies. This section solves the game in the tree itself, with one linear program whose size is that of the tree. We follow von Stengel [@vonstengel1996, Sections 3 to 5].

Let $\Gamma$ be a finite zero-sum game of two players with perfect recall. We write $u = u_1 = -u_2$.

## Sequences and realization plans

By perfect recall, all histories of an information set $I \in \mathcal{I}_i$ have the same experience $X_i(I)$, and $I$ occurs at most once in any experience (@sec:exgm-information). The list $X_i(I)$ followed by $(I, a)$ is therefore fixed by its last pair $(I, a)$, and we name it by this pair. The *sequences* of player $i$ are the empty sequence $\varnothing$ and the pairs $(I, a)$ with $I \in \mathcal{I}_i$ and $a \in A(I)$. They form the set
$$ Q_i = \{ \varnothing \} \cup \{ (I, a) : I \in \mathcal{I}_i , \ a \in A(I) \} , \qquad |Q_i| = 1 + \sum_{I \in \mathcal{I}_i} |A(I)| . $$
We regard $X_i(I)$ as an element of $Q_i$: it is $\varnothing$ or its last pair. In the same way $X_i(z) \in Q_i$ for $z \in Z$.

::: definition def:exgm-realization-plan (Realization plan) {lean="none: no Lean tie is planned"}
A **realization plan** of player $i$ is a vector $x \in \mathbb{R}^{Q_i}$ with $x \ge 0$, $x(\varnothing) = 1$ and
$$ \sum_{a \in A(I)} x(I, a) = x(X_i(I)) \qquad \text{for each } I \in \mathcal{I}_i . $$ {#eq:exgm-plan}
:::

The conditions are linear. For player 1 we write them as $E x = e$, where $E$ has a row for $\varnothing$ and a row for each $I \in \mathcal{I}_1$, and $e = (1, 0, \dots, 0)$. For player 2 we write $F y = f$ in the same way. The plans form the polytopes $X = \{ x \ge 0 : E x = e \}$ and $Y = \{ y \ge 0 : F y = f \}$. By @eq:exgm-plan and $x \ge 0$, each entry of a plan is at most the entry of the sequence before it, so $0 \le x \le 1$ and $X$ and $Y$ are compact.

A behavior strategy $\beta_i$ gives a plan: let $x(I, a)$ be the product of the probabilities $\beta_i(a' \mid I')$ over the pairs $(I', a')$ of the list $X_i(I)$ followed by $(I, a)$. Then @eq:exgm-plan holds since $\sum_a \beta_i(a \mid I) = 1$, and by @eq:exgm-realization the realization probability of $z$ is $\rho_i(\beta_i, z) = x(X_i(z))$. Conversely, a plan $x$ comes from the behavior strategy
$$ \beta_i(a \mid I) = \frac{x(I, a)}{x(X_i(I))} \quad \text{if } x(X_i(I)) > 0 , $$ {#eq:exgm-plan-behavior}
with any distribution where $x(X_i(I)) = 0$. Along the list $X_i(I)$, $(I, a)$ the quotients telescope to $x(I, a)$, as in the proof of @thm:exgm-kuhn. If an entry is $0$, then the first entry $0$ on the list has a quotient $0$, and the product is $0$ too [@vonstengel1996, Proposition 3.4].

## The payoff matrix

For $\sigma \in Q_1$ and $\tau \in Q_2$ let
$$ A(\sigma, \tau) = \sum \bigl\{ p_c(z) \, u(z) : z \in Z, \ X_1(z) = \sigma, \ X_2(z) = \tau \bigr\} . $$
Each leaf contributes to one entry, so $A$ has at most $|Z|$ entries that are not $0$. If $x$ and $y$ are the plans of the behavior strategies $\beta_1$ and $\beta_2$, then by @eq:exgm-outcome-law the expected payoff is
$$ \sum_{z \in Z} p_c(z) \, \rho_1(\beta_1, z) \, \rho_2(\beta_2, z) \, u(z) = \sum_{z \in Z} p_c(z) \, x(X_1(z)) \, y(X_2(z)) \, u(z) = x^{\mathsf T} A y . $$ {#eq:exgm-sequence-payoff}
The data $(A, E, e, F, f)$ form the **sequence form** of $\Gamma$.

::: proposition prop:exgm-sequence-form (Zero-sum games in sequence form) {lean="none: no Lean tie is planned"}
Let $\Gamma$ be a finite zero-sum game of two players with perfect recall, with the sequence form $(A, E, e, F, f)$. The linear programs
$$ \begin{aligned} (\mathrm{P}) \quad & \text{maximize } f^{\mathsf T} q \ \text{ subject to } \ E x = e , \ x \ge 0 , \ F^{\mathsf T} q \le A^{\mathsf T} x , \\ (\mathrm{D}) \quad & \text{minimize } e^{\mathsf T} p \ \text{ subject to } \ F y = f , \ y \ge 0 , \ E^{\mathsf T} p \ge A y , \end{aligned} $$ {#eq:exgm-sequence-lp}
with free vectors $q$ and $p$, have optimal solutions and the same optimal value $v$. If $(x, q)$ and $(y, p)$ are optimal, then the behavior strategies of $x$ and $y$ by @eq:exgm-plan-behavior are optimal strategies of the two players. Also, $v$ is the value of the mixed extension of the strategic form of $\Gamma$.
:::

::: proof
The plan is to remove the inner player by duality, so that each player's problem becomes one program, and then to see that the two programs are dual.

Fix $x \in X$. Player 2 wants to minimize $x^{\mathsf T} A y = (A^{\mathsf T} x)^{\mathsf T} y$ over $Y$. This is a program in the standard form @eq:lpsx-standard with the cost vector $A^{\mathsf T} x$ and the constraints $F y = f$, $y \ge 0$, and its dual @eq:lpsx-dual is "maximize $f^{\mathsf T} q$ subject to $F^{\mathsf T} q \le A^{\mathsf T} x$". The polytope $Y$ is compact and not empty, so the minimum is finite, and @thm:lpsx-duality gives
$$ \min_{y \in Y} x^{\mathsf T} A y = \max \{ f^{\mathsf T} q : F^{\mathsf T} q \le A^{\mathsf T} x \} . $$
So the optimal value of $(\mathrm{P})$ is $\max_{x \in X} \min_{y \in Y} x^{\mathsf T} A y$. In the same way, for fixed $y$, the program "maximize $(A y)^{\mathsf T} x$ subject to $E x = e$, $x \ge 0$" is the program @eq:lpsx-standard for the cost $-A y$. Its dual, after the change $p \mapsto -p$, is "minimize $e^{\mathsf T} p$ subject to $E^{\mathsf T} p \ge A y$". So $(\mathrm{D})$ is feasible, and its optimal value is $\min_{y \in Y} \max_{x \in X} x^{\mathsf T} A y$. This is the minimum of a continuous function on a compact set, so it is finite and attained.

Next, $(\mathrm{P})$ is the dual of $(\mathrm{D})$. The program $(\mathrm{D})$ minimizes over $y \ge 0$ and a free $p$, with the constraints $F y = f$ and $E^{\mathsf T} p - A y \ge 0$. By the rules that follow @def:lpsx-dual, its dual has a free variable $q$ for $F y = f$ and a variable $x \ge 0$ for the other constraints. It has the constraint $F^{\mathsf T} q - A^{\mathsf T} x \le 0$ for $y \ge 0$, the constraint $E x = e$ for the free $p$, and the objective $f^{\mathsf T} q$. This is $(\mathrm{P})$. Since $(\mathrm{D})$ has a finite optimal value, @thm:lpsx-duality, applied to $(\mathrm{D})$ in standard form, says that $(\mathrm{P})$ has an optimal solution with the same value $v$.

Let $(x^*, q^*)$ and $(y^*, p^*)$ be optimal. By the first step,
$$ \min_{y \in Y} x^{*\mathsf T} A y \ge f^{\mathsf T} q^* = v = e^{\mathsf T} p^* \ge \max_{x \in X} x^{\mathsf T} A y^* . $$
So $x^*$ guarantees player 1 at least $v$ against every plan of player 2, and $y^*$ holds her to at most $v$. Let $\beta_1^*$ and $\beta_2^*$ be the behavior strategies of $x^*$ and $y^*$. A mixed strategy of player 2 is equivalent to a behavior strategy by @thm:exgm-kuhn, whose plan $y$ gives the payoff $x^{*\mathsf T} A y \ge v$ by @eq:exgm-sequence-payoff. So $\beta_1^*$, and the mixed strategy equivalent to it, give player 1 at least $v$ against every mixed strategy of player 2, and in the same way $\beta_2^*$ gives her at most $v$. Hence $v$ is the value of the mixed extension (@thm:zsum-minimax), and the strategies are optimal.
:::

The program $(\mathrm{P})$ has $|Q_1| + |\mathcal{I}_2| + 1$ variables and $|\mathcal{I}_1| + 1 + |Q_2|$ constraints, so its size is linear in the size of the tree. The strategic form can be exponentially larger. If player 1 moves at $k$ information sets with two moves each, she has $2 k + 1$ sequences but $2^k$ pure strategies. Without perfect recall the problem is much harder. Von Stengel reports a result of Koller and Megiddo that it is then NP-hard to find an optimal mixed strategy, and that a max-min behavior strategy can involve irrational numbers [@vonstengel1996, Section 7]. For games that are not zero-sum, the sequence form gives a linear complementarity problem of the same size, which Lemke's algorithm solves [@kollermegiddovonstengel1996].

::: example ex:exgm-kuhn-poker (Kuhn's poker)
Three cards J, Q and K, ranked in this order, are shuffled, and each player gets one; each player puts $1$ into the pot. Player 1 checks or bets $1$. After a bet, player 2 folds, and player 1 wins the pot, or calls with $1$, and the higher card wins. After a check, player 2 checks, and the higher card wins, or bets $1$; then player 1 folds or calls, and the higher card wins. The net gains are $\pm 1$ after two checks or a fold, and $\pm 2$ after a call.

Each player has six information sets. Player 1 has them at her first move and after a check and a bet, with each of the three cards. Player 2 has them after a check and after a bet, with each card. Each set has two moves, so each player has $2^6 = 64$ pure strategies but only $13$ sequences. The program of @exr:exgm-kuhn-compute solves $(\mathrm{P})$ and $(\mathrm{D})$ exactly. The value of the game is $v = -\frac{1}{18}$: player 2, who moves second, has the advantage. The strategic form, a $64 \times 64$ matrix game, gives the same value, and best responses to the computed behavior strategies confirm that each guarantees $-\frac{1}{18}$.

The program returns this pair of optimal behavior strategies. Player 1 checks with every card. After a check and a bet she folds with J, calls with probability $\frac{1}{3}$ with Q, and calls with K. After a check, player 2 bets with probability $\frac{1}{3}$ with J, checks with Q and bets with K. After a bet, he folds with J, calls with probability $\frac{1}{3}$ with Q, and calls with K. So player 2 bluffs: with the worst card he sometimes bets. Optimal strategies need not be unique; the program returns one optimal pair.
:::

::: check chk:exgm-sequence-form
1. Write the matrix $E$ and the vector $e$ for player 1 in the card game of @ex:exgm-card-game.
2. In the card game, which plan of player 1 belongs to the behavior strategy of @ex:exgm-card-game?
:::
