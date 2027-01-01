---
title: Solutions
---

## Check yourself

::: answer chk:exgm-opening
1. For every $q \ge \frac12$, since $\mathrm{In}$ then gives the entrant $1 - 2 q \le 0$. The incumbent gets $2$ for every $q$, since its node is not reached.
2. Now the incumbent fights after $\mathrm{In}$, since $3 > 1$, and the entrant stays out, since $0 > -1$. Backward induction gives $(\mathrm{Out}, F)$.
:::

::: answer chk:exgm-trees
1. $Z = \{ (\mathrm{Out}), (\mathrm{In}, F), (\mathrm{In}, A) \}$, $H_1 = \{ \varnothing \}$ and $H_2 = \{ (\mathrm{In}) \}$. Each player has $2$ pure strategies.
2. Player 1 speaks after $0$, $2$ and $4$ words, at $1 + 4 + 16 = 21$ histories, so she has $2^{21}$ pure strategies. Player 2 speaks at $2 + 8 + 32 = 42$ histories and has $2^{42}$.
:::

::: answer chk:exgm-backward
1. At $(R, d)$ player 1 takes $x$, with the value $(3, 1)$. At $(R)$ player 2 compares $3$ from $c$ with $1$ from $d$, and the value is $(1, 3)$. At $\varnothing$ player 1 compares $2$ from $L$ with $1$ from $R$, and the value is $(2, 1)$.
2. Yes. At move 6 player 2 now passes, since $1300 > 1280$. Then at each earlier move the mover compares a take with $2560$ or $1300$, which is more, and passes. Backward induction now passes at every move.
:::

::: answer chk:exgm-information
1. Player 1 has $4$ strategies and player 2 has $2$. With the rows $bb$, $bc$, $cb$, $cc$ (the move with $\mathsf{H}$ first) and the columns fold and call, the payoffs of player 1 are $(1, 0)$, $(0, \frac12)$, $(1, -\frac12)$ and $(0, 0)$.
2. The first: the set contains $\varnothing$ and its extension $(C)$. Then the second fails too, since both lie on the history $(C, C)$.
:::

::: answer chk:exgm-sequence-form
1. The sequences are $\varnothing$, $(\mathsf{H}, b)$, $(\mathsf{H}, c)$, $(\mathsf{L}, b)$, $(\mathsf{L}, c)$. The rows of $E$ are $(1, 0, 0, 0, 0)$, $(-1, 1, 1, 0, 0)$ and $(-1, 0, 0, 1, 1)$, and $e = (1, 0, 0)$.
2. $x = (1, 1, 0, \frac13, \frac23)$.
:::

::: answer chk:exgm-bargaining
1. $1 - x_1^* = (1 - \delta_1 \delta_2 - 1 + \delta_2)/(1 - \delta_1 \delta_2) = \delta_2 (1 - \delta_1)/(1 - \delta_1 \delta_2) = \delta_2 x_2^*$.
2. $x_1^* = 0.5 / 0.75 = \frac23$, so player 1 proposes $(\frac23, \frac13)$. In period $1$ player 2 would propose $(\frac13, \frac23)$.
:::

::: answer chk:exgm-perfect
1. Only $(\mathrm{In}, A)$. In a perfect equilibrium the incumbent gives $F$ probability $0$, by part 2 of @thm:exgm-perfect-exists, and against $A$ the entrant comes in. Conversely, $(\mathrm{In}, A)$ is a best response to each completely mixed profile near it.
2. None: $F$ gives $-1$, and $A$ gives $\mu \cdot 1 + (1 - \mu) \cdot 0 = \mu \ge 0$.
:::

::: answer chk:exgm-paradoxes
1. About $0.53 \cdot 205 \approx 109$ plays, or $39$ percent. McKelvey and Palfrey give $0.384$ [@mckelveypalfrey1992, Table IIA]; the difference comes from the rounding of $0.53$.
2. It moves after an entry in town 1, at one history, and after an entry in town 2, at three histories, one for each outcome in town 1. So it has $2^4 = 16$ pure strategies.
:::

::: answer chk:exgm-next
1. The one-shot deviation principle, @prop:exgm-one-shot. It proves @thm:exgm-rubinstein, and Chapter 7 uses it for repeated games.
2. Perfect recall.
:::

## Exercises

::: solution exr:exgm-strategic-form-two
Player 2 has the strategies $l l'$, $l r'$, $r l'$, $r r'$, the move after $U$ first. Against them, $U$ gives $(3, 1)$, $(3, 1)$, $(0, 0)$, $(0, 0)$, and $D$ gives $(1, 2)$, $(2, 1)$, $(1, 2)$, $(2, 1)$. The pure equilibria are $(U, l l')$, $(U, l r')$ and $(D, r l')$. In the last one, player 2 threatens $r$ after $U$. Backward induction gives $l$ after $U$, $l'$ after $D$, since $2 > 1$, and $U$, since $3 > 1$. The subgame perfect equilibrium is $(U, l l')$.
:::

::: solution exr:exgm-three-players
Player 1 moves at $1$ history, player 2 at $2$ and player 3 at $4$, so they have $2$, $4$ and $16$ pure strategies. Player 3 takes $d$ after $L l$ ($1 > 0$), $u$ after $L r$ ($1 > 0$), $u$ after $R l$ ($2 > 1$) and $d$ after $R r$ ($3 > 0$). Player 2 then takes $r$ after $L$ ($1 > 0$) and $l$ after $R$ ($3 > 1$). Player 1 compares $2$ from $L$ with $0$ from $R$ and takes $L$. The play is $L r u$ with the payoffs $(2, 1, 1)$. No mover is ever indifferent, so this is the only subgame perfect equilibrium.
:::

::: solution exr:exgm-count-depth-four
Player 1 moves at $1$ history of length $0$ and $4$ of length $2$, so she has $2^5 = 32$ pure strategies. Player 2 moves at $2$ histories of length $1$ and $8$ of length $3$, so he has $2^{10} = 1024$. With the strategy of player 2 fixed, player 1 chooses one of $2$ moves at the root and one of $2$ moves at the one history of length $2$ that follows. So she can reach $4$ of the $16$ terminal histories. Each of them comes from $2^3 = 8$ of her strategies.
:::

::: solution exr:exgm-ultimatum-cents
In a subgame perfect equilibrium player 2 accepts each offer $y \ge 1$, since $y > 0$. At $y = 0$ both answers give her $0$. If she accepts $0$, player 1 offers $0$ and keeps $100$. If she rejects $0$, the offer $0$ gives player 1 nothing and the offer $1$ gives her $99$, the most, so she offers $1$. So there are exactly two: offer $0$ and accept every offer; offer $1$, accept every $y \ge 1$ and reject $0$.
:::

::: solution exr:exgm-depth-three-nash
With the rows $L x$, $L y$, $R x$, $R y$ and the columns $a c$, $a d$, $b c$, $b d$, the strategic form is
$$ \begin{array}{c|cccc} & a c & a d & b c & b d \\ \hline L x & (2, 1) & (2, 1) & (0, 0) & (0, 0) \\ L y & (2, 1) & (2, 1) & (0, 0) & (0, 0) \\ R x & (1, 3) & (3, 1) & (1, 3) & (3, 1) \\ R y & (1, 3) & (0, 2) & (1, 3) & (0, 2) \end{array} $$
Checking the sixteen cells gives four pure equilibria: $(L x, a c)$, $(L y, a c)$, $(R x, b c)$ and $(R y, b c)$. For instance, at $(L x, a d)$ player 1 gains by $R x$, and at $(R x, a d)$ player 2 gains by $a c$. Only $(L x, a c)$ is subgame perfect. In $(L y, a c)$ player 1 would not play $y$ at $(R, d)$, since $3 > 0$. In $(R x, b c)$ player 2 would not play $b$ after $L$, since $1 > 0$. In $(R y, b c)$ both moves are wrong.
:::

::: solution exr:exgm-nim
Call a position a loss if the player who moves there loses against good play. With two equal heaps $(a, a)$, the second player copies: if the first takes $k$ from one heap, she takes $k$ from the other. This keeps the heaps equal, so she takes the last object, and $(a, a)$ is a loss. From $(1, 2, 3)$, every move leads to a position from which the mover can reach two equal heaps: $(0, 2, 3) \to (0, 2, 2)$, $(1, 1, 3) \to (1, 1, 0)$, $(1, 0, 3) \to (1, 0, 1)$, $(1, 2, 2) \to (0, 2, 2)$, $(1, 2, 1) \to (1, 0, 1)$ and $(1, 2, 0) \to (1, 1, 0)$. So the second player answers each first move in this way and then copies, and she wins. This is backward induction (@thm:exgm-zermelo) in a finite game of win and loss. The volume D11 studies such games in depth.
:::

::: solution exr:exgm-forgetful
A behavior strategy plays $L$ with some probability $a$ and $l$ with some probability $b$, independently. It reaches $(L, l)$ with the probability $a b$ and $(R, r)$ with the probability $(1 - a)(1 - b)$. To match the mixed strategy we need $a b = \frac12$ and $(1 - a)(1 - b) = \frac12$. Then $1 - a - b + a b = \frac12$ gives $a + b = 1$, and $a b \le \frac14 (a + b)^2 = \frac14 < \frac12$, a contradiction. Perfect recall fails: the histories $(L)$ and $(R)$ have the experiences $((I_0, L))$ and $((I_0, R))$, where $I_0$ is the first information set.
:::

::: solution exr:exgm-driver
1. The plan visits the first junction with the probability $1$ and the second with the probability $p$, so $\alpha = 1/(1 + p)$.
2. At the first junction, continuing with $q$ at both junctions gives $4 q (1 - q) + q^2 = 4 q - 3 q^2$. At the second it gives $q + 4 (1 - q) = 4 - 3 q$. With $\alpha = \frac35$ the expected payoff is $\frac35 (4 q - 3 q^2) + \frac25 (4 - 3 q) = (8 + 6 q - 9 q^2)/5$. Its derivative $(6 - 18 q)/5$ is $0$ at $q = \frac13$.
3. The payoff is $\alpha (4 q - 3 q^2) + (1 - \alpha)(4 - 3 q)$, with the derivative $\alpha (4 - 6 q) - 3 (1 - \alpha)$. It is $0$ at $q = (7 \alpha - 3)/(6 \alpha)$. With $q = p$ and $\alpha = 1/(1 + p)$ this reads $7 - 3 (1 + p) = 6 p$, so $p = \frac49$, and she exits with the probability $\frac59$.
4. Now the payoff is $\alpha q \bigl( 4 (1 - p) + p \bigr) + (1 - \alpha)\bigl( q + 4 (1 - q) \bigr)$, linear in $q$ with the slope $\alpha (4 - 3 p) - 3 (1 - \alpha)$. For $\alpha = 1/(1 + p)$ the slope is $(4 - 6 p)/(1 + p)$, which is $0$ at $p = \frac23$. So at $p = \frac23$ every $q$ is best, also $q = \frac23$, and the plan survives this test.
:::

::: solution exr:exgm-finite-horizon
We prove a claim by induction on $T$, with $x(0) = 0$. In every subgame perfect equilibrium of a game with $T$ periods left, the proposer of the first period gets $x(T)$. The responder accepts an offer exactly when it gives her at least $\delta x(T - 1)$. For $T = 1$ this is the ultimatum game: the responder accepts every share $y > 0$, and as in @ex:exgm-ultimatum she must also accept $0$, since otherwise the proposer has no best offer. So $x(1) = 1$. For $T > 1$, a rejection leads to a game with $T - 1$ periods, where by induction the responder gets $x(T - 1)$, worth $\delta x(T - 1)$ now. So she accepts every share above $\delta x(T - 1)$ and rejects every share below it, and as before she accepts it exactly. The proposer offers exactly this share, since a larger one gives her less and a smaller one gives her at most $\delta (1 - x(T - 1))$, the outcome after a rejection, and $\delta (1 - x(T - 1)) < 1 - \delta x(T - 1)$ since $\delta < 1$. So $x(T) = 1 - \delta x(T - 1)$. The formula holds for $T = 1$, and
$$ 1 - \delta \cdot \frac{1 - (-\delta)^{T - 1}}{1 + \delta} = \frac{1 + \delta - \delta - (-\delta)^T}{1 + \delta} = \frac{1 - (-\delta)^T}{1 + \delta} . $$
As $T \to \infty$, $(-\delta)^T \to 0$ and $x(T) \to 1/(1 + \delta)$, the share $x_1^*$ of @eq:exgm-rubinstein-shares for $\delta_1 = \delta_2 = \delta$.
:::

::: solution exr:exgm-breakdown
An agreement on $(x_1, x_2)$ in period $t$ comes only if the talks did not break down after the $t$ rejections before it, which has the probability $(1 - q)^t$. So for each pure profile the expected payoff of player $i$ is $(1 - q)^t x_i$ if the profile leads to an agreement in period $t$ after no breakdown, and $0$ if it never leads to an agreement. These are the payoffs of Rubinstein's game with $\delta_1 = \delta_2 = 1 - q$. The histories after which a player moves are the same in both games, and a breakdown ends the game. A subgame that starts with the chance move after a rejection adds no condition. Its expected payoffs are $1 - q$ times those of the subgame after the talks go on, and a change of strategy changes only the play in that subgame. So the two games have the same strategies, the same expected payoffs in each subgame, and the same subgame perfect equilibria. By @thm:exgm-rubinstein player 1 gets $x_1^* = (1 - \delta)/(1 - \delta^2) = 1/(1 + \delta) = 1/(2 - q)$.
:::

::: solution exr:exgm-kuhn-compute
`Solve` prints the value $-\frac{1}{18}$ and the behavior strategies of @ex:exgm-kuhn-poker. Player 1 always checks first; after a check and a bet she folds with J, calls with the probability $\frac13$ with Q, and calls with K. Player 2 bets after a check with the probability $\frac13$ with J, never with Q and always with K. After a bet he folds with J, calls with the probability $\frac13$ with Q, and calls with K. The strategic form is a $64 \times 64$ matrix, and its value is again $-\frac{1}{18}$. `BestResponse` against the strategy of player 1 gives $-\frac{1}{18}$ as the least payoff that player 2 can force. Against the strategy of player 2 it gives $-\frac{1}{18}$ as the most that player 1 can get. The test `TestKuhnPoker` of the package does these checks in exact rational arithmetic.
:::

::: solution exr:exgm-never-stop
Every history where she moves is a list of $t$ moves "continue". Let $s$ stop at every time. At such a history, $s$ stops at once and gives $0$. A change at only this history continues once and then stops, and gives $0$ too. So no single change helps. But $s$ is not a best response in the subgame at this history: the strategy "never stop" gives $1$. So $s$ is not subgame perfect. The game is not continuous at infinity: the play that stops at time $T$ and the play that never stops agree on their first $T$ moves, and their payoffs differ by $1$. So $w(T) = 1$ for every $T$.
:::

::: solution exr:exgm-undominated
At $(B, L, l)$ player 1 gets $0$, and $T$ gives her $0$ too, so she cannot gain; the other players get $0$ always. Players 2 and 3 have constant payoffs, so none of their strategies is weakly dominated. A mixed strategy of player 1 that plays $T$ with the probability $\lambda > 0$ gives $-\lambda < 0$ against $(R, r)$, so it does not weakly dominate $B$. A mixed strategy that plays $T$ with the probability $\lambda < 1$ gives $\lambda < 1$ against $(L, r)$, where $T$ gives $1$, so it does not weakly dominate $T$ either.

Let $\sigma^k \to (B, L, l)$ be completely mixed, and let $a = \sigma^k_2(R)$ and $b = \sigma^k_3(r)$. Then $a, b \in (0, 1)$, and against $\sigma^k_{-1}$ the strategy $T$ gives
$$ (1 - a) b + a (1 - b) - a b = a + b - 3 a b . $$
For large $k$ we have $b < \frac13$, and then $a + b - 3 a b = a (1 - 3 b) + b > 0$. So $T$ is better than $B$, and $B$ is not a best response to $\sigma^k_{-1}$. Hence $(B, L, l)$ is not perfect.
:::

::: solution exr:exgm-signal
For the incumbent, $F$ gives $-\mu + (1 - \mu) = 1 - 2 \mu$ and $A$ gives $\mu$, so $F$ is best exactly when $\mu \le \frac13$. For the entrant, $\mathrm{In}_1$ gives $2 - 3 \varphi$, $\mathrm{In}_2$ gives $1 - 2 \varphi$ and $\mathrm{Out}$ gives $0$. Since $(2 - 3 \varphi) - (1 - 2 \varphi) = 1 - \varphi$, the move $\mathrm{In}_2$ is worse than $\mathrm{In}_1$ if $\varphi < 1$, and worse than $\mathrm{Out}$ if $\varphi = 1$. So no sequential equilibrium uses $\mathrm{In}_2$.

If the entrant comes in with positive probability, it uses only $\mathrm{In}_1$, so consistency gives $\mu = 1$, the incumbent plays $A$, and then $\mathrm{In}_1$ gives $2 > 0$. This is the equilibrium $(\mathrm{In}_1, A)$ with $\mu = 1$.

If the entrant stays out, it needs $2 - 3 \varphi \le 0$, that is, $\varphi \ge \frac23$; then also $1 - 2 \varphi < 0$. The incumbent's information set is not reached, and every $\mu \in [0, 1]$ is consistent. For this, let the entrant play $\mathrm{In}_1$ with the probability $\mu / k$ and $\mathrm{In}_2$ with $(1 - \mu)/k$ if $0 < \mu < 1$, and use $1 / k^2$ and $1 / k$ (or the reverse) for $\mu = 0$ (or $\mu = 1$). Sequential rationality asks $\mu \le \frac13$ if $\varphi = 1$, and $\mu = \frac13$ if $\frac23 \le \varphi < 1$. So the sequential equilibria are: $(\mathrm{In}_1, A)$ with $\mu = 1$; $(\mathrm{Out}, F)$ with any $\mu \le \frac13$; and $\mathrm{Out}$ with $\varphi \in [\frac23, 1)$ and $\mu = \frac13$.
:::

::: solution exr:exgm-agent-signal
The agent form has two agents, the entrant and the incumbent. Let $\sigma^k$ be completely mixed, let the entrant play $\mathrm{In}_1$ and $\mathrm{In}_2$ with the probabilities $e_1^k$ and $e_2^k$, and let $\varphi^k \in (0, 1)$ be the probability of $F$. Against $\varphi^k < 1$, $\mathrm{In}_2$ is worse than $\mathrm{In}_1$ by $1 - \varphi^k > 0$, so a perfect equilibrium gives $\mathrm{In}_2$ probability $0$. The incumbent's payoff is $2 (1 - e_1^k - e_2^k) + e_1^k (-1) + e_2^k$ for $F$ and $2 (1 - e_1^k - e_2^k) + e_1^k$ for $A$. So $F$ is a best response exactly when $e_2^k \ge 2 e_1^k$, that is, when $\mu^k = e_1^k / (e_1^k + e_2^k) \le \frac13$, and $A$ exactly when $\mu^k \ge \frac13$.

If the entrant plays $\mathrm{In}_1$ with positive probability in the limit, then $\mu^k \to 1$, the incumbent plays $A$, and the entrant plays $\mathrm{In}_1$. The trembles $e_1^k = 1 - 2 / k$, $e_2^k = 1 / k$, $\varphi^k = 1 / k$ for $k \ge 3$ show that $(\mathrm{In}_1, A)$ is perfect, with the limit belief $1$. If the entrant plays $\mathrm{Out}$, it needs $2 - 3 \varphi^k \le 0$ for all $k$, so $\varphi = \lim \varphi^k \ge \frac23$. If $\varphi = 1$, the incumbent needs $\mu^k \le \frac13$, and the trembles $e_1^k = \mu / k$, $e_2^k = (1 - \mu)/k$ (with $1 / k^2$ and $1 / k$ for $\mu = 0$) and $\varphi^k = 1 - 1 / k$ for $k \ge 3$ give each limit belief $\mu \le \frac13$. If $\frac23 \le \varphi < 1$, the incumbent needs $\mu^k = \frac13$, and $e_1^k = 1 / (3 k)$, $e_2^k = 2 / (3 k)$, $\varphi^k = \varphi$ work. These are exactly the sequential equilibria of @exr:exgm-signal, with the same beliefs.
:::

::: solution exr:exgm-lean-zermelo
The relation `CanWin p t` has three cases. First, `p` wins at a leaf that names `p`. Second, at a node of `p`, one child where `p` can win is enough. Third, at a node of the other player, `p` must be able to win at every child. The value `GTree.value` is backward induction: the mover wins if some child has her as its value. Induction on the tree shows that the value can force a win, and induction on `CanWin` shows that two players who can both force a win in one tree are equal.

Lean 4 with Mathlib accepts this file.

```lean
import Mathlib

/-- Finite trees of win and loss for the two players `true` and `false`. A leaf names the winner;
a node names the player who moves and has finitely many children. -/
inductive GTree where
  | leaf (winner : Bool) : GTree
  | node (mover : Bool) (n : ℕ) (kids : Fin n → GTree) : GTree

/-- `CanWin p t`: player `p` has a strategy in `t` that wins against every play of the other. -/
inductive CanWin (p : Bool) : GTree → Prop where
  | leaf : CanWin p (GTree.leaf p)
  | mine {m : Bool} {n : ℕ} {kids : Fin n → GTree} (hm : m = p) (i : Fin n)
      (h : CanWin p (kids i)) : CanWin p (GTree.node m n kids)
  | theirs {m : Bool} {n : ℕ} {kids : Fin n → GTree} (hm : m ≠ p)
      (h : ∀ i, CanWin p (kids i)) : CanWin p (GTree.node m n kids)

/-- The backward induction value: the mover wins if some child has the value `mover`. -/
def GTree.value : GTree → Bool
  | leaf w => w
  | node m _ kids => if ∃ i, (kids i).value = m then m else !m

theorem CanWin.unique {p : Bool} {t : GTree} (hp : CanWin p t) :
    ∀ q, CanWin q t → p = q := by
  induction hp with
  | leaf => intro q hq; cases hq; rfl
  | mine hm i h ih =>
    intro q hq
    cases hq with
    | mine hm' j h' => exact hm.symm.trans hm'
    | theirs hm' h' => exact ih q (h' i)
  | theirs hm h ih =>
    intro q hq
    cases hq with
    | mine hm' j h' => exact ih j q h'
    | theirs hm' h' =>
      revert hm hm'
      cases p <;> cases q <;> simp

theorem canWin_value (t : GTree) : CanWin t.value t := by
  induction t with
  | leaf w => exact CanWin.leaf
  | node m n kids ih =>
    show CanWin (if ∃ i, (kids i).value = m then m else !m) (GTree.node m n kids)
    split_ifs with h
    · obtain ⟨i, hi⟩ := h
      exact CanWin.mine rfl i (hi ▸ ih i)
    · refine CanWin.theirs (by cases m <;> decide) fun i => ?_
      have e : (kids i).value = !m := by
        have hne : (kids i).value ≠ m := fun e => h ⟨i, e⟩
        cases hv : (kids i).value <;> cases m <;> simp_all
      rw [← e]
      exact ih i

/-- Zermelo's theorem for trees of win and loss: exactly one player can force a win. -/
theorem zermelo (t : GTree) :
    (CanWin true t ∨ CanWin false t) ∧ ¬ (CanWin true t ∧ CanWin false t) := by
  refine ⟨?_, fun ⟨a, b⟩ => absurd (a.unique false b) (by decide)⟩
  have h := canWin_value t
  cases hv : t.value
  · exact Or.inr (hv ▸ h)
  · exact Or.inl (hv ▸ h)
```
:::
