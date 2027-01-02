---
title: Bayesian games
---

This section gives the model of the chapter. A game with private information becomes a game in which nature moves first: it draws a profile of types from a known law, and it tells each player her own type. This is Harsanyi's construction [@harsanyi1967; @harsanyi1968a; @harsanyi1968b].

## Types and the common prior

::: definition def:bayg-bayesian-game (Bayesian game) {lean="none: Mathlib has no games with private information"}
A finite **Bayesian game** consists of a finite set $N = \{1, \dots, n\}$ of players and, for each player $i$,

1. a finite nonempty set $T_i$, whose elements are the types of player $i$ (each element is a **type of a player**, here of player $i$);
2. a finite nonempty set $A_i$ of actions;
3. a payoff function $u_i : A \times T \to \mathbb{R}$, where $A = A_1 \times \dots \times A_n$ and $T = T_1 \times \dots \times T_n$;

together with a probability vector $p$ on $T$, the **common prior**. The marginal of player $i$ is $p_i(t_i) = \sum_{t_{-i}} p(t_i, t_{-i})$, where the sum runs over the profiles $t_{-i}$ of the types of the other players.
:::

The story is this. A profile $t = (t_1, \dots, t_n)$ is drawn with the law $p$. Player $i$ learns $t_i$ and nothing else. Then the players choose their actions at the same time, and player $i$ gets $u_i(a, t)$. All players know the whole description, including $p$. So the only thing that player $i$ does not know is the types of the others, and about them she has a belief: if $p_i(t_i) > 0$, the type $t_i$ assigns to $t_{-i}$ the [[conditional-probability|conditional probability]] (@def:conditional-probability)
$$ p(t_{-i} \mid t_i) = \frac{p(t_i, t_{-i})}{p_i(t_i)} . $$ {#eq:bayg-belief}
The word "common" carries the main assumption: the beliefs of all types of all players come from one law $p$ by conditioning. @exr:bayg-no-common-prior shows what fails without it. A type $t_i$ with $p_i(t_i) = 0$ has no belief by @eq:bayg-belief; we shall see that it plays no role. If $|T_i| = 1$ for every $i$, the Bayesian game is a game in strategic form.

A *pure strategy* of player $i$ is a map $s_i : T_i \to A_i$. A (behavior) *strategy* is a map $\sigma_i$ that gives each type $t_i$ a [[matrix-game|mixed strategy]] $\sigma_i(t_i) \in \Delta(A_i)$. For a profile $\sigma = (\sigma_1, \dots, \sigma_n)$ we write $\sigma(t) = (\sigma_1(t_1), \dots, \sigma_n(t_n))$, a mixed profile of the game with the payoffs $u_i(\cdot, t)$, and $u_i(\sigma(t), t)$ is its mixed payoff @eq:sgam-mixed-payoff. The *ex ante payoff* of player $i$ is the mean over the types:
$$ U_i(\sigma) = \sum_{t \in T} p(t) \, u_i(\sigma(t), t) . $$ {#eq:bayg-ex-ante}
For a type $t_i$ with $p_i(t_i) > 0$ and a mixed strategy $\alpha \in \Delta(A_i)$, the *interim payoff* of playing $\alpha$ against $\sigma_{-i}$ is
$$ V_i(\alpha, \sigma_{-i} \mid t_i) = \sum_{t_{-i}} p(t_{-i} \mid t_i) \, u_i\bigl(\alpha, \sigma_{-i}(t_{-i}), t\bigr) . $$ {#eq:bayg-interim}
Group the terms of @eq:bayg-ex-ante by the type of player $i$. The terms with $p_i(t_i) = 0$ vanish, and the others give
$$ U_i(\sigma) = \sum_{t_i : \, p_i(t_i) > 0} p_i(t_i) \, V_i\bigl(\sigma_i(t_i), \sigma_{-i} \mid t_i\bigr) . $$ {#eq:bayg-ex-ante-interim}
This is the law of total probability (@thm:total-probability) in the form of expectations.

::: definition def:bayg-bayes-nash-equilibrium (Bayes-Nash equilibrium) {lean="none: Mathlib has no games with private information"}
A profile $\sigma$ of strategies of a finite Bayesian game is a **Bayes-Nash equilibrium** if for every player $i$ and every strategy $\sigma_i'$ of player $i$,
$$ U_i(\sigma) \ge U_i(\sigma_i', \sigma_{-i}) . $$
:::

So a Bayes-Nash equilibrium is a Nash equilibrium of the game whose strategies are the maps $\sigma_i$ and whose payoffs are the ex ante payoffs. The next proposition says that it is the same as asking each type to best-respond to its own belief.

::: proposition prop:bayg-interim (Equilibrium type by type) {lean="none: Mathlib has no games with private information"}
A profile $\sigma$ is a Bayes-Nash equilibrium if and only if, for every player $i$ and every type $t_i$ with $p_i(t_i) > 0$, the mixed strategy $\sigma_i(t_i)$ maximizes $V_i(\cdot, \sigma_{-i} \mid t_i)$ on $\Delta(A_i)$. The strategies of the types with $p_i(t_i) = 0$ can be arbitrary.
:::

::: proof
Fix $i$ and $\sigma_{-i}$. A strategy $\sigma_i'$ is a free choice of one mixed strategy $\sigma_i'(t_i)$ for each type, and by @eq:bayg-ex-ante-interim, $U_i(\sigma_i', \sigma_{-i})$ is a sum of terms with positive weights $p_i(t_i)$. The term of $t_i$ depends only on $\sigma_i'(t_i)$. The types with $p_i(t_i) = 0$ do not appear at all.

Suppose that each $\sigma_i(t_i)$ with $p_i(t_i) > 0$ maximizes its term. Then for every $\sigma_i'$ each term of $U_i(\sigma_i', \sigma_{-i})$ is at most the term of $U_i(\sigma)$, so $U_i(\sigma_i', \sigma_{-i}) \le U_i(\sigma)$. Conversely, suppose that some type $t_i$ with $p_i(t_i) > 0$ and some $\alpha \in \Delta(A_i)$ give $V_i(\alpha, \sigma_{-i} \mid t_i) > V_i(\sigma_i(t_i), \sigma_{-i} \mid t_i)$. Let $\sigma_i'$ agree with $\sigma_i$ except that $\sigma_i'(t_i) = \alpha$. Then only the term of $t_i$ changes, and it grows by $p_i(t_i)$ times a positive number, so $U_i(\sigma_i', \sigma_{-i}) > U_i(\sigma)$ and $\sigma$ is not an equilibrium. Neither direction uses the types of probability $0$, so their strategies can be arbitrary.
:::

By @prop:sgam-multilinear, part 4, applied to the game with payoffs $V_i(\cdot, \sigma_{-i} \mid t_i)$, the condition of the proposition holds exactly when every action in the support of $\sigma_i(t_i)$ is a best action for the type $t_i$. The proof uses only that $T$ is finite. So the definition and the proposition hold with the same words for pure strategies when the sets $A_i$ are infinite, as in the Cournot example below.

## Existence

The proof of existence turns each type into a player of its own. The *agent form* of a finite Bayesian game is the game in strategic form with the players $(i, t_i)$ for $i \in N$ and $t_i \in T_i$. The player $(i, t_i)$ has the pure strategies $A_i$, and if the profile of actions is $a = (a_{j, t_j})$, it gets
$$ w_{i, t_i}(a) = \sum_{t_{-i}} p(t_i, t_{-i}) \, u_i\bigl(a_{1, t_1}, \dots, a_{n, t_n}, t\bigr) , $$
where the profile inside $u_i$ uses the action of the agent $(j, t_j)$ for each $j$, with $t_i$ fixed and $t_{-i}$ running over the sum. A mixed profile of the agent form is the same thing as a strategy profile $\sigma$ of the Bayesian game: the agent $(j, t_j)$ plays $\sigma_j(t_j)$.

::: proposition prop:bayg-existence (Existence of Bayes-Nash equilibria) {lean="none: Mathlib has no Brouwer fixed point theorem"}
Every finite Bayesian game has a Bayes-Nash equilibrium.
:::

::: proof
The agent form is a finite game, so by @thm:nfix-nash it has a Nash equilibrium, a mixed profile $\sigma$. Fix an agent $(i, t_i)$ and let it play $\alpha \in \Delta(A_i)$ while the others follow $\sigma$. The agents randomize independently, and the term of $t_{-i}$ in $w_{i, t_i}$ depends only on the agents $(j, t_j)$ with $j \ne i$ and on $(i, t_i)$ itself. So the mixed payoff of the agent is
$$ w_{i, t_i}(\alpha, \sigma_{-(i, t_i)}) = \sum_{t_{-i}} p(t_i, t_{-i}) \, u_i\bigl(\alpha, \sigma_{-i}(t_{-i}), t\bigr) . $$
If $p_i(t_i) > 0$, this equals $p_i(t_i) V_i(\alpha, \sigma_{-i} \mid t_i)$ by @eq:bayg-belief. The agent maximizes it at $\alpha = \sigma_i(t_i)$, so $\sigma_i(t_i)$ maximizes $V_i(\cdot, \sigma_{-i} \mid t_i)$. By @prop:bayg-interim, $\sigma$ is a Bayes-Nash equilibrium.
:::

A Bayesian game also has an *ex ante form*: the game in strategic form whose pure strategies are the maps $s_i : T_i \to A_i$ and whose payoffs are @eq:bayg-ex-ante. It has $|A_i|^{|T_i|}$ pure strategies for player $i$, usually far more than the agent form has players. A mixed strategy $x_i$ of the ex ante form gives a behavior strategy: the type $t_i$ plays $a$ with the probability $\sigma_i(t_i)(a) = \sum x_i(s_i)$, summed over the maps with $s_i(t_i) = a$. For a fixed $t$, the actions $s_1(t_1), \dots, s_n(t_n)$ of independently drawn maps have the laws $\sigma_1(t_1), \dots, \sigma_n(t_n)$ and are independent, so the two strategies give every player the same ex ante payoff. So an equilibrium of the ex ante form gives a Bayes-Nash equilibrium.

::: example ex:bayg-two-types (A game with two types)
Player $1$ chooses $T$ or $B$, and player $2$ chooses $L$ or $R$. Player $1$ has one type. Player $2$ has the type $x$ or the type $y$, each with the probability $\frac12$, and only she knows which. The payoffs are
$$ u_1 = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}, \qquad u_2(\cdot, x) = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}, \qquad u_2(\cdot, y) = \begin{pmatrix} 0 & 2 \\ 1 & 0 \end{pmatrix} , $$
with the rows $T$, $B$ and the columns $L$, $R$. The type $x$ wants to meet player $1$, and the type $y$ wants to avoid her.

Let player $1$ play $T$ with the probability $q$. The type $x$ gets $q$ from $L$ and $2(1 - q)$ from $R$, so it plays $L$ if $q > \frac23$ and $R$ if $q < \frac23$. The type $y$ gets $1 - q$ from $L$ and $2q$ from $R$, so it plays $L$ if $q < \frac13$ and $R$ if $q > \frac13$. Let $r$ be the probability that player $2$ plays $L$, over both types. Then player $1$ gets $2r$ from $T$ and $1 - r$ from $B$, so she plays $T$ if $r > \frac13$ and $B$ if $r < \frac13$.

If $q > \frac23$, then $x$ plays $L$ and $y$ plays $R$, so $r = \frac12$ and player $1$ plays $T$: this gives the pure equilibrium ($T$; $x \mapsto L$, $y \mapsto R$). If $\frac13 < q < \frac23$, both types play $R$, so $r = 0$ and player $1$ plays $B$, a contradiction. If $0 < q < \frac13$, then $r = \frac12$ and player $1$ plays $T$, a contradiction; and $q = 0$ fails in the same way. At $q = \frac23$ the type $x$ may mix, and player $1$ mixes only if $r = \frac13$; with $y$ on $R$ this needs $x$ to play $L$ with the probability $\frac23$. At $q = \frac13$ the type $y$ may mix, $x$ plays $R$, and $r = \frac13$ needs $y$ to play $L$ with the probability $\frac23$. So the game has exactly three Bayes-Nash equilibria:
$$ \bigl(T; \, L, R\bigr), \qquad \bigl(\tfrac23 T; \, \tfrac23 L, R\bigr), \qquad \bigl(\tfrac13 T; \, R, \tfrac23 L\bigr) , $$
where the entries after the semicolon are the plays of $x$ and $y$.

The ex ante form is a $2 \times 4$ bimatrix game. With the columns $LL$, $LR$, $RL$, $RR$, where the first letter is the action of $x$, its payoff matrices are
$$ A = \begin{pmatrix} 2 & 1 & 1 & 0 \\ 0 & \frac12 & \frac12 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} \frac12 & \frac32 & 0 & 1 \\ \frac12 & 0 & \frac32 & 1 \end{pmatrix} . $$
The program of this chapter builds $(A, B)$ from the types and runs support enumeration from Chapter 4 on it in exact arithmetic (@alg:lmkh-support-enumeration). It finds three equilibria, and they give the three equilibria above: for instance the mixed strategy $\frac23 LR + \frac13 RR$ of the second equilibrium makes $x$ play $L$ with the probability $\frac23$ and $y$ play $R$ for sure.
:::

## Cournot with a private cost

::: example ex:bayg-cournot (Cournot with a private cost)
Two firms sell one good at the price $P = \max(6 - q_1 - q_2, 0)$, as in @prop:sgam-cournot with $a = 6$ and $b = 1$. Firm $1$ has the unit cost $2$, and everybody knows it. The unit cost $c$ of firm $2$ is $1$ or $3$, each with the probability $\frac12$, and only firm $2$ knows it. So firm $2$ has two types, and a pure strategy of firm $2$ is a pair $(q_2(1), q_2(3))$.

The type $c$ of firm $2$ faces the known quantity $q_1$, so by part 1 of @prop:sgam-cournot its best response is $q_2(c) = (6 - c - q_1)/2$ when this is positive. Firm $1$ does not know $q_2$. If $q_1 \le 6 - q_2(1)$ and $q_1 \le 6 - q_2(3)$, the price is positive for both types, and the expected profit of firm $1$ is
$$ \tfrac12 q_1 (6 - q_1 - q_2(1) - 2) + \tfrac12 q_1 (6 - q_1 - q_2(3) - 2) = q_1 \bigl(4 - q_1 - \bar q_2\bigr) , $$
where $\bar q_2 = \frac12 (q_2(1) + q_2(3))$ is the mean quantity of firm $2$. Its maximum is at $q_1 = (4 - \bar q_2)/2$. The conditions of @prop:bayg-interim give three equations:
$$ q_2(1) = \frac{5 - q_1}{2}, \qquad q_2(3) = \frac{3 - q_1}{2}, \qquad q_1 = \frac{4 - \bar q_2}{2} . $$
The first two give $\bar q_2 = (4 - q_1)/2$, and then $q_1 = \frac43$, $q_2(1) = \frac{11}{6}$ and $q_2(3) = \frac56$. The prices are $\frac{17}{6}$ and $\frac{23}{6}$. It remains to check the quantities of firm $1$ where a price can be $0$. A quantity $q_1 > 6 - \frac{11}{6} = \frac{25}{6}$ makes the price at most $6 - q_1 < 2$ for both types, so its profit is negative. So $q_1 = \frac43$ is a best response, and the three quantities are a Bayes-Nash equilibrium.

Compare the games with complete information. If both costs are known, the equilibrium of the game with the costs $2$ and $1$ is $(1, 2)$, and with the costs $2$ and $3$ it is $(\frac53, \frac23)$ (@exr:bayg-cournot-linear treats general costs). With private information, firm $1$ produces $\frac43$, the mean of $1$ and $\frac53$, whatever the cost of firm $2$. The cheap type of firm $2$ produces $\frac{11}{6} < 2$, and the expensive type produces $\frac56 > \frac23$. Each type answers the quantity $\frac43$ of firm $1$, not the quantity that firm $1$ would choose if it knew the type.
:::

::: check chk:bayg-games
1. In @ex:bayg-two-types, change the prior to $\frac34$ on $x$ and $\frac14$ on $y$. Is ($T$; $x \mapsto L$, $y \mapsto R$) still an equilibrium?
2. How many players does the agent form of @ex:bayg-two-types have, and how many pure strategies does each player have in the ex ante form?
3. In @ex:bayg-cournot, what is the expected profit of firm $1$?
:::
