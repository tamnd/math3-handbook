---
title: Examples and failures
---

This section applies @thm:lind-lindeberg-feller to the arrays of @sec:lind-arrays. Two of them satisfy Lindeberg's condition. The other two fail it in different ways, and their sums have other limits.

## Cycles, records and weighted signs

::: example ex:lind-cycles-clt (Cycles and records)
In the cycle array, each term $(I_k - 1/k)/s_n$ is bounded by $1/s_n$, and $s_n \to \infty$. By part 4 of @prop:lind-lyapunov-implies and @thm:lind-lindeberg-feller,
$$ \frac{K_n - H_n}{s_n} \Rightarrow Z . $$
Since $H_n - \log n \to 0.5772$ and $s_n / \sqrt{\log n} \to 1$, @prop:clt-affine also gives $(K_n - \log n)/\sqrt{\log n} \Rightarrow Z$. The record count $R_n$ has the same law, so this proves the claim of @ex:clt-records. The convergence is slow. The Go program computes the exact distance $d_n = \sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ from the law of @alg:lind-cycles:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $d_n$ | $0.18195$ | $0.13141$ | $0.10574$ | $0.08946$ | $0.08000$ |
| $d_n s_n$ | $0.2137$ | $0.2477$ | $0.2556$ | $0.2553$ | $0.2586$ |

The product $d_n s_n$ settles near $0.26$, so $d_n$ falls like $1/\sqrt{\log n}$. Most of the distance comes from the jumps of the distribution function of $K_n$, which is a lattice variable with the spread $s_n$.
:::

::: example ex:lind-weighted-signs (Weighted signs)
Let $S_n = \sum_{k \le n} a_k \varepsilon_k$ with fair signs and $s_n^2 = \sum_{k \le n} a_k^2 > 0$. Each term $a_k \varepsilon_k / s_n$ has the fixed size $\lvert a_k \rvert / s_n$, so
$$ L_n(\varepsilon) = \frac{1}{s_n^2} \sum_{k \le n, \ \lvert a_k \rvert > \varepsilon s_n} a_k^2 . $$
If $\max_{k \le n} \lvert a_k \rvert / s_n \to 0$, then $L_n(\varepsilon) = 0$ for large $n$, and $S_n / s_n \Rightarrow Z$. This covers $a_k = k^b$ for each $b \ge -\frac12$: then $s_n^2 \to \infty$, and $\max_k a_k^2$ is $1$ for $b \le 0$ and $n^{2b}$ for $b > 0$, which is small compared with $s_n^2$. If the ratio does not tend to $0$, Feller's condition fails, and the theorem says nothing. For $a_k = 2^k$, @exr:lind-binary-signs shows that $S_n / s_n$ tends to the uniform law on $[-\sqrt{3}, \sqrt{3}]$.
:::

## One heavy term

In the heavy array, the row $n$ has $n$ fair signs times $1/(2\sqrt{n})$ and one more fair sign $\eta$ times $\sqrt{3}/2$. The first part of the sum, $T_n = \sum_{k \le n} \varepsilon_k / (2\sqrt{n})$, tends to $N(0, \frac14)$ by @thm:chf-clt. It is independent of $\eta$. So $S_n = T_n + (\sqrt{3}/2) \eta$ tends to the mixture
$$ \frac12 N\Big(-\frac{\sqrt3}{2}, \frac14\Big) + \frac12 N\Big(\frac{\sqrt3}{2}, \frac14\Big) , $$
which has the mean $0$ and the variance $\frac14 + \frac34 = 1$, but is not normal. The Go program computes the exact distances, on a grid of step $0.01$:

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| distance from $\Phi$ | $0.1200$ | $0.0921$ | $0.0830$ |
| distance from the mixture | $0.0601$ | $0.0183$ | $0.0059$ |

On a finer grid, the distance between the mixture and $\Phi$ is $0.0782$. Distribution functions hide the difference well, but the densities do not: the mixture has the density $0.1780$ at $0$, against $0.3989$ for the normal law. @fig:lind-failure shows both.

::: figure fig:lind-failure {fig=p3-lind-failure width=1.0 panels=2}
The array with one heavy term. (a) The distribution function of $S_{1000}$ (thin line), the mixture limit (thick line) and $\Phi$ (dashed). The first two almost coincide. (b) The density of the mixture, with two modes near $\pm\sqrt{3}/2$, against the standard normal density (dashed), and a histogram of $10^5$ simulated values of $S_{1000}$.
:::

For this array, $L_n(\varepsilon) \ge \frac34$ for each $\varepsilon < \sqrt{3}/2$, since the heavy term always exceeds $\varepsilon$. Feller's condition fails too. Now replace $\eta \sqrt{3}/2$ by an independent $N(0, \frac34)$ variable $W$. Lindeberg's sum still has $L_n(\varepsilon) \ge \frac34 \mathbb{P}(\lvert W \rvert > \varepsilon)$ for small $\varepsilon$, which does not tend to $0$. But $S_n = T_n + W$ tends to $N(0, \frac14) * N(0, \frac34) = N(0, 1)$. So the central limit theorem can hold without Lindeberg's condition, and part 2 of @thm:lind-lindeberg-feller needs Feller's condition.

## Rare large values

::: example ex:lind-rare (Variance from rare values)
Let $Y_k = \pm k$ with the probability $1/(2k^2)$ each, and $Y_k = 0$ otherwise, independent. Each $Y_k$ has the variance $1$, so $s_n = \sqrt{n}$, and the shares $1/n$ satisfy Feller's condition. As @sec:lind-condition computes, $L_n(\varepsilon) = 1 - \lfloor \varepsilon \sqrt{n} \rfloor / n \to 1$, and Lindeberg's condition fails. So by part 2 of @thm:lind-lindeberg-feller, $S_n / \sqrt{n}$ does not tend to $N(0, 1)$.

In fact $S_n / \sqrt{n} \to 0$ almost surely. Since $\sum_k \mathbb{P}(Y_k \ne 0) = \sum_k 1/k^2 < \infty$, the first lemma of Borel and Cantelli (@thm:borel-cantelli-first) says that almost surely only finitely many $Y_k$ are not $0$. On that event $S_n$ is constant for large $n$, and $S_n / \sqrt{n} \to 0$.
:::

The variance of $S_n$ is $n$, but it sits on events of small probability. The right scale for $S_n$ is not $s_n$ here. When the variance is infinite, there is no $s_n$ at all. @sec:lind-stable shows that sums of Pareto variables then need the scale $n^{1/\alpha}$, and their limits are stable laws, not normal ones.

::: check chk:lind-examples
1. For $a_k = 1/\sqrt{k}$, decide whether $S_n / s_n \Rightarrow Z$.
2. In the heavy array, compute $\mathbb{P}(S_n > 0)$ in the limit, and compare it with $\frac12$. Why is the comparison useless for detecting the failure?
3. In @ex:lind-rare, compute $\mathbb{P}(Y_k = 0 \text{ for all } k \ge 2)$.
:::
