---
title: "Link: the strong law of large numbers"
---

P1 stated the strong law of large numbers (@thm:strong-law) and proved it only under a bounded fourth moment. Now we have the tools for the full proof. @fig:fub-strong-law shows what the law says for the digits of @thm:fub-binary-digits: for almost every $x$, the share of ones among the first $n$ digits tends to $\frac12$.

::: figure fig:fub-strong-law {fig=n6-fub-strong-law width=0.95}
The running means $(d_1 + \cdots + d_n)/n$ of the binary digits of three random numbers $x$, for $n$ from $1$ to $4000$ on a logarithmic scale. They settle at $\frac12$. The dashed curves are $\frac12 \pm \frac{1}{\sqrt n}$, two standard deviations of the mean.
:::

## Etemadi's proof {#sec:fub-strong-law-proof link=P1}

### The theorem

Etemadi found a proof that needs only pairwise independence [@etemadi1981]. It uses truncation, Chebyshev's inequality along a sparse sequence, the lemma of Borel and Cantelli, and one trick with monotone sums.

::: theorem thm:fub-strong-law (Strong law of large numbers)
Let $X_1, X_2, \dots$ be pairwise independent random variables with one common law and $\mathbb{E}[|X_1|] < \infty$, and let $\mu = \mathbb{E}[X_1]$. Then $\frac1n (X_1 + \cdots + X_n) \to \mu$ almost surely.
:::

Independent variables are pairwise independent, so this proves @thm:strong-law.

### The proof

::: proof
Step 0: we may take $X_i \ge 0$. The variables $X_i^+$ are again pairwise independent with one common law, and so are the $X_i^-$. If the theorem holds for both, it holds for $X_i = X_i^+ - X_i^-$.

Step 1: truncation. Let $Y_i = X_i \mathbf{1}_{\{X_i \le i\}}$ and $T_n = Y_1 + \cdots + Y_n$. For $t \in (i - 1, i]$ we have $\mathbb{P}(X_1 > i) \le \mathbb{P}(X_1 > t)$, so by @prop:fub-tail-formula
$$ \sum_{i \ge 1} \mathbb{P}(X_i \ne Y_i) = \sum_{i \ge 1} \mathbb{P}(X_1 > i) \le \int_0^\infty \mathbb{P}(X_1 > t) \, dt = \mathbb{E}[X_1] < \infty . $$
By @prop:mct-borel-cantelli, almost surely $X_i = Y_i$ for all large $i$. So it is enough to show $T_n / n \to \mu$ almost surely.

Step 2: the means. $\mathbb{E}[Y_i] = \mathbb{E}[X_1 \mathbf{1}_{\{X_1 \le i\}}]$ increases to $\mu$ by @thm:mct-monotone. So the averages $\mathbb{E}[T_n] / n$ also tend to $\mu$.

Step 3: a sparse sequence. Fix $\alpha > 1$ and let $k_n = \lfloor \alpha^n \rfloor$. The $Y_i$ are pairwise independent, so their covariances vanish (@thm:expectation-product-independent), and @thm:variance-of-sum gives $\operatorname{Var}(T_k) = \sum_{i \le k} \operatorname{Var}(Y_i) \le \sum_{i \le k} \mathbb{E}[Y_i^2]$. Let $\varepsilon > 0$. By Chebyshev's inequality (@thm:chebyshev-inequality), and with the sums exchanged as Tonelli's theorem allows for terms $\ge 0$,
$$ \sum_{n \ge 1} \mathbb{P}\big(|T_{k_n} - \mathbb{E}[T_{k_n}]| > \varepsilon k_n\big) \le \frac{1}{\varepsilon^2} \sum_{n \ge 1} \frac{1}{k_n^2} \sum_{i \le k_n} \mathbb{E}[Y_i^2] = \frac{1}{\varepsilon^2} \sum_{i \ge 1} \mathbb{E}[Y_i^2] \sum_{n : k_n \ge i} \frac{1}{k_n^2} . $$
Since $\alpha^n \ge k_n \ge \frac{\alpha^n}{2}$, the inner sum is at most $\sum_{n : \alpha^n \ge i} 4 \alpha^{-2n} \le \frac{c}{i^2}$ with $c = \frac{4}{1 - \alpha^{-2}}$. Next, Tonelli's theorem for the sum and the expectation gives
$$ \sum_{i \ge 1} \frac{\mathbb{E}[Y_i^2]}{i^2} = \mathbb{E}\Big[ X_1^2 \sum_{i \ge \max(X_1, 1)} \frac{1}{i^2} \Big] \le \mathbb{E}\Big[ X_1^2 \cdot \frac{2}{\max(X_1, 1)} \Big] \le 2 \, \mathbb{E}[X_1] < \infty , $$
where we used $\sum_{i \ge j} \frac{1}{i^2} \le \frac{2}{j}$ with $j$ the least integer $\ge \max(X_1, 1)$. So the series of probabilities converges, and by @prop:mct-borel-cantelli, almost surely $|T_{k_n} - \mathbb{E}[T_{k_n}]| \le \varepsilon k_n$ for all large $n$. Take $\varepsilon = \frac1r$ for $r = 1, 2, \dots$: a countable union of null sets is null. With Step 2, $T_{k_n} / k_n \to \mu$ almost surely.

Step 4: between the terms of the sequence. Since $Y_i \ge 0$, $T_m$ increases with $m$. For $k_n \le m \le k_{n+1}$,
$$ \frac{T_{k_n}}{k_{n+1}} \le \frac{T_m}{m} \le \frac{T_{k_{n+1}}}{k_n} . $$
As $n \to \infty$, $\frac{k_{n+1}}{k_n} \to \alpha$, so almost surely $\frac{\mu}{\alpha} \le \liminf_m \frac{T_m}{m} \le \limsup_m \frac{T_m}{m} \le \alpha \mu$. Take $\alpha = 1 + \frac1r$ for $r = 1, 2, \dots$. Then $T_m / m \to \mu$ almost surely.
:::

### Normal numbers

For the digits of $x \in [0, 1)$, the theorem says that $\frac1n (d_1(x) + \cdots + d_n(x)) \to \frac12$ for almost every $x$. Borel proved this in 1909 [@borel1909]. The Go tests check it for one stream of $2^{20}$ random digits, whose mean is within $0.005$ of $\frac12$. The same argument for blocks of digits, and for every base, shows that almost every number is normal: each block of $j$ digits in base $b$ appears with the frequency $b^{-j}$ (@exr:fub-normal).

::: check chk:fub-strong-law
1. In Step 1, why can we replace $\mathbb{P}(X_i > i)$ by $\mathbb{P}(X_1 > i)$?
2. Find $k_1, \dots, k_5$ for $\alpha = 1.5$. Why is the sequence $k_n$ called sparse?
3. Where does the proof use that the $X_i \ge 0$, after Step 0?
:::
