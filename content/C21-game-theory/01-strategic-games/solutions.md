---
title: Solutions
---

## Check yourself

::: answer chk:sgam-opening
1. No. Against $D$ the row $C$ now gives $2$ and the row $D$ gives $1$, so $C$ is better there.
2. The four cells have the probabilities $pq$, $p(1 - q)$, $(1 - p) q$ and $(1 - p)(1 - q)$. So the payoff is $pq - p(1 - q) - (1 - p) q + (1 - p)(1 - q) = (2p - 1)(2q - 1)$.
3. The opera gives $2 \cdot \frac14 = \frac12$ and the match gives $1 \cdot \frac34 = \frac34$. So the match gives more.
:::

::: answer chk:sgam-games
1. The column player gets $3$ at $(C, C)$, $5$ at $(C, D)$, $0$ at $(D, C)$ and $1$ at $(D, D)$. So $u_2 = 3pq + 5p(1 - q) + (1 - p)(1 - q) = -pq + 4p - q + 1$.
2. It has $2 \cdot 3 \cdot 4 = 24$ pure profiles. The set of mixed profiles is $\Delta_2 \times \Delta_3 \times \Delta_4$, of the dimension $1 + 2 + 3 = 6$.
3. Against $y = (\frac13, \frac23)$ the row $O$ gives $2 \cdot \frac13 = \frac23$ and the row $F$ gives $1 \cdot \frac23 = \frac23$. By part 2 of @prop:sgam-multilinear, every $x = (p, 1 - p)$ gives $\frac23$, so each $x$ is a best answer.
:::

::: answer chk:sgam-dominance
1. The mixture gives $(4p, 4 - 4p)$. It beats $(1, 1)$ if and only if $4p > 1$ and $4 - 4p > 1$, that is $\frac14 < p < \frac34$.
2. No row goes first: $T$ is the only best row against $L$, $B$ against $C$ and $M$ against $R$, so no row is a never-best response. The first strategy to go is the column $R$, which $L$ strictly dominates.
3. Yes. In the game of the weak order the row $B$ is weakly dominated by $M$, but $B$ is a best response to the belief that puts all weight on $R$.
:::

::: answer chk:sgam-nash
1. The pure equilibria are $(1, 1)$ and $(2, 2)$. By @prop:sgam-two-by-two-odd with $e_1 = 1$, $f_1 = -1$, $e_2 = 1$ and $f_2 = -1$, the only other equilibrium is $x = y = (\frac12, \frac12)$.
2. By @eq:sgam-support they are equal, and they are the largest entry of $A y$.
3. No. The row player gains by a change to $D$: $5 > 3$.
:::

::: answer chk:sgam-two-by-two
1. $e_1 = 6 - 7 = -1$, $f_1 = 2 - 0 = 2$, $e_2 = 6 - 7 = -1$ and $f_2 = 2 - 0 = 2$. Then $e_1 f_1 < 0$, $e_2 f_2 < 0$ and $e_1 e_2 > 0$, so the game has three equilibria.
2. Let $p$ and $q$ be the probabilities of $C$. Each player takes $D$ against everything, so each graph is one edge of the square: $p = 0$ for the row player and $q = 0$ for the column player. They meet only at $(0, 0)$, the profile $(D, D)$.
3. Take $A = \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ and $B = A$. Then $e_1 = 0$, the column $1$ strictly dominates the column $2$, and the row player is indifferent against everything. Every $(p, 1)$ is an equilibrium.
:::

::: answer chk:sgam-potential
1. Take $\Phi(O, O) = 2$, $\Phi(O, F) = 1$, $\Phi(F, O) = 0$ and $\Phi(F, F) = 2$. For the row player the changes from $O$ to $F$ give $0 - 2 = -2$ against $O$ and $1 - 0 = 1$ against $F$, and $\Phi$ changes by $0 - 2$ and $2 - 1$. For the column player the changes from $O$ to $F$ give $-1$ against $O$ and $2$ against $F$, and $\Phi$ changes by $1 - 2$ and $2 - 0$.
2. The loads are $n_a = 2$ and $n_b = n_c = n_d = 1$. So $P = (1 + 2) + 1 + 1 + 4 = 9$.
3. Yes. On $s \to A \to t$ each driver takes $21 + 45 = 66$ minutes, and a driver who moves to $s \to B \to t$ takes $45 + 1901/100 = 64.01$ minutes.
:::

::: answer chk:sgam-continuous
1. By @prop:sgam-cournot each firm produces $q^* = 9/4$, and the price is $(10 + 3)/4 = \frac{13}{4}$.
2. At $(5, 5)$ firm $2$ sells $\frac52$ and earns $3 \cdot \frac52 = 7.5$. At the price $4$ it sells $6$ and earns $2 \cdot 6 = 12$.
3. No. Each candidate gets $\frac12$. Candidate $1$ moves to $\frac12$ and gets $\frac58$; in the same way candidate $2$ gains by a move to $\frac12$.
:::

::: answer chk:sgam-interpretations
1. Only $B$ and $C$. By @prop:sgam-rationalizable the rationalizable strategies are the strategies of $X^\infty = \{ B \} \times \{ C \}$.
2. Take $Z_1 = \{ O \}$ and $Z_2 = \{ O \}$. Each $O$ is a best response to the belief that the other plays $O$.
3. Only $D$, for each player. $C$ is strictly dominated, so it is not in $X^\infty$.
:::

::: answer chk:sgam-next
1. @thm:sgam-never-best-response, and through it @thm:sgam-iterated-elimination, @prop:sgam-survive and @prop:sgam-rationalizable.
2. Nash's theorem, @thm:sgam-nash.
:::

## Exercises

::: solution exr:sgam-chicken
At $(S, G)$ the row player gets $2$, and a change to $G$ gives $0$; the column player gets $7$, and a change to $S$ gives $6$. So $(S, G)$ is an equilibrium, with the payoffs $(2, 7)$, and so is $(G, S)$, with $(7, 2)$. At $(S, S)$ a change to $G$ gives $7 > 6$, and at $(G, G)$ a change to $S$ gives $2 > 0$. As in the first check question of @sec:sgam-two-by-two, $e_1 = e_2 = -1$ and $f_1 = f_2 = 2$, so @prop:sgam-two-by-two-odd gives one more equilibrium, with $p^* = q^* = \frac23$ on $S$. There $S$ gives $6 \cdot \frac23 + 2 \cdot \frac13 = \frac{14}{3}$ and $G$ gives $7 \cdot \frac23 = \frac{14}{3}$, so the payoffs are $(\frac{14}{3}, \frac{14}{3})$.
:::

::: solution exr:sgam-majority
At $(0, 0, 0)$ each player gets $1$, and a player who changes to $1$ is the only player with her choice, so she gets $0$. So $(0, 0, 0)$ is an equilibrium, and so is $(1, 1, 1)$. Each of the other six profiles has two equal choices and one different choice. The player with the different choice gets $0$, and a change makes her agree with the majority, with the payoff $1$. So there are exactly two pure equilibria.
:::

::: solution exr:sgam-mixed-dominator
The mixture gives $(5p, 5 - 5p)$ against $L$ and $R$. It strictly dominates $M$ if and only if $5p > 2$ and $5 - 5p > 2$, that is $\frac25 < p < \frac35$.
:::

::: solution exr:sgam-pd-general
Against $C$ the row $D$ gives $\alpha > \beta$, and against $D$ it gives $\gamma > \delta$. So $D$ strictly dominates $C$ for the row player, and by symmetry for the column player. The elimination removes both $C$ in one step and leaves $X^\infty = \{ (D, D) \}$. By part 2 of @prop:sgam-survive, $(D, D)$ is the only equilibrium. There each player gets $\gamma$, and at $(C, C)$ each gets $\beta > \gamma$.
:::

::: solution exr:sgam-support-three
Each row of $A$ and each column of $A$ has the sum $1$. So $A y = \frac13 \mathbf 1$ and $A^{\mathsf T} x = \frac13 \mathbf 1$. Every row gives the row player $\frac13$, and every column gives the column player $-\frac13$. So every pure strategy is a best response, and by @prop:sgam-support $(x, y)$ is an equilibrium, with the payoff $x^{\mathsf T} A y = \frac13$ for the row player.

The best row against the columns $1$, $2$ and $3$ is $2$, $3$ and $1$, since the largest entries of the columns are $a_{21}$, $a_{32}$ and $a_{13}$. The column player minimizes $a_{ij}$, so the best column against the rows $1$, $2$ and $3$ is $2$, $3$ and $1$. A pure equilibrium $(i, j)$ needs $i$ best against $j$ and $j$ best against $i$. The best responses go around the cycle row $1$, column $2$, row $3$, column $1$, row $2$, column $3$, row $1$, so no pair $(i, j)$ has both properties.
:::

::: solution exr:sgam-weak-removes
At $(B, R)$ each player gets $0$, and a change of one player gives $0$ again. So $(B, R)$ is an equilibrium. The row $T$ gives $(1, 0)$ and $B$ gives $(0, 0)$, so $T$ weakly dominates $B$; in the same way $L$ weakly dominates $R$. Remove $B$, or $R$, or both. In each case at most one more step leaves only $T$ and $L$, since against the row $T$ the column $L$ gives $1 > 0$, and against the column $L$ the row $T$ gives $1 > 0$. So the removal of weakly dominated strategies ends at $(T, L)$, and the equilibrium $(B, R)$ is gone.
:::

::: solution exr:sgam-three-player-belief
Under the belief $\frac12 (U, L) + \frac12 (D, R)$ the strategy $M_1$ gives $\frac12 \cdot 8 = 4$, $M_2$ gives $\frac12 \cdot 4 + \frac12 \cdot 4 = 4$, $M_3$ gives $4$ and $M_4$ gives $3$. So $M_2$ is a best response, and by @thm:sgam-never-best-response it is not strictly dominated.

Now let player $1$ choose $U$ with probability $p$ and player $2$ choose $L$ with probability $q$, independently. Put $a = pq$ and $b = (1 - p)(1 - q)$. Then $M_1$ gives $8a$, $M_2$ gives $4a + 4b$, $M_3$ gives $8b$ and $M_4$ gives $3$. The payoff of $M_2$ is the mean of the payoffs of $M_1$ and $M_3$, so it is at most their maximum, with equality only if $a = b$. From $pq = 1 - p - q + pq$ we get $p + q = 1$, and then $a = p(1 - p) \le \frac14$. So $M_2$ gives $8a \le 2 < 3$, and $M_4$ does better. In every case $M_2$ is not a best response.
:::

::: solution exr:sgam-potential-decomposition
Let $\Phi$ be an exact potential. By @eq:sgam-potential, $u_i(t, s_{-i}) - \Phi(t, s_{-i}) = u_i(s) - \Phi(s)$ for every $t \in S_i$. So $u_i - \Phi$ does not depend on the strategy of player $i$, and $d_i(s_{-i}) = u_i(s) - \Phi(s)$ is well defined. Conversely, if $u_i = \Phi + d_i$, then in $u_i(t, s_{-i}) - u_i(s)$ the two terms $d_i(s_{-i})$ cancel, and @eq:sgam-potential follows.
:::

::: solution exr:sgam-braess-six
Without the new road each route has $3$ drivers. Each driver takes $30 + 53 = 83$ minutes. A driver who changes routes puts the load $4$ on both roads of the other route and takes $54 + 40 = 94$ minutes. So this is an equilibrium.

With the road $A \to B$ and two drivers on each route, the loads are $4$ on $s \to A$ and on $B \to t$, and $2$ on $A \to t$, $s \to B$ and $A \to B$. Each route takes $40 + 52 = 92$ or $40 + 12 + 40 = 92$ minutes. The changes give these times:

| From | To | Time |
| --- | --- | --- |
| $s A t$ | $s B t$ | $53 + 50 = 103$ |
| $s A t$ | $s A B t$ | $40 + 13 + 50 = 103$ |
| $s B t$ | $s A t$ | $50 + 53 = 103$ |
| $s B t$ | $s A B t$ | $50 + 13 + 40 = 103$ |
| $s A B t$ | $s A t$ | $40 + 53 = 93$ |
| $s A B t$ | $s B t$ | $53 + 40 = 93$ |

All exceed $92$, so this is an equilibrium. The new road makes each driver slower, from $83$ to $92$ minutes. The test `TestExercises` checks both equilibria with `BetterResponse`.
:::

::: solution exr:sgam-cournot-costs
The proof of part 1 of @prop:sgam-cournot works with $c_i$ in place of $c$. So a positive best response of firm $i$ satisfies $2 b q_i = a - c_i - b Q_{-i}$, that is $b q_i = a - c_i - b Q$. Sum over $i$: $b Q = n a - \sum_j c_j - n b Q$, so $b Q = (n a - \sum_j c_j)/(n + 1)$. Then
$$ b q_i = a - c_i - \frac{n a - \sum_j c_j}{n + 1} = \frac{a - (n + 1) c_i + \sum_j c_j}{n + 1} . $$
:::

::: solution exr:sgam-lp-elimination
The test `TestRandomElimination` does this for $30$ games with a fixed seed, and both checks pass. The first check is @thm:sgam-iterated-elimination: all maximal sequences end at the same set. The second check is part 1 of @prop:sgam-survive: each pure equilibrium has its strategies in $X^\infty$.
:::

::: solution exr:sgam-lean-potential
Take a maximizer $s$ of $\Phi$ on the finite set of profiles. For each $i$ and $t$, the potential at the changed profile is at most $\Phi(s)$, so by @eq:sgam-potential the payoff does not grow.

```lean
import Mathlib

theorem exists_pure_equilibrium {ι : Type*} [Fintype ι] [DecidableEq ι]
    {S : ι → Type*} [∀ i, Fintype (S i)] [∀ i, Nonempty (S i)]
    (u : ι → (∀ i, S i) → ℝ) (Φ : (∀ i, S i) → ℝ)
    (hΦ : ∀ i (s : ∀ i, S i) (t : S i),
      u i (Function.update s i t) - u i s = Φ (Function.update s i t) - Φ s) :
    ∃ s : ∀ i, S i, ∀ i (t : S i), u i (Function.update s i t) ≤ u i s := by
  obtain ⟨s, -, hs⟩ := Finset.exists_max_image Finset.univ Φ Finset.univ_nonempty
  refine ⟨s, fun i t => ?_⟩
  have h1 := hs (Function.update s i t) (Finset.mem_univ _)
  have h2 := hΦ i s t
  linarith
```
:::

::: solution exr:sgam-bertrand-costs
Write $\pi_1$ and $\pi_2$ for the profits. A price of $10$ gives the profit $0$, so in an equilibrium $\pi_1, \pi_2 \ge 0$. The function $f(p) = (p - 2)(10 - p)$ grows strictly on $[2, 6]$.

Integer prices. Let $p_1 < p_2$. Firm $2$ earns $0$. A price $p$ with $4 < p < 10$ and $p < p_1$, or $p = p_1$ with $4 < p_1 < 10$, gives it a positive profit; so $p_1 \le 4$. If $p_1 = 2$, firm $1$ earns $0$, and the price $3$ gives it a positive profit. So $p_1 \in \{ 3, 4 \}$. Firm $1$ must maximize $f$ over the integers below $p_2$, and $f$ grows on $[2, 6]$, so $p_2 = p_1 + 1$. The profile $(3, 4)$ gives $\pi_1 = 7$; the other prices give firm $1$ at most $f(4)/2 = 6$ (at $4$) or $0$ or less. Firm $2$ earns $0$ at $(3, 4)$, and it sells only at a price of at most $3 < 4$, with a loss. The profile $(4, 5)$ gives $\pi_1 = 12$; firm $1$ gets $f(3) = 7$ at $3$ and $f(5)/2 = 7.5$ at $5$. Firm $2$ sells only at a price at most $4$, with the profit at most $0$. So both profiles are equilibria. Let $p_1 = p_2 = p$. Firm $2$ needs $p \ge 4$. If $4 \le p \le 9$, firm $1$ gains by $p - 1$, since $f(p - 1) > f(p)/2$ for these $p$ (the values are $7 > 6$, $12 > 7.5$, $15 > 8$, $16 > 7.5$, $15 > 6$ and $12 > 3.5$). If $p = 10$, firm $1$ gains by the price $6$. Let $p_2 < p_1$. Then firm $2$ sells, so $p_2 \ge 4$, and firm $1$ gains by $p_2 - 1$, with $f(p_2 - 1) > 0$. So the pure equilibria are exactly $(3, 4)$ and $(4, 5)$.

Real prices. Let $p_1 < p_2$. As above, firm $2$ gains unless $p_1 \le 4$. If $p_1 < 2$, firm $1$ sells at a loss and gains by the price $10$. If $2 \le p_1 \le 4$, firm $1$ gains by a price $p$ with $p_1 < p < \min(p_2, 6)$, since $f$ grows strictly there. Let $p_1 = p_2 = p$. Firm $2$ needs $p \ge 4$. If $4 \le p < 10$, firm $1$ earns $f(p)/2$, and a price a little below $p$ gives almost $f(p) > f(p)/2$. If $p = 10$, firm $1$ gains by the price $6$. Let $p_2 < p_1$. Then $p_2 \ge 4$, and firm $1$ gains by a price in $(2, p_2)$. So there is no pure equilibrium. On the grid the firm with the lower cost can price one unit below its rival, but on the continuum no price below $p_2$ is the best one.
:::

::: solution exr:sgam-infinite-elimination
1. The strategy $k$ is strictly dominated by $k + 1$, since $1 - \frac{1}{k + 1} > 1 - \frac1k$, and $\omega$ is strictly dominated by $2$. An equilibrium of a game with one player is a strategy with the largest payoff. The supremum of the payoffs is $1$, and no strategy attains it.
2. Each strategy $k$ is strictly dominated in $G_S$, so one step may remove all of them. Then $\{ \omega \}$ is left. A game with a single strategy has no dominated strategy.
3. After $\omega$ goes, the set that is left after finitely many more steps contains all $k$ from some $K$ on. Each strategy $k$ in it is strictly dominated by the strategy $k + 1$ or by a larger one that is still there. So each step leaves a set with dominated strategies, and no maximal sequence of this kind exists.

The theorem assumes that the game is finite. Here $S$ is infinite. The two ways of removal end differently, and the second way does not end at all.
:::

::: solution exr:sgam-improvement-cycles
The payoffs are $(1, 0)$ at $(1, 1)$, $(2, 0)$ at $(1, 2)$, $(2, 0)$ at $(2, 1)$ and $(0, 1)$ at $(2, 2)$. The row player gains by the changes from $(1, 1)$ to $(2, 1)$ and from $(2, 2)$ to $(1, 2)$. The column player is indifferent against row $1$, and gains by the change from $(2, 1)$ to $(2, 2)$. There are no other strict gains. So each profile has at most one improving change, and every improvement path is a part of the chain $(1, 1) \to (2, 1) \to (2, 2) \to (1, 2)$. It has at most three steps. The profile $(1, 2)$ is the pure equilibrium.

Suppose that $\Phi$ is an exact potential. Along the closed path $(1, 1)$, $(2, 1)$, $(2, 2)$, $(1, 2)$, $(1, 1)$, each step is a change of one player. By @eq:sgam-potential the changes of $\Phi$ are the changes of the payoff of the player who moves: $2 - 1 = 1$, $1 - 0 = 1$, $2 - 0 = 2$ and $0 - 0 = 0$. They sum to $4$, but the changes of $\Phi$ around a closed path sum to $0$. So no exact potential exists.

Suppose that $P$ has the property of the same sign. The first three steps of the closed path are strict gains, so $P(1, 1) < P(2, 1) < P(2, 2) < P(1, 2)$. The last step changes the payoff of the column player by $0$, so $P(1, 1) = P(1, 2)$. This is a contradiction [@monderershapley1996].
:::

::: solution exr:sgam-full-support-belief
If $S_1 = \{ s_1 \}$, every belief works, for example the uniform belief. Otherwise let $T = S_1 \setminus \{ s_1 \}$ and $P_{t c} = u_1(t, c) - u_1(s_1, c)$, as in the proof of @thm:sgam-never-best-response. We need a $\mu$ with all $\mu(c) > 0$ and $P \mu \le 0$.

Look at the pair @eq:lpsx-dual-inequality with the matrix $P^{\mathsf T}$, the right side $0$ and the cost $-P \mathbf 1$:
$$ \text{minimize } \ - \langle P \mathbf 1, y \rangle \ \text{ s.t. } \ P^{\mathsf T} y \ge 0 , \ y \ge 0 \quad \text{and} \quad \text{maximize } \ 0 \ \text{ s.t. } \ P z \le -P \mathbf 1 , \ z \ge 0 . $$
The point $y = 0$ is feasible for the first problem, with the cost $0$. Let $y$ be feasible with the cost below $0$. Then $y \ne 0$, and $\sigma = y / \sum_t y_t$ is a mixed strategy on $T$ with $u_1(\sigma, c) - u_1(s_1, c) = (P^{\mathsf T} \sigma)_c \ge 0$ for all $c$ and $\sum_c (P^{\mathsf T} \sigma)_c > 0$. So $\sigma$ weakly dominates $s_1$, against the hypothesis. So the first problem has the optimal value $0$. By @thm:lpsx-duality the second problem has a feasible point $z \ge 0$, and $P (z + \mathbf 1) \le 0$. Put $\mu = (z + \mathbf 1) / \sum_c (z_c + 1)$. Then $\mu(c) > 0$ for each $c$, and $u_1(t, \mu) - u_1(s_1, \mu) = (P \mu)_t \le 0$ for each $t \in T$. So $s_1$ is a best response to $\mu$. This is [@osborne1994, Exercise 64.2].
:::
