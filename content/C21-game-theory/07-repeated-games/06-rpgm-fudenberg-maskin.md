---
title: The folk theorem
---

The hardest punishment that the others can impose on player $i$ is his minmax payoff $w_i$. By @prop:rpgm-minmax-bound no equilibrium gives less. The **folk theorem** of Fudenberg and Maskin says that, with patient players, this bound is the only one: every point of $V^{*}$ is a subgame perfect equilibrium payoff. The difficulty is that minmaxing a player is often costly for the punishers. A punisher who is asked to punish forever would rather stop, so the threat would not be credible. The proofs therefore punish for a fixed number of periods only, and then give the punishers a reason to carry out the punishment.

## Hypotheses

We keep the public device of @sec:rpgm-friedman. We also assume that the punishers can be watched: each minmax profile $m^j$ of @def:rpgm-minmax can be chosen with a *pure* action $m^j_i$ for each $i \ne j$. The action $m^j_j$ of the punished player is a pure best response to $m^j_{-j}$, so $u_j(m^j) = w_j$.

If the minmax actions must be mixed, the same proofs work when the players see the mixed actions that the punishers use. This is so, for example, when the random devices of the players are seen after each period. Formally, add each mixed action $m^j_i$ as a new pure action of player $i$, with the payoffs of the mixed extension. This changes neither the minmax payoffs nor the feasible set, since a mixture of mixed actions is again a mixed action and $u(\alpha) \in V$. Fudenberg and Maskin make this assumption in their main theorems [@fudenberg1986, p. 536], and we return to it at the end of the section.

::: theorem thm:rpgm-fudenberg-maskin (Folk theorem of Fudenberg and Maskin) {lean="none: no Lean tie is planned"}
Assume the hypotheses above.

1. If $n = 2$, then for each $v \in V^{*}$ there is $\underline{\delta} < 1$ such that for each $\delta \in [\underline{\delta}, 1)$ the game $G^\infty(\delta)$ has a subgame perfect equilibrium with the payoff vector $v$.
2. If $n \ge 2$ and $V$ has interior points in $\mathbb{R}^n$, the same holds for each $v \in V^{*}$ that is an interior point of $V$.
:::

The plan of the proof is this.

- A deviation from the path is followed by a punishment of $L$ periods, with a number $L$ that does not depend on $\delta$.
- $L$ is chosen so large that the loss in the punishment exceeds any gain of one period.
- Each punisher must prefer to punish. For two players, the punishment is mutual, and a deviation only restarts it. For more players, the punishers get a small reward after the punishment ($\frac12 \rho$ in the proof), which the dimension of $V$ makes possible.
- All conditions are strict at $\delta = 1$, and continuity in $\delta$ finishes the proof.

Both parts use a device $(\Omega, \pi)$ that can realize a few lotteries at once. If the lotteries $\lambda^0, \dots, \lambda^n$ over pure profiles are needed, let $\omega = (\omega^0, \dots, \omega^n)$ have independent coordinates, with $\omega^l$ of the law $\lambda^l$. A state that needs the lottery $\lambda^l$ reads the coordinate $\omega^l$. We write $M_i = \overline{u}_i - \underline{u}_i$.

::: proof
*Part 1.* Let $n = 2$ and $v \in V^{*}$. Let $m = (m^2_1, m^1_2)$ be the *mutual minmax* profile, in which each player plays his action against the other. The other player then holds player $i$ to at most $w_i$, so $u_i(m) \le w_i < v_i$. Choose an integer $L \ge 1$ with
$$ L \bigl( v_i - u_i(m) \bigr) > M_i \qquad (i = 1, 2) . $$
The automaton has the state $R$ and the states $P_1, \dots, P_L$, with $q^0 = R$. In $R$ the device chooses a pure profile with a lottery of mean $v$, as in the proof of @thm:rpgm-friedman. In $P_k$ the players play $m$. The state $P_k$ means "$k$ periods of punishment are left".

- From $R$: if the chosen profile is played, stay in $R$; otherwise go to $P_L$.
- From $P_k$: if $m$ is played, go to $P_{k - 1}$, where $P_0$ means $R$; otherwise go to $P_L$.

So any deviation starts the punishment again from the beginning. By @eq:rpgm-state-values, $V_i(R) = v_i$ and
$$ V_i(P_k) = (1 - \delta^k) u_i(m) + \delta^k v_i = u_i(m) + \delta^k \bigl( v_i - u_i(m) \bigr) . $$
This decreases in $k$, so $V_i(P_L)$ is the least of them.

In $R$, a deviation of player $i$ gains at most $(1 - \delta) M_i$ in its period, and it lowers the continuation from $v_i$ to $V_i(P_L)$. So the test of @cor:rpgm-automaton holds if $\delta (v_i - V_i(P_L)) \ge (1 - \delta) M_i$. Since $v_i - V_i(P_L) = (1 - \delta^L)(v_i - u_i(m))$, this is
$$ (\delta + \delta^2 + \dots + \delta^L) \bigl( v_i - u_i(m) \bigr) \ge M_i . $$ {#eq:rpgm-fm-path}
In $P_k$, the other player plays $m^i_j$, so a deviation gives player $i$ at most $w_i$ in its period, and then $V_i(P_L)$. So the test holds if $V_i(P_k) \ge (1 - \delta) w_i + \delta V_i(P_L)$. The left side is least for $k = L$. For $k = L$ the inequality reads $(1 - \delta) u_i(m) + (1 - \delta) \delta^L (v_i - u_i(m)) \ge (1 - \delta) w_i$, that is
$$ \delta^L \bigl( v_i - u_i(m) \bigr) \ge w_i - u_i(m) . $$ {#eq:rpgm-fm-punish}
At $\delta = 1$ the left sides of @eq:rpgm-fm-path and @eq:rpgm-fm-punish are $L(v_i - u_i(m)) > M_i$ and $v_i - u_i(m) > w_i - u_i(m)$. Both left sides are continuous and increasing in $\delta$. So there is $\underline{\delta} < 1$ such that both inequalities hold for $\delta \in [\underline{\delta}, 1)$ and $i = 1, 2$. By @cor:rpgm-automaton the profile is then a subgame perfect equilibrium with the payoff $v$.

*Part 2.* Let $v \in V^{*}$ be an interior point of $V$. Choose $\rho > 0$ so small that $v_i - \rho > w_i$ for each $i$ and that the cube $\{ y : \lvert y_i - v_i \rvert \le \rho \text{ for all } i \}$ lies in $V$. For each player $j$ let $x^j \in V$ be the point with
$$ x^j_j = v_j - \rho , \qquad x^j_i = v_i - \tfrac12 \rho \quad (i \ne j) . $$
So $x^j_i - x^i_i = \frac12 \rho$ for $i \ne j$: a player gets more after the punishment of another player than after his own. Choose an integer $L \ge 1$ with $L (x^i_i - w_i) > M_i$ for each $i$.

The states are $A$, the states $B_j^k$ for $j \in N$ and $1 \le k \le L$, and the states $C_j$ for $j \in N$, with $q^0 = A$. In $A$ the device chooses a pure profile with a lottery of mean $v$, and in $C_j$ with a lottery of mean $x^j$. In $B_j^k$ the players play $m^j$, and $k$ periods of the punishment of $j$ are left. We say that player $i$ is the *only deviator* if the profile differs from the prescribed pure profile in the action of $i$ and only there. The phases are drawn in @fig:rpgm-phases.

- From $A$ and from $C_j$: if player $i$ is the only deviator, go to $B_i^L$; otherwise stay.
- From $B_j^k$: if a player $i \ne j$ is the only deviator, go to $B_i^L$. Otherwise go to $B_j^{k - 1}$, where $B_j^0$ means $C_j$. The action of $j$ himself is not checked.

If several players deviate at once, the deviation is ignored. This does not matter for the test, which looks at one deviator at a time. By @eq:rpgm-state-values, $V_i(A) = v_i$, $V_i(C_j) = x^j_i$ and
$$ V_i(B_j^k) = (1 - \delta^k) u_i(m^j) + \delta^k x^j_i . $$
In particular $V_i(B_i^L) = (1 - \delta^L) w_i + \delta^L x^i_i$, since $u_i(m^i) = w_i$. There are three tests.

- In $A$ or $C_j$, player $i$ deviates. The continuation on the path is $v_i$ or $x^j_i$, and both are at least $x^i_i$. The deviation gains at most $(1 - \delta) M_i$ and leads to $V_i(B_i^L)$. Since $x^i_i - V_i(B_i^L) = (1 - \delta^L)(x^i_i - w_i)$, the test holds if $(\delta + \dots + \delta^L)(x^i_i - w_i) \ge M_i$.
- In $B_j^k$, player $j$ deviates. His action does not change the next state, and $m^j_j$ is a best response to $m^j_{-j}$. So he gains nothing.
- In $B_j^k$, a punisher $i \ne j$ deviates. On the path he gets $V_i(B_j^k)$. This is a convex combination of $u_i(m^j)$ and $x^j_i$ with the weight $\delta^k \ge \delta^L$ on $x^j_i$, and both numbers are at least $\underline{u}_i$. So $V_i(B_j^k) \ge (1 - \delta^L) \underline{u}_i + \delta^L x^j_i$. A deviation gives at most $(1 - \delta) \overline{u}_i + \delta V_i(B_i^L)$. So the test holds if
$$ (1 - \delta^L) \underline{u}_i + \delta^L x^j_i \ge (1 - \delta) \overline{u}_i + \delta \bigl[ (1 - \delta^L) w_i + \delta^L x^i_i \bigr] . $$ {#eq:rpgm-fm-reward}

At $\delta = 1$ the first condition reads $L (x^i_i - w_i) > M_i$, and the two sides of @eq:rpgm-fm-reward are $x^j_i$ and $x^i_i = x^j_i - \frac12 \rho$. All sides are continuous in $\delta$, and the left side of the first condition increases in $\delta$. So there is $\underline{\delta} < 1$ such that all tests hold for every $\delta \in [\underline{\delta}, 1)$, every $i$ and every $j \ne i$. By @cor:rpgm-automaton the profile is a subgame perfect equilibrium with the payoff $v$.
:::

::: figure fig:rpgm-phases {fig=c21-rpgm-phases width=0.8}
The phases in the proof of part 2 of @thm:rpgm-fudenberg-maskin. The path $A$ plays the lottery for $v$. If player $i$ is the only deviator, the players minmax him for $L$ periods in $B_i$. Then they play the lottery for $x^i$ in $C_i$, which gives each punisher $k$ the payoff $\frac12 \rho$ more than he gets in $C_k$ after his own punishment. A deviation of $i$ in $C_i$ starts $B_i$ again, and a deviation by a punisher $k$ starts $B_k$.
:::

The reward $\frac12 \rho$ is what makes part 2 work. In $B_j$ a punisher may get much less than his minmax payoff. If he deviates, he is punished in turn, and after his punishment he gets $x^i_i$ instead of $x^j_i$. For a patient player the loss $\frac12 \rho$, which lasts forever, outweighs any gain in the deviation period and the $L$ periods that follow it. For two players no reward is needed: in the mutual minmax profile each player punishes the other, and a deviation only makes his own punishment start again.

::: example ex:rpgm-mutual-minmax (A costly punishment)
Take the game with the payoffs $(2, 2)$ at $(U, l)$, $(0, 1)$ at $(U, r)$, $(1, 1)$ at $(D, l)$ and $(0, 0)$ at $(D, r)$. The action $l$ is strictly dominant for player 2, and $U$ is the best response to $l$. So $(U, l)$ is the only Nash equilibrium, with $e = (2, 2)$. Against the column mix $q$ on $l$, player 1 gets $2q$ or $q$, so $w_1 = 0$, attained by $r$. Against the row mix $p$ on $U$, player 2 gets $1 + p$ from $l$ or $p$ from $r$, so $w_2 = 1$, attained by $D$.

$V$ is the triangle with the corners $(0, 0)$, $(0, 1)$ and $(2, 2)$. No point of $V$ gives both players more than $e$, so @thm:rpgm-friedman gives nothing beyond the stage equilibrium. Take $v = (1, \frac32) = \frac12 (2, 2) + \frac12 (0, 1)$ in $V^{*}$. The mutual minmax profile is $m = (D, r)$, with $u(m) = (0, 0)$. Here player 2 punishes at a cost: he gets $0$, below his minmax payoff $1$. With $M_1 = M_2 = 2$, the choice $L = 3$ works. The condition @eq:rpgm-fm-punish for player 2 reads $\frac32 \delta^3 \ge 1$, that is $\delta \ge (\frac23)^{1/3} \approx 0.874$. The condition @eq:rpgm-fm-path for player 1 reads $\delta + \delta^2 + \delta^3 \ge 2$, which holds for $\delta \ge 0.811$. The other two conditions are weaker.
:::

## What the hypotheses do

Part 2 can fail without the dimension condition. Fudenberg and Maskin give a game with three players in which each player gets $1$ if all three choose their first action, or all three their second, and $0$ otherwise. There $w = (0, 0, 0)$, but no subgame perfect equilibrium gives less than $\frac14$, for any $\delta < 1$ [@fudenberg1986, p. 543]. @exr:rpgm-fm-example proves this. In that game all players always get the same payoff, so $V$ is a segment, and no punisher can be rewarded without rewarding the punished player too. Fudenberg and Maskin relate the failure to this low dimension [@fudenberg1986, p. 543].

Fudenberg and Maskin prove part 2 for every point of $V^{*}$, with an auxiliary point $v'$ in the interior of $V^{*}$ that lies below $v$ in each coordinate [@fudenberg1986, p. 544]. We proved it for the interior points of $V$ only, where such a point is easy to find. Since the interior points of $V$ are dense in $V$, our version still shows that each point of $V^{*}$ is a limit of equilibrium payoffs of patient players.

The assumption that mixed actions are seen can be dropped. Fudenberg and Maskin prove that part 2 holds when the players see only the actions (their Theorem 5). The punishers then mix as the minmax profile asks, and the later rewards make them indifferent among the actions in the support [@fudenberg1986, pp. 552 and 553]. They also state that part 1 holds without this assumption, and omit the details [@fudenberg1986, p. 554]. With three or more players, the others can sometimes hold a player below $w_i$ by drawing their actions together in secret. Fudenberg and Maskin rule out such correlated punishments [@fudenberg1986, p. 536], and so do we (@exr:rpgm-correlated-punishers).

The punishments in our proofs depend on the history only through the phase. Fudenberg and Maskin note that Abreu's work shows that, with discounting, such simple punishments lose nothing [@fudenberg1986, p. 541]. Abreu's paper builds the theory of pure-strategy subgame perfect equilibria on optimal penal codes and simple strategy profiles [@abreu1988].

::: check chk:rpgm-fudenberg-maskin
1. In part 1 of the proof, why must a deviation during the punishment start the punishment again, instead of being ignored?
2. In part 2, what would go wrong if $x^j = x^i$ for all $i$ and $j$?
:::
