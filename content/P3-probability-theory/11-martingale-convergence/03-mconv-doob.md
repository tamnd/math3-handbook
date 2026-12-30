---
title: Doob's convergence theorem
---

A path that does not converge crosses some interval with rational end points infinitely often. The upcrossing inequality says that a submartingale bounded in $L^1$ crosses each interval only finitely often.

::: theorem thm:mconv-doob (Doob's convergence theorem)
Let $(X_n)$ be a submartingale with $\sup_n \mathbb{E}[X_n^+] < \infty$. Then $X_n$ converges almost surely to a limit $X_\infty$, and $\mathbb{E}\lvert X_\infty \rvert < \infty$.
:::

::: proof
Let $K = \sup_n \mathbb{E}[X_n^+]$, and fix rationals $a < b$. The counts $U_n[a, b]$ increase to the number $U_\infty[a, b]$ of all upcrossings. By @thm:mconv-upcrossing and $(x - a)^+ \le x^+ + \lvert a \rvert$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le K + \lvert a \rvert \quad \text{for each } n . $$
By monotone convergence (N6, @thm:mct-monotone), $\mathbb{E}\big[U_\infty[a, b]\big] < \infty$, so $U_\infty[a, b] < \infty$ almost surely. On the event $\{\liminf_n X_n < a < b < \limsup_n X_n\}$ the path makes infinitely many upcrossings of $[a, b]$, so this event is null. The union of these events over the countably many rational pairs is null too. Off this union $\liminf_n X_n = \limsup_n X_n$, so $X_n$ converges in $[-\infty, \infty]$ almost surely.

For the integrability, Fatou's lemma (N6, @thm:mct-fatou) gives $\mathbb{E}[X_\infty^+] \le \liminf_n \mathbb{E}[X_n^+] \le K$. Since $\mathbb{E}[X_n] \ge \mathbb{E}[X_0]$,
$$ \mathbb{E}[X_n^-] = \mathbb{E}[X_n^+] - \mathbb{E}[X_n] \le K - \mathbb{E}[X_0] , $$
and Fatou's lemma gives $\mathbb{E}[X_\infty^-] \le K - \mathbb{E}[X_0]$. So $\mathbb{E}\lvert X_\infty \rvert < \infty$, and in particular $X_\infty$ is finite almost surely.
:::

::: lean thm:mconv-doob
:::

This is the **martingale convergence theorem**. The same computation shows that $\sup_n \mathbb{E}[X_n^+] < \infty$ exactly when $\sup_n \mathbb{E}\lvert X_n \rvert < \infty$, so the condition says that the submartingale is bounded in $L^1$. For a supermartingale apply the theorem to $-X$.

::: proposition prop:mconv-supermartingale (Nonnegative supermartingales converge)
Let $(X_n)$ be a supermartingale with $X_n \ge 0$ for each $n$. Then $X_n \to X_\infty$ almost surely, and $\mathbb{E}[X_\infty] \le \mathbb{E}[X_0]$.
:::

::: proof
$(-X_n)$ is a submartingale with $(-X_n)^+ = 0$, so @thm:mconv-doob applies. By Fatou's lemma, $\mathbb{E}[X_\infty] \le \liminf_n \mathbb{E}[X_n] \le \mathbb{E}[X_0]$.
:::

::: lean prop:mconv-supermartingale
:::

## Three examples

The theorem gives almost sure convergence and nothing more. The first example shows that the means need not converge.

::: proposition prop:mconv-not-l1 (A martingale that does not converge in mean) {lean="none: this library has not proved yet that the fair walk reaches 1 almost surely"}
Let $S_n$ be the fair walk from $0$, let $\tau = \min\{n : S_n = 1\}$ and $X_n = S_{\tau \wedge n}$. Then $\tau < \infty$ and $X_n \to 1$ almost surely, while $\mathbb{E}[X_n] = 0$ for each $n$. So $X_n$ does not converge in $L^1$.
:::

::: proof
$(X_n)$ is a martingale (@prop:mart-stopped) with $X_n \le 1$, so $\mathbb{E}[X_n^+] \le 1$, and $X_n$ converges almost surely to a finite limit by @thm:mconv-doob. The steps of $X$ are $\pm 1$ until $\tau$ and $0$ after it. A convergent path with integer values is constant from some time on, so $\tau < \infty$, and the limit is $X_\tau = 1$. Since $\mathbb{E}[X_n] = \mathbb{E}[X_0] = 0$, $\mathbb{E}\lvert X_n - 1 \rvert \ge 1 - \mathbb{E}[X_n] = 1$.
:::

The proof shows $\tau < \infty$ again, with no computation. The mean stays at $0$ because the walks that have not stopped are far below $0$. By the reflection principle (D1, Chapter 3), $\mathbb{P}(\tau > n) = \mathbb{P}(S_n = 0) = 0.0796$ for $n = 100$, and these walks have the mean $-0.9204 / 0.0796 = -11.56$. The Go function `StoppedWalk` runs $100\,000$ walks with seed $5$ and finds $0.9206$ stopped and the mean $-11.51$ for the others. @fig:mconv-not-l1 shows the paths.

::: figure fig:mconv-not-l1 {fig=p3-mconv-not-l1 width=1.0 panels=2}
The fair walk stopped at $1$, from numpy seed $5$. (a) Twenty stopped paths up to $n = 400$. Most reach $1$ early, and a few wander far below. (b) For $10\,000$ walks, the fraction stopped by time $n$ (rising curve) and the mean of $X_n$ (flat at $0$).
:::

::: proposition prop:mconv-polya (The limit of Pólya's urn) {lean="none: this library has not defined the model of Pólya's urn yet"}
In Pólya's urn from $r$ red and $b$ blue balls, $M_n \to M_\infty$ almost surely, and $M_\infty$ has the beta density $\beta_{r,b}$ of @eq:mconv-mixture. For $r = b = 1$ the limit is uniform on $[0, 1]$.
:::

::: proof
$(M_n)$ is a martingale with values in $[0, 1]$, so it converges almost surely by @thm:mconv-doob. Let $f$ be continuous on $[0, 1]$. By @eq:mconv-mixture, $\mathbb{E}[f(M_n)] = \int_0^1 g_n(\theta) \, \beta_{r,b}(\theta) \, d\theta$, where $g_n(\theta) = \mathbb{E}\big[f\big((r + N)/(n + r + b)\big)\big]$ for $N$ binomial with the parameters $n$ and $\theta$. By the weak law, $(r + N)/(n + r + b) \to \theta$ in probability, so $g_n(\theta) \to f(\theta)$ by bounded convergence. Again by bounded convergence, $\mathbb{E}[f(M_n)] \to \int_0^1 f \beta_{r,b}$. Also $\mathbb{E}[f(M_n)] \to \mathbb{E}[f(M_\infty)]$, so $M_\infty$ has the law $\beta_{r,b}$.
:::

The third example is the branching process of P1 (@def:branching-process), with the offspring law $(p_k)$ of mean $m \in (0, \infty)$.

::: proposition prop:mconv-branching (Branching processes) {lean="none: this library has not defined the branching process yet"}
Let $(Z_n)$ be a branching process with offspring mean $m \in (0, \infty)$, and $\mathcal{F}_n = \sigma(Z_0, \ldots, Z_n)$.

1. $W_n = Z_n / m^n$ is a nonnegative martingale, so $W_n \to W$ almost surely.
2. If $m \le 1$ and $p_1 < 1$, then $Z_n = 0$ for each large $n$, almost surely.
:::

::: proof
1. Given $\mathcal{F}_n$, $Z_{n+1}$ is a sum of $Z_n$ independent offspring counts, so $\mathbb{E}[Z_{n+1} \mid \mathcal{F}_n] = m Z_n$, and $W$ is a martingale. Apply @prop:mconv-supermartingale.
2. Now $\mathbb{E}[Z_{n+1} \mid \mathcal{F}_n] = m Z_n \le Z_n$, so $(Z_n)$ is a nonnegative supermartingale, and it converges almost surely. Its values are integers, so it is constant from some time on. Fix $k \ge 1$. Since $p_1 < 1$, either $p_0 > 0$ or $p_j > 0$ for some $j \ge 2$. So $Z_{n+1} \ne k$ given $Z_n = k$ with some probability $c_k > 0$, and $\mathbb{P}(Z_N = Z_{N+1} = \cdots = Z_{N+i} = k) \le (1 - c_k)^i$ by the Markov property. Let $i \to \infty$, and take the union over $N$: the path stays at $k$ with probability $0$. So the constant is $0$.
:::

Part 2 is part 2 of @thm:extinction-probability for $m \le 1$, proved with no generating functions. For $m > 1$, the limit $W$ measures the growth: $Z_n \approx W m^n$. Take the offspring law $p_0 = p_1 = \frac14$ and $p_2 = \frac12$ of P1, with $m = \frac54$ and the extinction probability $q = \frac12$. The offspring variance is $\frac{11}{16}$, and $\operatorname{Var}(W_n) = \frac{11}{16} (1 - m^{-n}) / (m(m - 1))$ (@exr:mconv-branching-l2). The Go function `Branching` runs $20\,000$ processes for $30$ generations with seed $6$. It finds the mean $0.9865$ and the variance $2.2266$ of $W_{30}$, against $1$ and $2.1973$, and $Z_{30} = 0$ in $0.5072$ of the runs, against $\mathbb{P}(Z_{30} = 0) = 0.49997$. @fig:mconv-branching shows twenty runs.

::: figure fig:mconv-branching {fig=p3-mconv-branching width=1.0}
$W_n = Z_n / m^n$ for twenty branching processes with $p_0 = p_1 = \frac14$, $p_2 = \frac12$ and $m = \frac54$, from numpy seed $6$. About half the runs die out and give $W = 0$. The others settle at random positive levels.
:::

::: check chk:mconv-doob
1. Does the fair walk $S_n$ satisfy the condition of @thm:mconv-doob? Does it converge?
2. Let $X_n = \prod_{k \le n} \xi_k$ with i.i.d. $\xi_k \ge 0$ of mean $1$ that are not constant. Show that $X_n$ converges almost surely, and show that the limit is $0$.
3. In @prop:mconv-not-l1, why does the limit not satisfy $\mathbb{E}[X_\infty] = \mathbb{E}[X_0]$?
:::
