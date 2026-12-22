---
title: Compound Poisson and Lévy processes
---

Claims reach an insurer at the arrival times $T_1 < T_2 < \cdots$ of a Poisson process, and the claim at $T_i$ has the size $\xi_i$. The total of the claims up to $t$ is a process that jumps by random amounts.

::: definition def:ppp-compound (Compound Poisson process)
Let $(N_t)$ be a Poisson process of rate $\lambda > 0$, and let $\xi_1, \xi_2, \ldots$ be independent real variables with one law $\rho$, independent of $(N_t)$. The process $X_t = \sum_{i=1}^{N_t} \xi_i$, $t \ge 0$, is a **compound Poisson process** with the rate $\lambda$ and the jump law $\rho$.
:::

::: proposition prop:ppp-compound (Increments and characteristic function)
Let $\varphi(u) = \mathbb{E}[e^{iu\xi_1}]$. For a compound Poisson process $(X_t)$:

1. the increments over disjoint intervals are independent, and $X_t - X_s$ has the law of $X_{t-s}$ for $s < t$;
2. $\mathbb{E}[e^{iuX_t}] = \exp(t \lambda (\varphi(u) - 1))$ for each real $u$;
3. if $\mathbb{E}[\xi_1^2] < \infty$, then $\mathbb{E}[X_t] = \lambda t \, \mathbb{E}[\xi_1]$ and $\operatorname{Var}(X_t) = \lambda t \, \mathbb{E}[\xi_1^2]$.
:::

::: proof
By @ex:ppp-line and @thm:ppp-marking the pairs $(T_i, \xi_i)$ form a Poisson point process $\hat N$ on $[0, \infty) \times \mathbb{R}$ with the intensity $\lambda \, dx \otimes \rho$. For $s < t$,
$$ X_t - X_s = \sum_i f(T_i, \xi_i) , \qquad f(x, y) = y \, \mathbf{1}_{(s, t]}(x) . $$
Here $\int \min(\lvert f \rvert, 1) \, d\hat\Lambda \le \lambda (t - s) < \infty$. So part 3 of @thm:ppp-campbell gives
$$ \mathbb{E}\big[e^{iu(X_t - X_s)}\big] = \exp\Big(\int_s^t \int (e^{iuy} - 1) \, \rho(dy) \, \lambda \, dx\Big) = \exp\big((t - s) \lambda (\varphi(u) - 1)\big) . $$
This is part 2 for $s = 0$, since $T_1 > 0$ almost surely. It depends on $t - s$ only, so $X_t - X_s$ and $X_{t-s}$ have the same law. Increments over disjoint intervals are functions of the restrictions of $\hat N$ to disjoint strips, and these are independent by @prop:ppp-restriction. For part 3, $\int \lvert f \rvert \, d\hat\Lambda = \lambda(t - s) \mathbb{E}\lvert \xi_1 \rvert$ and $\int f^2 \, d\hat\Lambda = \lambda (t - s) \mathbb{E}[\xi_1^2]$ are finite, so parts 1 and 2 of @thm:ppp-campbell apply.
:::

The variance has $\mathbb{E}[\xi_1^2]$ and not $\operatorname{Var}(\xi_1)$, because the number of claims is random too. For the rate $2$, $t = 10$ and exponential claims of mean $1$, the mean is $20$ and the variance $2 \cdot 10 \cdot 2 = 40$. The Go function `Compound` gives $19.991$ and $39.762$ in $10^5$ runs with seed $4$.

## A first look at Lévy processes

::: definition def:ppp-levy (Lévy process)
A real process $(X_t)_{t \ge 0}$ is a **Lévy process** if

1. $X_0 = 0$ almost surely;
2. for $0 \le t_0 < t_1 < \cdots < t_k$ the increments $X_{t_1} - X_{t_0}, \ldots, X_{t_k} - X_{t_{k-1}}$ are independent;
3. $X_t - X_s$ has the law of $X_{t-s}$ for $s < t$;
4. for almost every $\omega$, the path $t \mapsto X_t(\omega)$ is continuous from the right and has limits from the left.
:::

A Lévy process is a random walk in continuous time. The line $X_t = bt$, Brownian motion (@def:brown-brownian) and each compound Poisson process are Lévy processes, and so is a sum of independent ones. A Lévy process can also have infinitely many jumps in each time interval, as the next example shows.

::: example ex:ppp-gamma (Infinitely many small jumps)
Let $\hat N$ be a Poisson point process on $[0, \infty) \times (0, \infty)$ with the intensity $dx \otimes y^{-1} e^{-y} \, dy$, and let its points be $(T_i, Y_i)$. Put $X_t = \sum_{i : T_i \le t} Y_i$. The integral $\int_0^\infty \min(y, 1) \, y^{-1} e^{-y} \, dy$ is at most $1$, so $X_t < \infty$ for all $t$ almost surely, by @thm:ppp-campbell. The path is increasing, and it is continuous from the right by dominated convergence for the sum. The increments are independent and stationary by the argument of @prop:ppp-compound. So $(X_t)$ is a Lévy process.

The number of jumps of size at most $1$ in $(s, t]$ has the law $\operatorname{Poisson}\big((t - s) \int_0^1 y^{-1} e^{-y} \, dy\big) = \operatorname{Poisson}(\infty)$. So there are infinitely many jumps in each interval. By @eq:ppp-campbell-chf the characteristic function of $X_1$ is $e^{\psi(u)}$ with
$$ \psi(u) = \int_0^\infty (e^{iuy} - 1) \frac{e^{-y}}{y} \, dy , \qquad \psi'(u) = \int_0^\infty i e^{iuy} e^{-y} \, dy = \frac{i}{1 - iu} . $$
The derivative under the integral is allowed, since $\lvert i e^{iuy} e^{-y} \rvert \le e^{-y}$. Let $\chi(u) = (1 - iu) e^{\psi(u)}$. Then $\chi'(u) = (-i + (1 - iu) \psi'(u)) e^{\psi(u)} = 0$ and $\chi(0) = 1$, so $e^{\psi(u)} = 1/(1 - iu)$. By @prop:chf-table and @thm:chf-uniqueness, $X_1 \sim \operatorname{Exp}(1)$. So an exponential variable is a sum of infinitely many Poisson jumps. For an integer $n$, $X_n$ is a sum of $n$ independent copies of $X_1$ and has the law $\operatorname{Gamma}(n, 1)$. The process is the gamma process.
:::

A drift, a Brownian part and jumps are all that a Lévy process can have. The jumps are the points of a Poisson process, with a correction when the small jumps have no finite sum.

::: proposition prop:ppp-levy-khintchine (Lévy-Khintchine formula)
Let $(X_t)$ be a Lévy process. There are exactly one $b \in \mathbb{R}$, one $\sigma^2 \ge 0$ and one measure $\nu$ on $\mathbb{R}$ with $\nu(\{0\}) = 0$ and $\int \min(y^2, 1) \, \nu(dy) < \infty$ such that $\mathbb{E}[e^{iuX_t}] = e^{t \psi(u)}$ for all $t \ge 0$ and real $u$, with
$$ \psi(u) = ibu - \frac{\sigma^2 u^2}{2} + \int \big(e^{iuy} - 1 - iuy \, \mathbf{1}\{\lvert y \rvert \le 1\}\big) \, \nu(dy) . $$ {#eq:ppp-levy-khintchine}
Conversely, each such triple $(b, \sigma^2, \nu)$ belongs to a Lévy process.
:::

We do not prove this. Applebaum gives a proof [@applebaum2009, Chapters 1 and 2]. The measure $\nu$ is the Lévy measure: $\nu(A)$ is the mean number of jumps with a size in $A$ in a unit of time. Brownian motion has the triple $(0, 1, 0)$. A compound Poisson process has $\sigma^2 = 0$ and $\nu = \lambda \rho$ without the mass at $0$, and $b = \int_{\lvert y \rvert \le 1} y \, \nu(dy)$, so the terms with $b$ and with the indicator cancel. The process of @ex:ppp-gamma has $\nu(dy) = y^{-1} e^{-y} \, dy$ on $(0, \infty)$, with $\nu((0, 1)) = \infty$.

## The ruin of an insurer

Lundberg studied the surplus of an insurer in his thesis of 1903 [@lundberg1903]. The insurer starts with the capital $u \ge 0$ and earns premiums at the constant rate $c > 0$. Claims $\xi_i > 0$ come at the arrival times of a Poisson process of rate $\lambda$. The surplus at the time $t$ is
$$ U_t = u + ct - \sum_{i=1}^{N_t} \xi_i , $$ {#eq:ppp-surplus}
a Lévy process with the start $u$. Ruin is the event that $U_t < 0$ for some $t$. If the claims have the mean $\mu$, the insurer pays $\lambda \mu$ on average in a unit of time, so it needs $c > \lambda \mu$.

::: proposition prop:ppp-ruin (Ruin with exponential claims)
Let the claims be exponential with the mean $\mu$, and let $c > \lambda \mu$. The probability of ruin is
$$ \mathbb{P}(U_t < 0 \text{ for some } t) = \frac{\lambda \mu}{c} \, e^{-Ru} , \qquad R = \frac{1}{\mu} - \frac{\lambda}{c} . $$ {#eq:ppp-ruin}
:::

::: proof
*The walk.* Between claims the surplus grows, so ruin can only happen at a claim. Let $G_i$ be the exponential gaps of the Poisson process. After $n$ claims the surplus is $u - S_n$ with
$$ S_n = \sum_{i=1}^{n} (\xi_i - c G_i) , \qquad S_0 = 0 . $$
So ruin is the event $\{\tau < \infty\}$ for $\tau = \min\{n : S_n > u\}$. By the strong law (@prop:slaw-iid-truncation), $S_n / n \to \mu - c/\lambda < 0$, so $S_n \to -\infty$ almost surely.

*A martingale.* We have $0 < R < 1/\mu$, $1 - R\mu = \lambda\mu/c$ and $\lambda + cR = c/\mu$. For the exponential laws of mean $\mu$ and of rate $\lambda$,
$$ \mathbb{E}[e^{R\xi_1}] = \frac{1}{1 - R\mu} = \frac{c}{\lambda \mu} , \qquad \mathbb{E}[e^{-RcG_1}] = \frac{\lambda}{\lambda + cR} = \frac{\lambda \mu}{c} . $$
The product is $1$. So $M_n = e^{R S_n}$ is a product of independent factors of mean $1$. It is a martingale for the σ-algebras $\mathcal{F}_n$ generated by $\xi_1, G_1, \ldots, \xi_n, G_n$.

*Stopping.* By @prop:mart-stopped, for each $n$
$$ 1 = \mathbb{E}[M_{\tau \wedge n}] = \mathbb{E}[M_\tau \mathbf{1}\{\tau \le n\}] + \mathbb{E}[e^{R S_n} \mathbf{1}\{\tau > n\}] . $$
On $\{\tau > n\}$ we have $S_n \le u$, so the last integrand is at most $e^{Ru}$, and it tends to $0$ almost surely since $S_n \to -\infty$. By dominated convergence the last term tends to $0$, and $1 = \mathbb{E}[M_\tau \mathbf{1}\{\tau < \infty\}]$ by monotone convergence.

*The overshoot.* On $\{\tau = k\}$ the claim $\xi_k$ is larger than $a = u - S_{k-1} + cG_k \ge 0$. The variable $a$ and the event $\{\tau > k - 1\}$ do not depend on $\xi_k$. The exponential law has no memory, so given $\tau = k$ the overshoot $S_k - u = \xi_k - a$ is exponential with the mean $\mu$. So
$$ \mathbb{E}[M_\tau \mathbf{1}\{\tau = k\}] = e^{Ru} \, \mathbb{E}[e^{R\xi_1}] \, \mathbb{P}(\tau = k) = e^{Ru} \frac{c}{\lambda \mu} \, \mathbb{P}(\tau = k) . $$
Sum over $k \ge 1$: $1 = e^{Ru} \frac{c}{\lambda\mu} \mathbb{P}(\tau < \infty)$.
:::

::: example ex:ppp-ruin (How much capital?)
Let claims come once a month on average with the mean $1$, in millions, and let the premium be $c = 1.25$. Then $R = 0.2$. The insurer that starts with nothing is ruined with the probability $0.8$, with $u = 5$ the probability is $0.8 \, e^{-1} = 0.2943$, and with $u = 10$ it is $0.1083$. The Go function `Ruined` simulates $10^5$ insurers for up to $500$ claims with seed $5$. It finds the fractions $0.7997$, $0.2933$ and $0.1089$. For a ruin probability of at most $1$ percent the insurer needs $u \ge 5 \ln 80 \approx 21.9$. @fig:ppp-compound shows one insurer.
:::

::: figure fig:ppp-compound {fig=p4-ppp-compound width=1.0 panels=2}
A simulated insurer with $\lambda = 1$, exponential claims of mean $1$, $c = 1.25$ and $u = 5$, from numpy seed $8$. (a) The total of the claims, a compound Poisson process, with its mean $t$ dashed. (b) The surplus $U_t$, which grows with the slope $1.25$ between the claims.
:::

::: check chk:ppp-levy
1. Show that the sum of two independent compound Poisson processes with the rates $\lambda_1, \lambda_2$ and the jump laws $\rho_1, \rho_2$ has the characteristic function of a compound Poisson process, and find its rate and jump law.
2. Find the triple of @prop:ppp-levy-khintchine for $X_t = 3t + 2B_t$ with a Brownian motion $(B_t)$.
3. What is the probability of ruin when $c \le \lambda \mu$? Treat $c < \lambda \mu$ with the strong law.
:::
