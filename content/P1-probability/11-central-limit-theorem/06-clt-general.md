---
title: The theorem in general
---

The mgf proof covers dice, coins, exponential and Poisson variables, and each bounded variable. It does not cover a law with a finite variance and heavy tails, such as the Pareto law of @pit:clt-mgf-exists. The theorem is true for these laws as well. This section states it, explains the changes to the proof, and describes two extensions: summands with different laws, and summands with an infinite variance.

## Finite variance is enough

::: theorem thm:clt (Central limit theorem)
Let $X_1, X_2, \ldots$ be i.i.d. random variables with the mean $\mu$ and the variance $\sigma^2$, where $0 < \sigma^2 < \infty$. Let $S_n = X_1 + \cdots + X_n$. Then
$$ \frac{S_n - n\mu}{\sigma\sqrt n} \xrightarrow{d} Z , $$
where $Z$ is standard normal. The convergence of the distribution functions is uniform on $\mathbb{R}$.
:::

::: lean thm:clt
:::

The proof is the proof of @thm:clt-mgf with the characteristic function
$$ \psi_Y(t) = \mathbb{E}\big[e^{itY}\big] = \mathbb{E}[\cos tY] + i \, \mathbb{E}[\sin tY] $$
in place of the mgf. The four steps change as follows.

1. The function $\psi_Y$ exists for each law and each real $t$, because $|e^{itY}| = 1$. No condition on the tails is necessary.
2. For independent $Y_i$, the characteristic function of the sum is the product, by the same argument as for mgfs.
3. If $\mathbb{E}[Y] = 0$ and $\mathbb{E}[Y^2] = 1$, then $\psi_Y(s) = 1 - \frac{s^2}{2} + o(s^2)$. The proof uses the bound $|e^{ix} - 1 - ix + \frac{x^2}{2}| \le \min(\frac{|x|^3}{6}, x^2)$ and the dominated convergence theorem, and it needs only the second moment.
4. The standard normal law has $\psi_Z(t) = e^{-t^2/2}$. Lévy's continuity theorem says that $\psi_{Z_n}(t) \to \psi_Z(t)$ for each real $t$ implies $Z_n \xrightarrow{d} Z$.

@lem:clt-exp-limit holds for complex $c_n$, with the same proof, and step 3 gives $\psi_{Z_n}(t) = \psi_Y(\frac{t}{\sqrt n})^n \to e^{-t^2/2}$. The analysis of complex expectations and the proof of Lévy's theorem are in Volume P3. Billingsley's book has both [@billingsley1995].

The full proof is in the Lean library Mathlib. There the theorem is `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, with the same conditions: independence, one law and a finite second moment. Its proof follows the four steps above, with characteristic functions and Lévy's continuity theorem. The statement divides by $\sqrt n$ only, so its limit is normal with the variance $\sigma^2$; @prop:clt-affine turns it into @thm:clt. @exr:clt-lean uses it, and the notes give the related names.

## Why the normal law

The limit does not depend on the law of $X_1$. A short argument shows that, if there is a limit at all, it must be normal. Let $Z_n$ be the standardized sum of $X_1, \ldots, X_n$, and let $Z_n'$ be the standardized sum of $X_{n+1}, \ldots, X_{2n}$. These two are independent and have the same law, and
$$ Z_{2n} = \frac{Z_n + Z_n'}{\sqrt 2} . $$
If $Z_n$ converges in distribution to $W$, the two sides tend to $W$ and to $\frac{W + W'}{\sqrt2}$, with $W'$ an independent copy of $W$. So the limit has the property that $W$ and $\frac{W + W'}{\sqrt 2}$ have the same law. The standard normal law has this property: by @thm:mgf-sum-independent and @prop:mgf-normal, the mgf of $\frac{W + W'}{\sqrt2}$ is $(e^{t^2/4})^2 = e^{t^2/2}$. Among the laws with the mean 0 and the variance 1, it is the only one, and @exr:clt-fixed-point proves this for laws with an mgf. So the normal law is the only fixed point of the operation "add two copies and rescale", and the central limit theorem says that this operation moves each law with a finite variance to it.

## Summands with different laws

Sums of errors in measurements, of incomes and of the heights of plants rarely have one law for each term. The theorem still holds when no single term is a large part of the sum. Let $X_1, X_2, \ldots$ be independent with the means $\mu_k$ and the finite variances $\sigma_k^2$, and let
$$ s_n^2 = \sigma_1^2 + \cdots + \sigma_n^2 = \operatorname{Var}(S_n) . $$
In 1922, Lindeberg proved the following theorem [@lindeberg1922]. Suppose that for each $\varepsilon > 0$,
$$ \frac{1}{s_n^2} \sum_{k=1}^n \mathbb{E}\big[(X_k - \mu_k)^2 \, \mathbf{1}\{|X_k - \mu_k| > \varepsilon s_n\}\big] \to 0 . $$ {#eq:clt-lindeberg}
Then $\frac{S_n - \mathbb{E}[S_n]}{s_n} \xrightarrow{d} Z$. The condition says that the terms that are large compared with $s_n$ carry only a small part of the variance. For i.i.d. variables it holds, because the sum is $\frac{1}{\sigma^2}\mathbb{E}[(X_1 - \mu)^2; |X_1 - \mu| > \varepsilon\sigma\sqrt n]$, which tends to 0. If all the $|X_k - \mu_k|$ are at most a constant $C$ and $s_n \to \infty$, then each indicator is 0 once $\varepsilon s_n > C$, and the condition holds. Lyapunov's condition of 1901 is easier to check, and it implies Lindeberg's: for some $\delta > 0$,
$$ \frac{1}{s_n^{2+\delta}} \sum_{k=1}^n \mathbb{E}\big[|X_k - \mu_k|^{2+\delta}\big] \to 0 . $$
@exr:clt-lindeberg proves this implication.

::: example ex:clt-records (Records in a random order)
Put the numbers $1, \ldots, n$ in a uniformly random order. Position $k$ is a record when its number is larger than all the numbers before it. Let $I_k$ be the indicator of this event. The largest of the first $k$ numbers is equally likely to be at each of the $k$ positions, so $\mathbb{P}(I_k = 1) = \frac1k$. The $I_k$ are independent. The number of records $R_n = I_1 + \cdots + I_n$ has
$$ \mathbb{E}[R_n] = \sum_{k=1}^n \frac1k \approx \ln n + 0.58 , \qquad s_n^2 = \sum_{k=1}^n \frac1k\Big(1 - \frac1k\Big) \approx \ln n - 1.07 . $$
The $I_k$ have different laws, but they are bounded and $s_n \to \infty$. By Lindeberg's theorem, $\frac{R_n - \ln n}{\sqrt{\ln n}}$ is approximately standard normal. The change from $\mathbb{E}[R_n]$ and $s_n$ to $\ln n$ and $\sqrt{\ln n}$ is allowed by @prop:clt-affine, since the differences are bounded. For $n = 10^6$, the mean is $14.4$ and the standard deviation is $3.6$: a million random numbers have few records.
:::

## Infinite variance

The conditions of @thm:clt are close to necessary. If the variance is infinite, the standardization does not exist, and the sums behave in a different way.

::: pitfall pit:clt-infinite-variance (Heavy tails break the theorem)
Let $X_1, X_2, \ldots$ be i.i.d. with the standard Cauchy law (@def:cauchy-law), with the density $\frac{1}{\pi(1 + x^2)}$. It has no mean. Its characteristic function is $e^{-|t|}$, so the mean $\overline{X}_n$ has the characteristic function $(e^{-|t|/n})^n = e^{-|t|}$. Thus $\overline{X}_n$ has the standard Cauchy law for each $n$. The average of a million Cauchy variables is as spread out as one of them. No centring and scaling with $\sqrt n$ makes $S_n$ normal. For a Pareto law with the density $\alpha x^{-\alpha-1}$ on $[1, \infty)$ and $1 < \alpha < 2$, the mean is finite but the variance is infinite. Then $S_n - n\mu$ grows like $n^{1/\alpha}$, faster than $\sqrt n$, and the limit is a skewed law with heavy tails. In data with heavy tails, such as the sizes of cities or of insurance claims, the normal approximation can be badly wrong.
:::

The possible limits of $\frac{S_n - b_n}{a_n}$ for i.i.d. summands are the stable laws. The normal law is the stable law of index 2; the Cauchy law has the index 1. Paul Lévy and Aleksandr Khinchin described all of them in the 1930s, and Volume P3 returns to them.

::: check chk:clt-general
1. Does @thm:clt apply to the Pareto law with the density $3x^{-4}$ on $[1, \infty)$? Does @thm:clt-mgf apply?
2. Let $X_k$ be independent, with $X_k = \pm k$ with the probabilities $\frac12$. Compute $s_n^2$, and check Lyapunov's condition with $\delta = 1$.
3. Let $X_1$ be normal with the variance 1 and $X_k = 0$ for $k \ge 2$. Is Lindeberg's condition true? Is $\frac{S_n}{s_n}$ normal?
:::
