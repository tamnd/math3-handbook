---
title: The central limit theorem for chains
---

A winter at Los Angeles has about 18 wet days of 90. For independent days the count would have a standard deviation of about $3.8$. But wet days come in spells, and this makes the count less stable. P1 stated a central limit theorem for finite chains without a proof (@sec:markov-ergodic). Regeneration proves it, for countable chains too.

## The theorem

Let $(X_k)$ now be a Markov chain on a countable set $S$, irreducible and positive recurrent with the stationary law $\pi$. Let $f : S \to \mathbb{R}$ have $\pi(|f|) < \infty$, and let $\bar f = f - \pi(f)$. By @thm:cmc-ergodic the average of $\bar f(X_k)$ tends to $0$. How large is the error?

::: theorem thm:renw-chain-clt (Central limit theorem for Markov chains) {lean="none: the proof rests on the fact that the excursions of a chain are independent and identically distributed, which is not in Lean yet"}
Suppose that for one state $x$
$$ s^2 = \mathbb{E}_x\Big[ \Big( \sum_{k=0}^{\tau_x^+ - 1} \bar f(X_k) \Big)^2 \Big] < \infty . $$ {#eq:renw-block-variance}
Then for each initial law, as $n \to \infty$,
$$ \frac{1}{\sqrt n} \sum_{k=0}^{n-1} \bar f(X_k) \to N(0, \sigma^2) \quad \text{in law, with} \quad \sigma^2 = \frac{s^2}{\mathbb{E}_x[\tau_x^+]} . $$ {#eq:renw-chain-clt}
This is the **central limit theorem for Markov chains**. For $\sigma = 0$ the limit is the constant $0$.
:::

::: proof
Let $m = \mathbb{E}_x[\tau_x^+] < \infty$ and $T_n = \sum_{k<n} \bar f(X_k)$. First let the chain start at $x$. Let $Y_j$ be the sum of $\bar f$ over the excursion $j$ from $x$. By @prop:cmc-excursions-iid the $Y_j$ are i.i.d., and so are the lengths. The mean is $\mathbb{E}_x[Y_1] = m \, \pi(\bar f) = 0$ by @eq:cmc-excursion-measure and @eq:cmc-kac, and the variance is $s^2$. Let $N_n$ be the number of returns to $x$ up to the time $n$. The renewal times are the return times, and
$$ T_n = \sum_{j=1}^{N_n} Y_j + r_n , \qquad r_n = \sum_{k = n - A_n}^{n-1} \bar f(X_k) , $$ {#eq:renw-clt-split}
where $A_n$ is the time since the last visit to $x$.

*Step 1: the last excursion.* Let $h_i = \sum_{k<i} \bar f(X_k)$, and let $\varepsilon > 0$. We split by the time $n - i$ of the last visit and use the Markov property there:
$$ \mathbb{P}_x\big(|r_n| > \varepsilon \sqrt n\big) = \sum_{i=0}^{n} \mathbb{P}_x(X_{n-i} = x) \, \mathbb{P}_x\big(\tau_x^+ > i, \ |h_i| > \varepsilon \sqrt n\big) \le \sum_{i=0}^{\infty} \mathbb{P}_x\big(\tau_x^+ > i, \ |h_i| > \varepsilon \sqrt n\big) . $$
For each $i$ the term tends to $0$ as $n \to \infty$, and it is at most $\mathbb{P}_x(\tau_x^+ > i)$. The sum of these bounds is $m < \infty$. By dominated convergence $r_n / \sqrt n \to 0$ in probability.

*Step 2: the random count.* Let $\ell = \lfloor n / m \rfloor$ and $\Sigma_j = Y_1 + \cdots + Y_j$. We compare $\Sigma_{N_n}$ with $\Sigma_\ell$. Fix $\varepsilon, \delta > 0$. If $|N_n - \ell| \le \delta n$, then $|\Sigma_{N_n} - \Sigma_\ell|$ is at most the largest of $|\Sigma_j - \Sigma_\ell|$ for $|j - \ell| \le \delta n$. Kolmogorov's maximal inequality (@thm:slaw-maximal) on each side of $\ell$ gives
$$ \mathbb{P}_x\big( |\Sigma_{N_n} - \Sigma_\ell| > \varepsilon \sqrt n \big) \le \mathbb{P}_x\big( |N_n - \ell| > \delta n \big) + 2 \, \frac{\delta n s^2}{\varepsilon^2 n} . $$
The first term tends to $0$, since $N_n / n \to 1/m$ almost surely by @eq:renw-rate. The second is $2 \delta s^2 / \varepsilon^2$, and $\delta$ is free. So $(\Sigma_{N_n} - \Sigma_\ell)/\sqrt n \to 0$ in probability.

*Step 3: the limit.* For $s = 0$ all $Y_j$ are $0$ almost surely, so $\Sigma_\ell = 0$. For $s > 0$ the central limit theorem (@thm:clt) gives $\Sigma_\ell / \sqrt \ell \to N(0, s^2)$ in law. Also $\ell / n \to 1/m$. So $\Sigma_\ell / \sqrt n \to N(0, s^2 / m)$. By Steps 1 and 2 and Slutsky's theorem (@thm:wconv-slutsky), $T_n / \sqrt n$ has the same limit.

*Step 4: other starts.* Let the chain start from any initial law, and write $\mathbb{P}$ for its probability. The hitting time $\tau_x$ is finite almost surely (@prop:cmc-recurrent-closed). Given $\tau_x = i$, the path after $i$ is a chain from $x$, and $T_n$ for $n > i$ is the finite sum $h_i$ plus a copy of $T_{n-i}$ from $x$. So given $\tau_x = i$, $T_n / \sqrt n$ has the limit $N(0, \sigma^2)$ by Steps 1 to 3. The distribution functions converge at each point where that of the limit is continuous. Average over $i$ with the weights $\mathbb{P}(\tau_x = i)$, by dominated convergence.
:::

The proof does not use the convergence theorem, so the chain may be periodic. The condition @eq:renw-block-variance holds for each $f$ on a finite set, since the return times have geometric tails there. On an infinite set it can fail (@exr:renw-clt-infinite).

## Wet days in a winter

Now let the chain have the two states 0 and 1, with $P(0, 1) = a$ and $P(1, 0) = b$, and let $f = \mathbf{1}_{\{1\}}$ count the visits to 1. Let $a, b \in (0, 1]$ and $\lambda = 1 - a - b$.

::: example ex:renw-two-state (The variance for two states)
Here $\pi_0 = \pi(0) = \frac{b}{a + b}$ and $\pi_1 = \pi(1) = \frac{a}{a + b}$. Take $x = 0$. An excursion from $0$ is a single dry day with the probability $1 - a$. Else it has a number $H$ of wet days after the dry day, with $H$ geometric of parameter $b$. So the block sum is $Y = I H - \pi_1 (1 + I H) = \pi_0 \, I H - \pi_1$ with $\mathbb{P}(I = 1) = a$ and $I$ independent of $H$. Its variance is $s^2 = \pi_0^2 \operatorname{Var}(I H)$. With $\mathbb{E}[H] = \frac1b$ and $\mathbb{E}[H^2] = \frac{2 - b}{b^2}$ we get $\operatorname{Var}(I H) = \frac{a (2 - b) - a^2}{b^2} = \frac{a (1 + \lambda)}{b^2}$. The mean return time is $1/\pi_0$, so $\sigma^2 = \pi_0^3 \, a (1 + \lambda) / b^2$. Now $a \pi_0 = b \pi_1$ and $b = \pi_0 (a + b) = \pi_0 (1 - \lambda)$, and we get
$$ \sigma^2 = \pi_0 \pi_1 \, \frac{1 + \lambda}{1 - \lambda} . $$ {#eq:renw-two-state-variance}
For independent days $\lambda = 0$, and $\sigma^2 = \pi_0 \pi_1$ is the variance of one day.
:::

For the rain chain (@eq:cmc-rain-chain), $a = \frac{269}{2148}$ and $b = \frac12$. So $\pi_1 = 0.2003$ and $\lambda = 0.3748$, and $\sigma^2 \approx 0.1602 \cdot 2.199 \approx 0.3522$. In a winter of $90$ days the chain predicts a count (@fig:renw-clt) with the mean $18.0$ and the standard deviation $\sqrt{90 \cdot 0.3522} = 5.63$.

::: figure fig:renw-clt {fig=p4-renw-clt width=1.0 panels=2}
The number of wet days in a winter. (a) The histogram of the standardized count $(\text{count} - 90 \pi_1)/\sqrt{90 \sigma^2}$ for $20000$ simulated winters of the rain chain, with the normal density. (b) The counts of the $30$ winters of the record as dots, with the bands $18.0 \pm 5.63$ and $18.0 \pm 2 \cdot 5.63$ of the chain.
:::

The $30$ winters of the record [@noaaghcnd2026] have between $5$ and $32$ wet days. Their mean is $17.9$, which says little, since the chain was fitted to the same days. But the fit did not use the totals of the winters. The standard deviation of the $30$ totals is $7.07$, and the chain predicts $5.63$. The variance of the record is $1.6$ times the predicted one. In a simulation of $20000$ records of the chain (seed 5) only $2.5$ percent had a variance as large. So the winters seem to differ more than one chain for all winters allows.

::: check chk:renw-chain-clt
1. Let $a + b = 1$. Show that the days are then independent, and check @eq:renw-two-state-variance.
2. A chain has $a = b = 0.01$. About how many steps give the same precision for $\pi_1$ as 100 independent draws?
3. Let $a = b = 1$, so the chain switches in each step. What is $\sigma^2$, and how large is $T_n$?
:::
