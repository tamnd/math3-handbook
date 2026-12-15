---
title: Solutions
---

## Check yourself

::: answer chk:lln-modes
1. Yes, to 0. For each $\varepsilon > 0$, $|X_n| \le \frac1n < \varepsilon$ for all $n > \frac1\varepsilon$, so $\mathbb{P}(|X_n| > \varepsilon) = 0$ for these $n$.
2. $|X_n(\omega) - X(\omega)| = \frac1n \to 0$ at each outcome $\omega$, so the convergence holds surely, and so almost surely.
3. The pieces that contain $0.6$ are $[\frac12, 1]$ (number 2), $[\frac12, \frac34]$ (number 5) and $[\frac12, \frac58]$ (number 11). So $X_n(0.6) = 1$ for $n = 2, 5, 11$.
:::

::: answer chk:lln-weak-law
1. The bound is $\frac{16}{n \cdot 1^2} \le 0.01$, so $n \ge 1600$.
2. Poisson: yes, since the variance is finite. Cauchy: no, since there is no mean. The mean of $n$ Cauchy variables has the Cauchy law again, so it does not settle.
3. The spins are independent, so the probability of black is the same after 8 reds. The law of large numbers does not compensate a run: it dilutes it among many later spins (@pit:lln-no-compensation).
:::

::: answer chk:lln-exponential-bounds
1. At most 450 heads means $\overline{X}_n - \frac12 \le -0.05$. The lower tail of @thm:hoeffding gives $e^{-2 \cdot 1000 \cdot 0.05^2} = e^{-5} \approx 0.0067$.
2. The step $\mathbb{P}(X \ge a) = \mathbb{P}(e^{tX} \ge e^{ta})$ needs an increasing function $x \mapsto e^{tx}$, so $t \ge 0$. For $t < 0$ the function decreases, and the same argument gives $\mathbb{P}(X \le a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$, a bound for the lower tail.
3. We need $2e^{-2n \cdot 10^{-6}} \le 10^{-6}$, so $n \ge \frac{\ln(2 \cdot 10^6)}{2 \cdot 10^{-6}} \approx 7.25 \cdot 10^6$.
:::

::: answer chk:lln-strong-law
1. $K = \mathbb{E}[(U - \frac12)^4] = \int_{-1/2}^{1/2} y^4 \, dy = \frac{1}{80}$.
2. In each of them, the factor $Y_2$ (or $Y_3$) has the index of no other factor. By independence the mean is $\mathbb{E}[Y_1^3] \, \mathbb{E}[Y_2] = 0$, and $\mathbb{E}[Y_1^2] \, \mathbb{E}[Y_2] \, \mathbb{E}[Y_3] = 0$.
3. The variables $X_i^2$ are i.i.d. with the mean $\mathbb{E}[X_1^2] = 2$, and $\mathbb{E}[X_1^8] = 8!$ is finite, so @thm:strong-law-fourth-moment applies. The limit is 2.
:::

::: answer chk:lln-monte-carlo
1. The integral is $\mathbb{E}[\sqrt{1 - U^2}]$ for $U$ uniform on $[0, 1]$, and it equals $\frac\pi4$. The values lie in $[0, 1]$, so the error bar is $\sqrt{\ln 40 / (2 \cdot 10^4)} \approx 0.0136$.
2. The values $4 \cdot \mathbf{1}$ lie in $[0, 4]$, so we need $4\sqrt{\ln 40 / (2n)} \le 0.001$, that is, $n \ge \frac{16 \ln 40}{2 \cdot 10^{-6}} \approx 2.95 \cdot 10^7$.
3. Hoeffding's bound depends only on $n$, on the range of the values and on the risk. The points need not fill the space. A grid rule needs a grid that fills the space, and with $n$ points in dimension $d$ the spacing is only $n^{-1/d}$.
:::

::: answer chk:lln-bernstein
1. $B_n f(x) = \mathbb{E}[(\frac{S_n}{n})^2] = \operatorname{Var}(\frac{S_n}{n}) + x^2 = x^2 + \frac{x(1 - x)}{n}$.
2. $B_n f(x)$ is the mean of the variable $f(\frac{S_n}{n}) \ge 0$, and a mean of a variable that is at least 0 is at least 0.
3. $B_n f(\frac12) - f(\frac12) = \mathbb{E}[|\frac{S_n}{n} - \frac12|]$, with $S_n$ binomial with the parameters $n$ and $\frac12$. Jensen's inequality with $\varphi(y) = y^2$ gives $\mathbb{E}[|Y|]^2 \le \mathbb{E}[Y^2] = \frac{1}{4n}$.
:::

## Exercises

::: solution exr:lln-sample-size
1. A die has the variance $\frac{35}{12}$. We need $\frac{35/12}{n \cdot 0.01} \le 0.05$, so $n \ge 5833.3$, and $n = 5834$ rolls are enough.
2. The variance is $p(1 - p) \le \frac14$. We need $\frac{1/4}{n \cdot 10^{-4}} \le 0.1$, so $n \ge 25000$.
3. We need $\frac{4}{n \cdot 0.25} \le 0.01$, so $n \ge 1600$.
:::

::: solution exr:lln-weak-law-examples
1. Yes: the variance is 3, and $\overline{X}_n \to 3$.
2. Yes: the variance is $\frac14$, and $\overline{X}_n \to \frac12$.
3. Yes: the variance is $\frac23$, and $\overline{X}_n \to 0$.
4. No. The Cauchy law has no mean, and $\overline{X}_n$ does not converge.
5. The mean is $\int_1^\infty \frac32 x^{-3/2} \, dx = 3$, and $\int_1^\infty \frac32 x^{-1/2} \, dx = \infty$. @thm:weak-law does not apply, but Khinchin's weak law of @exr:lln-truncation does, and $\overline{X}_n \to 3$ in probability. The strong law (@thm:strong-law) gives almost sure convergence.
:::

::: solution exr:lln-modes-examples
1. $|X_n| \le \frac1n$, so $X_n \to 0$ surely, and in all three modes.
2. For $U < 1$, $U^n \to 0$, and $\mathbb{P}(U < 1) = 1$. So $X_n \to 0$ almost surely, and so in probability and in distribution.
3. For $U > 0$, $X_n = 0$ as soon as $\frac1n < U$. So $X_n \to 0$ almost surely, and in the two other modes. But $\mathbb{E}[X_n] = n \cdot \frac1n = 1$ for each $n$, and the limit has the mean 0. Convergence in probability does not carry means.
4. $X_n$ is $U$ for even $n$ and $-U$ for odd $n$. These have different laws, uniform on $[0, 1]$ and on $[-1, 0]$, so the distribution functions do not converge, and $X_n$ converges in none of the three modes.
:::

::: solution exr:lln-chernoff-binomial
1. For $t \ge 0$, @thm:chernoff-bound gives $\mathbb{P}(S_n \ge an) \le e^{-tan} (1 - p + pe^t)^n = e^{-n g(t)}$ with $g(t) = ta - \ln(1 - p + pe^t)$. Then $g'(t) = 0$ when $\frac{pe^t}{1 - p + pe^t} = a$, that is, $e^t = \frac{a(1 - p)}{p(1 - a)}$, which is greater than 1 since $a > p$. Put this value into $g$: $1 - p + pe^t = \frac{1 - p}{1 - a}$, and $g(t) = a \ln \frac{a(1 - p)}{p(1 - a)} - \ln\frac{1 - p}{1 - a} = D(a \| p)$.
2. $D(p \| p) = 0$. As a function of $a$, $\frac{\partial D}{\partial a} = \ln\frac ap - \ln\frac{1 - a}{1 - p}$, which is 0 at $a = p$, and $\frac{\partial^2 D}{\partial a^2} = \frac{1}{a(1 - a)} \ge 4$. By Taylor's theorem in $a$ around $p$, $D(a \| p) \ge \frac12 \cdot 4 (a - p)^2 = 2(a - p)^2 > 0$. So Chernoff's bound is at least as good as Hoeffding's bound $e^{-2n(a - p)^2}$.
3. $D(0.2 \| 0.1) = 0.2 \ln 2 + 0.8 \ln\frac89 \approx 0.0444$, and the bound is $e^{-4.44} \approx 0.012$. Chebyshev gives $\frac{100 \cdot 0.09}{10^2} = 0.09$. The exact value is $0.0020$. Chernoff is 6 times too large, and Chebyshev 45 times.
:::

::: solution exr:lln-chernoff-poisson
1. For $t \ge 0$, $\mathbb{P}(X \ge a) \le e^{-ta + \lambda(e^t - 1)}$. The exponent is smallest at $e^t = \frac a\lambda > 1$, where it is $-a \ln\frac a\lambda + a - \lambda$. So $\mathbb{P}(X \ge a) \le e^{-\lambda} e^a \left(\frac\lambda a\right)^a = e^{-\lambda} \left(\frac{e\lambda}{a}\right)^a$.
2. $e^{-2} (e/3)^6 \approx 0.075$. The exact value is $0.0166$, and Markov's inequality gives $\frac26 \approx 0.33$.
:::

::: solution exr:lln-chernoff-normal
1. $\mathbb{P}(Z \ge a) \le e^{-ta + t^2/2}$ for $t \ge 0$, and $t = a$ gives $e^{-a^2/2}$.
2. $e^{-4.5} \approx 0.0111$ is about 8 times the true value $0.00135$. Chebyshev gives $\mathbb{P}(|Z| \ge 3) \le \frac19 \approx 0.111$, against the true value $0.0027$.
3. $\overline{Z}_n$ has the mgf $e^{t^2/(2n)}$ by @thm:mgf-sum-independent, so $\mathbb{P}(\overline{Z}_n \ge \varepsilon) \le e^{-t\varepsilon + t^2/(2n)}$, and $t = n\varepsilon$ gives $e^{-n\varepsilon^2/2}$.
:::

::: solution exr:lln-typewriter
1. Generation $k$ has the $2^k$ pieces of length $2^{-k}$, and they have the numbers $n = 2^k - 1, \ldots, 2^{k+1} - 2$, that is, $n + 1 = 2^k + j$ with $0 \le j < 2^k$. Piece $j$ of the generation is $[\frac{j}{2^k}, \frac{j+1}{2^k}]$. So $\mathbb{P}(X_n \ne 0) = 2^{-k}$, and $k \to \infty$ as $n \to \infty$. For each $\varepsilon > 0$, $\mathbb{P}(|X_n| > \varepsilon) \le 2^{-k} \to 0$.
2. The pieces of generation $k$ cover $[0, 1]$, so $\omega$ lies in one of them, and then $X_n(\omega) = 1$ for its number $n$. For $k \ge 2$, some piece of generation $k$ misses $\omega$, so $X_n(\omega) = 0$ for some $n$ of the generation. So the sequence takes both values 0 and 1 infinitely often, and it does not converge.
3. Take $n_k = 2^k - 1$, the first piece $[0, 2^{-k}]$ of each generation. For $\omega > 0$, $X_{n_k}(\omega) = 0$ as soon as $2^{-k} < \omega$. So $X_{n_k} \to 0$ outside $\{0\}$, an event with the probability 0.
:::

::: solution exr:lln-subsequence
For each $k$, $\mathbb{P}(|X_n - X| > 2^{-k}) \to 0$ as $n \to \infty$, so we can choose $n_k > n_{k-1}$ with $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) \le 2^{-k}$. Let $A_k$ be this event. Then $\sum_k \mathbb{P}(A_k) \le 1 < \infty$, and by @thm:borel-cantelli-first only finitely many $A_k$ occur, almost surely. Outside the event "infinitely many $A_k$", we have $|X_{n_k} - X| \le 2^{-k}$ for all large $k$, so $X_{n_k} \to X$.
:::

::: solution exr:lln-constant-limit
The constant $c$ has the distribution function $F(x) = 0$ for $x < c$ and $F(x) = 1$ for $x \ge c$, and each $x \ne c$ is a point of continuity. Let $\varepsilon > 0$. Then
$$ \mathbb{P}(|X_n - c| > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) . $$
As $n \to \infty$, $F_n(c - \varepsilon) \to 0$ and $F_n(c + \varepsilon) \to 1$. So the right side tends to 0.
:::

::: solution exr:lln-uncorrelated
1. $\operatorname{Var}(S_n) = \sum_i \operatorname{Var}(X_i) + \sum_{i \ne j} \operatorname{Cov}(X_i, X_j) \le n\sigma^2$. Then Chebyshev's inequality gives $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0$, as in the proof of @thm:weak-law.
2. Each $X_n$ is $\pm 1$ with the probability $\frac12$, so $\mathbb{E}[X_n] = 0$ and $\operatorname{Var}(X_n) = 1$. The product of two different terms is a product of $Y$s in which some $Y_i$ appears exactly once: for example $Y_1 \cdot Y_1 Y_2 = Y_2$. Its mean is 0, so the terms are pairwise uncorrelated. They are not independent: $X_1 X_2 X_3 = Y_1^2 Y_2^2 = 1$ at each outcome, while for independent terms $\mathbb{E}[X_1 X_2 X_3] = \mathbb{E}[X_1] \, \mathbb{E}[X_2] \, \mathbb{E}[X_3] = 0$. By part 1, $\overline{X}_n \to 0$ in probability.
3. $\operatorname{Var}(S_n) \le n\sigma^2 + 2n \sum_{k \ge 1} c^k = n\left(\sigma^2 + \frac{2c}{1 - c}\right)$, so the bound of part 1 holds with a larger constant.
:::

::: solution exr:lln-hoeffding-poll
1. Chebyshev: $\frac{1/4}{n \cdot 0.0004} \le 0.01$ gives $n \ge 62500$. Hoeffding: $2e^{-2n \cdot 0.0004} \le 0.01$ gives $n \ge \frac{\ln 200}{0.0008} \approx 6623$.
2. The half width is $\sqrt{\ln 40 / 5000} \approx 0.027$, so the interval is $[0.493, 0.547]$. It contains values below $\frac12$, so the poll cannot say that most people support the plan, at this risk.
3. The union bound gives $20 \cdot 0.05 = 1$, which says nothing. If the polls are independent, the probability that all 20 intervals contain their $p$ is at least $0.95^{20} \approx 0.36$, so some interval misses with a probability up to $0.64$. To make the year safe at the risk $0.05$, each poll needs the risk $0.0025$.
:::

::: solution exr:lln-hoeffding-sum
1. Here $\sum (b_i - a_i)^2 = 100$, and the two tails together give $\mathbb{P}(|S| \ge s) \le 2e^{-2s^2/100}$. For $s = 10$ this is $2e^{-2} \approx 0.27$, and for $s = 20$ it is $2e^{-8} \approx 0.00067$.
2. $\operatorname{Var}(S) = \frac{100}{12} \approx 8.33$. Chebyshev gives $\frac{8.33}{100} \approx 0.083$ for $s = 10$ and $\frac{8.33}{400} \approx 0.021$ for $s = 20$.
3. Chebyshev is better for 10 euros, and Hoeffding for 20 euros. Hoeffding's inequality uses only the range of each error, and a range of length 1 allows a variance up to $\frac14$, three times the true variance. Chebyshev's inequality uses the true variance, but its bound decreases only like $\frac{1}{s^2}$. Far in the tail, the exponential decrease wins.
:::

::: solution exr:lln-monte-carlo-ball
1. The function `BallVolume` of the package does this, and the test `TestBallVolume` runs it with the seed $(2026, 10)$. It gives $3.174 \pm 13.9$ for $n = 10^4$, $2.734 \pm 4.40$ for $n = 10^5$ and $2.557 \pm 1.39$ for $n = 10^6$. The true volume is $2.550$.
2. Hoeffding's bound uses only the range $[0, 1024]$ of the values. Most values are 0, and the variance $1024^2 \hat p(1 - \hat p)$ is about 400 times smaller than the square of the range. The bar of Chapter 11 uses the variance, and the test prints $1.12$, $0.33$ and $0.10$. The bar of Hoeffding's inequality holds for each $n$, and the bar of Chapter 11 holds only in the limit.
3. The test `TestPiCoverageSmall` does this with the seed $(2026, 11)$: 998 of 1000 intervals contain $\pi$. The guarantee is 900 on average, and the bound is not tight.
:::

::: solution exr:lln-lean-strong-law
The Mathlib theorem has the same conditions, written with the notation `X i ⟂ᵢ[μ] X j` for `IndepFun (X i) (X j) μ`. So the proof is one line:

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : ℕ → Ω → ℝ) (hint : Integrable (X 0) P)
    (hindep : Pairwise fun i j => IndepFun (X i) (X j) P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ range n, X i ω) / n) atTop (𝓝 P[X 0]) :=
  strong_law_ae_real X hint hindep hident
```

The theorem `MeasureTheory.tendstoInMeasure_of_tendsto_ae` says that almost sure convergence implies convergence in measure, for a finite measure, if each function is almost everywhere strongly measurable. This is @prop:as-implies-probability, and it turns the strong law into the weak law. Mathlib needs only pairwise independence. The proof of Etemadi gives this stronger form [@etemadi1981].
:::

::: hint exr:lln-strong-law-details
1. Expand $T_n^4$. Only the terms $Y_i^4$ and $Y_i^2 Y_j^2$ with $i \ne j$ have a nonzero mean, as in the proof of @thm:strong-law-fourth-moment, and there are $n$ and $3n(n - 1)$ of them.
2. $T_2$ takes the values $2, 0, 0, -2$, so $\mathbb{E}[T_2^4] = 8 = 2 \cdot 1 + 3 \cdot 2 \cdot 1$.
3. $\mathbb{P}(|\overline{X}_{k^2} - \mu| > \varepsilon) \le \frac{\sigma^2}{k^2 \varepsilon^2}$, and $\sum_k \frac{1}{k^2} < \infty$.
4. For $X_i \ge 0$, $S_{k^2} \le S_n \le S_{(k+1)^2}$. Divide by $n$, and use $\frac{(k + 1)^2}{k^2} \to 1$.
:::

::: hint exr:lln-bernstein-lipschitz
1. $|B_n f(x) - f(x)| \le L \, \mathbb{E}[|\frac{S_n}{n} - x|]$, and Jensen's inequality with $y^2$ gives $\mathbb{E}[|Y|] \le \sqrt{\mathbb{E}[Y^2]}$.
2. Use the Taylor expansion of @ex:lln-bernstein-sine. The first order term has the mean 0, and the second is at most $\frac12 \lVert f'' \rVert \frac{x(1 - x)}{n}$.
3. For $\sin(2\pi x)$, part 2 gives $\frac{4\pi^2}{8n} \approx \frac{4.93}{n}$, and the computed errors are close to $\frac{3.9}{n}$.
:::


::: hint exr:lln-truncation
1. The union bound gives the first claim. For the second, $cn \, \mathbf{1}_{\{|X_1| > cn\}} \le |X_1| \mathbf{1}_{\{|X_1| > cn\}}$, and the mean of the right side tends to 0 as $n \to \infty$, since $X_1$ is integrable.
2. $|\mathbb{E}[Y_{n,1}] - \mu| \le \mathbb{E}[|X_1| \mathbf{1}_{\{|X_1| > \varepsilon^3 n\}}] \to 0$.
3. $Y_{n,1}^2 \le \varepsilon^3 n \, |X_1|$.
4. $\mathbb{P}(|\frac1n \sum_i Y_{n,i} - \mathbb{E}[Y_{n,1}]| > \varepsilon) \le \frac{\varepsilon^3 n \, \mathbb{E}[|X_1|]}{n \varepsilon^2} = \varepsilon \, \mathbb{E}[|X_1|]$. Together with parts 1 and 2, $\limsup_n \mathbb{P}(|\overline{X}_n - \mu| > 2\varepsilon) \le \varepsilon \, \mathbb{E}[|X_1|]$ for each $\varepsilon$. This is the method of Khinchin [@khinchin1929].
:::

::: hint exr:lln-borel-normal
1. The event $\{D_1 = d_1, \ldots, D_k = d_k\}$ is an interval of length $10^{-k}$.
2. Apply @cor:lln-frequency to the events $\{D_i = d\}$.
3. For a block $w$ of length $k$ and a class $r$, the events "the block $w$ starts at place $mk + r$", for $m = 0, 1, 2, \ldots$, use disjoint sets of digits. So they are independent, each with the probability $10^{-k}$. The frequency over all places is the mean of the $k$ class frequencies.
4. A countable union of events with the probability 0 has the probability 0. Each rational number is not normal in base 10, since its digits repeat; for example $\frac13 = 0.333\ldots$. Borel's paper of 1909 is the source [@borel1909].
:::
