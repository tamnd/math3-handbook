---
title: Existence without a fixed point
---

By @prop:creq-polytope, part 2, every Nash equilibrium gives a correlated equilibrium, so correlated equilibria exist. That proof needs Nash's theorem, and so Brouwer's fixed point theorem. But the correlated equilibria are the solutions of a finite system of linear inequalities, and such a system has a solution exactly when a dual system has none. Hart and Schmeidler used this in 1989 to prove that correlated equilibria exist with the minimax theorem alone [@hartmascolell2000, Section 4(i)]. The minimax theorem of Chapter 2 is a theorem about linear inequalities: C4 proves it from the duality of linear programs (@thm:lpsx-minimax), and Chapter 2 proves it by separation. This section gives the proof. It needs one fact about stochastic matrices.

## Stationary distributions

A [[stochastic-matrix|stochastic matrix]] is a square matrix $P$ with entries $P(a, b) \ge 0$ and row sums $\sum_b P(a, b) = 1$. It is the transition matrix of a Markov chain, and a probability vector $\pi$ with $\pi P = \pi$ is a [[stationary-distribution|stationary distribution]] of $P$ (@def:stationary-distribution). P1 proves that an irreducible chain on a finite set has exactly one (@thm:stationary-exists-unique). We need existence for every stochastic matrix, with no condition on the chain.

::: lemma lem:creq-stationary (Stationary distributions exist) {lean="none: Mathlib has no stationary distributions of stochastic matrices"}
Every stochastic $m \times m$ matrix $P$ has a stationary distribution: some $\pi \in \Delta_m$ has $\pi P = \pi$.
:::

::: proof
Write the vectors as rows. For $\rho \in \Delta_m$, the row $\rho P$ has the entries $\sum_a \rho(a) P(a, b) \ge 0$, with the sum $\sum_a \rho(a) \sum_b P(a, b) = 1$. So $P$ maps $\Delta_m$ into $\Delta_m$. Fix $\rho_0 \in \Delta_m$, and let
$$ \bar\rho_N = \frac1N \sum_{k = 0}^{N - 1} \rho_0 P^k \qquad (N \ge 1) . $$
Each $\rho_0 P^k$ lies in $\Delta_m$, which is convex, so $\bar\rho_N \in \Delta_m$. The sum telescopes:
$$ \bar\rho_N P - \bar\rho_N = \frac1N \bigl( \rho_0 P^N - \rho_0 \bigr) . $$
Both rows on the right lie in $\Delta_m$, so each entry of the bracket lies in $[-1, 1]$, and each entry of $\bar\rho_N P - \bar\rho_N$ has absolute value at most $\frac1N$. The simplex $\Delta_m$ is closed and bounded, so by @thm:bolzano-weierstrass-rn some subsequence $\bar\rho_{N_k}$ converges to a point $\pi$ of $\Delta_m$. The map $\rho \mapsto \rho P - \rho$ is linear, so it is continuous, and
$$ \pi P - \pi = \lim_{k \to \infty} \bigl( \bar\rho_{N_k} P - \bar\rho_{N_k} \bigr) = 0 . $$
:::

The lemma is also a case of Brouwer's theorem, since $\rho \mapsto \rho P$ maps $\Delta_m$ continuously into itself. The proof above avoids it, because the map is linear. For a stochastic $2 \times 2$ matrix with $P(1, 2) = \alpha$ and $P(2, 1) = \beta$ and $\alpha + \beta > 0$, the equation $\pi P = \pi$ gives $\pi(1) \alpha = \pi(2) \beta$, so $\pi = \frac{1}{\alpha + \beta} (\beta, \alpha)$.

## The theorem of Hart and Schmeidler

::: theorem thm:creq-hart-schmeidler (Hart and Schmeidler) {lean="none: Mathlib has no games in strategic form"}
Every finite game has a correlated equilibrium.
:::

The plan of the proof:

1. write the inequalities @eq:creq-ce as the columns of one matrix $M$, so that the correlated equilibria are the $\mu$ with $\mu^{\mathsf T} M \ge 0$;
2. for each mixed strategy $\lambda$ of the column player of the matrix game $M$, build one stochastic matrix $P_i$ for each player $i$, and take a stationary distribution $\pi_i$ of it;
3. show that the product $\mu = \pi_1 \otimes \dots \otimes \pi_n$ has $\mu^{\mathsf T} M \lambda = 0$;
4. apply the minimax theorem to $M$: a $\mu$ for each $\lambda$ gives one $\mu$ for all $\lambda$.

::: proof
Step 1. Let $K$ be the set of triples $(i, a, b)$ with $i \in N$, $a, b \in S_i$ and $a \ne b$. If $K$ is empty, each player has only one strategy, and the point mass at the only profile is a correlated equilibrium. Let $K$ be nonempty. Define the $S \times K$ matrix
$$ M\bigl(s, (i, a, b)\bigr) = \begin{cases} u_i(s) - u_i(b, s_{-i}) & \text{if } s_i = a , \\ 0 & \text{if } s_i \ne a . \end{cases} $$
For $\mu \in \Delta(S)$ the entry of $\mu^{\mathsf T} M$ at the column $(i, a, b)$ is $\sum_{s_{-i}} \mu(a, s_{-i}) (u_i(a, s_{-i}) - u_i(b, s_{-i}))$, the left side of @eq:creq-ce. For $b = a$ this left side is $0$. So $\mu$ is a correlated equilibrium if and only if $\mu^{\mathsf T} M \ge 0$. Read $M$ as a matrix game in which the row player chooses $\mu \in \Delta(S)$ and maximizes, and the column player chooses $\lambda \in \Delta(K)$ and minimizes.

Step 2. Fix $\lambda \in \Delta(K)$ and a player $i$. Define the $S_i \times S_i$ matrix
$$ P_i(a, b) = \lambda(i, a, b) \quad (b \ne a) , \qquad P_i(a, a) = 1 - \sum_{b \ne a} \lambda(i, a, b) . $$
Its entries off the diagonal are at least $0$. The entries of $\lambda$ are at least $0$ with the sum $1$, so $\sum_{b \ne a} \lambda(i, a, b) \le 1$ and $P_i(a, a) \ge 0$. Each row sums to $1$. So $P_i$ is a stochastic matrix, and by @lem:creq-stationary it has a stationary distribution $\pi_i \in \Delta(S_i)$. If $\lambda$ puts no weight on the triples of player $i$, then $P_i$ is the identity matrix, and every $\pi_i$ is stationary.

Step 3. Let $\mu(s) = \pi_1(s_1) \cdots \pi_n(s_n)$, and let $c_i(a) = u_i(a, \pi_{-i})$ be the payoff of the pure strategy $a$ of player $i$ against the product of the other $\pi_j$, as in @eq:sgam-mixed-payoff. As in the proof of @prop:creq-polytope, part 2, the entry of $\mu^{\mathsf T} M$ at the column $(i, a, b)$ is $\pi_i(a) (c_i(a) - c_i(b))$. So
$$ \mu^{\mathsf T} M \lambda = \sum_{i \in N} \sum_{a \ne b} \lambda(i, a, b) \, \pi_i(a) \bigl( c_i(a) - c_i(b) \bigr) = \sum_{i \in N} \sum_{a, b \in S_i} \pi_i(a) P_i(a, b) \bigl( c_i(a) - c_i(b) \bigr) . $$
The second equality holds since $P_i(a, b) = \lambda(i, a, b)$ for $b \ne a$, and the terms with $b = a$ are $0$. For each $i$, the rows of $P_i$ sum to $1$, and $\sum_a \pi_i(a) P_i(a, b) = \pi_i(b)$ by stationarity. So the inner double sum is
$$ \sum_a \pi_i(a) c_i(a) \sum_b P_i(a, b) - \sum_b c_i(b) \sum_a \pi_i(a) P_i(a, b) = \sum_a \pi_i(a) c_i(a) - \sum_b \pi_i(b) c_i(b) = 0 . $$
So $\mu^{\mathsf T} M \lambda = 0$.

Step 4. By step 3, for every $\lambda \in \Delta(K)$ some $\mu \in \Delta(S)$ has $\mu^{\mathsf T} M \lambda \ge 0$, so $\max_\mu \mu^{\mathsf T} M \lambda \ge 0$ for every $\lambda$. Thus the right side of @eq:zsum-minimax for the matrix $M$ is at least $0$. By the minimax theorem (@thm:zsum-minimax) the left side is equal to it, and some $\mu^*$ attains the maximum on the left. So $\min_\lambda \mu^{*\mathsf T} M \lambda \ge 0$. By @eq:zsum-pure-reply this minimum is the smallest entry of $\mu^{*\mathsf T} M$. So $\mu^{*\mathsf T} M \ge 0$, and by step 1, $\mu^*$ is a correlated equilibrium.
:::

The proof uses a fixed point, but only of linear maps, the stationary distributions of step 2, and their existence needs only compactness. Step 3 is the heart of the proof. A player who is told $a$ and who moves to $b$ with the probabilities $P_i(a, b)$ has, in the mean over the stationary $\pi_i$, the same distribution of strategies as before. So her mean payoff does not change, and the gains and losses of the moves add to $0$.

The auxiliary game of the proof has a meaning of its own [@hartmascolell2000, Section 4(i)]. The row player is a designer who chooses a device $\mu$. The column player chooses a player $i$, an instruction $a$ and a deviation $b$. The payoff to the column player is minus the gain of player $i$ from obedience, that is, the regret of player $i$ for not moving from $a$ to $b$. The correlated equilibria are the strategies of the designer that guarantee $0$. @sec:creq-swap-regret meets the same construction again: there a learner plays a stationary distribution of a stochastic matrix at each round.

::: example ex:creq-hart-schmeidler-chicken (The auxiliary game of chicken)
In chicken, $K$ has the four triples $(1, S, G)$, $(1, G, S)$, $(2, S, G)$ and $(2, G, S)$. With the rows $SS$, $SG$, $GS$, $GG$ and the columns in this order, the matrix of step 1 is
$$ M = \begin{pmatrix} -1 & 0 & -1 & 0 \\ 2 & 0 & 0 & 1 \\ 0 & 1 & 2 & 0 \\ 0 & -2 & 0 & -2 \end{pmatrix} . $$
For instance the entry at $(SG, (1, S, G))$ is $u_1(S, G) - u_1(G, G) = 2 - 0$, and the entry at $(SG, (2, G, S))$ is $u_2(S, G) - u_2(S, S) = 7 - 6$. The four columns of $\mu^{\mathsf T} M \ge 0$ are the four inequalities @eq:creq-chicken.

Take $\lambda$ uniform on $K$. Then $P_1 = P_2 = \begin{pmatrix} \frac34 & \frac14 \\ \frac14 & \frac34 \end{pmatrix}$, whose stationary distribution is $(\frac12, \frac12)$. So step 3 gives the product of two fair coins, $\mu = \frac14 (1, 1, 1, 1)$. Then $\mu^{\mathsf T} M = \frac14 (1, -1, 1, -1)$ and $\mu^{\mathsf T} M \lambda = 0$, as step 3 says. This $\mu$ is not a correlated equilibrium, since two entries of $\mu^{\mathsf T} M$ are negative: it answers this one $\lambda$ only. The minimax theorem supplies one $\mu$ that answers all $\lambda$ together.
:::

::: check chk:creq-existence
1. Find all stationary distributions of the stochastic matrix $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, and of $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
2. In @ex:creq-hart-schmeidler-chicken, let $\lambda$ put the weight $1$ on $(1, S, G)$. Which $\mu$ does step 3 give, and what is $\mu^{\mathsf T} M \lambda$?
3. Which step of the proof would fail if the column player could choose triples with $a = b$? Would the conclusion change?
:::
