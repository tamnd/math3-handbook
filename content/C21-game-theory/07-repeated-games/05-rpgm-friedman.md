---
title: Nash threats
---

Grim trigger punishes a defection with the stage equilibrium $(D, D)$ forever. @lem:rpgm-stage-nash shows that such a punishment is credible: nobody gains by leaving a stage equilibrium that is played after every history. Friedman used this idea to support every feasible payoff that gives each player more than some stage equilibrium does. Fudenberg and Maskin state the result as Theorem C and credit it to Friedman [@fudenberg1986, p. 538].

::: theorem thm:rpgm-friedman (Friedman's theorem) {lean="none: no Lean tie is planned"}
Let $\alpha$ be a Nash equilibrium of the mixed extension of $G$, with the payoff vector $e = u(\alpha)$. Let $v \in V$ with $v_i > e_i$ for each player $i$. Then there is $\underline{\delta} < 1$ such that for each $\delta \in [\underline{\delta}, 1)$ the repeated game $G^\infty(\delta)$ with a suitable public device has a subgame perfect equilibrium with the payoff vector $v$. One can take
$$ \underline{\delta} = \max_{i \in N} \frac{\overline{u}_i - \underline{u}_i}{\overline{u}_i - \underline{u}_i + v_i - e_i} . $$ {#eq:rpgm-friedman-bound}
:::

::: proof
The plan is to let a public lottery choose a pure profile in each period, so that the expected payoff is $v$, and to punish any deviation by the stage equilibrium $\alpha$ forever. Then @cor:rpgm-automaton reduces the proof to one inequality for each player.

*The lottery.* The set $V$ is the convex hull of the finite set $\{ u(a) : a \in A \}$ in $\mathbb{R}^n$. By Carathéodory's theorem (@thm:cvxs-caratheodory) there are pure profiles $a_1, \dots, a_K$ with $K \le n + 1$ and weights $\lambda_k > 0$ with $\sum_k \lambda_k = 1$ and $v = \sum_k \lambda_k u(a_k)$. Take the device $\Omega = \{ 1, \dots, K \}$ with $\pi(k) = \lambda_k$.

*The automaton.* There are two states, $R$ and $P$, with $q^0 = R$. In $R$ the players play $f(R, k) = a_k$ when the device shows $k$. In $P$ they play $\alpha$, whatever the device shows. From $R$ the play goes back to $R$ if the profile $a_k$ was played, and to $P$ if any other profile was played. The state $P$ is never left.

*The values.* By @eq:rpgm-state-values, $V_i(P) = (1 - \delta) u_i(\alpha) + \delta V_i(P)$, so $V_i(P) = e_i$. On the path from $R$, the profile $a_k$ comes with the probability $\lambda_k$ and the state stays $R$, so $V_i(R) = (1 - \delta) v_i + \delta V_i(R)$ and $V_i(R) = v_i$. So the payoff of the profile is $v$.

*The test in* $P$. The state stays $P$ after every profile, so both sides of the test of @cor:rpgm-automaton have the same second term $\delta e_i$. The test reduces to $u_i(\alpha) \ge u_i(a_i', \alpha_{-i})$, which holds because $\alpha$ is a Nash equilibrium.

*The test in* $R$. Let the device show $k$, and write $a = a_k$. If player $i$ plays $a_i' \ne a_i$, the profile differs from $a$, and the state becomes $P$. So the test is
$$ (1 - \delta) u_i(a) + \delta v_i \ge (1 - \delta) u_i(a_i', a_{-i}) + \delta e_i . $$ {#eq:rpgm-friedman-test}
Since $u_i(a_i', a_{-i}) - u_i(a) \le \overline{u}_i - \underline{u}_i$, the test holds if $\delta (v_i - e_i) \ge (1 - \delta)(\overline{u}_i - \underline{u}_i)$. This is $\delta \ge (\overline{u}_i - \underline{u}_i)/(\overline{u}_i - \underline{u}_i + v_i - e_i)$, and it holds for $\delta \ge \underline{\delta}$. The bound $\underline{\delta}$ is less than $1$, since $v_i - e_i > 0$.

By @cor:rpgm-automaton the profile is a subgame perfect equilibrium.
:::

The device acts before the players move, and its outcome is seen by all. So in $R$ each player knows which profile he must play, and every deviation is seen at once. In $P$ a deviation from the mixed action $\alpha_i$ cannot be seen, but it need not be seen: the state $P$ is never left, and $\alpha$ is a stage equilibrium.

::: example ex:rpgm-friedman-pd (A lopsided payoff in the prisoner's dilemma)
In the prisoner's dilemma take $e = (1, 1)$, the payoff of $(D, D)$, and $v = (4, \frac32) = \frac12 (5, 0) + \frac12 (3, 3)$. A fair public coin chooses $(D, C)$ or $(C, C)$. Here $\overline{u}_i - \underline{u}_i = 5$, so @eq:rpgm-friedman-bound gives $\frac58$ for player 1 and $5/(5 + \frac12) = \frac{10}{11}$ for player 2. The exact tests @eq:rpgm-friedman-test are these.

- At $(D, C)$, player 1 already plays his best action. Player 2 gets $\frac32 \delta$, and $D$ gives him $(1 - \delta) + \delta = 1$. The test is $\delta \ge \frac23$.
- At $(C, C)$, player 1 gets $3(1 - \delta) + 4 \delta$, and $D$ gives him $5(1 - \delta) + \delta$. The test is $\delta \ge \frac25$.
- At $(C, C)$, player 2 gets $3(1 - \delta) + \frac32 \delta$, and $D$ gives him $5(1 - \delta) + \delta$. The test is $\delta \ge \frac45$.

So the profile is a subgame perfect equilibrium if and only if $\delta \ge \frac45$. The bound $\frac{10}{11}$ of the theorem is safe but not sharp. Player 2 has the smaller margin $v_2 - e_2 = \frac12$, so he needs more patience.
:::

In the prisoner's dilemma the stage equilibrium gives $e = w = (1, 1)$. So @thm:rpgm-friedman already gives every point of $V^{*}$, the shaded set of @fig:rpgm-opening. The same holds for the battle of the sexes of @ex:rpgm-bos, with the mixed equilibrium, for which $e = w = (\frac23, \frac23)$. In many games, however, every stage equilibrium gives some player more than his minmax payoff. Then the payoffs between $w$ and $e$ need harder punishments, and these are the subject of @sec:rpgm-fudenberg-maskin.

Without a public device the players can still reach $v = u(a)$ for a pure profile $a$, by playing $a$ in every period (@exr:rpgm-friedman-pure). For other points of $V$, Fudenberg and Maskin note that the players can play pure profiles in turn, with the right frequencies. This method brings the payoffs within $\varepsilon$ of $v$ for each $\varepsilon > 0$ [@fudenberg1986, p. 537].

::: check chk:rpgm-friedman
1. In the proof of @thm:rpgm-friedman, why can the punishment state $P$ play a mixed equilibrium, although the players see only actions?
2. For the prisoner's dilemma and $v = (3, 3)$, what does @eq:rpgm-friedman-bound give, and what is the exact bound?
:::
