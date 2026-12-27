---
title: Harmonic sums
---

## A product for a sum of dilations

Let $g$ be a function on $(0, \infty)$, and let $\lambda_k \in \mathbb{C}$ and $\mu_k > 0$ for $k$ in a finite or countable set. The sum
$$ G(x) = \sum_k \lambda_k \, g(\mu_k x) $$ {#eq:melh-harmonic-sum}
is a **harmonic sum** with the *base function* $g$, the *amplitudes* $\lambda_k$ and the *frequencies* $\mu_k$. The sum $D(x)$ of @sec:melh-opening has $g(x) = e^{-x}$, $\lambda_n = d(n)$ and $\mu_n = n$. The Mellin transform separates $g$ from the numbers $\lambda_k$ and $\mu_k$. The numbers go into a Dirichlet series.

::: theorem thm:melh-harmonic (Transform of a harmonic sum) {lean="none: Mathlib has the transform of a sum of exponentials as hasSum_mellin; the general base function comes with the Lean file of the volume"}
Let $g$ be locally integrable on $(0, \infty)$, and let $\sigma$ be a real number with
$$ \int_0^\infty |g(x)| \, x^{\sigma - 1} \, dx < \infty , \qquad \sum_k |\lambda_k| \, \mu_k^{-\sigma} < \infty . $$ {#eq:melh-harmonic-condition}

1. The series @eq:melh-harmonic-sum converges absolutely for almost every $x > 0$, and $G^*(s)$ converges absolutely for $\operatorname{Re} s = \sigma$. There
$$ G^*(s) = \Lambda(s) \, g^*(s) , \qquad \Lambda(s) = \sum_k \lambda_k \, \mu_k^{-s} . $$ {#eq:melh-harmonic}
2. If $g$ is also continuous with $|g(x)| \le C x^{-\sigma}$ for all $x > 0$, then the series converges absolutely for every $x > 0$, and $G$ is continuous.
:::

::: proof
*Part 1.* The substitution $y = \mu_k x$ gives $\int_0^\infty |g(\mu_k x)| \, x^{\sigma - 1} \, dx = \mu_k^{-\sigma} \int_0^\infty |g(y)| \, y^{\sigma - 1} \, dy$. So by @thm:fub-tonelli
$$ \int_0^\infty \sum_k |\lambda_k \, g(\mu_k x)| \, x^{\sigma - 1} \, dx = \sum_k |\lambda_k| \, \mu_k^{-\sigma} \int_0^\infty |g(y)| \, y^{\sigma - 1} \, dy < \infty . $$
Hence the series converges absolutely almost everywhere. By @thm:fub-fubini we may integrate term by term, and the rule for $g(\mu_k x)$ gives @eq:melh-harmonic.

*Part 2.* For $x \ge \alpha > 0$ we have $|\lambda_k \, g(\mu_k x)| \le C \, |\lambda_k| \, \mu_k^{-\sigma} \max(\alpha^{-\sigma}, x^{-\sigma})$. So on each interval $[\alpha, \beta]$ the series has a convergent majorant, and its sum is continuous.
:::

If the conditions hold for all $\sigma$ in an interval $(a, b)$, then $a < \operatorname{Re} s < b$ is in the fundamental strip of $G$. Then @thm:melh-converse applies to $G$, if the product $\Lambda(s) g^*(s)$ is small enough on vertical lines. For $\mu_n = n$ and $\lambda_n = 1$ we have $\Lambda = \zeta$, and @exr:psum-zeta-general of N8 has this case for even Schwartz functions.

The bound for $\zeta$ comes from Chapter 2. For each integer $m \ge 1$ there is a constant $K_m$ with
$$ |\zeta(s)| \le K_m \, |s|^{2m} \qquad \text{for } \tfrac32 - 2m \le \operatorname{Re} s \le 2 , \; |\operatorname{Im} s| \ge 1 . $$ {#eq:melh-zeta-bound}
Take @thm:eums-zeta with $N = 1$. The first sum is empty. The terms $\frac12$ and $\frac{1}{s - 1}$ are at most 1. The products $(s)_{2j-1}$ and $(s)_{2m}$ are polynomials in $s$ of a degree up to $2m$, and $|s| \ge 1$. In the integral $|\tilde B_{2m}(x) \, x^{-s-2m}| \le |B_{2m}| \, x^{-3/2}$ by @eq:eums-bernoulli-size. So every term is at most a constant times $|s|^{2m}$.

## Sums over divisors

::: proposition prop:melh-divisors (The sum over divisors) {lean="none: Mathlib has no expansion of a Lambert series at 0"}
As $x \to 0+$,
$$ \sum_{n=1}^\infty d(n) \, e^{-nx} = \frac{\gamma - \ln x}{x} + \frac14 - \frac{x}{144} + O(x^3) . $$ {#eq:melh-divisors}
:::

::: proof
Let $g(x) = e^{-x}$, $\lambda_n = d(n)$, $\mu_n = n$. For each $\sigma > 1$ both conditions of @thm:melh-harmonic hold, and $e^{-x} \le C_\sigma x^{-\sigma}$. So $D$ is continuous, and $D^*(s) = \Gamma(s) \zeta(s)^2$ for $\operatorname{Re} s > 1$, as in @eq:melh-divisor-transform. The function $\Gamma(s) \zeta(s)^2$ is meromorphic in the plane. We check the conditions of @thm:melh-converse with $M = \frac72$ and $c = 2$.

*The poles.* In $-\frac72 \le \operatorname{Re} s \le 2$ the poles can only be at $1$, $0$, $-1$, $-2$ and $-3$. None is on the line $\operatorname{Re} s = -\frac72$. At $s = -2$ there is no pole, because $\zeta(s)^2$ has a zero there.

*The size.* By @eq:melh-zeta-bound with $m = 3$, $|\zeta(s)|^2 \le K_3^2 \, |s|^{12}$ for $-\frac72 \le \operatorname{Re} s \le 2$ and $|t| \ge 1$, where $t = \operatorname{Im} s$. By @cor:eums-vertical, $|\Gamma(s)| \le K |t|^{3/2} e^{-\pi|t|/2}$ in the same region. The product is at most a constant times $|s|^{-2}$.

So $D(x)$ is the sum of the residues at $1$, $0$, $-1$ and $-3$ plus $O(x^{7/2})$. The first three are in @sec:melh-opening. The last one is $-\frac{x^3}{86400}$, and with the error it is $O(x^3)$.
:::

With larger $M$ we get more terms. For $j \ge 1$ the pole at $1 - 2j$ gives, with $\zeta(1 - 2j) = -\frac{B_{2j}}{2j}$, the term $-\frac{1}{(2j - 1)!} \big( \frac{B_{2j}}{2j} \big)^2 x^{2j-1}$. For each fixed $x$ these terms tend to $\infty$ in modulus, because $|B_{2j}|$ grows like $\frac{2 \, (2j)!}{(2\pi)^{2j}}$. So the full sum of residues diverges. The expansion is asymptotic, in the sense of @def:asxp-expansion, and @thm:melh-converse gives it for each finite $M$ only.

::: example ex:melh-theta (A sum with two terms)
Let $G(x) = \sum_{n \ge 1} e^{-n^2 x}$. Here $g(x) = e^{-x}$, $\lambda_n = 1$ and $\mu_n = n^2$, so $\Lambda(s) = \zeta(2s)$ and
$$ G^*(s) = \Gamma(s) \, \zeta(2s) \qquad (\operatorname{Re} s > \tfrac12) . $$
The factor $\zeta(2s)$ has a pole at $\frac12$ with the residue $\frac12$. The factor $\Gamma(s)$ has poles at $0, -1, -2, \dots$, but $\zeta(-2) = \zeta(-4) = \dots = 0$, so only $s = 0$ is left. The bounds are as in the last proof, for each $M$. With $\Gamma(\frac12) = \sqrt\pi$ and $\zeta(0) = -\frac12$
$$ \sum_{n=1}^\infty e^{-n^2 x} = \frac12 \sqrt{\frac{\pi}{x}} - \frac12 + O(x^M) \qquad \text{for each } M > 0 . $$ {#eq:melh-theta}
All later terms are 0. For $x = \frac12$ the sum is $0.7533141440$ and the two terms give $0.7533141373$. The transformation of theta (@prop:gz-theta) tells what is missing: with $\theta(\frac x\pi) = 1 + 2 G(x)$ the error is $\sqrt{\pi/x} \, \sum_{n \ge 1} e^{-\pi^2 n^2/x}$. For $x = \frac12$ this is $6.7 \cdot 10^{-9}$. It is smaller than every power of $x$, and no pole can show it.
:::

*Smooth cutoffs.* The number $-\frac{1}{12}$ in @thm:smby-smooth-cutoff has the same origin. Let $\eta$ be a smooth function with compact support on $[0, \infty)$ and $\eta(0) = 1$, and let $x = \frac1N$. The sum $\sum n \, \eta(nx)$ has the transform $\zeta(s - 1) \, \eta^*(s)$ for $\operatorname{Re} s > 2$. The pole of $\zeta(s - 1)$ at 2 gives $\eta^*(2) \, x^{-2} = N^2 \int_0^\infty y \, \eta(y) \, dy$. By @thm:melh-direct, $\eta^*$ has at $s = -k$ a simple pole with the residue $\frac{\eta^{(k)}(0)}{k!}$. So the pole at $0$ gives $\zeta(-1) = -\frac{1}{12}$, the pole at $-1$ gives $\zeta(-2) \, \eta'(0) \, x = 0$, and the pole at $-2$ gives $\zeta(-3) \, \frac{\eta''(0)}{2} \, x^2 = \frac{\eta''(0)}{240 N^2}$. These are the terms of the theorem in Chapter 3. Each term belongs to a pole.

## A sum that oscillates

Poles on a vertical line give a term that does not decay and does not converge.

::: example ex:melh-binary (A binary sum)
Let $x > 0$ and
$$ B(x) = \sum_{k=0}^\infty \big( 1 - e^{-x/2^k} \big) . $$ {#eq:melh-binary-sum}
About $\log_2 x$ of the terms are near 1, so $B(x)$ grows like $\log_2 x = \frac{\ln x}{\ln 2}$. We ask for the rest as $x \to \infty$.

*The transform.* Let $g(x) = 1 - e^{-x}$. Since $0 \le g(x) \le \min(1, x)$, its transform converges for $-1 < \operatorname{Re} s < 0$. The function $x g'(x) = x e^{-x}$ has the transform $\Gamma(s + 1)$, so $g^*(s) = -\frac{\Gamma(s + 1)}{s} = -\Gamma(s)$. With $\mu_k = 2^{-k}$ we have $\Lambda(s) = \sum_{k \ge 0} 2^{ks} = \frac{1}{1 - 2^s}$ for $\operatorname{Re} s < 0$. By @thm:melh-harmonic, $B$ is continuous (take $\sigma = -\frac12$ in part 2, since $\min(1, x) \le x^{1/2}$) and
$$ B^*(s) = -\frac{\Gamma(s)}{1 - 2^s} \qquad (-1 < \operatorname{Re} s < 0) . $$
Since $B$ is continuous and $B^*$ decays exponentially on $\operatorname{Re} s = -\frac12$, @thm:melh-inversion applies on this line.

*The poles.* For $x \to \infty$ we move the line to the right, to $\operatorname{Re} s = 1$. The denominator is 0 at the points $\chi_j = \frac{2\pi i j}{\ln 2}$ with $j \in \mathbb{Z}$. They are infinitely many, so @thm:melh-converse does not apply as it stands. But we can choose the horizontal sides of the rectangle halfway between two poles, at $\operatorname{Im} s = \pm \frac{(2n + 1)\pi}{\ln 2}$. There $2^s = -2^{\operatorname{Re} s}$, so $|1 - 2^s| > 1$, and the factor $\Gamma(s)$ makes the integrals over the sides tend to 0 for $n \to \infty$. The residues converge absolutely, since $|\Gamma(\chi_j)|$ decays exponentially in $|j|$ (@cor:eums-vertical).

*The residues.* At $s = 0$ we have $1 - 2^s = -s \ln 2 \, (1 + \frac{s \ln 2}{2} + O(s^2))$ and $\Gamma(s) = \frac1s - \gamma + O(s)$. So $B^*(s) x^{-s}$ is
$$ \frac{1}{\ln 2} \cdot \frac{1}{s^2} \Big( 1 - \gamma s - \frac{s \ln 2}{2} - s \ln x + O(s^2) \Big) , $$
and its residue is $-\log_2 x - \frac{\gamma}{\ln 2} - \frac12$. At $\chi_j$ with $j \ne 0$ the denominator has the derivative $-\ln 2$, and the residue is $\frac{1}{\ln 2} \Gamma(\chi_j) \, x^{-\chi_j}$ with $x^{-\chi_j} = e^{-2\pi i j \log_2 x}$.

*The integral on* $\operatorname{Re} s = 1$. Here $-\frac{1}{1 - 2^s} = \sum_{k \ge 1} 2^{-ks}$, and @eq:melh-exp-line turns the integral into $\sum_{k \ge 1} e^{-2^k x}$. We may exchange the sum and the integral, because $\sum_k 2^{-k} \int |\Gamma(1 + it)| \, dt < \infty$. When the line moves to the right, the residues get a minus sign. For every $x > 0$
$$ B(x) = \log_2 x + \frac{\gamma}{\ln 2} + \frac12 + P(\log_2 x) + \sum_{k=1}^\infty e^{-2^k x} , \qquad P(v) = -\frac{1}{\ln 2} \sum_{j \ne 0} \Gamma(\chi_j) \, e^{-2\pi i j v} . $$ {#eq:melh-binary}
The function $P$ has period 1 and mean value 0. It is not constant, because $\Gamma$ has no zeros, but it is small: $|P(v)| < 1.58 \cdot 10^{-6}$. @fig:melh-periodic shows it.
:::

::: figure fig:melh-periodic {fig=n23-melh-periodic width=0.85}
The difference $B(x) - \log_2 x - \frac{\gamma}{\ln 2} - \frac12$ for $16 \le x \le 128$ against $\log_2 x$. One period is a factor 2 in $x$. The amplitude is $1.57 \cdot 10^{-6}$. The points are computed from the sum @eq:melh-binary-sum, and the curve is the term with $j = \pm 1$ of $P$.
:::

The sum has a meaning in probability. Let the number of players be a Poisson variable with the mean $x$, and let each player toss a fair coin until the first tail. The number of players with more than $k$ tosses is Poisson with the mean $x/2^k$. So the longest game has more than $k$ tosses with the probability $1 - e^{-x/2^k}$, and $B(x)$ is its mean length.

::: pitfall pit:melh-limit (A table that shows a limit)
For $x = 10$, $100$ and $1000$ the difference $B(x) - \log_2 x$ is $1.332747$, $1.332745$ and $1.332747$. One would write that it tends to $1.33275$. It has no limit. The table cannot show this, because the term that oscillates has the size $10^{-6}$. The poles of $B^*$ on the line $\operatorname{Re} s = 0$ show it at once.
:::

::: check chk:melh-sums
1. Find $G^*$ for $G(x) = \sum_{n \ge 1} (-1)^{n-1} e^{-nx}$. Which poles are left, and what is $G(x)$ in closed form?
2. Let $\sigma(n)$ be the sum of the divisors of $n$. Show that $\sum \sigma(n) e^{-nx} = \frac{\pi^2}{6x^2} - \frac{1}{2x} + \frac{1}{24} + O(x^M)$ for each $M$. Use $\sum \sigma(n) n^{-s} = \zeta(s) \zeta(s - 1)$.
3. Replace 2 by 10 in @eq:melh-binary-sum. Is the term that oscillates larger or smaller?
:::
