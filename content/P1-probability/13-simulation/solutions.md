---
title: Solutions
---

## Check yourself

::: answer chk:sim-generators
1. From 0 the states are $0, 1, 6, 7, 4, 5, 2, 3$ and then 0 again. So the period is 8, the full period for the modulus 8.
2. The generator has at most $2^{32} \approx 4.3 \cdot 10^9$ states, so its period is at most this number by @prop:sim-period. After that many numbers the sequence repeats, and the rest of the run copies its start. The samples are not independent, and the error bars are false.
3. A fixed seed makes a run reproducible: a failure can be run again and found. A fixed seed does not show that the code works for other seeds, and a test that passes for one seed can pass by luck.
:::

::: answer chk:sim-inverse
1. $F(x) = x^3$ on $[0, 1]$, so $F^{-1}(u) = u^{1/3}$, and $0.125^{1/3} = 0.5$.
2. $F^{-1}(u) = u^{1/n}$, so $X = U^{1/n}$ has the law of the maximum.
3. The distribution function of the die is $F(x) = \lfloor x \rfloor / 6$ for $0 \le x \le 6$. So $F^{-1}(u) = \min\{k : k/6 \ge u\} = \lceil 6u \rceil$. For $u$ that is not a multiple of $\frac16$, $\lceil 6u \rceil = \lfloor 6u \rfloor + 1$. These multiples have the probability 0, so $X = F^{-1}(U)$ with probability 1. For $U = 0$, which `Float64` can return, the program gives 1, a value of the die.
:::

::: answer chk:sim-discrete
1. The partial sums are $0.1$, $0.3$ and $1$. So $U = 0.05$ gives 0, $U = 0.25$ gives 1, and $U = 0.95$ gives 2. The value $k$ needs $k + 1$ comparisons, and the mean is $1 \cdot 0.1 + 2 \cdot 0.2 + 3 \cdot 0.7 = 2.6$.
2. Column 0 gives 0. Column 1 gives 1 with the probability $0.6$ and 0 with $0.4$. Column 2 gives 2 with $0.3$ and 1 with $0.7$. Each column has the probability $\frac13$, so the law is $\left(\frac{1.4}{3}, \frac{1.3}{3}, \frac{0.3}{3}\right) = \left(\frac{7}{15}, \frac{13}{30}, \frac{1}{10}\right) \approx (0.4667, 0.4333, 0.1)$.
3. Each step of the construction finishes one short column, and it fills the top of that column from one tall column. After that the column is not touched again. So each column holds its own value and at most one alias.
:::

::: answer chk:sim-rejection
1. The rate of acceptance is $\frac1M = 0.4$, so $M = 2.5$. The number of rounds $N$ is geometric, and $\mathbb{P}(N > 3) = 0.6^3 = 0.216$.
2. $f(x) = 6x(1 - x)$ has its largest value $\frac32$ at $x = \frac12$, so the best $M$ is $1.5$.
3. Where $f(Y) \ge 1$, the test $V \le f(Y)$ always accepts, so the output has a density proportional to $\min(f, 1)$ and not to $f$. The envelope must satisfy $f \le M g$, as in @eq:sim-envelope.
:::

::: answer chk:sim-normal
1. $R = \sqrt{-2 \ln e^{-2}} = 2$ and the angle is $2\pi \cdot \frac14 = \frac\pi2$. So $(Z_1, Z_2) = (2 \cos \frac\pi2, 2 \sin \frac\pi2) = (0, 2)$.
2. $X = 5 + 2Z$, since the variance 4 is the square of the standard deviation 2 (@thm:normal-affine).
3. The rate of acceptance is the area of the disk over the area of the square, $\frac\pi4 \approx 0.785$. So a fraction $1 - \frac\pi4 \approx 0.215$ is rejected.
:::

::: answer chk:sim-monte-carlo
1. The standard error is $2 / \sqrt{10^4} = 0.02$, and the interval is $3.2 \pm 1.96 \cdot 0.02 = [3.161, 3.239]$. A half-width of $0.01$ needs $n = (1.96 \cdot 2 / 0.01)^2 = 392^2 = 153664$ samples.
2. The pair mean is $A = \frac12 (\sqrt U + \sqrt{1 - U})$. The function $\sqrt u$ is increasing, so $\rho \le 0$ by @prop:sim-antithetic, and $\operatorname{Var}(A) \le \frac{\sigma^2}{2}$, the variance with two independent samples. In numbers, $\sigma^2 = \frac12 - \frac49 = \frac1{18}$ and $\operatorname{Cov}(\sqrt U, \sqrt{1 - U}) = \frac\pi8 - \frac49 \approx -0.0517$, so $\rho \approx -0.93$. The antithetic pair is about 14 times better than two independent samples.
3. Also 98 percent. The control $1 - u$ is an affine function of $u$, so its correlation with $e^U$ has the same size and the opposite sign, and $v(b^*) = \sigma^2 (1 - \rho^2)$ in @eq:sim-control depends only on $\rho^2$. The best $b^*$ changes its sign.
:::

::: answer chk:sim-metropolis
1. From $i$ to $j$: $\min(1, 0.04 / 0.1) = 0.4$. From $j$ to $i$: $\min(1, 0.1 / 0.04) = 1$.
2. The algorithm uses $\pi$ only through the ratio $\pi(j) / \pi(i)$, and the constant cancels in this ratio.
3. Not always. A high rate of acceptance usually means small steps, and a chain with small steps moves slowly through the space. The chain with $w = 0.5$ in @ex:sim-two-humps accepts 91.5 percent of its proposals and has the worst mean.
:::

::: answer chk:sim-testing
1. $E_i = 100$, and $X^2 = (100 + 100 + 0 + 25 + 25 + 0) / 100 = 2.5$. With $k - 1 = 5$ degrees of freedom the 95 percent point is $11.07$, so the test does not reject the fair die.
2. $D_{400} > 1.36 / \sqrt{400} = 0.068$.
3. The points satisfy $x_{(k)} \approx 3 + 2 z_k$, where $z_k$ are the normal quantiles. So the sample looks like a sample of $3 + 2Z$, that is of $\mathcal N(3, 4)$, with the mean 3 and the standard deviation 2.
:::

## Exercises

::: solution exr:sim-inverse-practice
1. $F(x) = x^2$, so $F^{-1}(u) = \sqrt u$, and $u = 0.25$ gives $0.5$.
2. Solve $u = \frac12 + \frac1\pi \arctan x$: $F^{-1}(u) = \tan\big(\pi (u - \frac12)\big)$, and $u = 0.25$ gives $\tan(-\frac\pi4) = -1$.
3. Solve $u = 1 / (1 + e^{-x})$: $e^{-x} = (1 - u)/u$, so $F^{-1}(u) = \ln \frac{u}{1 - u}$, and $u = 0.25$ gives $\ln \frac13 \approx -1.0986$.
:::

::: solution exr:sim-lcg-hand
With $a = 3$ the states are $1, 3, 2, 6, 4, 5, 1$, so the period is 6. With $a = 2$ they are $1, 2, 4, 1$, and the period is 3. From the seed 0 the generator stays at 0, with the period 1. Since $x_k = a^k x_0 \bmod 7$, the period from a seed $x_0 \ne 0$ is the smallest $k \ge 1$ with $a^k \equiv 1 \pmod 7$. The powers give the periods 1, 3, 6, 3, 6, 2 for $a = 1, \dots, 6$. So $a = 3$ and $a = 5$ give the period 6. They are the primitive roots modulo 7.
:::

::: solution exr:sim-discrete-order
1. The partial sums are $0.1, 0.3, 0.6, 1$. So $U = 0.35$ gives 3 and $U = 0.72$ gives 4.
2. In the order 1, 2, 3, 4 the value $k$ needs $k$ comparisons, and the mean is $\sum_k k \cdot \frac{k}{10} = \frac{1 + 4 + 9 + 16}{10} = 3$. In the order 4, 3, 2, 1 the value 4 needs one comparison, 3 needs two, and so on, and the mean is $1 \cdot 0.4 + 2 \cdot 0.3 + 3 \cdot 0.2 + 4 \cdot 0.1 = 2$. The second order gives other values for some $U$, but the same law. A search in the order of decreasing probability is the fastest.
:::

::: solution exr:sim-sample-size
The half-width is $1.96 \sqrt{p(1 - p)/n}$. For $p = 0.3$ and the half-width $0.005$, $n = 1.96^2 \cdot 0.21 / 0.005^2 \approx 32270$. Since $p(1 - p) \le \frac14$, the number $n = 1.96^2 \cdot 0.25 / 0.005^2 = 38416$ is enough for every $p$. Half the width needs four times as many samples.
:::

::: solution exr:sim-chi-squared-hand
The expected counts are $(500, 300, 200)$, and
$$ X^2 = \frac{40^2}{500} + \frac{20^2}{300} + \frac{20^2}{200} = 3.2 + 1.33 + 2 = 6.53 . $$
With $k - 1 = 2$ degrees of freedom the 95 percent point is $5.99$. So the test rejects the law at the level $0.05$.
:::

::: solution exr:sim-alias-hand
The heights are $h = \left(2, \frac43, \frac13, \frac13\right)$, with Small $= [2, 3]$ and Large $= [0, 1]$.

1. $s = 3$, $l = 1$: $\mathrm{Prob}(3) = \frac13$, $\mathrm{Alias}(3) = 1$, and $h(1) = \frac43 - \frac23 = \frac23$. Column 1 moves to Small $= [2, 1]$.
2. $s = 1$, $l = 0$: $\mathrm{Prob}(1) = \frac23$, $\mathrm{Alias}(1) = 0$, and $h(0) = 2 - \frac13 = \frac53$.
3. $s = 2$, $l = 0$: $\mathrm{Prob}(2) = \frac13$, $\mathrm{Alias}(2) = 0$, and $h(0) = \frac53 - \frac23 = 1$. Column 0 stays in Large.
4. Small is empty, so $\mathrm{Prob}(0) = 1$ and $\mathrm{Alias}(0) = 0$.

The table is $\mathrm{Prob} = \left(1, \frac23, \frac13, \frac13\right)$ and $\mathrm{Alias} = (0, 0, 0, 1)$. By @eq:sim-alias-law, the value 0 gets $\frac14 \left(1 + \frac13 + \frac23\right) = \frac12$ from the columns 0, 1 and 2. The value 1 gets $\frac14 \left(\frac23 + \frac23\right) = \frac13$ from the columns 1 and 3. The values 2 and 3 get $\frac14 \cdot \frac13 = \frac1{12}$ each.
:::

::: solution exr:sim-integral-transform
First let $0 < u < 1$ and $y = F^{-1}(u)$. We show $F(y) = u$. By the switching rule with $x = y$, $u \le F(y)$. Each $x < y$ has $F(x) < u$, again by the switching rule. Since $F$ is continuous, $F(y) = \lim_{x \uparrow y} F(x) \le u$. So $F(y) = u$.

Now the switching rule gives $\{F(X) \ge u\} = \{X \ge y\}$. So
$$ \mathbb{P}(F(X) \ge u) = 1 - \mathbb{P}(X < y) = 1 - F(y) = 1 - u , $$
where $\mathbb{P}(X < y) = \mathbb{P}(X \le y) = F(y)$ because $F$ has no jump at $y$. So $\mathbb{P}(F(X) < u) = u$ for all $u \in (0, 1)$. The events $\{F(X) < u + \frac1n\}$ decrease to $\{F(X) \le u\}$, so $\mathbb{P}(F(X) \le u) = \lim_n (u + \frac1n) = u$ by the continuity of probability (@thm:continuity-of-probability). For $u$ near 1 use the limit through numbers below 1, and $F(X) \in [0, 1]$ with $\mathbb{P}(F(X) = 0) = \mathbb{P}(F(X) = 1) = 0$ by the same formula. This is the distribution function of the uniform law on $(0, 1)$.
:::

::: solution exr:sim-antithetic-square
1. $\operatorname{Var}(U^2) = \frac15 - \frac19 = \frac4{45}$, so the plain mean of $2n$ samples has the variance $\frac{4}{45 \cdot 2n} = \frac{2}{45 n}$.
2. The pair mean is $A = \frac12 \big(U^2 + (1 - U)^2\big) = U^2 - U + \frac12$. Then $\operatorname{Var}(A) = \mathbb{E}[(U^2 - U)^2] - \left(\frac13 - \frac12\right)^2 = \frac1{30} - \frac1{36} = \frac1{180}$. With $n$ pairs the variance is $\frac1{180 n}$, eight times smaller than $\frac{2}{45 n} = \frac{8}{180 n}$.
3. For $h(u) = (u - \frac12)^2$, $h(1 - U) = h(U)$, so $\rho = 1$ and $\operatorname{Var}(A) = \sigma^2 = \frac1{80} - \frac1{144} = \frac1{180}$. Two independent samples give $\frac{\sigma^2}{2} = \frac1{360}$, so the antithetic pairs are twice worse. The function is not monotone, and @prop:sim-antithetic does not apply.
:::

::: solution exr:sim-metropolis-hand
The ratios are $\pi(j)/\pi(i) = j/i$. From 1 the move to 2 is accepted, and the move to 0 is rejected. The matrix is
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 & 0 \\ \frac14 & \frac14 & \frac12 & 0 \\ 0 & \frac13 & \frac16 & \frac12 \\ 0 & 0 & \frac38 & \frac58 \end{pmatrix} . $$
For example $P(3, 2) = \frac12 \cdot \frac23$ and $P(4, 3) = \frac12 \cdot \frac34$. With $\pi = \frac1{10}(1, 2, 3, 4)$: $\pi(1) P(1, 2) = \frac1{20} = \pi(2) P(2, 1)$, $\pi(2) P(2, 3) = \frac1{10} = \pi(3) P(3, 2)$, and $\pi(3) P(3, 4) = \frac3{20} = \pi(4) P(4, 3)$. So $\pi$ is stationary by @prop:detailed-balance-stationary. The chain is irreducible and $P(1, 1) > 0$, so it is aperiodic, and it converges to $\pi$ by @thm:markov-convergence.
:::

::: solution exr:sim-ks-free
The law of $D_n$ depends only on the joint law of $X_1, \dots, X_n$. By @thm:inverse-transform we may take $X_k = F^{-1}(U_k)$ with $U_1, \dots, U_n$ independent and uniform. By the switching rule, $X_k \le x$ exactly when $U_k \le F(x)$. So $F_n(x) = G_n(F(x))$ for all $x$, and
$$ D_n = \sup_{x} \big| G_n(F(x)) - F(x) \big| = \sup_{t \in F(\mathbb{R})} |G_n(t) - t| . $$
Since $F$ is continuous with the limits 0 and 1, its values $F(\mathbb{R})$ contain the interval $(0, 1)$ by the intermediate value theorem, and they lie in $[0, 1]$. With probability 1 no $U_k$ is 0 or 1, so $G_n(t) - t$ is 0 at $t = 0$ and $t = 1$ and is continuous from the inside there. So the supremum over $F(\mathbb{R})$ is the supremum over $[0, 1]$.
:::

::: solution exr:sim-lean
The set is the interval $(0, F(x)]$. The switching rule turns $G(u) \le x$ into $u \le F(x)$, and $F(x) \le 1$ makes the condition $u \le 1$ automatic. Then `Real.volume_Ioc` gives its length.

```lean
open MeasureTheory Set

example (F G : ℝ → ℝ) (hF : ∀ x, F x ≤ 1)
    (hG : ∀ u ∈ Ioc (0 : ℝ) 1, ∀ x, G u ≤ x ↔ u ≤ F x) (x : ℝ) :
    volume {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = ENNReal.ofReal (F x) := by
  have h : {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = Ioc 0 (F x) := by
    ext u
    simp only [mem_setOf_eq, mem_Ioc]
    constructor
    · rintro ⟨⟨h0, h1⟩, hu⟩
      exact ⟨h0, (hG u ⟨h0, h1⟩ x).1 hu⟩
    · rintro ⟨h0, hu⟩
      exact ⟨⟨h0, hu.trans (hF x)⟩, (hG u ⟨h0, hu.trans (hF x)⟩ x).2 hu⟩
  rw [h, Real.volume_Ioc, sub_zero]
```

If $F(x) \le 0$, the interval is empty and `ENNReal.ofReal (F x)` is 0, so the proof needs no case for this.
:::

::: solution exr:sim-envelope-compute
The test `TestWrongEnvelope` of the package draws $10^5$ samples with each constant. The bound is $1.36 / \sqrt{10^5} = 0.00430$.

| $M$ | mean | $D_n$ |
|---:|---:|---:|
| $2.109375$ | $0.3332$ | $0.00211$ |
| $1.5$ | $0.3440$ | $0.04600$ |

The right sampler passes, and the wrong one fails by a factor of ten. With $M = 1.5$ the sampler accepts $Y$ with the probability $\min(1, f(Y)/1.5)$, so it draws the density proportional to $\min(f(x), 1.5)$ on $[0, 1]$. This law has less mass near the mode $\frac14$, and its mean is larger than $\frac13$.
:::

::: solution exr:sim-metropolis-compute
The test `TestMetropolisErrorBars` keeps $n = 199000$ states. The naive standard error is $0.0050$ for both step sizes, because it depends only on the spread of the law and on $n$. The batch standard errors are $0.0957$ for $w = 0.5$ and $0.0250$ for $w = 2.5$. So
$$ n_{\text{eff}} \approx 199000 \cdot \Big(\frac{0.0050}{0.0957}\Big)^2 \approx 540 , \qquad n_{\text{eff}} \approx 199000 \cdot \Big(\frac{0.0050}{0.0250}\Big)^2 \approx 7960 . $$
The slow chain is worth about 540 independent samples, the better chain about 8000. Both are far fewer than the 199000 states.
:::

::: solution exr:sim-rejection-general
1. For each $x$ with $q(x) > 0$, $\mathbb{P}(Y = x, \text{accept}) = q(x) \cdot \frac{p(x)}{M q(x)} = \frac{p(x)}{M}$. Where $q(x) = 0$, also $p(x) = 0$. The sum over $x$ is $\frac1M$, the rate of acceptance. Given acceptance, the value is $x$ with the probability $p(x)$. The rounds are independent, so the output has the law $p$, as in the proof of @thm:rejection-correct.
2. Divide by $c$: $f \le (\tilde M / c) g$, and the test $V \tilde M g(Y) \le \tilde f(Y)$ is the test $V (\tilde M / c) g(Y) \le f(Y)$. So this is the sampler of @thm:rejection-correct with $M = \tilde M / c$. The output has the density $f$, and the rate of acceptance is $c / \tilde M = \int \tilde f / \tilde M$.
:::

::: solution exr:sim-box-muller-full
The map $T(u_1, u_2) = (z_1, z_2)$ is a bijection from $(0, 1)^2$ onto the plane without the half-line $\{z_2 = 0, z_1 \ge 0\}$, which has the probability 0. Let $r^2 = z_1^2 + z_2^2$. The inverse has $u_1 = e^{-r^2/2}$ and $u_2 = \theta / (2\pi)$, with $\partial \theta / \partial z_1 = -z_2 / r^2$ and $\partial \theta / \partial z_2 = z_1 / r^2$. So
$$ \det \frac{\partial(u_1, u_2)}{\partial(z_1, z_2)} = \frac{1}{2\pi} \det \begin{pmatrix} -z_1 e^{-r^2/2} & -z_2 e^{-r^2/2} \\ -z_2 / r^2 & z_1 / r^2 \end{pmatrix} = -\frac{1}{2\pi} e^{-r^2/2} . $$
The density of $(U_1, U_2)$ is 1 on the square. By @thm:jd-change-of-variables the density of $(Z_1, Z_2)$ is $\frac{1}{2\pi} e^{-(z_1^2 + z_2^2)/2} = \varphi(z_1) \varphi(z_2)$. So $Z_1$ and $Z_2$ are independent and standard normal by @thm:independence-product-density.
:::

::: solution exr:sim-polar-method
1. The point is uniform in the disk of the area $\pi$. For $0 < s \le 1$ and $0 \le t \le 2\pi$, the set $\{S \le s, \Theta \le t\}$ is a sector of the radius $\sqrt s$ and the angle $t$, of the area $\frac12 s t$. So $\mathbb{P}(S \le s, \Theta \le t) = s \cdot \frac{t}{2\pi}$. This is the product of the distribution functions of the uniform laws on $(0, 1)$ and on $[0, 2\pi)$, so $S$ and $\Theta$ are independent with these laws.
2. $V_1 / \sqrt S = \cos \Theta$ and $V_2 / \sqrt S = \sin \Theta$. So the output is $\big(\sqrt{-2 \ln S} \cos \Theta, \sqrt{-2 \ln S} \sin \Theta\big)$, which is the output of @thm:box-muller with $U_1 = S$ and $U_2 = \Theta / (2\pi)$. These are independent and uniform, so the two numbers are independent and standard normal.
3. A pair is accepted with the probability $\frac{\pi}{4}$, the area of the disk over the area of the square $(-1, 1)^2$. The center has the probability 0. The number of pairs is geometric with the mean $\frac4\pi \approx 1.27$.
:::

::: solution exr:sim-control-optimal
The estimator uses $h(X) - b(c(X) - \mathbb{E}[c(X)])$, with the mean $\theta$. By @prop:jd-covariance-rules its variance is $v(b) = \sigma^2 - 2b \operatorname{Cov}(h, c) + b^2 \operatorname{Var}(c)$. This is a quadratic in $b$ with a positive leading term, and $v'(b) = 0$ at $b^* = \operatorname{Cov}(h, c) / \operatorname{Var}(c)$. Then
$$ v(b^*) = \sigma^2 - \frac{\operatorname{Cov}(h, c)^2}{\operatorname{Var}(c)} = \sigma^2 \Big( 1 - \frac{\operatorname{Cov}(h, c)^2}{\sigma^2 \operatorname{Var}(c)} \Big) = \sigma^2 (1 - \rho_{hc}^2) . $$
For $h(u) = e^u$ and $c(u) = u$: $\mathbb{E}[U e^U] = 1$ by parts, so $\operatorname{Cov}(e^U, U) = 1 - \frac{e - 1}{2} = \frac{3 - e}{2} \approx 0.14086$. With $\operatorname{Var}(U) = \frac1{12}$, $b^* = 6(3 - e) \approx 1.690$. Also $\sigma^2 = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.24204$. So $\rho_{hc}^2 = 0.14086^2 / (0.24204 / 12) \approx 0.984$, and the control removes 98.4 percent of the variance.
:::

::: solution exr:sim-antithetic-monotone
Let $h$ be increasing; the decreasing case is the same with $-h$. For all $u$ and $v$ in $(0, 1)$, the numbers $h(u) - h(v)$ and $h(1 - u) - h(1 - v)$ have opposite signs or are 0, because $u \ge v$ gives $1 - u \le 1 - v$. So
$$ \big( h(u) - h(v) \big) \big( h(1 - u) - h(1 - v) \big) \le 0 . $$
Put $u = U$ and $v = V$ with $V$ an independent copy of $U$, and take expectations. Expand the product. The pairs $(U, 1 - U)$ and $(V, 1 - V)$ have the same law and are independent, so the four terms give
$$ 2 \, \mathbb{E}[h(U) h(1 - U)] - 2 \, \mathbb{E}[h(U)] \, \mathbb{E}[h(1 - V)] = 2 \operatorname{Cov}\big(h(U), h(1 - U)\big) \le 0 . $$
So $\rho \le 0$.
:::

::: solution exr:sim-hastings
For $j \ne i$ the chain moves from $i$ to $j$ with the probability $P(i, j) = Q(i, j) \, a(i, j)$. If $Q(i, j) = 0$, then $Q(j, i) = 0$, and both sides of detailed balance are 0. Otherwise
$$ \pi(i) P(i, j) = \min\big( \pi(i) Q(i, j), \ \pi(j) Q(j, i) \big) , $$
since $\pi(i) Q(i, j) \min(1, r) = \min(\pi(i) Q(i, j), \pi(i) Q(i, j) r)$ with $r = \pi(j) Q(j, i) / (\pi(i) Q(i, j))$. The right side does not change when $i$ and $j$ change places, so $\pi(i) P(i, j) = \pi(j) P(j, i)$. For $j = i$ there is nothing to check. So $\pi$ is stationary by @prop:detailed-balance-stationary. The algorithm uses $\pi$ only in the ratio $\pi(j) / \pi(i)$, where a constant factor cancels. For a symmetric $Q$ the rule is the rule of @alg:metropolis.
:::

::: solution exr:sim-importance
1. $\mathbb{E}\big[h(Y) f(Y) / g(Y)\big] = \int h(y) \frac{f(y)}{g(y)} g(y) \, dy = \int h f = \theta$. By @thm:variance-of-sum,
$$ \operatorname{Var}(\hat\theta) = \frac1n \Big( \int \frac{h^2 f^2}{g} - \theta^2 \Big) . $$
2. With $g = h f / \theta$, each term is $h f / g = \theta$, a constant, and the variance is 0. A program cannot use this $g$, because $g$ contains the unknown number $\theta$.
3. $f(y) / g(y) = \exp\big(-\frac{y^2}{2} + \frac{(y - 4)^2}{2}\big) = e^{8 - 4y}$. The second moment of one term is $\mathbb{E}[\mathbf{1}_{Y > 4} e^{16 - 8Y}]$. Write $Y = 4 + W$ with $W \sim \mathcal N(0, 1)$. It is $e^{-16} \mathbb{E}[e^{-8W} \mathbf{1}_{W > 0}] = e^{-16} e^{32} (1 - \Phi(8))$, since $e^{-8w} \varphi(w) = e^{32} \varphi(w + 8)$. So the variance of one term is $e^{16}(1 - \Phi(8)) - p^2 \approx 4.52 \cdot 10^{-9}$, and its standard deviation is $2.12 \, p$. A relative half-width of 10 percent needs $n = (1.96 \cdot 2.12 / 0.1)^2 \approx 1730$ samples. The plain estimator needs $n \approx 3.84 / (p \cdot 0.01) \approx 1.2 \cdot 10^7$, seven thousand times more. The test `TestImportanceTail` agrees. With $10^4$ samples, importance sampling gives $3.206 \cdot 10^{-5}$ with the relative standard error $0.022$. Plain Monte Carlo with $10^6$ samples gives $3.4 \cdot 10^{-5}$ with the relative standard error $0.18$.
:::

::: solution exr:sim-alias-split
Call a column finished when step 3 or step 5 sets its entries. The claim is that the heights $h$ of the unfinished columns add up to their number. At the start the sum is $\sum n p(i) = n$. Step 3 finishes $s$ and lowers $h(l)$ by $1 - h(s)$, so the sum drops by $h(s) + (1 - h(s)) = 1$, and the number drops by 1.

The loop ends when Small or Large is empty, after at most $n$ rounds. If Small is empty, all the unfinished heights are at least 1 and add up to their number, so they all equal 1. If Large is empty, all are below 1 and add up to their number, which is possible only when no column is left. So step 5 gives the probability 1 only to columns of the height 1.

For the law: the value $j$ starts with the mass $h_0(j) = n p(j)$. Each round in which $j$ is the tall column $l$ moves the mass $1 - h(s)$ to the top of column $s$, and $j$ keeps the rest in its own column. So the total mass of $j$ in the table stays $n p(j)$, and the sampler gives $j$ with the probability $p(j)$, as @eq:sim-alias-law says.

In each round the column $l$ stays in one of the two lists. So the last $l$ is finished in step 5, with its own value as the alias. Hence at least one column has no real alias, and at most $n - 1$ columns are split.
:::

::: solution exr:sim-randu-planes
1. The derivation is in @sec:sim-testing. Since $0 < u_k < 1$, the sum $9 u_k - 6 u_{k+1} + u_{k+2}$ lies strictly between $-6$ and $10$. So $c \in \{-5, \dots, 9\}$.
2. Two parallel planes $\mathbf{n} \cdot \mathbf{x} = c$ and $\mathbf{n} \cdot \mathbf{x} = c + 1$ lie at the distance $1 / |\mathbf{n}|$, with $\mathbf{n} = (9, -6, 1)$ and $|\mathbf{n}| = \sqrt{81 + 36 + 1} = \sqrt{118}$.
3. The full cycle of RANDU spreads its points evenly over each plane, with the same density on each plane. So the share of the plane $c$ is proportional to the area of the plane inside the cube. For a uniform point of the cube, $f_S(c)$ is this area divided by $|\mathbf{n}|$, so the shares are close to $f_S(c)$. The sum $A = 9 U_0 - 6 U_1$ has a density that rises linearly from 0 at $-6$ to $\frac19$ at 0, stays $\frac19$ up to 3, and falls to 0 at 9. Then $f_S(c) = \int_{c - 1}^{c} f_A$. So $f_S(-5) = \int_{-6}^{-5} \frac{s + 6}{54} \, ds = \frac1{108} \approx 0.00926$ and $f_S(2) = \frac19 \approx 0.1111$. The test found the shares $0.00936$ and $0.1117$.
4. $(6 \cdot 2^{31})^{1/3} \approx 2344$. RANDU uses 15 planes, far fewer than the bound allows, so its gaps of $0.092$ are wide. A good multiplier for this modulus puts the triples on many more planes, much closer together.
:::
