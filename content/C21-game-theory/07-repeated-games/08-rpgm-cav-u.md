---
title: Incomplete information on one side
---

In the games so far, both players know the stage game. Now let one player know more. Two players play a zero-sum matrix game many times, and only player 1 knows which matrix it is. Each action that player 1 takes can tell player 2 something about the matrix. If player 1 uses his knowledge, he may give it away; if he hides it, he cannot use it. We find exactly how much his knowledge is worth in a long game. The answer is a concave function, and its proof uses martingales.

## The game

::: definition def:rpgm-incomplete (Repeated game with incomplete information on one side) {lean="none: no Lean tie is planned"}
Let $K$, $I$ and $J$ be finite sets, let $G^k \in \mathbb{R}^{I \times J}$ be a matrix for each $k \in K$, and let $p \in \Delta(K)$. The repeated game with **incomplete information on one side** $\Gamma_n(p)$ is played as follows.

- Chance chooses $k \in K$ with the law $p$. Player 1 is told $k$, and player 2 is not.
- In each period $t = 1, \dots, n$ the players choose $i_t \in I$ and $j_t \in J$ at the same time. Then both see $(i_t, j_t)$. Nobody sees the payoffs.
- Player 2 pays player 1 the amount $\frac1n \sum_{t = 1}^n G^k_{i_t j_t}$.
:::

A history of length $t$ is $h = (i_1, j_1, \dots, i_t, j_t)$. A behavior strategy of player 1 is a family $\sigma = (\sigma^k)_{k \in K}$ of maps from histories to $\Delta(I)$, and one of player 2 is a map $\tau$ from histories to $\Delta(J)$. The game is a finite extensive game (@def:exgm-extensive-game) in which both players have perfect recall. The minimax theorem (@thm:zsum-minimax), applied to its finite strategic form, gives a value $v_n(p)$. By Kuhn's theorem (@thm:exgm-kuhn) the mixed strategies and the behavior strategies give the same payoffs, so
$$ v_n(p) = \max_\sigma \min_\tau \gamma_n(\sigma, \tau) = \min_\tau \max_\sigma \gamma_n(\sigma, \tau) , $$
where $\gamma_n$ is the expected payment and $\sigma$ and $\tau$ run over the behavior strategies.

A strategy $\sigma$ is **nonrevealing** if $\sigma^k(h)$ does not depend on $k$, for all $k$ with $p^k > 0$. Then the actions of player 1 tell player 2 nothing. If player 1 uses a nonrevealing strategy, he in effect plays the *average game*
$$ D(p) = \sum_{k \in K} p^k G^k \in \mathbb{R}^{I \times J} $$
in each period. Let $u(p) = \mathrm{val}(D(p))$ be its value. Player 1 can get $u(p)$ in each period by playing an optimal strategy $x(p)$ of $D(p)$ in every period, whatever happened before, so $v_n(p) \ge u(p)$.

Let $C = \max_{k, i, j} \lvert G^k_{ij} \rvert$. Each entry of $D(p) - D(q)$ is $\sum_k (p^k - q^k) G^k_{ij}$, so it is at most $C \lVert p - q \rVert_1$ in absolute value. By @prop:zsum-value-lipschitz,
$$ \lvert u(p) - u(q) \rvert \le C \lVert p - q \rVert_1 . $$ {#eq:rpgm-u-lipschitz}

## Concavification

::: definition def:rpgm-cav (Concavification) {lean="none: no Lean tie is planned"}
Let $f \colon \Delta(K) \to \mathbb{R}$ be bounded. A *splitting* of $p$ is a finite family of points $p_1, \dots, p_L \in \Delta(K)$ with weights $\lambda \in \Delta(\{ 1, \dots, L \})$ such that $\sum_l \lambda_l p_l = p$. The **concavification** of $f$ is
$$ \operatorname{cav} f(p) = \sup \Bigl\{ \sum_{l} \lambda_l f(p_l) : (p_l, \lambda_l)_l \text{ is a splitting of } p \Bigr\} . $$
:::

::: lemma lem:rpgm-cav (Concavification is the least concave majorant) {lean="none: no Lean tie is planned"}
Let $f \colon \Delta(K) \to \mathbb{R}$ be bounded. Then $\operatorname{cav} f$ is [[concave-function|concave]], $\operatorname{cav} f \ge f$, and $\operatorname{cav} f \le g$ for every concave function $g \ge f$. A concave function $g$ on $\Delta(K)$ satisfies $\mathbb{E} \, g(P) \le g(\mathbb{E} P)$ for each random point $P$ of $\Delta(K)$ with finitely many values.
:::

::: proof
The plan is to prove the inequality for random points first, and then to combine splittings. The inequality is the statement $g(\sum_l \lambda_l p_l) \ge \sum_l \lambda_l g(p_l)$ for finite families. For two points it is the definition of concavity. If it holds for $L - 1$ points and $\lambda_L < 1$, write $\sum_{l \le L} \lambda_l p_l = (1 - \lambda_L) q + \lambda_L p_L$ with $q = \sum_{l < L} \lambda_l p_l / (1 - \lambda_L)$, and use the case of two points and then the case of $L - 1$ points.

The trivial splitting with $L = 1$ gives $\operatorname{cav} f \ge f$. The sums in the definition lie below $\sup f$, so $\operatorname{cav} f$ is finite. If $g \ge f$ is concave and $(p_l, \lambda_l)$ is a splitting of $p$, then $\sum_l \lambda_l f(p_l) \le \sum_l \lambda_l g(p_l) \le g(p)$, so $\operatorname{cav} f(p) \le g(p)$. For concavity, let $p = \theta p' + (1 - \theta) p''$ with $\theta \in [0, 1]$, and let $\varepsilon > 0$. Choose splittings of $p'$ and of $p''$ whose sums exceed $\operatorname{cav} f(p') - \varepsilon$ and $\operatorname{cav} f(p'') - \varepsilon$. The points of both, with their weights multiplied by $\theta$ and by $1 - \theta$, form a splitting of $p$. So $\operatorname{cav} f(p) \ge \theta \operatorname{cav} f(p') + (1 - \theta) \operatorname{cav} f(p'') - \varepsilon$ for every $\varepsilon > 0$.
:::

## The theorem of Aumann and Maschler

::: theorem thm:rpgm-cav-u (The cav u theorem) {lean="none: no Lean tie is planned"}
For each $n \ge 1$ and each $p \in \Delta(K)$,
$$ \operatorname{cav} u(p) \le v_n(p) \le \operatorname{cav} u(p) + \frac{C}{\sqrt{n}} \sum_{k \in K} \sqrt{p^k (1 - p^k)} . $$ {#eq:rpgm-cav-u}
In particular $v_n \to \operatorname{cav} u$ uniformly on $\Delta(K)$ as $n \to \infty$.
:::

The plan of the proof is this.

- For the lower bound, player 1 splits $p$ by a private lottery that depends on $k$, and then plays a nonrevealing strategy. Player 2 then believes $p_l$ with the probability $\lambda_l$.
- For the upper bound, player 2 follows the beliefs $p_t$ about $k$ and plays optimally in $D(p_t)$. Player 1 gains over $u(p_t)$ only as much as he moves the beliefs.
- The beliefs form a martingale. Its moves have the total expected size $O(\sqrt{n})$, and $\mathbb{E} \, u(p_t) \le \operatorname{cav} u(p)$.

::: proof
*The lower bound.* Let $(p_l, \lambda_l)_{l \le L}$ be a splitting of $p$ with all $\lambda_l > 0$. For $k$ with $p^k > 0$ put $\mu^k(l) = \lambda_l p_l^k / p^k$. These numbers are at least $0$, and their sum over $l$ is $p^k / p^k = 1$. Let player 1, when told $k$, draw $l$ with the law $\mu^k$, and then play $x(p_l)$ in every period, independently. Chance and player 1 then choose the pair $(k, l)$ with the probability $p^k \mu^k(l) = \lambda_l p_l^k$. So $l$ has the law $\lambda$, and given $l$, the state $k$ has the law $p_l$.

Let player 2 use any behavior strategy $\tau$. Given $l$, the actions of both players are made from the private draws of the players, and these do not depend on $k$. So, given $l$ and a history $h$ of length $t - 1$, the state $k$ still has the law $p_l$, and $i_t$ and $j_t$ are drawn independently with the laws $x(p_l)$ and $\tau(h)$. The expected payment of period $t$ given $(l, h)$ is
$$ \sum_k p_l^k \, x(p_l)^{\mathsf T} G^k \tau(h) = x(p_l)^{\mathsf T} D(p_l) \, \tau(h) \ge u(p_l) . $$
Average over $h$ and $l$: the payment is at least $\sum_l \lambda_l u(p_l)$ against every $\tau$. So $v_n(p) \ge \sum_l \lambda_l u(p_l)$, and the supremum over splittings gives $v_n(p) \ge \operatorname{cav} u(p)$.

*The beliefs.* Fix a behavior strategy $\sigma$ of player 1, and a behavior strategy $\tau$ of player 2. For a history $h$ of length $t - 1$ with positive probability, let $p_t(h) \in \Delta(K)$ be the conditional law of $k$ given $h$, and let $\bar\sigma(h) = \sum_k p_t^k(h) \, \sigma^k(h)$. So $p_1 = p$. The action $j_t$ does not depend on $k$ given $h$. If $i_t = i$, Bayes' rule gives
$$ p_{t + 1}^k = \frac{p_t^k \, \sigma^k(h)(i)}{\bar\sigma(h)(i)} , $$
for each $i$ with $\bar\sigma(h)(i) > 0$. Write $\Delta_t^k = p_{t + 1}^k - p_t^k$. Given $h$,
$$ \begin{aligned} \mathbb{E}[\Delta_t^k \mid h] &= \sum_i \bigl( p_t^k \sigma^k(h)(i) - \bar\sigma(h)(i) \, p_t^k \bigr) = 0 , \\ \mathbb{E} \bigl[ \lvert \Delta_t^k \rvert \bigm| h \bigr] &= p_t^k \, \bigl\lVert \sigma^k(h) - \bar\sigma(h) \bigr\rVert_1 . \end{aligned} $$ {#eq:rpgm-belief-moves}
So for each $k$ the beliefs $p_1^k, \dots, p_{n + 1}^k$ form a martingale (@def:mart-martingale) with respect to the histories. Each $p_t$ takes finitely many values. The first part of @eq:rpgm-belief-moves makes the moves orthogonal: for $s < t$, $\Delta_s^k$ is fixed by the history of length $t - 1$, so $\mathbb{E}[\Delta_s^k \Delta_t^k] = 0$. This is @eq:mconv-orthogonal in our finite setting, and it gives
$$ \sum_{t = 1}^n \mathbb{E} \bigl[ (\Delta_t^k)^2 \bigr] = \mathbb{E} \bigl[ (p_{n + 1}^k)^2 \bigr] - (p^k)^2 \le \mathbb{E} \bigl[ p_{n + 1}^k \bigr] - (p^k)^2 = p^k (1 - p^k) , $$
since $(p^k_{n + 1})^2 \le p^k_{n + 1}$ and $\mathbb{E} \, p_{n + 1}^k = p^k$.

*The upper bound.* Given $\sigma$, let $\tau$ play, after each history $h$ of length $t - 1$, an optimal strategy $y(p_t(h))$ of player 2 in $D(p_t(h))$. Given $h$, the expected payment of period $t$ is
$$ \begin{aligned} \sum_k p_t^k \, \sigma^k(h)^{\mathsf T} G^k y &= \bar\sigma(h)^{\mathsf T} D(p_t) \, y + \sum_k p_t^k \bigl( \sigma^k(h) - \bar\sigma(h) \bigr)^{\mathsf T} G^k y \\ &\le u(p_t) + C \sum_k p_t^k \bigl\lVert \sigma^k(h) - \bar\sigma(h) \bigr\rVert_1 , \end{aligned} $$
with $y = y(p_t)$, since $y$ holds the payoff in $D(p_t)$ to at most $u(p_t)$. By @eq:rpgm-belief-moves the last sum is $\mathbb{E}[\sum_k \lvert \Delta_t^k \rvert \mid h]$. Now $u \le \operatorname{cav} u$, and $\operatorname{cav} u$ is concave by @lem:rpgm-cav, so $\mathbb{E} \, u(p_t) \le \operatorname{cav} u(\mathbb{E} \, p_t) = \operatorname{cav} u(p)$. By the Cauchy-Schwarz inequality, used for the expectation and then for the sum over $t$,
$$ \sum_{t = 1}^n \mathbb{E} \lvert \Delta_t^k \rvert \le \sum_{t = 1}^n \sqrt{\mathbb{E} \bigl[ (\Delta_t^k)^2 \bigr]} \le \sqrt{n} \, \sqrt{p^k (1 - p^k)} . $$
Add over $t$ and divide by $n$: $\gamma_n(\sigma, \tau) \le \operatorname{cav} u(p) + \frac{C}{\sqrt n} \sum_k \sqrt{p^k (1 - p^k)}$. Since $v_n(p) = \max_\sigma \min_\tau \gamma_n(\sigma, \tau)$, this bounds $v_n(p)$.

The sum $\sum_k \sqrt{p^k (1 - p^k)}$ is at most $\lvert K \rvert / 2$, so the convergence is uniform.
:::

Player 1 thus reveals his information in a simple way, if at all: at the start he splits the belief of player 2, and after that he reveals nothing. In the limit his knowledge is worth $\operatorname{cav} u(p) - u(p)$ per period. Zamir states @eq:rpgm-cav-u as his Proposition 3.15 and the limit as Theorem 3.16, which he credits to Aumann and Maschler (1967) [@zamir1992, pp. 124 and 125]. He calls the construction of the lower bound the splitting procedure [@zamir1992, p. 118]. Renault states the same theorem with a uniform value, and dates it 1966 [@renault2015].

## Three examples

Let $K = \{ 1, 2 \}$, and write $p$ for $p^1$. The three games come from Zamir, who treats them in his introduction and again after the theorem [@zamir1992, pp. 111, 112, 129 and 130].

::: example ex:rpgm-cav-examples (Hide, reveal, and reveal in part)
*Hide.* Let $G^1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ and $G^2 = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Then $D(p)$ is the diagonal matrix with the entries $p$ and $1 - p$, and $u(p) = p(1 - p)$. This is concave, so $\operatorname{cav} u = u$, and $v_n(p) \to p(1 - p)$. In one period, player 1 plays the top row in state 1 and the bottom row in state 2, and he gets $v_1(p) = \min(p, 1 - p) > p(1 - p)$ for $0 < p < 1$. In a long game this use of the information would give it away, and it is worth nothing in the limit. Zamir reports that here $v_n(p) - p(1 - p)$ is $O((\ln n)/n)$ [@zamir1992, p. 129].

*Reveal.* Let $G^1 = \begin{pmatrix} -1 & 0 \\ 0 & 0 \end{pmatrix}$ and $G^2 = \begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$. Then $u(p) = -p(1 - p)$, which is convex, and $\operatorname{cav} u = 0$. Player 1 gets $0$ in every period by playing the bottom row in state 1 and the top row in state 2. This reveals $k$ at once, but player 2 cannot use it. No payment is positive, so $v_n = 0$ for every $n$.

*Reveal in part.* Let
$$ G^1 = \begin{pmatrix} 4 & 0 & 2 \\ 4 & 0 & -2 \end{pmatrix} , \qquad G^2 = \begin{pmatrix} 0 & 4 & -2 \\ 0 & 4 & 2 \end{pmatrix} . $$
The first two columns of $D(p)$ are constant, with the entries $4p$ and $4 - 4p$. The third column has the entries $4p - 2$ and $2 - 4p$, and its payment is $\lvert 4p - 2 \rvert$ when player 1 chooses the better row. So $u(p) = \min(4p, 4 - 4p, \lvert 4p - 2 \rvert)$, and
$$ \operatorname{cav} u(p) = \min(4p, \, 1, \, 4 - 4p) . $$
At $p = \frac12$, $u = 0$ but $\operatorname{cav} u = 1$, from the splitting into $\frac14$ and $\frac34$ with the weights $\frac12$. In $D(\frac14)$ the bottom row guarantees $1$, and in $D(\frac34)$ the top row does. So by the proof, player 1 plays the top row forever with the probability $\frac34$ in state 1 and $\frac14$ in state 2, and the bottom row forever otherwise. After the first period, player 2 believes state 1 with the probability $\frac34$ or $\frac14$, and player 1 gets at least $1$ per period. The functions $u$ and $\operatorname{cav} u$ are drawn in @fig:rpgm-cav-u.
:::

::: figure fig:rpgm-cav-u {fig=c21-rpgm-cav-u width=0.6}
The game that reveals in part. The function $u$ has four pieces and vanishes at $p = 0, \frac12, 1$. Its concavification $\operatorname{cav} u$ is the dashed line, with the value $1$ on $[\frac14, \frac34]$. At $p = \frac12$ the optimal splitting sends the belief of player 2 to $\frac14$ or $\frac34$.
:::

::: check chk:rpgm-cav-u
1. In the game that hides, compute $u(\frac12)$, $v_1(\frac12)$ and the bound of @eq:rpgm-cav-u for $v_4(\frac12)$.
2. In the game that reveals in part, why does player 1 not reveal $k$ completely at $p = \frac12$?
:::
