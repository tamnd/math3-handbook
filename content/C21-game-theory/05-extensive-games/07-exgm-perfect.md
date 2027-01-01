---
title: Perfect and sequential equilibria
---

Backward induction tests a move at a node where the player knows the history. With information sets, a player can move at a set of nodes. A subgame can then start only at a history $h$ that is an information set by itself and such that every information set lies inside $\Gamma(h)$ or outside it. A profile is *subgame perfect* if it gives a Nash equilibrium in each subgame. Many games have few subgames, and then this test is weak.

::: example ex:exgm-two-doors (Two doors into the market)
Change the entry game. The entrant can stay out, with the payoffs $(0, 2)$, or come in by one of two ways, $\mathrm{In}_1$ or $\mathrm{In}_2$, and the incumbent sees that the entrant came in but not which way. After $\mathrm{In}_1$, fighting gives $(-1, -1)$ and accommodating gives $(1, 1)$. After $\mathrm{In}_2$, fighting gives $(-2, -1)$ and accommodating gives $(0, 0)$. The only subgame is the whole game, so every Nash equilibrium is subgame perfect, and $(\mathrm{Out}, F)$ is one: against $F$ the entrant gets $-1$ or $-2$ if it comes in. But at its information set the incumbent gets $-1$ by fighting and $0$ or $1$ by accommodating, whatever way the entrant came in. The threat is as empty as in @sec:exgm-opening.
:::

This section gives two ways to test the moves off the path of play. The first lets every player make mistakes with small probabilities, so that every information set is reached. The second gives each player a belief at each of her information sets.

## Trembling hands

Let $G$ be a finite strategic game with the sets $S_i$ and the payoffs $u_i$. A mixed strategy $\sigma_i$ is *completely mixed* if $\sigma_i(s_i) > 0$ for each $s_i \in S_i$, and a profile is completely mixed if each of its strategies is.

::: definition def:exgm-perfect-equilibrium (Perfect equilibrium) {lean="none: no Lean tie is planned"}
A mixed profile $\sigma$ of a finite strategic game is a **perfect equilibrium** if there are completely mixed profiles $\sigma^k$ with $\sigma^k \to \sigma$ and with the following property. For each $i$ and each $k$, $\sigma_i$ is a best response to $\sigma^k_{-i}$.
:::

Each player wants to play $\sigma_i$, but the hands of the others can slip, with small probabilities, to any strategy. A perfect equilibrium stays a best response to such small mistakes. The idea is due to Selten [@selten1975], and Kreps and Wilson speak of Selten's trembling-hand perfect equilibria [@kreps1982]. A mixed best response puts positive probability only on pure best responses, since its payoff is an average of their payoffs; we use this fact twice below.

::: theorem thm:exgm-perfect-exists (Perfect equilibria) {lean="none: no Lean tie is planned"}
Let $G$ be a finite strategic game.

1. Every perfect equilibrium of $G$ is a Nash equilibrium.
2. In a perfect equilibrium, no player gives positive probability to a weakly dominated pure strategy.
3. $G$ has a perfect equilibrium.
:::

::: proof
Let $\sigma^k \to \sigma$ be as in @def:exgm-perfect-equilibrium.

Part 1. For each $t_i \in S_i$ we have $u_i(\sigma_i, \sigma^k_{-i}) \ge u_i(t_i, \sigma^k_{-i})$. The payoffs are polynomials in the probabilities (@prop:sgam-multilinear), so in the limit $u_i(\sigma_i, \sigma_{-i}) \ge u_i(t_i, \sigma_{-i})$, and $\sigma$ is a Nash equilibrium.

Part 2. Let $\tau_i$ weakly dominate $s_i$, with $u_i(\tau_i, s_{-i}) > u_i(s_i, s_{-i})$ for some profile $s_{-i}$. The profile $\sigma^k_{-i}$ gives $s_{-i}$ positive probability, so $u_i(\tau_i, \sigma^k_{-i}) > u_i(s_i, \sigma^k_{-i})$. So $s_i$ is not a best response to $\sigma^k_{-i}$, and the best response $\sigma_i$ gives it probability $0$.

Part 3. The plan is to force each pure strategy to have probability at least $\eta$, to find an equilibrium of this constrained game by a fixed point theorem, and to let $\eta \to 0$.

Let $0 < \eta < \min_i 1/|S_i|$, and let $\Delta_i^\eta$ be the set of $\sigma_i \in \Delta(S_i)$ with $\sigma_i(s_i) \ge \eta$ for each $s_i$. It is compact and convex, and it contains the uniform distribution. The game with the strategy sets $\Delta_i^\eta$ and the mixed payoffs is a concave game, since the payoffs are continuous and affine in $\sigma_i$ (@prop:sgam-multilinear). By @thm:nfix-concave-games it has an equilibrium $\sigma^\eta$, which is completely mixed. Let $s_i$ be a pure strategy that is not a best response to $\sigma^\eta_{-i}$, and let $t_i$ be one that is. If $\sigma^\eta_i(s_i) > \eta$, move the mass $d = \sigma^\eta_i(s_i) - \eta$ from $s_i$ to $t_i$. The new strategy lies in $\Delta_i^\eta$, and the payoff of $i$ grows by $d \, ( u_i(t_i, \sigma^\eta_{-i}) - u_i(s_i, \sigma^\eta_{-i}) ) > 0$, which is impossible. So $\sigma^\eta_i(s_i) = \eta$.

Take $\eta_k \to 0$. The profiles $\sigma^{\eta_k}$ lie in the compact set $\prod_i \Delta(S_i)$, so by the Bolzano-Weierstrass theorem a subsequence converges to some $\sigma$; we keep only this subsequence. If $\sigma_i(s_i) > 0$, then $\sigma^{\eta_k}_i(s_i) > \eta_k$ for all large $k$, so $s_i$ is a best response to $\sigma^{\eta_k}_{-i}$. There are finitely many pure strategies. So there is a $k_0$ such that, for $k \ge k_0$ and each $i$, every pure strategy in the support of $\sigma_i$ is a best response to $\sigma^{\eta_k}_{-i}$. Then so is $\sigma_i$. The tail $(\sigma^{\eta_k})_{k \ge k_0}$ shows that $\sigma$ is perfect.
:::

In the entry game, $F$ is weakly dominated by $A$ in the table @eq:exgm-entry-form, so $(\mathrm{Out}, F)$ is not perfect. @fig:exgm-trembles shows why. If the entrant comes in by mistake with the probability $\varepsilon$, then $F$ gives the incumbent $2 (1 - \varepsilon) - \varepsilon$ and $A$ gives $2 (1 - \varepsilon) + \varepsilon$. For each $\varepsilon > 0$, $A$ is strictly better, so $F$ is not a best response to any completely mixed strategy of the entrant. In the same way $(\mathrm{Out}, F)$ in @ex:exgm-two-doors is not perfect.

::: figure fig:exgm-trembles {fig=c21-exgm-trembles width=0.6}
The payoffs of the incumbent from $F$ and from $A$ when the entrant comes in by mistake with the probability $\varepsilon$. At $\varepsilon = 0$ they are equal, and for every $\varepsilon > 0$ the move $A$ is strictly better.
:::

## The agent form

In an extensive game, a perfect equilibrium of the strategic form can still contain a move that is wrong at a node that the player herself avoids.

::: example ex:exgm-agent-form (Perfection needs agents)
One player moves twice. First she chooses $a$, which ends the game with payoff $1$, or $b$. After $b$ she chooses $c$, with payoff $1$, or $d$, with payoff $0$. Her pure strategies $ac$, $ad$, $bc$ and $bd$ give $1$, $1$, $1$ and $0$. There are no other players, so the condition of @def:exgm-perfect-equilibrium only asks that the strategy is a best response, and $ad$ is one. So $ad$ is a perfect equilibrium of the strategic form, but the move $d$ after $b$ is wrong.
:::

The remedy is the *agent form* of a finite extensive game $\Gamma$. It is the strategic game whose players are the information sets $I$ of all players, called agents. The pure strategies of the agent $I$ are the moves in $A(I)$, and the payoff of $I \in \mathcal{I}_i$ is the payoff of $i$. A profile of the agent form is a profile of behavior strategies of $\Gamma$. In @ex:exgm-agent-form the agent at the second node has the payoffs $1$ for $c$ and $0$ for $d$ whenever the first agent plays $b$ with positive probability. So $d$ is not a best response to a completely mixed profile, and every perfect equilibrium of the agent form plays $c$. The agent form is a finite strategic game, so @thm:exgm-perfect-exists gives it a perfect equilibrium.

## Beliefs

Let $\Gamma$ be a finite extensive game with perfect recall. Let $\beta$ be a profile of behavior strategies, and let $h$ and $z$ be histories such that $h$ is a prefix of $z$. Let $\mathbb{P}_\beta(z \mid h)$ be the product of the probabilities that chance and $\beta$ give to the moves of $z$ after $h$. Let $\mathbb{P}_\beta(h) = \mathbb{P}_\beta(h \mid \varnothing)$, and $\mathbb{P}_\beta(I) = \sum_{h \in I} \mathbb{P}_\beta(h)$ for an information set $I$. An *assessment* is a pair $(\beta, \mu)$. Here $\beta$ is a profile of behavior strategies and $\mu$ gives, for each information set $I$, a probability distribution $\mu(\cdot \mid I)$ on $I$, the *belief* of the player who moves at $I$. The expected payoff of player $i$ at $I \in \mathcal{I}_i$ is
$$ U_i(\beta \mid I, \mu) = \sum_{h \in I} \mu(h \mid I) \sum_{z \in Z \text{ with the prefix } h} \mathbb{P}_\beta(z \mid h) \, u_i(z) . $$ {#eq:exgm-belief-payoff}

::: definition def:exgm-sequential-equilibrium (Sequential equilibrium) {lean="none: no Lean tie is planned"}
An assessment $(\beta, \mu)$ of a finite extensive game with perfect recall is a **sequential equilibrium** if it has two properties.

1. Sequential rationality: for each player $i$, each $I \in \mathcal{I}_i$ and each behavior strategy $\beta_i'$ of $i$, $U_i(\beta \mid I, \mu) \ge U_i(\beta_i', \beta_{-i} \mid I, \mu)$.
2. Consistency: there are profiles $\beta^k \to \beta$ of completely mixed behavior strategies such that $\mu(h \mid I) = \lim_k \mathbb{P}_{\beta^k}(h) / \mathbb{P}_{\beta^k}(I)$ for each $I$ and each $h \in I$.
:::

Under a completely mixed $\beta^k$ every history has positive probability, and the quotient in part 2 is the conditional probability of $h$ given $I$ by Bayes's rule (@thm:bayes). Consistency asks that the beliefs follow from the strategies where this is possible, and that off the path of play they are limits of such beliefs. Sequential rationality asks that each player, at each of her information sets, plays a best response to her belief and to the later play. At a set $I$ with $\mathbb{P}_\beta(I) > 0$, consistency forces $\mu(h \mid I) = \mathbb{P}_\beta(h) / \mathbb{P}_\beta(I)$. In @ex:exgm-two-doors, $A$ is better than $F$ for each belief, so no sequential equilibrium plays $F$, and the only sequential equilibrium outcome is entry by $\mathrm{In}_1$ with accommodation. A game where beliefs matter is the subject of @exr:exgm-signal.

Sequential equilibria were defined by Kreps and Wilson [@kreps1982]. We read only the abstract of their paper, which says that it gives the connections with Selten's trembling-hand perfect equilibria. We state two facts of this kind without proof, and we did not open a source for them. Every perfect equilibrium $\beta$ of the agent form gives a sequential equilibrium $(\beta, \mu)$, where $\mu$ is a limit of the beliefs of its trembles along a subsequence. So a sequential equilibrium exists by @thm:exgm-perfect-exists.

::: check chk:exgm-perfect
1. In the entry game, find all perfect equilibria.
2. In @ex:exgm-two-doors, which beliefs $\mu$ of the incumbent make $F$ a best response?
:::
