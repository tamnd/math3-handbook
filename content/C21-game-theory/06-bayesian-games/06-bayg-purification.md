---
title: Mixed equilibria as pure play
---

In a mixed equilibrium each player is indifferent among the actions in her support (@prop:sgam-support). So she has no reason to use the equilibrium probabilities rather than other ones, and the equilibrium seems to rest on nothing. Harsanyi gave an answer with the tools of this chapter [@harsanyi1973]. A player is never exactly indifferent, because her payoffs have small private parts that the other player does not know. In the Bayesian game with such parts, almost every type has a strict best action and plays it. The other player does not see the type, so to her the pure play looks like a random action, and its law is close to the mixed equilibrium. This passage from mixed play to pure play is called **purification**. This section works out one game in full and then states the general theorem.

## Matching pennies with private shocks

Recall matching pennies from Chapter 2. Each player shows $H$ or $T$. Player $1$ wins $1$ from player $2$ if the two coins match, and loses $1$ if they differ, so her payoff matrix is $\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$. The game has one equilibrium, in which both players mix $\frac12 H + \frac12 T$; the support condition (@prop:sgam-support) finds it.

Now add private shocks. Fix $\varepsilon > 0$. Player $i$ has a type $\theta_i$, uniform on $[0, 1]$; the types of the two players are independent, and each player knows only her own type. The payoff of player $i$ is that of matching pennies, plus $\varepsilon \theta_i$ when she plays $H$. So for small $\varepsilon$ the game is close to matching pennies, and a player with a large type likes $H$ a little more than a player with a small type.

Let $q$ be the probability that player $2$ plays $H$, over all her types. Player $1$ of type $\theta_1$ gets
$$ q - (1 - q) + \varepsilon \theta_1 = 2q - 1 + \varepsilon \theta_1 \ \text{from } H, \qquad -q + (1 - q) = 1 - 2q \ \text{from } T . $$
So she strictly prefers $H$ when $\varepsilon \theta_1 > 2 - 4q$ and $T$ when $\varepsilon \theta_1 < 2 - 4q$. In the same way, if player $1$ plays $H$ with the probability $p$, player $2$ of type $\theta_2$ gets $1 - 2p + \varepsilon \theta_2$ from $H$ and $2p - 1$ from $T$, so she strictly prefers $H$ when $\varepsilon \theta_2 > 4p - 2$. Each type is indifferent for at most one value of $\theta_i$, an event of probability $0$. We call a strategy a *threshold strategy* with threshold $c$ if it plays $H$ for $\theta_i > c$ and $T$ for $\theta_i < c$.

::: proposition prop:bayg-purified-pennies (Purified matching pennies) {lean="none: no Lean tie is planned"}
For every $\varepsilon \in (0, 1]$ the game with shocks has a Bayes-Nash equilibrium in which player $i$ uses the threshold strategy with the threshold $c_i$, where
$$ c_1 = \frac{8 - 2\varepsilon}{16 + \varepsilon^2}, \qquad c_2 = \frac{8 + 2\varepsilon}{16 + \varepsilon^2} . $$ {#eq:bayg-purified-thresholds}
In it player $1$ plays $H$ with the probability $p$ and player $2$ with the probability $q$, where
$$ p = \frac{8 + 2\varepsilon + \varepsilon^2}{16 + \varepsilon^2}, \qquad q = \frac{8 - 2\varepsilon + \varepsilon^2}{16 + \varepsilon^2} . $$
Every Bayes-Nash equilibrium agrees with this one except on types of probability $0$. As $\varepsilon \to 0$, the thresholds and the probabilities $p$ and $q$ tend to $\frac12$.
:::

::: proof
For $q \in [0, 1]$ let $\operatorname{cl}(x) = \min(\max(x, 0), 1)$ and
$$ \varphi(q) = 1 - \operatorname{cl}\Bigl(\frac{2 - 4q}{\varepsilon}\Bigr), \qquad \psi(p) = 1 - \operatorname{cl}\Bigl(\frac{4p - 2}{\varepsilon}\Bigr) . $$
Let player $2$ use a strategy that plays $H$ with the total probability $q$. By the computation above, a best response of player $1$ then plays $H$ for $\theta_1 > (2 - 4q)/\varepsilon$ and $T$ for $\theta_1 < (2 - 4q)/\varepsilon$, so it plays $H$ with the probability $\varphi(q)$, since $\theta_1$ is uniform on $[0, 1]$. In the same way every best response of player $2$ plays $H$ with the probability $\psi(p)$. As in @sec:bayg-second-price, we use the interim form of the definition: a profile is an equilibrium when every type best-responds. The type at the threshold is indifferent and can play anything, but it has probability $0$. So in every equilibrium $p = \varphi(q)$ and $q = \psi(p)$, and the strategies are threshold strategies up to types of probability $0$.

The function $\varphi$ is nondecreasing and $\psi$ is nonincreasing, so $\varphi \circ \psi$ is nonincreasing, and $p \mapsto p - \varphi(\psi(p))$ is strictly increasing. So the equation $p = \varphi(\psi(p))$ has at most one solution, and it determines $q = \psi(p)$. This proves uniqueness.

For existence, put $c_1 = 1 - p$ and $c_2 = 1 - q$, the thresholds of the two players. If $c_1$ and $c_2$ lie in $[0, 1]$, the equations become $c_1 = (2 - 4q)/\varepsilon$ and $c_2 = (4p - 2)/\varepsilon$, that is,
$$ \varepsilon c_1 = 4 c_2 - 2, \qquad \varepsilon c_2 = 2 - 4 c_1 . $$
The second gives $c_2 = (2 - 4c_1)/\varepsilon$, and the first becomes $\varepsilon^2 c_1 = 8 - 16 c_1 - 2\varepsilon$. So $c_1 = (8 - 2\varepsilon)/(16 + \varepsilon^2)$, and then
$$ c_2 = \frac{2(16 + \varepsilon^2) - 4(8 - 2\varepsilon)}{\varepsilon(16 + \varepsilon^2)} = \frac{8 + 2\varepsilon}{16 + \varepsilon^2} . $$
For $0 < \varepsilon \le 1$ the numerators lie between $6$ and $10$ and the denominators between $16$ and $17$, so $c_1, c_2 \in (0, 1)$, and the solution is valid. Then $p = 1 - c_1$ and $q = 1 - c_2$ give the stated formulas, and the limits as $\varepsilon \to 0$ follow from them.
:::

For $\varepsilon = \frac{1}{10}$ the thresholds are $c_1 = \frac{780}{1601}$ and $c_2 = \frac{820}{1601}$, and the probabilities are $p = \frac{821}{1601} \approx 0.5128$ and $q = \frac{781}{1601} \approx 0.4878$. @fig:bayg-purification draws the four numbers as functions of $\varepsilon$.

::: figure fig:bayg-purification {fig=c21-bayg-purification width=0.75}
Matching pennies with the private shocks $\varepsilon \theta_i$. The thresholds $c_1$, $c_2$ and the probabilities $p$, $q$ of the action $H$ in the unique Bayes-Nash equilibrium, for $\varepsilon \in (0, 1]$. All four tend to $\frac12$, the mixed equilibrium of matching pennies, as $\varepsilon \to 0$.
:::

The proposition shows what the theory claims. For each $\varepsilon$, no player randomizes: all types except one play a pure action, and each type has a strict reason for it. Yet player $2$ faces the action $H$ with the probability $p$, close to $\frac12$, and the pure play of the types of player $1$ reproduces the mixed strategy of matching pennies in the limit. The probability $p$ is a little above $\frac12$ because the shocks favour $H$; player $2$ then plays $H$ a little less, as a player who wants to mismatch.

::: remark rem:bayg-symmetric-shocks (Symmetric shocks)
If the types are uniform on $[-1, 1]$ instead, the same computation with the thresholds $c_1 = c_2 = 0$ gives $p = q = \frac12$ exactly, for every $\varepsilon > 0$: a player of type $\theta_1$ then prefers $H$ when $\varepsilon \theta_1 > 2 - 4q = 0$, which has the probability $\frac12$. So with shocks whose law is symmetric about $0$, the law of the pure play is the mixed equilibrium itself. We chose types on $[0, 1]$ so that the approach to the limit is visible.
:::

## Harsanyi's theorem

The general form replaces matching pennies by any finite game and the uniform shocks by any small private shocks with densities. We state it in the words of the abstract of the paper, which we read; the exact conditions on the shocks and on the exceptional games are in the paper, which we did not open.

::: theorem thm:bayg-harsanyi-purification (Harsanyi's purification theorem, stated) {lean="none: stated only"}
Let $\Gamma$ be a finite game in strategic form, and let $\Gamma^*_\varepsilon$ be the Bayesian game in which the payoffs of each player are disturbed by $\varepsilon$ times a random vector that only this player observes, with the vectors of different players independent. Then "almost always" every Nash equilibrium of $\Gamma$, pure or mixed, is the limit as $\varepsilon \to 0$ of equilibria of $\Gamma^*_\varepsilon$ in pure strategies. In these equilibria almost every type plays one action, and the probability with which each action is played tends to its weight in the equilibrium of $\Gamma$ [@harsanyi1973].
:::

"Almost always" refers to the games $\Gamma$: the payoff vectors for which the statement fails form a small exceptional set, and the paper also asks for regularity of the laws of the shocks. The answer to the question of the opening is then this: a player of a mixed equilibrium does not need to choose the right probabilities. She plays the action that her small private incentives favour, and the probabilities appear to the others because they do not know these incentives.

::: check chk:bayg-purification
1. For $\varepsilon = 1$, compute $c_1$, $c_2$, $p$ and $q$ from the proposition.
2. In the game with shocks, does player $1$ of type $\theta_1 = 0.9$ play $H$ or $T$ when $\varepsilon = \frac{1}{10}$?
3. Why does the proof of uniqueness need that $\varphi$ and $\psi$ are monotone in opposite directions?
:::
