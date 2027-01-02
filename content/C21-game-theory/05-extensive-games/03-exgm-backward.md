---
title: Backward induction
---

A threat is credible only if the player would carry it out when the time comes. To say this exactly, we cut the tree at a history and look at the game that starts there.

Let $\Gamma$ be a game with perfect information (@def:exgm-extensive-game) and let $h \in H \setminus Z$. The **subgame** $\Gamma(h)$ is the game whose histories are the sequences $g$ with $(h, g) \in H$, where $(h, g)$ is $h$ followed by $g$. It has the same players, and its player function, chance probabilities and payoffs at $g$ are those of $\Gamma$ at $(h, g)$. A pure strategy $s_i$ of $\Gamma$ gives a strategy $s_i|_h$ of $\Gamma(h)$, with $s_i|_h(g) = s_i((h, g))$, and $s|_h = (s_1|_h, \dots, s_n|_h)$. We write $U_i^h$ for the expected payoff @eq:exgm-expected-payoff in $\Gamma(h)$.

::: definition def:exgm-subgame-perfect (Subgame perfect equilibrium) {lean="none: no Lean tie is planned"}
A pure profile $s$ of a game with perfect information is a **subgame perfect equilibrium** if, for every $h \in H \setminus Z$, the profile $s|_h$ is a Nash equilibrium of $\Gamma(h)$.
:::

For $h = \varnothing$ the definition asks that $s$ is a Nash equilibrium of $\Gamma$. In the entry game, $(\mathrm{Out}, F)$ is not subgame perfect, since in the subgame after $\mathrm{In}$ the incumbent gains by $A$.

## Zermelo's theorem

Let $\Gamma$ be finite and let $s$ be a pure profile. The *value* of $s$ at $h \in H$ is the vector $v^s(h) = (U_1^h(s|_h), \dots, U_n^h(s|_h))$, with $v^s(z) = u(z)$ for $z \in Z$. Following the first move of the subgame gives the recursion
$$ \begin{aligned} v^s(h) &= v^s\bigl( (h, s_i(h)) \bigr) && \text{if } P(h) = i , \\ v^s(h) &= \sum_{a \in A(h)} p_c(a \mid h) \, v^s\bigl( (h, a) \bigr) && \text{if } P(h) = c . \end{aligned} $$ {#eq:exgm-value-recursion}
So $v^s(h)$ depends only on the moves of $s$ at the histories after $h$. A profile $s$ is a **backward induction** profile if
$$ v_i^s\bigl( (h, s_i(h)) \bigr) = \max_{a \in A(h)} v_i^s\bigl( (h, a) \bigr) \qquad \text{for each } i \text{ and each } h \in H_i . $$ {#eq:exgm-backward-induction}
In words, at each of her histories, each player chooses a move that is best for her, given what everybody does afterward.

::: theorem thm:exgm-zermelo (Zermelo's theorem) {lean="none: a version for trees of win and loss is in exr:exgm-lean-zermelo"}
Let $\Gamma$ be a finite game with perfect information.

1. A pure profile is a subgame perfect equilibrium if and only if it is a backward induction profile.
2. $\Gamma$ has a subgame perfect equilibrium in pure strategies.
3. If $\Gamma$ has no chance moves and each $u_i$ is one-to-one on $Z$, then $\Gamma$ has exactly one pure subgame perfect equilibrium.
:::

::: proof
The plan is to compare a strategy with a change at one history, and to go up the tree by induction on the height.

Part 1, "only if". Let $s$ be subgame perfect, $h \in H_i$ and $a \in A(h)$. Let $t_i$ agree with $s_i$ except that $t_i(h) = a$. No history after $(h, a)$ is equal to $h$, so in $\Gamma(h)$ the profile $(t_i, s_{-i})|_h$ moves to $(h, a)$ and then follows $s$, and its payoff to $i$ is $v_i^s((h, a))$. The payoff of $s|_h$ is $v_i^s((h, s_i(h)))$. Since $s|_h$ is a Nash equilibrium of $\Gamma(h)$, the first number is at most the second.

Part 1, "if". Let $s$ be a backward induction profile. We prove, by induction on the height $m$ of $h$, that $U_j^h(t_j, s_{-j}|_h) \le v_j^s(h)$ for every player $j$ and every pure strategy $t_j$ of $\Gamma(h)$; this says that $s|_h$ is a Nash equilibrium of $\Gamma(h)$. For $z \in Z$ there is nothing to prove. Let $m \ge 1$, and write $t_j'$ for the strategy that $t_j$ gives in the subgame after the first move. If $P(h) = c$, then by the induction hypothesis
$$ U_j^h(t_j, s_{-j}|_h) = \sum_{a} p_c(a \mid h) \, U_j^{(h, a)}(t_j', s_{-j}|_{(h, a)}) \le \sum_{a} p_c(a \mid h) \, v_j^s\bigl( (h, a) \bigr) = v_j^s(h) . $$
If $P(h) = k \ne j$, the play moves to $b = s_k(h)$, and the same argument with one term gives $U_j^h \le v_j^s((h, b)) = v_j^s(h)$. If $P(h) = j$, the play moves to $a = t_j(\varnothing)$, and
$$ U_j^h(t_j, s_{-j}|_h) \le v_j^s\bigl( (h, a) \bigr) \le v_j^s\bigl( (h, s_j(h)) \bigr) = v_j^s(h) $$
by the induction hypothesis and @eq:exgm-backward-induction.

Part 2. The value $v^s((h, a))$ depends only on the moves of $s$ at histories after $(h, a)$, and these have smaller height than $h$. So we can fix the moves in the order of increasing height: at $h \in H_i$ of height $m$, all values $v^s((h, a))$ are already known. We let $s_i(h)$ be a move where $v_i^s((h, a))$ is largest. It exists, since $A(h)$ is finite. The result satisfies @eq:exgm-backward-induction, so it is subgame perfect by part 1.

Part 3. Let $s$ and $t$ be subgame perfect, so both are backward induction profiles by part 1. We prove that they agree at every history of height $m$, by induction on $m$. Let $h \in H_i$ have height $m$. By the induction hypothesis, $s$ and $t$ agree after each $(h, a)$, so $v^s((h, a)) = v^t((h, a))$. Without chance, $v^s((h, a)) = u(z_a)$ for the terminal history $z_a$ that $s$ reaches from $(h, a)$. The histories $z_a$ for different $a$ have different prefixes, so they are different, and since $u_i$ is one-to-one, the numbers $v_i^s((h, a))$ are different. So exactly one move attains the largest value, and $s_i(h) = t_i(h)$.
:::

Part 3 needs both hypotheses. Take a game with one player, where player 1 chooses between the payoff $2$ and a fair coin that gives $1$ or $3$. Then $u_1$ is one-to-one on the three leaves, but both moves are worth $2$ and both are subgame perfect. Ties also give mixed subgame perfect equilibria, which part 1 does not describe.

::: remark rem:exgm-chess (Chess)
Let $\Gamma$ be a finite game of two players without chance moves in which each terminal history is a win for player 1, a draw or a win for player 2. Then exactly one of three cases holds. In case 1, player 1 has a strategy that wins against every strategy of player 2. In case 2, player 2 has a strategy that wins against every strategy of player 1. In case 3, each player has a strategy that gives her at least a draw against every strategy of the other. To see this, let $u_1$ be $1$, $0$ or $-1$ for a win of player 1, a draw or a win of player 2, let $u_2 = -u_1$, and let $s$ be a subgame perfect equilibrium. If $v_1^s(\varnothing) = 1$, then for each $t_2$ the Nash property gives $U_2(s_1, t_2) \le U_2(s) = -1$, so $s_1$ always wins. The cases $-1$ and $0$ are the same. At most one case holds, since the strategies of two cases would meet in a play with two different results.

The rules of chess make it finite by a stopping rule; the usual rule ends the game when the same position has appeared three times [@schwalbe2001, footnote 6]. So chess is a determined game: one of the three cases holds, although nobody knows which. A strategy that always wins is a winning strategy. In D11 such games without payoffs, Nim among them, are played by backward induction, and in F9 infinite games of this kind lead to questions of set theory. Schwalbe and Walker show that most modern statements of "Zermelo's theorem" say more, or other things, than Zermelo's paper of 1913 [@schwalbe2001, Section 1]; the notes say more.
:::

## Changes at one history

To test a profile in a finite game, part 1 of @thm:exgm-zermelo looks at one history at a time. A *one-shot deviation* of player $i$ from $s_i$ at $h \in H_i$ is a strategy $t_i$ that differs from $s_i$ only at $h$. It is *profitable* if $U_i^h((t_i, s_{-i})|_h) > U_i^h(s|_h)$. The proof of part 1 shows that $s$ is a backward induction profile if and only if no player has a profitable one-shot deviation. The **one-shot deviation principle** says that this test also works in many infinite games. These games need a condition: the moves after a long time must change the payoffs by only a small amount. For $z \in Z$ let $z|_T$ be the prefix of $z$ of length $T$, or $z$ itself if $z$ is shorter. The game is *continuous at infinity* if for each player $i$
$$ w_i(T) = \sup \{ |u_i(z) - u_i(z')| : z, z' \in Z, \ z|_T = z'|_T \} \to 0 \qquad (T \to \infty) . $$ {#eq:exgm-continuity-infinity}

::: proposition prop:exgm-one-shot (One-shot deviation principle) {lean="none: no Lean tie is planned"}
Let $\Gamma$ be a game with perfect information that is finite, or that has no chance moves and is continuous at infinity. A pure profile $s$ is a subgame perfect equilibrium if and only if no player has a profitable one-shot deviation at any history.
:::

::: proof
A one-shot deviation at $h$ gives a strategy of $\Gamma(h)$, so a subgame perfect equilibrium has no profitable one. For finite $\Gamma$ the converse is part 1 of @thm:exgm-zermelo with its proof.

Let $\Gamma$ have no chance moves, be continuous at infinity, and have no profitable one-shot deviation. Without chance, each profile of $\Gamma(g)$ gives one terminal history, and we write $o^g(t)$ for the terminal history of $\Gamma$ that it gives. Suppose that $s|_h$ is not a Nash equilibrium of $\Gamma(h)$: some player $i$ and some strategy $t_i$ have $u_i(o^h(t_i, s_{-i})) > u_i(o^h(s)) + \varepsilon$ with $\varepsilon > 0$. Take $T > \ell(h)$ with $w_i(T) < \varepsilon / 2$, where $\ell(h)$ is the length of $h$. For $\ell(h) \le k \le T$ let $t^k$ be the strategy that agrees with $t_i$ at histories of length less than $k$ and with $s_i$ at the others. The plays of $(t_i, s_{-i})$ and $(t^T, s_{-i})$ agree on their first $T$ moves, so
$$ u_i(o^h(t^T, s_{-i})) > u_i(o^h(t_i, s_{-i})) - \frac{\varepsilon}{2} > u_i(o^h(s)) + \frac{\varepsilon}{2} . $$
We show that $u_i(o^h(t^k, s_{-i})) \ge u_i(o^h(t^{k + 1}, s_{-i}))$ for $\ell(h) \le k < T$. Since $t^{\ell(h)}$ is $s_i$ after $h$, this gives $u_i(o^h(s)) \ge u_i(o^h(t^T, s_{-i}))$, a contradiction.

The strategies $t^k$ and $t^{k + 1}$ differ only at histories of length $k$. Both plays agree until they reach a history $g$ of length $k$, or a terminal history before that, and then they are equal. If $g \notin H_i$, the next move is the same, and so are the plays. If $g \in H_i$, then after $g$ the strategy $t^{k + 1}$ makes the move $t_i(g)$ and then follows $s_i$, so in $\Gamma(g)$ it is a one-shot deviation from $s_i|_g$, and $t^k$ follows $s_i|_g$. Both plays pass through $g$, so their terminal histories are $o^g$ of these two profiles, and the deviation is not profitable.
:::

Two kinds of infinite games are continuous at infinity. If $u_i(z) = \sum_{t \ge 0} \delta^t r_t(z)$ with $0 < \delta < 1$ and stage payoffs $|r_t| \le R$ that depend only on the first $t + 1$ moves, then $w_i(T) \le 2 R \delta^T / (1 - \delta)$. In the bargaining game of @sec:exgm-bargaining, two plays that agree for $T$ periods either end with the same agreement, or both pay player $i$ at most $\delta_i^T$. @exr:exgm-never-stop shows that the condition cannot be dropped.

## Two sharp predictions

::: example ex:exgm-centipede (The centipede game)
Two players take turns. At each of six moves, the player who moves can take the larger part of a pot and end the game, or pass; a pass doubles the pot. In the version of McKelvey and Palfrey the pot starts with $40$ and $10$ cents, and the payoffs in cents are, for a take at moves $1$ to $6$,
$$ (40, 10), \ (20, 80), \ (160, 40), \ (80, 320), \ (640, 160), \ (320, 1280) , $$
and $(2560, 640)$ if both pass at all six moves [@mckelveypalfrey1992, Section 2 and Figure 2]. Player 1 moves at the odd moves (@fig:exgm-centipede).

Backward induction starts at move 6, where player 2 takes, since $1280 > 640$. At move 5, player 1 compares $640$ with the $320$ that she gets after a pass, and takes. In the same way each player takes at each move: $320 > 160$, $160 > 80$, $80 > 40$, $40 > 20$. The payoffs are one-to-one on the seven leaves, so by @thm:exgm-zermelo the only subgame perfect equilibrium has each player take at once, and player 1 ends the game at the first move with $40$ cents. The players could both get more than ten times as much.
:::

::: figure fig:exgm-centipede {fig=c21-exgm-centipede width=0.75}
The centipede game with six moves, payoffs in cents. Down means take, across means pass. At each leaf the payoff of player 1 is above the payoff of player 2. The thick edges show that backward induction takes at every node.
:::

A game of this kind is a **centipede game**, after the shape of its tree. @sec:exgm-paradoxes reports what people do in it.

::: example ex:exgm-ultimatum (The ultimatum game)
Player 1 offers player 2 a share $y \in [0, 1]$ of a dollar, and keeps $1 - y$. Player 2 accepts, and then the payoffs are $(1 - y, y)$, or rejects, and then both get $0$. This is the **ultimatum game**. It is not finite, since player 1 has infinitely many moves, so @thm:exgm-zermelo does not apply. A strategy of player 2 says, for each $y$, whether she accepts.

In a subgame perfect equilibrium, player 2 accepts each $y > 0$, since $y > 0$. If she rejects $y = 0$, then player 1 gets $1 - y$ for $y > 0$ and $0$ for $y = 0$, and no offer is best, since $1 - y < 1 - y/2$. So she accepts $y = 0$ too, and the best offer is $y = 0$. The only subgame perfect equilibrium is: offer $0$, accept everything.

The Nash equilibria are many more. For each $y_0 \in [0, 1]$, let player 2 accept exactly the offers $y \ge y_0$, and let player 1 offer $y_0$. A larger offer gives player 1 less, and a smaller one gives her $0 \le 1 - y_0$; player 2 gets $y_0 \ge 0$ and cannot do better against the offer $y_0$. So every division of the dollar is a Nash outcome, supported by the threat to reject smaller offers.
:::

::: check chk:exgm-backward
1. In @ex:exgm-depth-three, compute the backward induction values at $(R, d)$, at $(R)$ and at $\varnothing$.
2. In the centipede game, change the payoff for passing at all six moves to $(2560, 1300)$. Does backward induction change?
:::
