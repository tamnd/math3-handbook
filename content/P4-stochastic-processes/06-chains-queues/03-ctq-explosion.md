---
title: Explosion
---

The mean of the holding time in $x$ is $1 / q(x)$. So the sum of these means along the jump chain is the natural guess for the size of $\zeta$. We set $1/0 = \infty$.

::: theorem thm:ctq-explosion (Explosion and the jump chain)
Let $R = \sum_{n=0}^{\infty} 1 / q(Y_n)$. For each initial law, the events $\{\zeta < \infty\}$ and $\{R < \infty\}$ differ by a null set. So the chain explodes with positive probability exactly when $R < \infty$ with positive probability.
:::

::: proof
Fix the path $(y_n)$ of the jump chain. The clocks $E_n = q(Y_{n-1}) S_n$ are independent of the jump chain. So, given the path, $\zeta$ is the sum of independent variables $S_n$ with the laws $\operatorname{Exp}(q(y_{n-1}))$. By Fubini's theorem it is enough to show, for each fixed path, that $\zeta < \infty$ almost surely if $R < \infty$, and $\zeta = \infty$ almost surely if $R = \infty$.

Let $R < \infty$. By monotone convergence the mean of $\zeta$ is $\sum_n 1/q(y_{n-1}) = R$, so $\zeta < \infty$ almost surely.

Let $R = \infty$. If some $q(y_n) = 0$, then $\zeta = \infty$. Otherwise a variable with the law $\operatorname{Exp}(q)$ has $\mathbb{E}[e^{-S}] = q/(q+1) = (1 + 1/q)^{-1}$. By independence and dominated convergence,
$$ \mathbb{E}[e^{-\zeta}] = \prod_{n=0}^{\infty} \Big( 1 + \frac{1}{q(y_n)} \Big)^{-1} \le \Big( 1 + \sum_{n=0}^{\infty} \frac{1}{q(y_n)} \Big)^{-1} = 0 , $$
since a product of factors $1 + a_n$ with $a_n \ge 0$ is at least $1 + \sum_n a_n$. So $e^{-\zeta} = 0$ almost surely.
:::

::: proposition prop:ctq-nonexplosion (Conditions against explosion)
The chain from $x$ does not explode, almost surely, in each of these cases:

1. the rates are bounded, $\sup_y q(y) < \infty$, in particular if $S$ is finite;
2. the state $x$ is recurrent for the jump chain.
:::

::: proof
In the first case each term of $R$ is at least $1 / \sup_y q(y) > 0$, so $R = \infty$. In the second case the jump chain visits $x$ infinitely often almost surely, so $R$ has infinitely many terms equal to $1/q(x)$. Again $R = \infty$. Now use @thm:ctq-explosion.
:::

The number of callers at the help desk has rates of at most $\lambda + 3 \mu$, so it cannot explode.

::: example ex:ctq-births (Births of rate n and of rate n squared)
For the Yule process from $1$ we have $R = \sum_n 1/n = \infty$, so it does not explode. The rates grow without bound, and yet each path has finitely many births in each bounded time. For the birth rates $n^2$ we have $R = \sum_n 1/n^2 = \pi^2 / 6$. This chain explodes almost surely, and $\mathbb{E}_1[\zeta] = \pi^2/6 \approx 1.645$. In a run of $4000$ paths up to the state $1000$, from seed $1$, the mean of the last jump time was $1.623$, and the fraction $0.737$ of the paths ended before the time $2$. The exact probability $\mathbb{P}_1(\zeta \le 2)$ is $0.7300$ (@exr:ctq-explosion-law).
:::

::: figure fig:ctq-explosion {fig=p4-ctq-explosion width=1.0}
Eight simulated paths of the pure birth chain with the rates $n^2$ from $1$, from numpy seed $@@seed-explosion@@$, on a log scale. Each path goes to infinity at its own explosion time, marked by a dotted line. @@explosion-count@@ of the eight paths explode before the time $2$.
:::

The two chains differ in size at a fixed time as well. The number $N_t$ in the Yule process from $1$ has a geometric law with the mean $e^t$ (@exr:ctq-yule-geometric). Its paths grow like $e^t$ with a random factor.

::: proposition prop:ctq-yule (Growth of the Yule process)
Let $N$ be the Yule process of rate $1$ from $1$. Then $e^{-t} N_t \to W$ almost surely as $t \to \infty$, where $W \sim \operatorname{Exp}(1)$.
:::

The proof is @exr:ctq-yule-limit. It uses that $e^{-t} N_t$ is a nonnegative martingale. The random factor $W$ is decided by the first few births. After that the many individuals average out the randomness, and @fig:ctq-yule shows curves that run in parallel.

::: figure fig:ctq-yule {fig=p4-ctq-yule width=1.0 panels=2}
Six simulated Yule paths from $1$, from numpy seed $@@seed-yule@@$. (a) The number $N_t$ on a log scale, with the mean $e^t$ dashed. (b) The ratio $e^{-t} N_t$ for the same paths, which settles at a random limit.
:::

A test function decides non-explosion when the jump chain is hard to follow. Suppose that $V \ge 0$ takes values below each bound on finitely many states only, and that
$$ \sum_{y} q(x, y) V(y) \le c \, V(x) \quad \text{for all } x \in S , $$ {#eq:ctq-drift-condition}
with a constant $c > 0$. So $V(X_t)$ grows on average at most like $e^{ct}$. Then the chain does not explode (@exr:ctq-explosion-drift). This is the continuous version of the drift conditions of Chapter 3.

::: check chk:ctq-explosion
1. Does the pure birth chain with $b_n = n^{3/2}$ explode? And with $b_n = 5n + 7$?
2. Give an explosive chain for which some path does not explode with positive probability.
3. An irreducible chain has a recurrent jump chain and unbounded rates. Can it explode?
:::
