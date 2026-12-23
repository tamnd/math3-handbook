---
title: Renewal processes
---

::: definition def:renw-process (Renewal process)
Let $X_1, X_2, \ldots$ be i.i.d. random variables with $\mathbb{P}(X_1 > 0) = 1$ and the mean $\mu = \mathbb{E}[X_1] \in (0, \infty]$. Let $S_0 = 0$ and $S_n = X_1 + \cdots + X_n$. The sequence $(S_n)$ is a **renewal process** with the gaps $X_n$ and the renewal times $S_1, S_2, \ldots$. Its counting process is
$$ N_t = \max\{n \ge 0 : S_n \le t\} \quad (t \ge 0) . $$ {#eq:renw-count}
:::

::: lean def:renw-process
:::

In this chapter $(S_n)$ is always such a process, $X$ is a variable with the law of the gaps, and $1/\infty = 0$. The times and the counts are tied by
$$ \{N_t \ge n\} = \{S_n \le t\} . $$ {#eq:renw-inverse}
By the strong law $S_n \to \infty$ almost surely, so $N_t$ is finite for all $t$ at once. For exponential gaps the counting process is the Poisson process.

P3 proved that $N_t / t \to 1 / \mu$ almost surely for a finite $\mu$. The proof there works for $\mu = \infty$ too, with @prop:slaw-infinite-mean in place of the strong law with a finite mean. So
$$ \frac{N_t}{t} \to \frac1\mu \quad \text{almost surely, for each } \mu \in (0, \infty] . $$ {#eq:renw-rate}
@fig:renw-counting shows five paths.

::: figure fig:renw-counting {fig=p4-renw-counting width=1.0}
The ratio $N_t / t$ for five simulated lamps with the gamma lifetimes of Section 7.1. All paths approach the rate $1/\mu = 0.5$. The dashed curves are $0.5 \pm 2 \cdot \sqrt{0.25/t}$, two standard deviations by the central limit theorem of the next section.
:::

## The renewal function

::: definition def:renw-function (Renewal function)
The **renewal function** is $U(t) = \mathbb{E}[N_t]$ for $t \ge 0$.
:::

::: lean def:renw-function
:::

The start at the time $0$ is not counted. Books that count it have the function $1 + U$. By @eq:renw-inverse and the tail formula,
$$ U(t) = \sum_{n=1}^{\infty} \mathbb{P}(S_n \le t) . $$ {#eq:renw-series}

::: proposition prop:renw-finite (The renewal function is finite)
Let $q = \mathbb{E}[e^{-X}]$. Then $q < 1$, and for all $t \ge 0$ and $n \ge 1$,
$$ \mathbb{P}(N_t \ge n) \le e^t q^n , \qquad U(t) \le \frac{q \, e^t}{1 - q} < \infty . $$
So all moments of $N_t$ are finite. For $s, h \ge 0$,
$$ U(s + h) - U(s) \le 1 + U(h) . $$ {#eq:renw-window}
:::

::: proof
Since $X > 0$ almost surely, $e^{-X} < 1$ almost surely, and $q < 1$. By Markov's inequality and independence, $\mathbb{P}(N_t \ge n) = \mathbb{P}(e^{-S_n} \ge e^{-t}) \le e^t \, \mathbb{E}[e^{-S_n}] = e^t q^n$. Sum over $n \ge 1$ to bound $U(t)$. The tail of $N_t$ is geometric, so all moments are finite.

For @eq:renw-window let $M = N_s + 1$, so that $S_M$ is the first renewal time after $s$. If $S_M > s + h$, there is no renewal in $(s, s + h]$. If $S_M \le s + h$, the renewals in $(s, s + h]$ are $S_M$ itself and some of the $S_{M + k}$ with $S_{M+k} - S_M \le h$. For each $m$ the event $\{M = m\}$ is decided by $X_1, \ldots, X_m$, so given $M = m$ the gaps $X_{m+1}, X_{m+2}, \ldots$ are again i.i.d. with the law of $X$. So the mean number of these $k \ge 1$ is $U(h)$, and the total is at most $1 + U(h)$.
:::

::: lean prop:renw-finite
:::

By @eq:renw-window no window of a given length can expect too many renewals, wherever it lies. Section 7.4 needs this bound.

## Wald's identity at the next renewal

Let $\mathcal{F}_n$ be the $\sigma$-algebra of $X_1, \ldots, X_n$. The proof used that $N_t + 1$, the index of the first renewal after $t$, is a [[stopping-time]], since $\{N_t + 1 \le n\} = \{S_n > t\} \in \mathcal{F}_n$. Its mean $U(t) + 1$ is finite. So for $\mu < \infty$ Wald's identity (@thm:mart-wald) gives
$$ \mathbb{E}[S_{N_t + 1}] = \mu \, (U(t) + 1) . $$ {#eq:renw-wald}

The time $S_{N_t + 1}$ is $t$ plus the wait $R_t = S_{N_t + 1} - t$ until the next renewal. So @eq:renw-wald is the same as
$$ U(t) = \frac{t}{\mu} - 1 + \frac{\mathbb{E}[R_t]}{\mu} . $$ {#eq:renw-count-residual}
For the bulbs, the simulated mean wait $1.501$ gives $43.8 - 1 + 0.7505 = 43.55$, close to the simulated count $43.56$.

::: example ex:renw-gamma (Gamma lifetimes)
A gamma variable with the shape $2$ and the rate $1$ is the sum of two independent exponential variables of rate $1$. So the renewal times of the lamp are the arrivals number $2, 4, 6, \ldots$ of a Poisson process of rate $1$. If $M$ is its count up to $t$, then $N_t = \lfloor M / 2 \rfloor = \frac12 M - \frac12 \mathbf{1}_{\{M \text{ odd}\}}$. A Poisson variable of mean $t$ is odd with the probability $\frac12 (1 - e^{-2t})$, so
$$ U(t) = \frac t2 - \frac14 + \frac14 e^{-2t} . $$ {#eq:renw-gamma}
At $t = 87.6$ this is $43.55$. @fig:renw-function shows $U$ and the line $t/2$.
:::

::: figure fig:renw-function {fig=p4-renw-function width=1.0 panels=2}
The renewal function of the lamp. In (a) $U(t)$ is drawn as a line and $t/\mu$ is dashed. The dots are means over 20000 simulated lamps. In (b) the difference $U(t) - t/\mu$ falls to its limit $-\frac14$.
:::

::: check chk:renw-process
1. Show that $\{N_t = n\} = \{S_n \le t < S_{n+1}\}$, and that this event lies in $\mathcal{F}_{n+1}$.
2. The gaps are equal to a constant $c > 0$. Find $N_t$, $U(t)$ and $R_t$, and check @eq:renw-count-residual.
3. Use @eq:renw-gamma and @eq:renw-count-residual to find $\mathbb{E}[R_t]$ for the lamp. What is it at $t = 0$, and why?
:::
