---
title: Continuous semimartingales
---

A Brownian motion with drift, $x + \sigma B_t + \mu t$, is not a local martingale when $\mu \ne 0$, but it is a local martingale plus a process of finite variation. The integrals of Chapter 2 and the solutions of the equations of Chapter 5 have the same form.

::: definition def:qvs-semimartingale (Continuous semimartingale)
A **continuous semimartingale** is a process of the form
$$ X_t = X_0 + M_t + A_t , $$ {#eq:qvs-semimartingale}
where $X_0$ is $\mathcal{F}_0$-measurable, $M$ is a continuous local martingale with $M_0 = 0$, and $A$ is a process of finite variation with $A_0 = 0$.
:::

::: proposition prop:qvs-unique-decomposition (The decomposition is unique)
If $X_0 + M + A = X_0 + M' + A'$ are two decompositions as in @eq:qvs-semimartingale, then $M = M'$ and $A = A'$.
:::

::: proof
The process $M - M' = A' - A$ is a continuous local martingale, and a process of finite variation, with the value $0$ at time $0$. By @thm:qvs-fv-constant it is $0$.
:::

So $M$ and $A$ are determined by $X$, and they are called its local martingale part and its finite variation part. For two continuous semimartingales $X = X_0 + M + A$ and $Y = Y_0 + N + C$ put
$$ \langle X \rangle = \langle M \rangle , \qquad \langle X, Y \rangle = \langle M, N \rangle . $$ {#eq:qvs-semimartingale-bracket}
The next theorem shows that these are again the limits of the sums along partitions, so the finite variation parts leave no trace in them.

::: theorem thm:qvs-semimartingale-bracket (The bracket of a semimartingale)
Let $X = X_0 + M + A$ and $Y = Y_0 + N + C$ be continuous semimartingales, let $t > 0$, and let $\pi_n$ be partitions of $[0, t]$ with mesh tending to $0$. Then
$$ \sup_{s \le t} \Big\lvert \sum_k \big( X_{t_k \wedge s} - X_{t_{k-1} \wedge s} \big) \big( Y_{t_k \wedge s} - Y_{t_{k-1} \wedge s} \big) - \langle X, Y \rangle_s \Big\rvert \to 0 $$
in probability, where the sum runs along $\pi_n$. In particular $Q_s(X, \pi_n) \to \langle X \rangle_s$ uniformly in $s \le t$, in probability.
:::

::: proof
For a process $Z$ write $\Delta_k Z = Z_{t_k \wedge s} - Z_{t_{k-1} \wedge s}$. Then $\Delta_k X \, \Delta_k Y$ is the sum of $\Delta_k M \, \Delta_k N$ and of the three cross terms $\Delta_k M \, \Delta_k C$, $\Delta_k A \, \Delta_k N$ and $\Delta_k A \, \Delta_k C$. By part 2 of @prop:qvs-covariation-properties, the sums of $\Delta_k M \, \Delta_k N$ tend to $\langle M, N \rangle_s = \langle X, Y \rangle_s$, uniformly in $s \le t$, in probability. For the cross term with $M$ and $C$, let $V$ be the variation process of $C$. For every $s \le t$,
$$ \Big\lvert \sum_k \Delta_k M \, \Delta_k C \Big\rvert \le \max_k \lvert \Delta_k M \rvert \sum_k \lvert \Delta_k C \rvert \le w(\lvert \pi_n \rvert) \, V_t , $$
where $w(\delta)$ is the largest change of the path of $M$ between two times in $[0, t]$ at a distance at most $\delta$. The path is uniformly continuous on $[0, t]$, so $w(\lvert \pi_n \rvert) \to 0$, and this bound tends to $0$ for every $\omega$. The other two cross terms have the same bound with $A$ or with $N$ in the maximum. A sum of terms that tend to $0$ uniformly in probability does the same. With $Y = X$ the sums are $Q_s(X, \pi_n)$.
:::

A process of finite variation is a continuous semimartingale with $M = 0$, so its bracket is $0$. Hence the sums of squares of a path of finite variation tend to $0$, as for the smooth functions of @sec:qvs-opening. By @cor:qvs-bracket-zero, a continuous semimartingale with $\langle X \rangle = 0$ is a process of finite variation plus $X_0$.

::: example ex:qvs-semimartingale-examples (Drift, and squares of martingales)
1. Let $X_t = x + \sigma B_t + \mu t$. Its parts are $M = \sigma B$ and $A_t = \mu t$, and by @exr:qvs-scaling, $\langle X \rangle_t = \sigma^2 \langle B \rangle_t = \sigma^2 t$. So the sums of squares on one path on $[0, t]$ give $\sigma^2$ in the limit, while the drift $\mu$ leaves no trace in them.
2. Let $M$ be a continuous local martingale. By @thm:qvs-bracket,
$$ M^2 = M_0^2 + \big( M^2 - \langle M \rangle - M_0^2 \big) + \langle M \rangle $$
is a continuous semimartingale, with the local martingale part $M^2 - \langle M \rangle - M_0^2$ and the finite variation part $\langle M \rangle$. For $M = B$ this is $B_t^2 = (B_t^2 - t) + t$. In the same way @prop:qvs-covariation-properties makes $MN$ a continuous semimartingale with the finite variation part $\langle M, N \rangle$.
:::

@fig:qvs-semimartingale shows the second case for $M = B$.

::: figure fig:qvs-semimartingale {fig=p6-qvs-semimartingale width=0.95}
A path of the semimartingale $X_t = B_t^2$ on $[0, 2]$ (solid), its local martingale part $M_t = B_t^2 - t$ (dashed) and its finite variation part $A_t = t$ (dotted). At each time $X = M + A$.
:::

::: check chk:qvs-semimartingales
1. Find the two parts and the bracket of $X_t = 2 + 3B_t - t^2$.
2. Let $X$ be a continuous semimartingale with $X_0 = 0$ and $\langle X \rangle_t = 0$ for all $t$. What is its local martingale part?
:::
