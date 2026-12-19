---
title: Solutions
---

## Check yourself

::: answer chk:cexp-partition
1. On the odd outcomes $\frac13(1 + 9 + 25) = \frac{35}{3}$, and on the even ones $\frac13(4 + 16 + 36) = \frac{56}{3}$.
2. The average of $\omega$ on $[j 2^{-k}, (j + 1) 2^{-k})$ is the midpoint $(j + \frac12) 2^{-k}$.
3. $Z$ takes the values $0, 1, 2$, and $\mathbb{E}[X \mid Z]$ is $0$, $\frac12$ and $1$ on them. So $\mathbb{E}[X \mid Z] = Z/2$.
:::

::: answer chk:cexp-projection
1. The vectors $\mathbf{1}_A/\sqrt{\mathbb{P}(A)}$ and $\mathbf{1}_{A^c}/\sqrt{\mathbb{P}(A^c)}$ are orthonormal and span $L^2(\mathcal{G})$. The projection is $\frac{\mathbb{E}[X \mathbf{1}_A]}{\mathbb{P}(A)} \mathbf{1}_A + \frac{\mathbb{E}[X \mathbf{1}_{A^c}]}{\mathbb{P}(A^c)} \mathbf{1}_{A^c}$, as in @prop:cexp-partition.
2. Take $Z = 0$: $\mathbb{E}[X^2] = \mathbb{E}[(X - Y)^2] + \mathbb{E}[Y^2] \ge \mathbb{E}[Y^2]$.
3. $N = \{Y_1 < 0\} \cup \bigcup_n \{Y_n > Y_{n+1}\}$, and each set is in $\mathcal{G}$ because the $Y_n$ are $\mathcal{G}$-measurable.
:::

::: answer chk:cexp-properties
1. $\mathbb{E}[X + Z \mid Z] = \mathbb{E}[X] + Z$ by linearity, @prop:cexp-independent and part 4 of @thm:cexp-properties. The product $XZ$ is integrable by @prop:indep-mean-product, and part 4 gives $\mathbb{E}[XZ \mid Z] = Z \, \mathbb{E}[X]$.
2. Jensen gives $\mathbb{E}[X \mid \mathcal{G}]^2 \le \mathbb{E}[X^2 \mid \mathcal{G}]$.
3. $\mathbb{E}[X]$ and $X$ (@exr:cexp-extremes).
:::

::: answer chk:cexp-probability
1. $0$ on $\{1, 2\}$ and $\frac34$ on $\{3, 4, 5, 6\}$.
2. Part 3 of @thm:cexp-properties with $X = \mathbf{1}_A$.
3. $\mathbb{P}(A)$, by @prop:cexp-independent.
:::

::: answer chk:cexp-conditional-independence
1. $\mathbb{P}(A \cap B \mid \mathcal{F}) = \mathbf{1}_{A \cap B} = \mathbf{1}_A \mathbf{1}_B$.
2. $\mathbb{P}(S_3 = 3) = \frac14$ by part 1 of @prop:cexp-random-bias, and $\mathbb{P}(X_4 = 1 \mid S_3 = 3) = \frac45$ by part 3.
3. $\frac{n + 1}{n + 2} \to 1$.
:::

::: answer chk:cexp-regular
1. $\kappa(y, dx) = \frac1y \mathbf{1}_{(0, y)}(x) \, dx$, and $\mathbb{E}[X] = \int_0^1 \frac{y}{2} \, dy = \frac14$.
2. $\mathbb{P}(X \in B, Y \in A) = \mathbb{P}_X(B) \mathbb{P}_Y(A) = \int_A \mathbb{P}_X(B) \, \mathbb{P}_Y(dy)$, which is @eq:cexp-regular.
3. $e^{-Y}$.
:::

::: answer chk:cexp-gaussian
1. $a = 1$, so $\mathbb{E}[X \mid Y] = Y$, and $v = 4 - 1 = 3$.
2. $g_k \to 1$ and $m_k \to Y_k$, with $p_k \to 0$: in the limit an exact measurement is the answer.
3. $p_k = p_k^- r/(p_k^- + r) \le r$.
:::

## Exercises

::: solution exr:cexp-die
1. $\mathbb{E}[X \mid \mathcal{G}]$ is $1.5$ on $\{1, 2\}$ and $4.5$ on $\{3, 4, 5, 6\}$. $\mathbb{E}[X^2 \mid \mathcal{G}]$ is $\frac{1 + 4}{2} = 2.5$ and $\frac{9 + 16 + 25 + 36}{4} = 21.5$.
2. $\frac13 \cdot 1.5 + \frac23 \cdot 4.5 = 0.5 + 3 = 3.5$.
3. $2.5 - 2.25 = 0.25$ and $21.5 - 20.25 = 1.25$.
:::

::: solution exr:cexp-extremes
1. The only $\{\emptyset, \Omega\}$-measurable variables are the constants, and @eq:cexp-defining with $G = \Omega$ forces the constant $\mathbb{E}[X]$. The only null set in $\{\emptyset, \Omega\}$ is $\emptyset$, so the version is unique everywhere.
2. $X$ is $\mathcal{F}$-measurable and integrable, and it satisfies @eq:cexp-defining.
3. The constant $\mathbb{E}[X]$ is $\mathcal{G}$-measurable. For $G \in \mathcal{G}$ with $\mathbb{P}(G) = 0$ both sides of @eq:cexp-defining are $0$, and for $\mathbb{P}(G) = 1$ both are $\mathbb{E}[X]$. So $\mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X]$.
:::

::: solution exr:cexp-tower-partitions
Let $C$ be a cell of $\mathcal{Q}$, the union of the cells $B_i$ of $\mathcal{P}$ that lie in it. On $C$,
$$ \mathbb{E}\big[\mathbb{E}[X \mid \sigma(\mathcal{P})] \bigm| \sigma(\mathcal{Q})\big] = \frac{1}{\mathbb{P}(C)} \sum_{B_i \subseteq C} \frac{\mathbb{E}[X \mathbf{1}_{B_i}]}{\mathbb{P}(B_i)} \, \mathbb{P}(B_i) = \frac{\mathbb{E}[X \mathbf{1}_C]}{\mathbb{P}(C)} , $$
which is $\mathbb{E}[X \mid \sigma(\mathcal{Q})]$ on $C$. The average of averages, weighted by the masses, is the average.
:::

::: solution exr:cexp-triangle
1. The density is $2$ on the triangle. Given $Y = y$, $X$ is uniform on $(y, 1)$, and given $X = x$, $Y$ is uniform on $(0, x)$. So $\mathbb{E}[X \mid Y] = \frac{1 + Y}{2}$ and $\mathbb{E}[Y \mid X] = \frac{X}{2}$.
2. $\mathbb{E}[X] = \int_0^1 2x \cdot x \, dx = \frac23$ and $\mathbb{E}[Y] = \int_0^1 2y(1 - y) \, dy = \frac13$. Then $\mathbb{E}\big[\frac{1 + Y}{2}\big] = \frac23$ and $\mathbb{E}\big[\frac X2\big] = \frac13$.
3. $\kappa(y, dx) = \frac{1}{1 - y} \mathbf{1}_{(y, 1)}(x) \, dx$ for $0 < y < 1$, and a fixed law for the other $y$.
:::

::: solution exr:cexp-total-variance
1. Let $Y = \mathbb{E}[X \mid \mathcal{G}] \in L^2$. Expand $(X - Y)^2$ and use part 4 of @thm:cexp-properties: $\mathbb{E}[XY \mid \mathcal{G}] = Y^2$ and $\mathbb{E}[Y^2 \mid \mathcal{G}] = Y^2$. So $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - 2Y^2 + Y^2$.
2. By part 1 and part 3 of @thm:cexp-properties, $\mathbb{E}[\operatorname{Var}(X \mid \mathcal{G})] = \mathbb{E}[X^2] - \mathbb{E}[Y^2]$, and $\operatorname{Var} Y = \mathbb{E}[Y^2] - \mathbb{E}[X]^2$. Add.
3. $\operatorname{Var} X = \frac{35}{12} = 2.9167$. $\mathbb{E}[\operatorname{Var}(X \mid \mathcal{G})] = \frac13 \cdot 0.25 + \frac23 \cdot 1.25 = 0.9167$, and $\operatorname{Var}(\mathbb{E}[X \mid \mathcal{G}]) = \frac13 (1.5 - 3.5)^2 + \frac23 (4.5 - 3.5)^2 = 2$.
:::

::: solution exr:cexp-exchangeable
1. Both are $\frac{1! \, 1!}{3!} = \frac16$, by part 1 of @prop:cexp-random-bias.
2. By part 1 the probability of a sequence depends only on its number of ones, which a permutation does not change.
3. $\operatorname{Cov}(X_1, X_2) = \frac13 - \frac14 = \frac{1}{12}$. All pairs have this covariance by part 2, so $\operatorname{Var}(S_n) = \frac n4 + \frac{n(n - 1)}{12} = \frac{n(n + 2)}{12}$. This is the variance of the uniform law on $\{0, \ldots, n\}$, as part 1 of @prop:cexp-random-bias says it must be. It grows like $n^2/12$, not like $n/4$.
:::

::: solution exr:cexp-symmetric-sum
1. Let $S = X + X'$. The pairs $(X, X')$ and $(X', X)$ have the same law, so $\mathbb{E}[X \mathbf{1}\{S \in B\}] = \mathbb{E}[X' \mathbf{1}\{S \in B\}]$ for each Borel $B$. So a version of $\mathbb{E}[X \mid S]$ satisfies @eq:cexp-defining for $X'$ too.
2. By part 1 and linearity, $2 \, \mathbb{E}[X \mid S] = \mathbb{E}[X + X' \mid S] = S$.
3. The same argument for all pairs gives $\mathbb{E}[X_i \mid S_n] = \mathbb{E}[X_1 \mid S_n]$ for each $i$, and the sum is $S_n$. So $\mathbb{E}[X_1 \mid S_n] = S_n/n$.
:::

::: solution exr:cexp-ci-examples
1. The cell $\{X + Z = 1\}$ has the probability $\frac12$. On it $\mathbb{P}(X = 1 \mid X + Z) = \mathbb{P}(Z = 1 \mid X + Z) = \frac12$, but $\mathbb{P}(X = 1, Z = 1 \mid X + Z) = 0 \ne \frac14$.
2. Given $U$, @eq:cexp-bias-model gives the product $U^{x_1 + x_2}(1 - U)^{2 - x_1 - x_2}$ of the two conditional laws. Part 2 of @prop:cexp-random-bias shows that they are not independent.
3. Part 1 gives independent variables that are not conditionally independent, and part 2 the reverse.
:::

::: solution exr:cexp-poisson-mixture
1. $\kappa(y, \{k\}) = e^{-y} y^k/k!$. By @thm:cexp-disintegration,
$$ \mathbb{P}(N = k) = \int_0^\infty e^{-y} \frac{y^k}{k!} \, e^{-y} \, dy = \frac{1}{k!} \int_0^\infty y^k e^{-2y} \, dy = \frac{1}{2^{k + 1}} , $$
a geometric law on $\{0, 1, 2, \ldots\}$.
2. $\mathbb{E}[N \mid Y] = Y$, so $\mathbb{E}[N] = 1$. By @exr:cexp-total-variance, $\operatorname{Var} N = \mathbb{E}[Y] + \operatorname{Var} Y = 2$.
3. $\mathbb{P}(Y \in A, N = k) = \int_A e^{-2y} y^k/k! \, dy$. Divide by $2^{-k - 1}$: given $N = k$, $Y$ has the density $2^{k + 1} y^k e^{-2y}/k!$, the gamma law with the shape $k + 1$ and the rate $2$.
:::

::: solution exr:cexp-self-adjoint
1. $Z - PZ$ is orthogonal to $L^2(\mathcal{G})$, which contains $PX$. So $\mathbb{E}[Z \, PX] = \mathbb{E}[PZ \, PX]$. Exchange the roles of $X$ and $Z$.
2. Linearity is part 1 of @thm:cexp-properties. $PX$ is $\mathcal{G}$-measurable, so $P(PX) = PX$. The bound follows from @prop:cexp-best-predictor with $Z = 0$.
3. $RX$ is $\mathcal{H}$-measurable, so it is $\mathcal{G}$-measurable, and $P R X = R X$. The tower rule gives $R P X = R X$. In $L^2$, $L^2(\mathcal{H}) \subseteq L^2(\mathcal{G})$. The projection on the smaller subspace is the same as the projection on the larger one followed by the projection on the smaller one.
:::

::: solution exr:cexp-gaussian-vector
1. Let $A = \Sigma_{XY} \Sigma_{YY}^{-1}$ and $W = X - \mu_X - A(Y - \mu_Y)$. The vector $(W, Y)$ is Gaussian by @prop:lind-gaussian-linear, and the covariance of $W$ and $Y$ is $\Sigma_{XY} - A \Sigma_{YY} = 0$. By @prop:lind-uncorrelated-independent, $W$ is independent of $Y$. Its covariance matrix is
$$ \Sigma_{XX} - A \Sigma_{YX} - \Sigma_{XY} A^{\mathsf T} + A \Sigma_{YY} A^{\mathsf T} = \Sigma_{XX} - \Sigma_{XY} \Sigma_{YY}^{-1} \Sigma_{YX} . $$
2. Coordinate by coordinate, as in @prop:cexp-gaussian, $\mathbb{E}[X \mid Y] = \mu_X + A(Y - \mu_Y)$. The law $N\big(\mu_X + A(y - \mu_Y), \Sigma_{XX} - \Sigma_{XY} \Sigma_{YY}^{-1} \Sigma_{YX}\big)$ is a regular conditional law, by the same use of Tonelli's theorem.
:::

::: solution exr:cexp-kalman-steady
1. $f(p) = r - \frac{r^2}{p + q + r}$, so $f'(p) = \frac{r^2}{(p + q + r)^2}$, which lies in $(0, 1)$ for $p \ge 0$, since $q > 0$.
2. $f$ maps $[0, \infty)$ into $[0, r)$, and $\lvert f(p) - f(p') \rvert \le \frac{r^2}{(q + r)^2} \lvert p - p' \rvert$, a contraction. So $p_k$ converges to the fixed point. $f(p) = p$ means $p(p + q + r) = (p + q) r$, that is $p^2 + qp - qr = 0$, with one positive root. Since $f$ is increasing, $p_1 \ge p_0$ implies $p_2 \ge p_1$ and so on, and $p_1 \le p_0$ implies a nonincreasing sequence.
3. $p_\infty = \frac{-1 + \sqrt{17}}{2} = 1.5616$. The gain tends to $\frac{p_\infty + q}{p_\infty + q + r} = \frac{p_\infty}{r} = 0.3904$.
:::

::: solution exr:cexp-markov-ci
1. On each cell $\{X_0 = i_0, \ldots, X_n = i\}$ of positive probability, @eq:markov-property gives $\mathbb{P}(X_{n+1} = j \mid \mathcal{F}_n) = P(i, j)$. Multiply by $f(j)$ and sum over $j$, with conditional dominated convergence for the series.
2. By the tower rule and part 4 of @thm:cexp-properties,
$$ \mathbb{P}(X_{n+1} = j, X_{n+2} = l \mid \mathcal{F}_n) = \mathbb{E}\big[\mathbf{1}\{X_{n+1} = j\} \, \mathbb{P}(X_{n+2} = l \mid \mathcal{F}_{n+1}) \bigm| \mathcal{F}_n\big] = P(X_n, j) P(j, l) . $$
3. The right side of part 2 is $\sigma(X_n)$-measurable, so by the tower rule it is also the conditional probability given $X_n$. Each event of $\sigma(X_{n+1}, X_{n+2})$ is a countable disjoint union of events $\{X_{n+1} = j, X_{n+2} = l\}$, and conditional monotone convergence adds them. Since $\sigma(\sigma(X_n), \mathcal{F}_{n-1}) = \mathcal{F}_n$, @prop:cexp-ci-forms gives the claim.
:::

::: solution exr:cexp-borel-limits
1. $f_Y(y) = y + \frac12$, and $\kappa(y, dx) = \frac{x + y}{y + 1/2} \, dx$ on $[0, 1]$. It is continuous in $y$.
2. By part 2 of @prop:cexp-borel-kolmogorov the limit is $\kappa(\frac12, [0, \frac12]) = \int_0^{1/2} (x + \frac12) \, dx = \frac18 + \frac14 = \frac38$.
3. $X > 0$ almost surely, and then $Z = 0$ exactly when $Y = \frac12$. The event $\{\lvert Z \rvert < \varepsilon\}$ is $\{\lvert Y - \frac12 \rvert < \varepsilon X\}$, a wedge that is wide where $X$ is large. Since $x + y$ is linear in $y$, for $\varepsilon \le \frac12$,
$$ \mathbb{P}\big(X \le \tfrac12, \lvert Z \rvert < \varepsilon\big) = \int_0^{1/2} 2\varepsilon x \big(x + \tfrac12\big) \, dx = 2\varepsilon \cdot \frac{5}{48} , $$
and in the same way $\mathbb{P}(\lvert Z \rvert < \varepsilon) = 2\varepsilon \cdot \frac{7}{12}$. So the limit is $\frac{5}{28} = 0.1786$, not $\frac38$. The two variables $Y$ and $Z$ have the same null event, but they approach it through different events, as on the sphere of @rem:ce-borel-kolmogorov.
:::

::: solution exr:cexp-kolmogorov1933
1. Kolmogorov fixes a function $u$ on the space of outcomes and defines $\mathbf{P}_u(B)$ as a function of the value of $u$. It satisfies $\mathbb{P}(B \cap \{u \in A\}) = \int_A \mathbf{P}_u(B) \, \mathbb{P}^{(u)}(du)$ for the sets $A$ of values, where $\mathbb{P}^{(u)}$ is the law of $u$. In our notation $\mathbf{P}_u(B)$ at $u = Y(\omega)$ is a version of $\mathbb{P}(B \mid Y)$, and the formula is @eq:cexp-regular for one set $B$. The existence comes from Nikodym's theorem [@nikodym1930].
2. Kolmogorov proves the axioms for $\mathbf{P}_u$ outside a null set that depends on the events involved. This is the statement before @ex:cexp-bad-versions. The example shows that the null sets for all sequences together may cover the whole space, so $\mathbf{P}_u$ need not be a probability for any $u$.
3. Kolmogorov explains the paradox of Borel. The condition to lie on a great circle is an event of probability zero. A conditional probability given it has no meaning by itself, only as part of the family $\mathbf{P}_u$ for a function $u$. This is part 1 of @prop:cexp-borel-kolmogorov. Part 2 adds the limit over shrinking events, which selects one value when the kernel is continuous.
:::

::: solution exr:cexp-doob1953
1. Doob defines the conditional expectation relative to a Borel field by the defining property @eq:cexp-defining, and he proves the existence with the theorem of Radon and Nikodym. This is N6, @def:radn-conditional.
2. A conditional expectation in the wide sense is the orthogonal projection on the closed linear span of the constants and the conditioning variables. It is in general a worse guess than @thm:cexp-l2-projection, which projects on all of $L^2(\mathcal{G})$. For a Gaussian vector, part 1 of @prop:cexp-gaussian shows that $\mathbb{E}[X \mid Y]$ is affine in $Y$, so it lies in the linear span, and the two projections agree.
3. Doob proves the existence through the rational values of a conditional distribution function, as in @thm:cexp-regular-exists. Monotone limits fill in the other values, and the exceptional null set is a countable union. Doob also extends the result to values in a space that is in a bijection with a Borel set of the line that is measurable with a measurable inverse.
:::

::: solution exr:cexp-binned
1. The run gives:

| bin of $Y$ | count | mean of $Y$ | mean of $X$ | $0.8 \times$ mean of $Y$ |
| --- | --- | --- | --- | --- |
| $[-2.5, -2)$ | $1708$ | $-2.2145$ | $-1.7659$ | $-1.7716$ |
| $[-2, -1.5)$ | $4341$ | $-1.7143$ | $-1.3891$ | $-1.3715$ |
| $[-1.5, -1)$ | $9086$ | $-1.2248$ | $-0.9813$ | $-0.9799$ |
| $[-1, -0.5)$ | $14998$ | $-0.7341$ | $-0.5920$ | $-0.5873$ |
| $[-0.5, 0)$ | $19276$ | $-0.2456$ | $-0.1968$ | $-0.1965$ |
| $[0, 0.5)$ | $19247$ | $0.2470$ | $0.1943$ | $0.1976$ |
| $[0.5, 1)$ | $14842$ | $0.7351$ | $0.5883$ | $0.5881$ |
| $[1, 1.5)$ | $9025$ | $1.2226$ | $0.9680$ | $0.9781$ |
| $[1.5, 2)$ | $4493$ | $1.7139$ | $1.3764$ | $1.3711$ |
| $[2, 2.5)$ | $1668$ | $2.2049$ | $1.7775$ | $1.7639$ |

The differences in the last two columns are within about two standard errors $0.6/\sqrt{\text{count}}$.

2. By @prop:cexp-gaussian, $X = \rho Y + W$ with $W$ independent of $Y$ and $\operatorname{Var} W = 1 - \rho^2$. Given $Y \in J$, the law of $W$ does not change, and $\operatorname{Var}(X \mid Y \in J) = \rho^2 \operatorname{Var}(Y \mid Y \in J) + 1 - \rho^2$. In a bin of width $0.5$ where the density of $Y$ is nearly flat, $\operatorname{Var}(Y \mid Y \in J)$ is close to $0.5^2/12 = 0.0208$, so the sample variance is near $0.36 + 0.64 \cdot 0.0208 = 0.373$.
3. Now $\operatorname{Var}(X \mid Y \in J)$ is about $0.75$, so a bin with $n_J$ pairs has the standard error about $\sqrt{0.75/n_J}$, and we need $n_J \ge 30\,000$. The bins inside $[-1, 1]$ with the least mass are $[-1, -0.9)$ and $[0.9, 1)$, with $\Phi(1) - \Phi(0.9) = 0.0254$. So about $30\,000/0.0254 \approx 1.2 \times 10^6$ pairs are needed.
:::

::: solution exr:cexp-lean-independent
The σ-algebra of $X$ lies in `mΩ` because $X$ is measurable, and $X$ is strongly measurable for its own σ-algebra. The theorem needs the measure to be σ-finite on `𝒢`, which holds for a probability.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} {𝒢 : MeasurableSpace Ω} [mΩ : MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {X : Ω → ℝ} (hX : Measurable X) (h𝒢 : 𝒢 ≤ mΩ)
    (hind : Indep (MeasurableSpace.comap X inferInstance) 𝒢 μ) :
    μ[X | 𝒢] =ᵐ[μ] fun _ => μ[X] := by
  have : SigmaFinite (μ.trim h𝒢) := by infer_instance
  exact condExp_indep_eq hX.comap_le h𝒢 (comap_measurable X).stronglyMeasurable hind
```
:::
