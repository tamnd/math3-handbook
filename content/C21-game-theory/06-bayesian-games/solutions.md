---
title: Solutions
---

## Check yourself

::: answer chk:bayg-opening
1. The bid $v/2 = 0.3$, with the expected payoff $(0.6 - 0.3) \cdot 0.6 = 0.18$.
2. She pays the other value $v_2$ when $v_2 < v$, so on average $\int_0^v t \, dt = v^2/2$.
3. No. The bid $b \le \frac12$ now wins with the probability $(2b)^2$, and $(v - b) \cdot 4b^2$ has its maximum at $b = 2v/3$.
:::

::: answer chk:bayg-games
1. Yes. Against $T$ the type $x$ still prefers $L$ and the type $y$ prefers $R$, so $r = \frac34 > \frac13$, and $T$ is still the best reply of player $1$.
2. The agent form has three players: player $1$ and the two types of player $2$. In the ex ante form player $1$ has $2$ pure strategies and player $2$ has $2^2 = 4$.
3. $\bar q_2 = \frac12(\frac{11}{6} + \frac56) = \frac43$, so firm $1$ gets $\frac43 (4 - \frac43 - \frac43) = \frac{16}{9}$.
:::

::: answer chk:bayg-knowledge
1. $K_1(\{1, \dots, 6\}) = \{1, \dots, 6\}$, $K_2(\{7, 8\}) = \{7, 8\}$ and $K_1(\{7, 8\}) = \varnothing$.
2. Yes: $\mathcal{M}(8) = \{7, 8, 9\}$ lies in the event. The event $\{7, 8\}$ is not common knowledge at $8$, since $\mathcal{M}(8) \not\subseteq \{7, 8\}$; indeed player $1$ does not know it.
3. Both posteriors are $0$ on $\mathcal{M}(7) = \{7, 8, 9\}$, so they are common knowledge and equal, as the theorem says: $\mathbb{P}(E \mid \{7, 8, 9\}) = 0$.
:::

::: answer chk:bayg-second-price
1. Bidder $2$, with the bid $0.7$, wins and pays $0.5$.
2. She wins with the probability $v$ and pays on average $v^2/2$, so she gets $v \cdot v - v^2/2 = v^2/2$.
3. Against $c \in (0.6, 0.8)$ she wins and pays more than her value, and against $c = 0.8$ she ties and loses in expectation; the bid $0.6$ gets $0$ in these cases. For all other $c$ the two bids give the same payoff.
:::

::: answer chk:bayg-first-price
1. $\beta(0.9) = \frac23 \cdot 0.9 = 0.6$.
2. $G(\frac12) = F(\frac12) = \frac12(\frac12 + \frac14) = \frac38$.
3. The bid $v$ gives the payoff $0$, while a bid $\beta(w)$ with $0 < w < v$ wins with the probability $G(w) > 0$ and gives a positive payoff. So the best bid is not $v$; in the formula, $\beta(v)$ is the mean of $Y_i$ below $v$.
:::

::: answer chk:bayg-purification
1. $c_1 = \frac{6}{17}$, $c_2 = \frac{10}{17}$, $p = \frac{11}{17}$ and $q = \frac{7}{17}$.
2. $H$, since $0.9 > c_1 = \frac{780}{1601} \approx 0.487$.
3. Then $\varphi \circ \psi$ is nonincreasing, so $p - \varphi(\psi(p))$ is strictly increasing and has at most one zero. If both were nondecreasing, the composition would be nondecreasing and could meet the diagonal several times, as the best responses of a coordination game do.
:::

::: answer chk:bayg-global-games
1. $(I, I)$, since $0.7^2 = 0.49 > 0.09 = 0.3^2$.
2. The other player invests when $x_j > \frac12$, and $x_j$ has the law $N(0.6, 0.02)$ given $x$. So the probability is $1 - \Phi\bigl(\frac{0.5 - 0.6}{0.1\sqrt2}\bigr) = \Phi(1/\sqrt2) \approx 0.760$.
3. The strategies in $S^m$ need not be threshold strategies, so the gain against them is not given by $h$. Part 4 of the lemma bounds the gain against every strategy that invests above $k$ by the gain against the threshold $k$.
:::

::: answer chk:bayg-signaling
1. The type $1$ gets $1 - 0 = 1$, and the type $2$ gets $2 - \frac34 = \frac54$.
2. No. The type $1$ would get $\frac32 - \frac34 = \frac34$, but at $e = 0$ she gets at least $1$.
3. $w = 1 + \frac14 = \frac54$, by @eq:bayg-spence-wage.
:::

::: answer chk:bayg-next
1. The existence result, @prop:bayg-existence. The chapter found equilibria with infinitely many types by hand in the auctions of @sec:bayg-second-price and @sec:bayg-first-price, in the game with shocks of @sec:bayg-purification and in the global game of @sec:bayg-global-games.
2. The common prior.
:::

## Exercises

::: solution exr:bayg-two-types-exercise
Each type of player $2$ has a strictly dominant action, so by @prop:bayg-interim every type with positive probability plays it: $t_1$ plays $L$ and $t_2$ plays $R$. Let $0 < p < 1$. Then player $2$ plays $L$ with the total probability $p$, and player $1$ gets $2p$ from $T$ and $1 - p$ from $B$. So the equilibria are ($T$; $L$, $R$) for $p > \frac13$, ($B$; $L$, $R$) for $p < \frac13$, and ($\alpha T + (1 - \alpha) B$; $L$, $R$) for every $\alpha \in [0, 1]$ when $p = \frac13$. If $p = 0$, the type $t_1$ has probability $0$ and may play anything, and player $1$ plays $B$. If $p = 1$, the type $t_2$ may play anything, and player $1$ plays $T$.
:::

::: solution exr:bayg-knowledge-six
The chain $1, 2, 3, 4, 5, 6$ alternates the cells $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 5\}$, $\{5, 6\}$, so the meet has the single class $\Omega$. Next, $K_1(E) = E$ and $K_2(E) = \{1, 2, 3\}$, so $K(E) = \{1, 2, 3\}$. Then $K_1(\{1, 2, 3\}) = \{1, 2\}$ and $K_2(\{1, 2, 3\}) = \{1, 2, 3\}$, so $K^2(E) = \{1, 2\}$. Then $K_1(\{1, 2\}) = \{1, 2\}$ and $K_2(\{1, 2\}) = \{1\}$, so $K^3(E) = \{1\}$. Finally $K_1(\{1\}) = \varnothing$, so $K^4(E) = \varnothing$. At the state $1$ three levels hold: both know $E$, both know that both know it, and both know that. The fourth level fails, and $E$ is not common knowledge at $1$, since $\mathcal{M}(1) = \Omega \not\subseteq E$.
:::

::: solution exr:bayg-second-price-three
Here $G(t) = t^2$. The value $v$ wins with the probability $v^2$ and pays on average $\int_0^v t \cdot 2t \, dt = \frac23 v^3$ by @eq:bayg-second-price-payment, so she gets $v^3 - \frac23 v^3 = \frac13 v^3$. The revenue is $3 \int_0^1 \frac23 v^3 \, dv = \frac12$, which is $(n - 1)/(n + 1)$ for $n = 3$.
:::

::: solution exr:bayg-first-price-four
By @ex:bayg-first-price-uniform, $\beta(v) = \frac34 v$, so the value $0.6$ bids $0.45$. The value $v$ wins with the probability $v^3$, so she pays on average $\frac34 v \cdot v^3 = \frac34 v^4$. The revenue is $4 \int_0^1 \frac34 v^4 \, dv = \frac35$. In the second-price auction she pays on average $\int_0^v t \cdot 3t^2 \, dt = \frac34 v^4$, the same, as part 3 of @thm:bayg-first-price says.
:::

::: solution exr:bayg-purified-symmetric
With $\theta_1$ uniform on $[-1, 1]$, $\mathbb{P}(\theta_1 > x) = \operatorname{cl}((1 - x)/2)$. As in the proof of @prop:bayg-purified-pennies, in every equilibrium $p = \varphi(q)$ and $q = \psi(p)$ with
$$ \varphi(q) = \operatorname{cl}\Bigl(\frac12 - \frac{1 - 2q}{\varepsilon}\Bigr), \qquad \psi(p) = \operatorname{cl}\Bigl(\frac12 - \frac{2p - 1}{\varepsilon}\Bigr) , $$
and the strategies are threshold strategies up to types of probability $0$. Again $\varphi$ is nondecreasing and $\psi$ nonincreasing, so there is at most one solution. And $p = q = \frac12$ is one: $\varphi(\frac12) = \psi(\frac12) = \frac12$. The thresholds are $0$ for both players.
:::

::: solution exr:bayg-muddy-children
A state is $\omega \in \{0, 1\}^3$, with $\omega_i = 1$ when child $i$ has mud. Child $i$ sees the others, so her cell at $\omega$ is $\{\omega, \omega^i\}$, where $\omega^i$ differs from $\omega$ only in the coordinate $i$. Let $|\omega|$ be the number of children with mud. The father's statement removes the state $000$.

We prove by induction on $r \ge 1$: at the start of round $r$ the remaining states are those with $|\omega| \ge r$. This holds for $r = 1$. In round $r$, at a remaining state $\omega$, a child $i$ with $\omega_i = 1$ knows her forehead exactly when $\omega^i$ is not remaining, that is $|\omega| - 1 < r$, so exactly when $|\omega| = r$. A child with $\omega_i = 0$ never knows, since $\omega^i$ has $|\omega| + 1 \ge r$ children with mud and remains. So at the states with $|\omega| > r$ all children answer "no", and at the states with $|\omega| = r$ the children with mud answer "yes". If the true state has $|\omega| = k > r$, the public answers are all "no", and they remove the states with $|\omega| = r$, which proves the step. In the true state with $|\omega| = k$, the rounds $1, \dots, k - 1$ therefore bring only "no", and in round $k$ the children with mud answer "yes".

Without the statement of the father, the state $000$ stays. Then in round $1$ at every state each child's cell has two states, one with each value of her own coordinate, so all answer "no" at every state. Such answers remove nothing, and the same happens in every round: nobody ever knows. The father tells the children nothing that each does not see when $k \ge 2$, but he makes it common knowledge.
:::

::: solution exr:bayg-no-common-prior
(a) Each partition has the single cell $\Omega$, so the meet is $\Omega$, and the posteriors $\frac13$ and $\frac23$ are constant and hence common knowledge. Let player $1$ receive $1$ from player $2$ if $\omega = b$ and pay $1$ if $\omega = a$. Player $1$ expects $\frac23 - \frac13 = \frac13$, and player $2$ expects $\frac23 - \frac13 = \frac13$ as well. Both accept, and this is common knowledge. The assumption that fails is the common prior: the two players use different laws on $\Omega$.

(b) Write $p_{jk} = p(x_j, y_k)$. The beliefs of player $1$ give $p_{11} = p_{12}$ and $p_{21} = p_{22}$. The type $y_1$ gives $p_{11} = p_{21}$, and the type $y_2$ gives $p_{12} / (p_{12} + p_{22}) = \frac13$, so $p_{22} = 2 p_{12}$. Then $p_{12} = p_{11} = p_{21} = p_{22} = 2 p_{12}$, so $p_{12} = 0$ and all four numbers vanish, which is impossible.
:::

::: solution exr:bayg-all-pay
Let the other bidder bid $v_2^2/2$. A bid $b = w^2/2$ with $w \in [0, 1]$ wins with the probability $w$, since ties have probability $0$, and the bid is paid in any case. So the value $v$ gets $v w - w^2/2$, which has its maximum at $w = v$. A bid $b > \frac12$ wins for sure and gives $v - b < v - \frac12$, the payoff of $w = 1$. So $v^2/2$ is a best bid. The value $v$ pays $v^2/2 = \int_0^v t \, dt$, the same mean payment as in the other two auctions, and the revenue is $2 \int_0^1 \frac{v^2}{2} \, dv = \frac13$.
:::

::: solution exr:bayg-first-price-reserve
The function $\beta$ has $\beta(r) = r$ and $\beta'(v) = (v^2 - r^2)/(2v^2) > 0$ for $v > r$, so it increases from $r$ to $(1 + r^2)/2$. Let the other bidder follow the strategy, and let $v \ge r$. A bid $\beta(w)$ with $w \in [r, 1]$ beats the other bidder exactly when her value is below $w$: if it is below $r$ she does not bid, and if it lies in $[r, w)$ she bids less. So the bid wins with the probability $w$ and gives
$$ \bigl(v - \beta(w)\bigr) w = v w - \frac{w^2 + r^2}{2} , $$
a concave function of $w$ with its maximum at $w = v$, where it equals $(v^2 - r^2)/2 \ge 0$. Bids above $\beta(1)$ are worse than $\beta(1)$, and bids below $r$ or no bid give $0$. So $\beta(v)$ is best for $v \ge r$. For $v < r$ every accepted bid is at least $r > v$, so a win gives a loss, and not bidding is best.

The mean payment of one bidder is $\int_r^1 \beta(v) \, v \, dv = \int_r^1 \frac{v^2 + r^2}{2} \, dv = \frac12 \bigl(\frac{1 - r^3}{3} + r^2 (1 - r)\bigr)$. Twice this is $\frac13 + r^2 - \frac43 r^3$. Its derivative $2r - 4r^2$ vanishes in $(0, 1)$ only at $r = \frac12$, where the second derivative $2 - 8r$ is negative. So $r = \frac12$ is best, with the revenue $\frac13 + \frac14 - \frac16 = \frac{5}{12} > \frac13$.
:::

::: solution exr:bayg-cournot-linear
By part 1 of @prop:sgam-cournot with $b = 1$, the type $c$ of firm $2$ answers $q_1$ with $q_2(c) = (a - c - q_1)/2$, so $\bar q_2 = (a - \bar c - q_1)/2$. Firm $1$ maximizes $q_1 (a - c_1 - q_1 - \bar q_2)$, so $q_1 = (a - c_1 - \bar q_2)/2$. Substituting, $4 q_1 = 2a - 2c_1 - a + \bar c + q_1$, so $q_1 = (a - 2c_1 + \bar c)/3$, and then
$$ q_2(c) = \frac{a - c}{2} - \frac{a - 2c_1 + \bar c}{6} = \frac{2a + 2c_1 - 3c - \bar c}{6} . $$
With complete information and the cost $c$ of firm $2$, the same computation with $\bar c$ replaced by $c$ gives $q_1 = (a - 2c_1 + c)/3$, which is linear in $c$; its mean over $c_L$ and $c_H$ is $(a - 2c_1 + \bar c)/3$. For $a = 6$, $c_1 = 2$, $c_L = 1$, $c_H = 3$ and $\bar c = 2$ we get $q_1 = \frac43$, $q_2(1) = \frac{11}{6}$ and $q_2(3) = \frac56$.
:::

::: solution exr:bayg-global-cost
The gain of investing at $x$ against a strategy $s_j$ is $x - c \, \mathbb{P}(s_j(x_j) = N \mid x)$, and against the threshold $k$ it is $h_c(x, k) = x - c \, \Phi((k - x)/(\sigma\sqrt2))$. The proof of @lem:bayg-global-gain goes through with $c\Phi$ in place of $\Phi$. So $h_c$ is increasing in $x$ and decreasing in $k$, and the zero $b_c(k)$ lies in $(0, c)$ and increases with $k$. The bounds of part 4 hold, and $h_c(k, k) = k - c/2$, so $k = c/2$ is the only fixed point of $b_c$. The gain lies between $x - c$ and $x$, so the first round removes $N$ above $c$ and $I$ below $0$. With $\bar k_1 = c$ and $\underline k_1 = 0$, the proof of @thm:bayg-global-games shows that the two sequences converge to $c/2$ and that exactly the strategies with $I$ above $c/2$ and $N$ below it survive. At $(I, I)$ a deviation costs $\theta$, and at $(N, N)$ it costs $c - \theta$; so $(I, I)$ is risk dominant when $\theta^2 > (c - \theta)^2$, that is $\theta > c/2$.
:::

::: solution exr:bayg-global-compute
The program finds the counts $14$, $20$, $66$, $123$ and $571$ for $\sigma = 1$, $0.5$, $0.1$, $0.05$ and $0.01$. The slopes $b'(\frac12) = a/(1 + a)$ are about $0.2200$, $0.3607$, $0.7383$, $0.8494$ and $0.9658$, and the estimates $\ln(2 \cdot 10^{-9}) / \ln b'(\frac12)$ are about $13.2$, $19.6$, $66.0$, $122.8$ and $575.0$. The estimate assumes that the distance to $\frac12$ shrinks by the factor $b'(\frac12)$ at every step from the start; far from $\frac12$ the map $b$ has other slopes, which explains the small differences. The count grows roughly like $1/\sigma$, since $-\ln b'(\frac12) \approx 1/a = 2\sigma\sqrt\pi$ for small $\sigma$.
:::

::: solution exr:bayg-second-price-other
Bidder $1$ wins at the price $0$ and gets $v_1$, the most any bid can give her. Bidder $j \ge 2$ with the value $v_j$ loses with every bid below $1$ and gets $0$. A bid above $1$ wins at the price $1$ and gives $v_j - 1 \le 0$, and the bid $1$ ties and gives at most $0$. So no bidder gains by a change, and the seller gets the price $0$. For a value $v_j > 0$, the bid $0$ is weakly dominated by the bid $v_j$ (@prop:bayg-second-price): it is never better, and it is worse when the highest other bid lies in $(0, v_j)$. So the strategy "always bid $0$" is weakly dominated by bidding the value. The strategy of bidder $1$ is weakly dominated too, for the values $v_1 < 1$.
:::

::: solution exr:bayg-dialogue
Let $\Pi_1^t$ and $\Pi_2^t$ be the partitions after $t$ announcements. Each announcement refines the partition of the listener or leaves it, so the total number of cells does not decrease, and it grows at each change. It is at most $2|\Omega|$, so there are finitely many changes, and after the last one the partitions are fixed, $\Pi_1^*$ and $\Pi_2^*$. Let $q_1$ and $q_2$ be the posteriors computed with these partitions.

After the last change, player $1$ speaks again, and her announcement does not refine $\Pi_2^*$. So $q_1$ takes one value on each cell of $\Pi_2^*$; it also takes one value on each cell of $\Pi_1^*$, by its definition. A function that is constant on the cells of both partitions is constant along every chain, so it is constant on each class of the meet $\mathcal{M}^*$ of $\Pi_1^*$ and $\Pi_2^*$. In the same way $q_2$ is constant on each class of $\mathcal{M}^*$. So at every state $\omega$ both posteriors are common knowledge in the model $(\Omega, p, \Pi_1^*, \Pi_2^*)$, and @thm:bayg-aumann-agreement gives $q_1(\omega) = q_2(\omega) = \mathbb{P}(E \mid \mathcal{M}^*(\omega))$.
:::

::: solution exr:bayg-intuitive-pooling
In the pooling equilibrium with $e_p \in [0, \frac12]$ the type $1$ gets $\frac32 - e_p$ and the type $2$ gets $\frac32 - e_p/2$. Take $e \in (\frac12 + e_p, 1 + e_p)$; it is off the path, since $e > e_p$. With any belief the type $1$ gets at most $2 - e < \frac32 - e_p$, so $e$ is equilibrium-dominated for her. With the belief $\mu(e) = 1$ the type $2$ gets $2 - e/2 > \frac32 - e_p/2$, so $e$ is not equilibrium-dominated for her, and she gains from it when the receiver puts the probability $1$ on the type $2$. So the equilibrium fails the test.
:::

::: solution exr:bayg-email-game
In $G_b$ the action $A$ gives each player $0$ whatever the other does. So the question at each type is whether $B$ can be better, and $B$ pays $M$ only against $B$ in $G_b$ and $-L$ against $A$.

The type $T_2 = 0$ of player $2$ arises at $(0, 0)$, with the probability $1 - p$, and at $(1, 0)$, with the probability $p\varepsilon$. So she puts the probability $z_0 = (1 - p)/(1 - p + p\varepsilon) > \frac12$ on $G_a$, where player $1$ plays $A$. Then $A$ gives her $z_0 M > 0$, and $B$ gives at most $-z_0 L + (1 - z_0) M < 0$, since $z_0 > \frac12$ and $L > M$. So she plays $A$.

Now let $t \ge 1$. The type $T_1 = t$ of player $1$ knows that the game is $G_b$, and she arises at $(t, t - 1)$ and at $(t, t)$, with the probabilities $p\varepsilon(1 - \varepsilon)^{2t - 2}$ and $p\varepsilon(1 - \varepsilon)^{2t - 1}$. So she puts the probability $z = 1/(2 - \varepsilon) > \frac12$ on $T_2 = t - 1$. If the type $t - 1$ of player $2$ plays $A$, then $A$ gives player $1$ the payoff $0$, and $B$ gives at most $-zL + (1 - z)M < 0$; so she plays $A$. The type $T_2 = t$ of player $2$ arises at $(t, t)$ and $(t + 1, t)$, with the probabilities $p\varepsilon(1 - \varepsilon)^{2t - 1}$ and $p\varepsilon(1 - \varepsilon)^{2t}$, so she puts the same probability $z > \frac12$ on $T_1 = t$. If that type plays $A$, then in the same way she plays $A$.

By induction, the types $T_2 = 0$, $T_1 = 1$, $T_2 = 1$, $T_1 = 2$, and so on, all play $A$; the preferences are strict, so this holds for mixed strategies too. The surprise: after many messages each player knows that the game is $G_b$, knows that the other knows it, and so on to a high order, and $(B, B)$ would give both $M$. Yet they play $A$. High orders of mutual knowledge are not common knowledge, and a small doubt at each level spreads along the chain [@rubinstein1989, Proposition 1].
:::

::: solution exr:bayg-lean-averaging
The proof follows @lem:bayg-averaging. For each cell $j$, either $p(C_j) > 0$, and then the assumption gives $p(E \cap C_j) = q \, p(C_j)$; or $p(C_j) = 0$, and then $0 \le p(E \cap C_j) \le p(C_j) = 0$, so the equation holds again. Summing over the cells with `Finset.sum_fiberwise` gives $p(E) = q \, p(\Omega)$, and dividing by $p(\Omega) > 0$ ends the proof. Lean 4 with Mathlib accepts this file.
```lean
import Mathlib

open Finset

/-- If the event `E` has the conditional probability `q` in every cell of positive
weight, then it has the conditional probability `q` in the whole space. -/
theorem averaging {Ω ι : Type*} [Fintype Ω] [DecidableEq Ω] [Fintype ι] [DecidableEq ι]
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (cell : Ω → ι) (E : Finset Ω) (q : ℝ)
    (h : ∀ j, 0 < ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω →
      ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
        = q * ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω)
    (hM : 0 < ∑ ω, p ω) :
    (∑ ω ∈ E, p ω) / (∑ ω, p ω) = q := by
  have key : ∀ j, ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
      = q * ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω := by
    intro j
    rcases (sum_nonneg (fun ω _ => hp ω) :
        (0 : ℝ) ≤ ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω).lt_or_eq with hpos | hzero
    · exact h j hpos
    · rw [← hzero, mul_zero]
      apply le_antisymm
      · calc ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
            ≤ ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω :=
              sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun ω _ _ => hp ω)
          _ = 0 := hzero.symm
      · exact sum_nonneg (fun ω _ => hp ω)
  have hE : ∑ ω ∈ E, p ω = q * ∑ ω, p ω := by
    rw [← sum_fiberwise E cell p, ← sum_fiberwise univ cell p, mul_sum]
    refine sum_congr rfl (fun j _ => ?_)
    rw [← key j]
    congr 1
    ext ω
    simp [and_comm]
  rw [hE]
  field_simp
```
:::
