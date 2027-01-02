---
title: Solutions
---

## Check yourself

::: answer chk:rpgm-opening
1. He gets $5$ in period $0$ and $1$ after that, so $(1 - 0.4) \cdot 5 + 0.4 \cdot 1 = 3.4 > 3$. For $\delta = 0.4$ grim trigger is not an equilibrium.
2. The stream is $3 \sum_t \delta^{2 t} + \delta \sum_t \delta^{2 t} = (3 + \delta)/(1 - \delta^2)$ before the factor $1 - \delta$. Multiply by $1 - \delta$ and use $1 - \delta^2 = (1 - \delta)(1 + \delta)$.
:::

::: answer chk:rpgm-model
1. Both players get the stream $3, 1, 3, 1, \dots$, so the payoff is $\frac{3 + \delta}{1 + \delta} (1, 1) = \frac{1}{1 + \delta} (3, 3) + \frac{\delta}{1 + \delta} (1, 1)$. This is a convex combination of two payoff vectors of the game, so it lies in $V$.
2. Yes, since $1 > \frac23$. But it is not the payoff of a mixed profile. With $p = \alpha_1(O)$ and $q = \alpha_2(O)$, $u_1 - u_2 = p q - (1 - p)(1 - q) = p + q - 1$, so $u_1 = u_2$ forces $q = 1 - p$. Then $u_1 = 3 p (1 - p) \le \frac34 < 1$.
:::

::: answer chk:rpgm-finite
1. It plays $(D, D)$ three times, so each player gets $3$.
2. By @lem:rpgm-stage-nash, play $(O, O)$ in both periods after every history; or play $(O, O)$ in period $0$ and $(F, F)$ in period $1$ after every history.
:::

::: answer chk:rpgm-automata
1. $Q = \{ q \}$, $f(q) = (D, D)$ and $\phi(q, a) = q$, so $V(q) = (1, 1)$. The test for player 1 is $(1 - \delta) \cdot 1 + \delta \ge (1 - \delta) \cdot 0 + \delta$, which holds for every $\delta$, and the same for player 2.
2. In the state $R$, each player gains by $D$: he gets $0.6 \cdot 5 + 0.4 \cdot 1 = 3.4$ instead of $3$, a gain of $0.4$. In the state $P$ no deviation gains.
:::

::: answer chk:rpgm-friedman
1. The test in $P$ compares pure actions $a_i'$ with $\alpha_i$. Since $P$ is never left, every action leads to the same continuation $e_i$, and no action is better than $\alpha_i$ against $\alpha_{-i}$. So no deviation needs to be seen.
2. The bound is $5/(5 + 2) = \frac57$. The exact test at $(C, C)$ is $3 \ge 5 (1 - \delta) + \delta$, that is $\delta \ge \frac12$.
:::

::: answer chk:rpgm-fudenberg-maskin
1. In the mutual minmax profile a punisher may get less than his minmax payoff; in @ex:rpgm-mutual-minmax player 2 gets $0$ at $(D, r)$ but $1$ from $l$. If a deviation were ignored, he would play $l$ in every period of the punishment and lose nothing later. The restart costs him at least one more period of punishment, and this is the test @eq:rpgm-fm-punish.
2. Then at $\delta = 1$ the two sides of @eq:rpgm-fm-reward are equal, so the terms of order $1 - \delta$ decide the test. A punisher $i$ whose payoff $u_i(m^j)$ is far below $w_i$ could then gain by a deviation: he exchanges some periods at $u_i(m^j)$ for periods at $w_i$ and returns to the same $x_i$. The difference $\frac12 \rho$ is a loss that does not vanish as $\delta \to 1$.
:::

::: answer chk:rpgm-self-generation
1. $(1, 1)$ is the value of $a = (D, D)$ with $\gamma \equiv (1, 1)$, and this pair is admissible because $(D, D)$ is a stage equilibrium. So $\{ (1, 1) \} \subset B(\{ (1, 1) \})$. The automaton has one state, which plays $(D, D)$ forever.
2. The pair is admissible if $(1 - \delta) 3 + 3 \delta \ge (1 - \delta) 5 + \delta$, that is for $\delta \ge \frac12$.
:::

::: answer chk:rpgm-cav-u
1. $u(\frac12) = \frac14$ and $v_1(\frac12) = \frac12$. Here $C = 1$ and $\sum_k \sqrt{p^k (1 - p^k)} = 1$, so the bound is $v_4(\frac12) \le \frac14 + \frac12 = \frac34$.
2. After a full revelation player 2 knows $k$, and the game becomes $G^1$ or $G^2$, whose values are $u(1) = u(0) = 0$. The splitting into the beliefs $\frac14$ and $\frac34$ gives $1$ per period instead.
:::

::: answer chk:rpgm-next
1. A bad signal has positive probability even when nobody deviates. If no bad signal were ever followed by a punishment, the future would not depend on the actions, and each player would play a stage best response. So punishments must follow some bad signals, and these occur on the path.
2. Take one state $s$ with the stage payoffs $u(a)$ and the transition $P(s \mid s, a) = 1$ for every profile $a$. @def:zsum-stochastic-game is stated for the zero-sum case, and here each player has his own payoff function.
:::

## Exercises

::: solution exr:rpgm-grim-general
In the state of cooperation, a deviation gives $(1 - \delta) T + \delta P$, and the path gives $R$. The test $R \ge (1 - \delta) T + \delta P$ is $\delta (T - P) \ge T - R$. In the state of punishment $(D, D)$ is a stage equilibrium and the state stays, so the test holds. By @cor:rpgm-automaton the condition is $\delta \ge (T - R)/(T - P)$. For the given payoffs this is $\frac{10 - 4}{10 - 2} = \frac34$.
:::

::: solution exr:rpgm-minmax-examples
1. If player 2 plays heads with the probability $q$, player 1 gets $2 q - 1$ or $1 - 2 q$, and the larger is $\lvert 2 q - 1 \rvert$, least at $q = \frac12$. So $w_1 = 0$, and $w_2 = 0$ in the same way. Against a pure action the other player can always match or mismatch, so both pure minmax payoffs are $1$.
2. If player 2 plays $C$ with the probability $q$, player 1 gets $2 + 4 q$ from $C$ and $7 q$ from $D$. Both increase in $q$, so the larger is least at $q = 0$, where it is $2$. So $w_1 = 2$, attained by the pure action $D$, and the pure minmax payoff is also $2$. By symmetry $w_2 = 2$.
:::

::: solution exr:rpgm-chicken-feasible
The points $(2, 7)$ and $(7, 2)$ lie on the line $x + y = 9$, and $(6, 6)$ lies above it, so $V$ is the quadrilateral with the corners $(0, 0)$, $(7, 2)$, $(6, 6)$ and $(2, 7)$. The side from $(0, 0)$ to $(7, 2)$ is $y = \frac27 x$, which meets $y = 2$ only at $(7, 2)$; in the same way the line $x = 2$ meets the side from $(0, 0)$ to $(2, 7)$ only at $(2, 7)$. So the part with $x, y \ge 2$ is the quadrilateral with the corners $(2, 2)$, $(7, 2)$, $(6, 6)$ and $(2, 7)$.

With $e = (\frac{14}{3}, \frac{14}{3})$, @thm:rpgm-friedman gives the points of $V$ with both coordinates above $\frac{14}{3}$. The line $x = \frac{14}{3}$ meets the side from $(2, 7)$ to $(6, 6)$ at $(\frac{14}{3}, \frac{19}{3})$, and $y = \frac{14}{3}$ meets the side from $(6, 6)$ to $(7, 2)$ at $(\frac{19}{3}, \frac{14}{3})$. So the theorem gives the quadrilateral with the corners $(\frac{14}{3}, \frac{14}{3})$, $(\frac{19}{3}, \frac{14}{3})$, $(6, 6)$ and $(\frac{14}{3}, \frac{19}{3})$, without its two lower sides. The pure equilibria give $(7, 2)$ and $(2, 7)$, and neither is below a point of $V$ in both coordinates.
:::

::: solution exr:rpgm-finite-pd
Let $\sigma$ be a Nash equilibrium, and suppose that at some reached history a player plays $C$ with positive probability. Let $t$ be the last period in which this happens, at the reached history $h$, for player $i$. Change $\sigma_i$ to $D$ at $h$ and at every later history. At $h$ this raises the stage payoff of $i$ against each action of the other player. After $h$, on the path of $\sigma$, every reached history has $(D, D)$, so player $i$ gets $1$ in each later period. After the change he plays $D$, and $u_i(D, a_j) \ge 1$ for both $a_j$, so he gets at least $1$. The change gains, with positive probability, and never loses. This contradicts the choice of $\sigma$.
:::

::: solution exr:rpgm-tft-never
1. Tit for tat plays $C$ in the even periods and $D$ in the odd periods, since it copies player 1 one period late. So player 1 gets $10, 0, 10, 0, \dots$, with the payoff $(1 - \delta) \cdot 10/(1 - \delta^2) = 10/(1 + \delta)$.
2. $10/(1 + \delta) > 5 > 4$ for every $\delta < 1$, so this strategy beats tit for tat against tit for tat. Grim trigger needs $\delta \ge \frac34$ by @exr:rpgm-grim-general.
3. The alternation gives $(T + \delta S)/(1 + \delta)$, which is more than $R$ exactly when $T - R > \delta (R - S)$. If $T + S > 2 R$, then $T - R > R - S > \delta (R - S)$ for every $\delta < 1$.
:::

::: solution exr:rpgm-correlated-punishers
1. Let players 1 and 2 play $a$ with the probabilities $p$ and $q$. Then $L$ gives $1 - (1 - p)(1 - q)$ and $R$ gives $1 - p q$, and the larger is $1 - \min(p q, (1 - p)(1 - q))$. Since $p (1 - p) \le \frac14$ and $q (1 - q) \le \frac14$, the minimum is at most $\sqrt{p q (1 - p)(1 - q)} \le \frac14$. So player 3 gets at least $\frac34$, with equality at $p = q = \frac12$, and $w_3 = \frac34$.
2. $L$ gives $1$ only on heads and $R$ only on tails, so each gives $\frac12$.
3. The proof of part 2 uses that, given what player $i$ sees, the others draw their actions independently. With a secret common event their actions are correlated given what player 3 sees, and the bound $w_3$ over independent mixed actions no longer applies. Fudenberg and Maskin exclude such punishments [@fudenberg1986, p. 536].
:::

::: solution exr:rpgm-two-equilibria
1. Against $D$, the actions $C$, $D$, $R$ give $0$, $2$, $-1$, so $(D, D)$ is an equilibrium. Against $R$ they give $-1$, $-1$, $0$, so $(R, R)$ is one. Against $C$, $D$ gives $4 > 3$, so $(C, C)$ is not.
2. After a deviation the play is $(R, R)$ in every period after every history, which is subgame perfect by @lem:rpgm-stage-nash. In the period $T - 1$ on the path, $(D, D)$ is a stage equilibrium. In a period $t < T - 1$ on the path, $C$ gives $3$ and then $c_t = \sum_{s = t + 1}^{T - 2} 3 \delta^{s - t} + 2 \delta^{T - 1 - t}$. $D$ gives $4$ and then $0$, and $R$ gives less. So the test is $c_t \ge 1$. For $t = T - 2$ it is $2 \delta \ge 1$. For $t < T - 2$, $c_t \ge 3 \delta \ge 1$ once $\delta \ge \frac12$. The proof of @prop:rpgm-one-shot also works in the finite game $G^T$, without the cutting step, since there are only $T$ periods. So the profile is subgame perfect if and only if $\delta \ge \frac12$.
:::

::: solution exr:rpgm-friedman-pure
The automaton has the states $R$, which plays $a$, and $P$, which plays $\alpha$ forever, as in the proof of @thm:rpgm-friedman. The values are $V(R) = u(a)$ and $V(P) = e$. In $P$ the test holds since $\alpha$ is a stage equilibrium. In $R$ the best deviation of $i$ gives $(1 - \delta) d_i + \delta e_i$, so the test is $\delta (d_i - e_i) \ge d_i - u_i(a)$. Here $d_i \ge u_i(a) > e_i$, so this is the stated bound, and it holds for every $\delta$ if $d_i = u_i(a)$. Apply @cor:rpgm-automaton.
:::

::: solution exr:rpgm-limit-pd
1. $V$ is the quadrilateral with the corners $(1, 1)$, $(5, 0)$, $(3, 3)$ and $(0, 5)$. The line $y = 1$ meets the side $3 x + 2 y = 15$ at $(\frac{13}{3}, 1)$, and $x = 1$ meets $2 x + 3 y = 15$ at $(1, \frac{13}{3})$. The sides from $(1, 1)$ to $(5, 0)$ and to $(0, 5)$ lie below $y = 1$ and left of $x = 1$. This gives $Q$, and $E(\delta) \subset Q$ by @prop:rpgm-minmax-bound with $w = (1, 1)$.
2. Use @thm:rpgm-friedman with $e = (1, 1)$ and $\overline{u}_i - \underline{u}_i = 5$: the bound is $\max_i 5/(4 + v_i)$.
3. Let $v \in Q$, and let $v(\varepsilon) = (1 - \varepsilon) v + \varepsilon (3, 3)$. Its coordinates are at least $1 + 2 \varepsilon$, so $v(\varepsilon) \in E(\delta)$ if $\delta \ge 5/(5 + 2 \varepsilon)$. Take $\varepsilon = 5 (1 - \delta)/(2 \delta)$ for $\delta \ge \frac57$. Then $v(\varepsilon) \in E(\delta)$, and $v(\varepsilon) \to v$ as $\delta \to 1$.
:::

::: solution exr:rpgm-l-period
1. Let $P_k$ mean "$k$ periods of punishment are left". From $R$, the profile $(C, C)$ leads back to $R$ and any other to $P_L$. From $P_k$, $(D, D)$ leads to $P_{k - 1}$, with $P_0 = R$, and any other profile to $P_L$. Then $V(R) = 3$ and $V(P_k) = (1 - \delta^k) + 3 \delta^k = 1 + 2 \delta^k$ for both players.
2. In $R$ the test is $3 \ge 5 (1 - \delta) + \delta (1 + 2 \delta^L)$, that is $2 \delta^{L + 1} - 4 \delta + 2 \le 0$. In $P_k$, $D$ gives $(1 - \delta) + \delta (1 + 2 \delta^{k - 1}) = 1 + 2 \delta^k$, and $C$ gives $\delta (1 + 2 \delta^L) < 1 + 2 \delta^k$. So only the test in $R$ counts.
3. For $L = 1$, $\delta^2 - 2 \delta + 1 = (1 - \delta)^2 > 0$. For $L = 2$, $\delta^3 - 2 \delta + 1 = (\delta - 1)(\delta^2 + \delta - 1)$, which is at most $0$ exactly when $\delta^2 + \delta - 1 \ge 0$, that is $\delta \ge (\sqrt5 - 1)/2 \approx 0.618$. If $\delta \le \frac12$, then $\delta^{L + 1} - 2 \delta + 1 > 0$ for every $L$. If $\delta > \frac12$, then $\delta^{L + 1} \le 2 \delta - 1$ for all large $L$. So the least $\delta$ that works tends to $\frac12$, the bound of grim trigger.
:::

::: solution exr:rpgm-cav-compute
The function `Tree` of the package builds $\Gamma_n(p)$ as a game tree. Chance chooses the state, and then the two players choose a row and a column in each of the $n$ periods. Player 1 knows the state and all earlier actions. Player 2 knows only the earlier actions. A leaf pays the average of the $n$ payments. The function `Value` forms the sequence form of this tree with the package `examples/C21/extensive` and solves its linear program in floating point. The simplex method pivots on a slightly perturbed right-hand side, to break the ties at the many degenerate vertices, and then computes the solution for the true right-hand side from the final basis. It then rounds the two strategies to exact behavior strategies and computes exact best responses to them. This gives exact rational numbers $\mathrm{Lo} \le v_n(p) \le \mathrm{Hi}$, so the floating point can make the interval wide but never wrong. At $p = 0$ and $p = 1$ the state is known, and $v_n$ is the value of $G^1$ or $G^2$. The test `TestCavTable` prints the numbers when the variable `REPEATED_TABLE` is set. In every case below the two ends agree to six decimals, and the test checks the bounds of @eq:rpgm-cav-u with $C = \max \lvert G^k_{ij} \rvert$.

*Hide.* Here $u = \operatorname{cav} u = p(1 - p)$. The numbers at $1 - p$ are the same as at $p$, as the symmetry of the game says, so the table stops at $p = \frac12$.

| $p$ | $u(p)$ | $v_1$ | $v_2$ | $v_3$ | $v_4$ |
| --- | --- | --- | --- | --- | --- |
| $\frac18$ | $0.1094$ | $0.1250$ | $0.1250$ | $0.1250$ | $0.1250$ |
| $\frac14$ | $0.1875$ | $0.2500$ | $0.2500$ | $0.2500$ | $0.2344$ |
| $\frac38$ | $0.2344$ | $0.3750$ | $0.3438$ | $0.3125$ | $0.2991$ |
| $\frac12$ | $0.2500$ | $0.5000$ | $0.3750$ | $0.3333$ | $0.3214$ |

So $v_n(p) \ge \operatorname{cav} u(p)$ at each point, as @eq:rpgm-cav-u says. The first column is $v_1(p) = \min(p, 1 - p)$, as in @ex:rpgm-cav-examples. At $p = \frac12$ the values $\frac12$, $\frac38$, $\frac13$ and $0.3214$ (which agrees with $\frac{9}{28}$ to six decimals) decrease toward $\frac14$. The excess $v_n(\frac12) - \frac14$ is $0.25$, $0.125$, $0.083$ and $0.071$. Four values cannot show an order of decrease, but Zamir reports the order $(\ln n)/n$ for this game [@zamir1992, p. 129]. The bound of @eq:rpgm-cav-u allows $1/\sqrt{n}$ at $p = \frac12$, since $C = 1$, and this is far larger. At $p = \frac18$ the computed value stays at $\frac18 = \min(p, 1 - p)$ for $n \le 4$. Since $v_n \to u(\frac18) = \frac{7}{64}$, the fall must come in longer games.

*Reveal in part.* Here $u(p) = \min(4p, 4 - 4p, \lvert 4p - 2 \rvert)$ and $\operatorname{cav} u(p) = \min(4p, 1, 4 - 4p)$. Again the numbers are symmetric in $p$ and $1 - p$.

| $p$ | $u(p)$ | $\operatorname{cav} u(p)$ | $v_1$ | $v_2$ | $v_3$ | $v_4$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\frac18$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ |
| $\frac14$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\frac38$ | $0.5$ | $1$ | $1.5$ | $1$ | $1$ | $1$ |
| $\frac12$ | $0$ | $1$ | $2$ | $1$ | $1$ | $1$ |

For $n \ge 2$ the computed values are equal to $\operatorname{cav} u$ at each point, to six decimals. For $p \in [\frac14, \frac34]$ the strategy of @ex:rpgm-cav-examples, which splits the belief at $\frac14$ and $\frac34$ and then plays one row forever, guarantees $1 = \operatorname{cav} u(p)$. For the other $p$ a nonrevealing optimal strategy of $D(p)$ guarantees $u(p) = \operatorname{cav} u(p)$. So for $n = 2, 3, 4$ these strategies are optimal at the points of the table. In one period he can do better: at $p = \frac12$ he plays the top row in state 1 and the bottom row in state 2, and each column then pays $2$ on average. At $p = \frac12$ a player who does not use his information at all gets only $u(\frac12) = 0$ per period, and not $1$.

*The game of @exr:rpgm-order-root-n.* The same program gives $v_n(\frac12) = 0.5$, $0.25$, $0.25$ and $0.1875$ for $n = 1, 2, 3, 4$. These lie between $1/(4 \sqrt{n})$ and $1/(2 \sqrt{n})$, and so above the bound $1/(45 \sqrt{n})$ of that exercise. Here $\operatorname{cav} u = 0$, so the excess $v_n - \operatorname{cav} u$ is of the order $1/\sqrt{n}$, as the exercise proves.
:::

::: solution exr:rpgm-lean-grim
Multiply by $1 - \delta > 0$. The inequality becomes $5 (1 - \delta) + \delta \le 3$, that is $\delta \ge \frac12$. Conversely, $3/(1 - \delta)$ is $5 + \delta/(1 - \delta)$ plus $2 (2 \delta - 1)/(1 - \delta)$, and this term is at least $0$ when $\delta \ge \frac12$.

Lean 4 with Mathlib accepts this file.

```lean
import Mathlib

theorem grim_trigger (δ : ℝ) (h0 : 0 ≤ δ) (h1 : δ < 1) :
    5 + δ / (1 - δ) ≤ 3 / (1 - δ) ↔ 1 / 2 ≤ δ := by
  have hpos : 0 < 1 - δ := by linarith
  have hne : 1 - δ ≠ 0 := hpos.ne'
  constructor
  · intro h
    have h2 := mul_le_mul_of_nonneg_right h hpos.le
    have e1 : (5 + δ / (1 - δ)) * (1 - δ) = 5 * (1 - δ) + δ := by
      field_simp
    have e2 : 3 / (1 - δ) * (1 - δ) = 3 := by
      field_simp
    rw [e1, e2] at h2
    linarith
  · intro h
    have e : (3 : ℝ) / (1 - δ) = (5 + δ / (1 - δ)) + 2 * (2 * δ - 1) / (1 - δ) := by
      field_simp
      ring
    rw [e]
    have : 0 ≤ 2 * (2 * δ - 1) / (1 - δ) := div_nonneg (by linarith) hpos.le
    linarith
```
:::

::: solution exr:rpgm-fm-example
1. If the other two players choose different actions, player $i$ gets $0$ whatever he does, so $w_i = 0$. Every profile gives $(1, 1, 1)$ or $(0, 0, 0)$, so $V$ is the segment between them.
2. Two of the three numbers $p_1, p_2, p_3$ lie on the same side of $\frac12$, say $p_j$ and $p_k$. If both are at least $\frac12$, the third player gets $p_j p_k \ge \frac14$ from the action $1$. If both are at most $\frac12$, he gets $(1 - p_j)(1 - p_k) \ge \frac14$ from the action $2$.
3. Subgame perfect equilibria exist by @lem:rpgm-stage-nash, and in each of them all players get the same payoff. Take one, and a point $\omega$ of the device in period $0$. By part 2 some player $i$ has an action that gives him at least $\frac14$ against $\sigma_{-i}(\varnothing, \omega)$. After any first profile, the continuation is a subgame perfect equilibrium of the same game, so it gives at least $\beta$. So $i$ can get at least $(1 - \delta) \frac14 + \delta \beta$ by a one-shot deviation, and since $\sigma$ is an equilibrium, the common payoff given $\omega$ is at least this. Average over $\omega$ and take the infimum over $\sigma$: $\beta \ge (1 - \delta) \frac14 + \delta \beta$, so $\beta \ge \frac14$. Fudenberg and Maskin give this argument [@fudenberg1986, p. 543].
:::

::: solution exr:rpgm-self-generating-pd
1. Let $(x, y) \in L$, so $3 x + 2 y = 15$, $3 \le x \le \frac{13}{3}$ and $1 \le y \le 3$.

   If $y \le \frac94$, the value of $(D, C)$ with the promise $\gamma$ is $\frac14 (5, 0) + \frac34 \gamma = (x, y)$. The promise satisfies $3 \cdot \frac{4 x - 5}{3} + 2 \cdot \frac{4 y}{3} = \frac43 (3 x + 2 y) - 5 = 15$, and $\frac{4 y}{3} \in [\frac43, 3]$, so it lies on $L$. Player 1 plays his best stage action and gets $x \ge 3$; with $C$ he would get $\frac34 + \frac34 = \frac32$. Player 2 gets $y \ge 1$; with $D$ he would get $\frac14 + \frac34 = 1$.

   If $y > \frac94$, then $x < \frac72$, and the value of $(C, C)$ with the promise is $\frac14 (3, 3) + \frac34 \gamma = (x, y)$. Again $3 (\frac{4 x}{3} - 1) + 2 (\frac{4 y}{3} - 1) = 15$, with $\frac{4 y}{3} - 1 \in (2, 3]$, so the promise lies on $L$. A deviation to $D$ gives $\frac54 + \frac34 = 2$, less than $x$ and $y$.

   The same pairs, with the players exchanged, work on $L'$, and $(1, 1)$ is the value of $(D, D)$ with $\gamma \equiv (1, 1)$. All promises lie in $W$, so $W \subset B(W)$.
2. $W$ is bounded, so @thm:rpgm-self-generation gives $W \subset B(W) \subset \mathcal{E}(\frac34)$.
3. The convex hull of $W$ is $Q$, since $W$ contains the four corners of $Q$. So $v = \sum_k \lambda_k x_k$ with $x_k \in W$ and at most three terms, by @thm:cvxs-caratheodory. Take the device $\pi(k) = \lambda_k$. In period $0$ it draws $k$, and then the players follow a pure subgame perfect equilibrium with the payoff $x_k$ and ignore the later draws. Every continuation is a continuation of one of these equilibria, and in period $0$ the test is the test of that equilibrium at $\varnothing$. So by @prop:rpgm-one-shot the profile is subgame perfect, with the payoff $v$. With $E(\frac34) \subset Q$ from @exr:rpgm-limit-pd, the payoffs are exactly the points of $Q$.
:::

::: solution exr:rpgm-concave-u
1. The strategy does not depend on $k$, so the beliefs of player 2 stay at $p$, and in each period the expected payment given the history is at least $u(p)$. If $u$ is concave, then $\operatorname{cav} u = u$, and @thm:rpgm-cav-u gives $v_n(p) \le u(p) + (C/\sqrt{n}) \sum_k \sqrt{p^k (1 - p^k)}$. No strategy guarantees more than $v_n(p)$.
2. In $\Gamma_1(p)$ player 1 chooses a row for each state. The plan "top in state 1, bottom in state 2" gives $p$ against the left column and $1 - p$ against the right one, and no other plan gives more against either column. Against the column mix $y$ on the left, the best plan gives $y p + (1 - y)(1 - p)$, which is least, $\min(p, 1 - p)$, at $y = 0$ or $y = 1$. So $v_1(p) = \min(p, 1 - p)$.
3. In period $1$ player 2 plays the left column if $p \le \frac12$ and the right one otherwise, and pays $\min(p, 1 - p)$. After it he knows $k$ and plays the right column in state 1 and the left one in state 2, and pays $0$. So the average is $\min(p, 1 - p)/n$. Since $u(p) = \min(p, 1 - p) \max(p, 1 - p)$ and $\max(p, 1 - p) \ge \frac12$, this is less than $u(p)$, for $0 < p < 1$, exactly when $n \ge 3$, or $n = 2$ and $p \ne \frac12$.
:::

::: solution exr:rpgm-order-root-n
1. $D(p) = \begin{pmatrix} a & -b \\ -a & b \end{pmatrix}$ with $a = 2 + p$ and $b = 2 - p$. The two rows are opposite, so each column mix gives $z$ and $-z$ for some $z$, and the column mix with $z = 0$ holds player 1 to $0$. The row mix $(\frac12, \frac12)$ gives $0$ against both columns. So $u(p) = 0$.
2. Given the history, let $q = q_t$. Against the left column the expected payment is $q \cdot 6 \varepsilon - (1 - q) \cdot 4 \varepsilon = \varepsilon (10 q - 4)$, and against the right one it is $-q \cdot 2 \varepsilon + (1 - q) \cdot 4 \varepsilon = \varepsilon (4 - 6 q)$. Both are at least $\varepsilon (1 - 10 \lvert q - \frac12 \rvert)$, and so is every mix of them.
3. After the top row, Bayes' rule gives $q_{t + 1} - q_t = 2 \varepsilon q_t (1 - q_t)/(\frac12 + \varepsilon (2 q_t - 1))$, and the denominator is at least $\frac12 - \varepsilon$; the bottom row is the same with $-\varepsilon$. So $\lvert q_{t + 1} - q_t \rvert \le \frac{\varepsilon/2}{1/2 - \varepsilon} = \varepsilon/(1 - 2 \varepsilon)$. The beliefs form a martingale, so by @eq:mconv-orthogonal $\mathbb{E} (q_t - \frac12)^2$ is the sum of the squared increments, at most $(t - 1) \varepsilon^2/(1 - 2 \varepsilon)^2$. Then use $\mathbb{E} \lvert X \rvert \le (\mathbb{E} X^2)^{1/2}$ and $t \le n$.
4. With $\varepsilon = 1/(20 \sqrt{n})$ we get $10 \sqrt{n} \, \varepsilon = \frac12$ and $1 - 2 \varepsilon \ge \frac{9}{10}$. So each expected payment is at least $\varepsilon (1 - \frac59) = \frac{4}{9} \varepsilon = 1/(45 \sqrt{n})$, whatever player 2 does. The theorem gives $v_n(\frac12) \le 3/\sqrt{n}$. Zamir reports the sharper bounds $p (1 - p)/\sqrt{n} \le v_n(p) \le \sqrt{p (1 - p)}/\sqrt{n}$ for this game [@zamir1992, p. 140]. He also states that $\sqrt{n} \, v_n(p)$ converges, with a limit given by the normal distribution [@zamir1992, p. 141].
:::
