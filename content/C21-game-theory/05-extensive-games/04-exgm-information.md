---
title: Information sets and Kuhn's theorem
---

In poker a player does not see the cards of the others, and in the card game below the second player does not see the card of the first. Then a player who moves does not know the history, only a set of histories that contains it. In this section all games are finite.

::: definition def:exgm-information-set (Extensive game with imperfect information) {lean="none: no Lean tie is planned"}
An extensive game with imperfect information is a finite extensive game (@def:exgm-extensive-game) together with, for each player $i$, a partition $\mathcal{I}_i$ of $H_i$ such that $A(h) = A(h')$ whenever $h$ and $h'$ lie in the same block. Each block $I \in \mathcal{I}_i$ is an **information set of a game**, or for short an information set of player $i$, and $A(I)$ is the common set of moves. We assume that different information sets have disjoint sets of moves.
:::

When player $i$ moves at $h \in I$, she knows $I$ but not which history in $I$ has happened. So her strategy cannot depend on more than $I$. A *pure strategy* of player $i$ is a function $s_i$ on $\mathcal{I}_i$ with $s_i(I) \in A(I)$. The strategic form, its payoffs @eq:exgm-expected-payoff and the count $|S_i| = \prod_{I \in \mathcal{I}_i} |A(I)|$ of @prop:exgm-strategic-form carry over with the same proofs. A history $z$ is consistent with $s$ if $s_i(I)$ is the next move after each prefix of $z$ that lies in some $I \in \mathcal{I}_i$. A game with perfect information is the case where all information sets have one element. In pictures, a dashed line joins the histories of one information set.

## Perfect recall

The partition can say that a player forgets. To describe what she remembers, we use the *experience* $X_i(h)$ of player $i$ at a history $h$. It is the list of the pairs $(I, a)$, in the order of the play, such that some prefix $g$ of $h$ lies in $I \in \mathcal{I}_i$ and $(g, a)$ is also a prefix of $h$. It lists the information sets where $i$ moved before $h$ and the moves she made there.

::: definition def:exgm-perfect-recall (Perfect recall) {lean="none: no Lean tie is planned"}
Player $i$ has **perfect recall** if $X_i(h) = X_i(h')$ whenever $h$ and $h'$ lie in the same information set of $i$.
:::

So a player with perfect recall never forgets what she knew or what she did. Two facts follow. First, no information set $I$ of $i$ contains a history $g$ and a longer history $h$ that has $g$ as a prefix. Otherwise $X_i(h)$ would contain $X_i(g)$ followed by the pair $(I, a)$ with the move $a$ after $g$, so it would be longer than $X_i(g)$. Second, along a history each information set of $i$ occurs at most once. If prefixes $g$ and $h$ of a history lie in $I$, then one is a prefix of the other, so $g = h$ by the first fact. Under perfect recall we write $X_i(I)$ for the common experience at the histories of $I$.

## Behavior strategies

A mixed strategy $\sigma_i \in \Delta(S_i)$ draws a complete plan at the start. A player can also draw her move only when she comes to an information set.

::: definition def:exgm-behavior-strategy (Behavior strategy) {lean="none: no Lean tie is planned"}
A **behavior strategy** $\beta_i$ of player $i$ gives, for each $I \in \mathcal{I}_i$, a probability distribution $\beta_i(\cdot \mid I)$ on $A(I)$. The draws at different information sets are independent.
:::

Both kinds of strategies give probabilities to terminal histories. For $z \in Z$, a pure strategy $s_i$ is *consistent with $z$* if $s_i(I)$ is the next move after each prefix of $z$ in each $I \in \mathcal{I}_i$. We set
$$ \rho_i(\sigma_i, z) = \sigma_i \bigl( \{ s_i \in S_i : s_i \text{ is consistent with } z \} \bigr) , \qquad \rho_i(\beta_i, z) = \prod_{g} \beta_i(a_g \mid I_g) , $$ {#eq:exgm-realization}
where the product runs over the prefixes $g$ of $z$ in $H_i$, $I_g$ is the information set of $g$, and $a_g$ is the move after $g$. A profile $s$ reaches $z$ exactly when each $s_i$ is consistent with $z$, so a profile of mixed or behavior strategies, drawn independently, reaches $z$ with the probability
$$ \mathbb{P}(z) = p_c(z) \prod_{i \in N} \rho_i(\tau_i, z) , $$ {#eq:exgm-outcome-law}
where each $\tau_i$ is a mixed or a behavior strategy. The number $\rho_i(\tau_i, z)$ is the *realization probability* of $z$ for $\tau_i$. Two strategies of player $i$ are *equivalent* if they have the same realization probabilities. By @eq:exgm-outcome-law, equivalent strategies give the same law on $Z$, and so the same expected payoffs, against every profile of the others. **Kuhn's theorem** says that, under perfect recall, the two kinds of strategies can do the same things.

::: theorem thm:exgm-kuhn (Kuhn's theorem) {lean="none: no Lean tie is planned"}
Let $\Gamma$ be a finite extensive game, and let player $i$ have perfect recall. Then every mixed strategy of $i$ is equivalent to a behavior strategy, and every behavior strategy of $i$ is equivalent to a mixed strategy.
:::

::: proof
The plan is to define the behavior probabilities as conditional probabilities and to see that their product along a history telescopes.

For a list $X = ((I_1, a_1), \dots, (I_m, a_m))$ let $S_i(X)$ be the set of $s_i$ with $s_i(I_k) = a_k$ for $k = 1, \dots, m$. A pure strategy is consistent with $z$ exactly when it lies in $S_i(X_i(z))$, so $\rho_i(\sigma_i, z) = \sigma_i(S_i(X_i(z)))$.

From mixed to behavior. Let $\sigma_i$ be given. For $I \in \mathcal{I}_i$ and $a \in A(I)$ put
$$ \beta_i(a \mid I) = \frac{\sigma_i \bigl( S_i(X_i(I), (I, a)) \bigr)}{\sigma_i \bigl( S_i(X_i(I)) \bigr)} $$
if the denominator is positive, and let $\beta_i(\cdot \mid I)$ be any distribution otherwise. Here $(X_i(I), (I, a))$ is the list $X_i(I)$ followed by $(I, a)$. The pair $(I, a)$ is not in $X_i(I)$, since $I$ occurs at most once along a history, so $S_i(X_i(I))$ is the disjoint union of the sets $S_i(X_i(I), (I, a))$ over $a \in A(I)$, and the numbers $\beta_i(a \mid I)$ add up to $1$.

Let $z \in Z$ and $X_i(z) = ((I_1, a_1), \dots, (I_m, a_m))$. The prefix of $z$ in $I_k$ has the experience $((I_1, a_1), \dots, (I_{k - 1}, a_{k - 1}))$, and by perfect recall this is $X_i(I_k)$. Let $T_k$ be the set of strategies in $S_i$ that choose $a_1, \dots, a_k$ at $I_1, \dots, I_k$, so that $S_i = T_0 \supseteq T_1 \supseteq \dots \supseteq T_m = S_i(X_i(z))$, and $\beta_i(a_k \mid I_k) = \sigma_i(T_k) / \sigma_i(T_{k - 1})$ whenever $\sigma_i(T_{k - 1}) > 0$. If $\sigma_i(T_m) > 0$, all the sets have positive measure, and
$$ \rho_i(\beta_i, z) = \prod_{k = 1}^{m} \frac{\sigma_i(T_k)}{\sigma_i(T_{k - 1})} = \frac{\sigma_i(T_m)}{\sigma_i(T_0)} = \sigma_i(T_m) = \rho_i(\sigma_i, z) . $$
If $\sigma_i(T_m) = 0$, let $k$ be the least index with $\sigma_i(T_k) = 0$. Then $k \ge 1$, since $\sigma_i(T_0) = 1$, and $\beta_i(a_k \mid I_k) = 0 / \sigma_i(T_{k - 1}) = 0$, so both realization probabilities are $0$.

From behavior to mixed. Let $\beta_i$ be given, and let $\sigma_i(s_i) = \prod_{I \in \mathcal{I}_i} \beta_i(s_i(I) \mid I)$, which is a probability distribution on $S_i = \prod_I A(I)$. For $z$ as above, the sets $I_1, \dots, I_m$ are different, so
$$ \sigma_i(T_m) = \prod_{k = 1}^{m} \beta_i(a_k \mid I_k) \prod_{I \ne I_1, \dots, I_m} \ \sum_{a \in A(I)} \beta_i(a \mid I) = \prod_{k = 1}^{m} \beta_i(a_k \mid I_k) = \rho_i(\beta_i, z) . \qquad $$
:::

So with perfect recall a player loses nothing if she draws her moves one at a time. A behavior strategy is also much smaller: it has $\sum_I (|A(I)| - 1)$ free numbers, while a mixed strategy has $|S_i| - 1 = \prod_I |A(I)| - 1$.

::: example ex:exgm-card-game (A card game)
Chance deals player 1 a high card $\mathsf{H}$ or a low card $\mathsf{L}$, with the probability $\frac12$ each. Player 1 sees her card and checks or bets. After a check, she wins $1$ from player 2 with $\mathsf{H}$ and loses $1$ with $\mathsf{L}$. After a bet, player 2, who does not see the card, folds or calls. If he folds, player 1 wins $1$. If he calls, she wins $2$ with $\mathsf{H}$ and loses $2$ with $\mathsf{L}$. Player 1 has the information sets $\{ (\mathsf{H}) \}$ and $\{ (\mathsf{L}) \}$, player 2 has the one information set $\{ (\mathsf{H}, \mathrm{bet}), (\mathsf{L}, \mathrm{bet}) \}$, and both have perfect recall (@fig:exgm-information-sets). The game is zero-sum, and we give the payoffs of player 1.

With $\mathsf{H}$, a bet gives $1$ or $2$ and a check gives $1$, so player 1 bets. Let $p$ be the probability that she bets with $\mathsf{L}$, a bluff, and $q$ the probability that player 2 calls. Her expected payoff is
$$ \tfrac12 (1 + q) + \tfrac12 \bigl( p (1 - 3 q) - (1 - p) \bigr) = \tfrac12 (q + 2 p - 3 p q) . $$
For $p = \frac13$ this is $\frac13$ for every $q$, and for $q = \frac23$ it is $\frac13$ for every $p$; with $q = \frac23$ a bet with $\mathsf{H}$ gives $\frac53 > 1$. So bluffing with the probability $\frac13$ and calling with the probability $\frac23$ form a saddle point, and the value of the game is $\frac13$ (@def:zsum-zero-sum-game). The behavior strategy of player 1 is equivalent to the mixed strategy that plays (bet, bet) with the probability $\frac13$ and (bet, check) with the probability $\frac23$, where the first move is for $\mathsf{H}$. Conversely, the formula in the proof gives $\beta_1(\mathrm{bet} \mid \{ (\mathsf{L}) \}) = \frac13 / 1$.
:::

::: figure fig:exgm-information-sets {fig=c21-exgm-information-sets width=0.7}
The card game. Chance deals $\mathsf{H}$ or $\mathsf{L}$. Player 1 sees the card. The dashed line joins the two histories where player 2 must answer a bet without seeing the card. Payoffs are to player 1.
:::

## Without perfect recall

::: example ex:exgm-absent-minded (The absent-minded driver)
A driver on a highway at night must take the second exit to get home, with the payoff $4$. The first exit leads to a bad area, with the payoff $0$, and if she passes both exits she must stay at a motel, with the payoff $1$. She cannot tell the two junctions apart and does not remember whether she has passed one [@piccionerubinstein1997, Section 2]. So the histories $\varnothing$ and $(C)$, where $C$ means "continue" and $E$ means "exit", form one information set, against the first fact above.

She has two pure strategies. Exit gives $0$ and continue gives $1$, so every mixed strategy gives at most $1$. The behavior strategy "continue with the probability $p$ at each junction" gives
$$ (1 - p) \cdot 0 + p (1 - p) \cdot 4 + p^2 \cdot 1 = 4 p - 3 p^2 , $$
which is largest at $p = \frac23$, with the value $\frac43$ (@fig:exgm-absent-minded). So this behavior strategy is equivalent to no mixed strategy, since no mixed strategy reaches $(C, E)$. Kuhn's theorem fails in the other direction too: the mixture of exit and continue with the probability $\frac12$ each reaches $(E)$ and $(C, C)$ with the probability $\frac12$ each, but $1 - p = \frac12$ and $p^2 = \frac12$ cannot both hold.
:::

::: figure fig:exgm-absent-minded {fig=c21-exgm-absent-minded width=0.75}
Left: the absent-minded driver; the dashed line joins the two junctions. Right: the payoff $4 p - 3 p^2$ of the behavior strategy against $p$, with the largest value $\frac43$ at $p = \frac23$, and the payoffs $0$ and $1$ of the pure strategies.
:::

@exr:exgm-forgetful gives a game where a player forgets her own move, and @exr:exgm-driver shows a second puzzle of the driver: at a junction, her plan stops looking optimal.

::: check chk:exgm-information
1. In the card game, how many pure strategies does each player have? Write the strategic form.
2. Does the driver's information set break the first or the second fact that follows from perfect recall?
:::
