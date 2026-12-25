---
title: The ergodic theorem in continuous time
---

P3 saw the stationary law of the M/M/1 queue as fractions of time in a long simulation, and it left the proof to this volume. The theorem below gives it for all positive recurrent chains, with the frequency of each kind of jump.

For a set $A$ of pairs $(x, y)$ with $x \ne y$ let $N_T(A)$ be the number of jumps up to $T$ that go from some $x$ to some $y$ with $(x, y) \in A$. Let $d_{TV}$ be the [[total-variation-distance|total variation distance]].

::: theorem thm:ctq-ergodic (Ergodic theorem in continuous time) {lean="none: the proof rests on the ergodic theorem for Markov chains, which is not in Lean yet"}
Let $Q$ be irreducible, and let the chain be positive recurrent with the stationary law $\pi$. Then for each initial law $\mu$ the following hold.

1. If $\sum_x \pi(x) |f(x)| < \infty$, then $\frac1T \int_0^T f(X_s) \, ds \to \sum_x \pi(x) f(x)$ almost surely as $T \to \infty$. In particular the fraction of time in $x$ tends to $\pi(x)$.
2. If $r(A) = \sum_{(x, y) \in A} \pi(x) q(x, y) < \infty$, then $N_T(A) / T \to r(A)$ almost surely.
3. $d_{TV}(\mu P_t, \pi) \to 0$ as $t \to \infty$. In particular $P_t(x, y) \to \pi(y)$ for all $x, y$.
:::

::: proof
Fix a state $z$, and let $H^0 < H^1 < H^2 < \cdots$ be the successive times at which the chain enters $z$, with $H^0 = 0$ if $X_0 = z$. The jump chain is irreducible and recurrent, so it reaches $z$ almost surely (@prop:cmc-recurrent-closed), and the chain does not explode. So all $H^k$ are finite. By the restart at jump times, the pieces of the path between $H^{k-1}$ and $H^k$, for $k \ge 1$, are i.i.d. with the law of the path from $z$ up to $H_z$. The first piece up to $H^0$ is finite, and it changes no limit below. The strong law for i.i.d. variables with a finite mean (@prop:slaw-iid-truncation) gives $H^k / k \to m_z$.

(1) It is enough to take $f \ge 0$. The integral of $f(X_s)$ over one piece has the mean $\sum_x \lambda_z(x) f(x) = m_z \sum_x \pi(x) f(x)$, by @eq:ctq-occupation and $\lambda_z = m_z \pi$. By the strong law, the integral up to $H^k$ divided by $k$ tends to this mean. For $H^k \le T < H^{k+1}$ the integral up to $T$ lies between the integrals up to $H^k$ and up to $H^{k+1}$, and $H^{k+1}/H^k \to 1$. So the limit of the ratio is $m_z \sum_x \pi(x) f(x) / m_z$.

(2) In one piece the jump chain visits $x$ on average $\mu_z(x)$ times, and each time it goes to $y$ with the probability $\Pi(x, y)$. So the mean number of jumps of the kind $A$ is $\sum_{(x, y) \in A} \mu_z(x) \Pi(x, y)$. Now $\mu_z(x) = q(x) \lambda_z(x) = m_z \pi(x) q(x)$, so this mean is $m_z r(A)$. Finish as in (1).

(3) Consider the chain at the times $0, 1, 2, \ldots$ only. It is a chain in discrete time with the matrix $P_1$, which is stochastic, since there is no explosion. All entries of $P_1$ are positive by @prop:ctq-recurrence. So $P_1$ is irreducible, and it is aperiodic because $P_1(x, x) > 0$. The law $\pi$ is stationary for $P_1$, so $P_1$ is positive recurrent (@thm:cmc-positive-recurrence). By @thm:cmc-convergence, $d_{TV}(\mu P_1^n, \pi) \to 0$. For $t = n + s$ with $0 \le s < 1$ we have $\mu P_t = \mu P_1^n P_s$ and $\pi = \pi P_s$. The matrix $P_s \ge 0$ has the row sums $1$, so it does not increase $\sum_x |\mu P_1^n(x) - \pi(x)|$, and $d_{TV}(\mu P_t, \pi) \le d_{TV}(\mu P_1^n, \pi)$.
:::

In discrete time, convergence needs [[aperiodic-chain|aperiodicity]]. Here the holding times are random, so $P_h(x, x) \ge e^{-q(x) h} > 0$ for each $h > 0$, and no period survives (@fig:ctq-ergodic). The jump chain can still have a period. For a birth and death chain it alternates between even and odd states, so the law of $Y_n$ from a fixed start does not converge.

::: figure fig:ctq-ergodic {fig=p4-ctq-ergodic width=1.0}
The fractions of time that one simulated path of the help desk spends with $0$, $1$, $3$ and $4$ callers up to the time $T$ in minutes, from numpy seed $1$. The dashed lines are the stationary probabilities $\frac19$, $\frac29$, $\frac{4}{27}$ and $\frac{8}{81}$.
:::

By part 2 the balance equation @eq:ctq-balance says that jumps into $y$ are as frequent as jumps out of $y$. Part 2 also tells us which states an arriving customer sees.

::: example ex:ctq-arrivals-see (What an arriving customer sees)
Let new customers come at the rate $\lambda$ in each state, so that an arrival is a jump $x \to x + 1$ with the rate $\lambda$. By part 2 the arrivals come at the rate $\sum_x \pi(x) \lambda = \lambda$, and those that find the system in $x$ come at the rate $\pi(x) \lambda$. So the fraction of customers who find $x$ others in the system tends to $\pi(x)$, the fraction of time in $x$. If the arrival rate depends on the state, the two fractions differ. For example, if customers go away when a queue is full, then no customer who joins finds a full queue.
:::

::: check chk:ctq-ergodic
1. The chain on $\{1, 2\}$ has the rates $q(1, 2) = q(2, 1) = 1$. Does the law of the jump chain from $1$ converge? Does the law of $X_t$?
2. Why does the theorem not list non-explosion as a hypothesis?
:::
