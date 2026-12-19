---
title: Exercises
---

::: exercise exr:lind-growing-uniform {level=1}
Let $Y_k$ be uniform on $[-k, k]$, independent, and let $S_n = Y_1 + \cdots + Y_n$.

1. Show that $s_n^2 = \operatorname{Var} S_n = n(n + 1)(2n + 1)/18$.
2. Use part 4 of @prop:lind-lyapunov-implies to prove that $S_n / s_n \Rightarrow Z$.
3. Is the same true for $Y_k$ uniform on $[-2^k, 2^k]$?
:::

::: exercise exr:lind-cycle-moments {level=1}
Let $K_n = I_1 + \cdots + I_n$ be the number of cycles, as in @prop:lind-cycles.

1. Show that $\mathbb{E} K_n = H_n$ and $\operatorname{Var} K_n = H_n - \sum_{k \le n} 1/k^2$, and check the values $2.9290$ and $1.3792$ for $n = 10$.
2. Prove that $\log(n + 1) \le H_n \le 1 + \log n$, and that $\operatorname{Var} K_n / \log n \to 1$.
:::

::: exercise exr:lind-gaussian-linear {level=1}
Let $X \sim N(0, \Sigma)$ with $\Sigma = \begin{pmatrix} 1 & 0.8 \\ 0.8 & 1 \end{pmatrix}$, as in @ex:lind-correlated-pair. Let $U = X_1 + X_2$ and $V = X_1 - X_2$.

1. Use @prop:lind-gaussian-linear to find the law of $(U, V)$.
2. Show that $U$ and $V$ are independent, and compute $\mathbb{P}(U > 0, V > 0)$.
:::

::: exercise exr:lind-records {level=2}
Let $R_n$ be the number of records in a uniformly random order of $1, \ldots, n$, as in @ex:clt-records.

1. Prove that $(R_n - \log n)/\sqrt{\log n} \Rightarrow Z$, with the details that @ex:clt-records leaves out.
2. For $n = 1000$, estimate $\mathbb{P}(R_n \ge 12)$ with the normal law, in three ways: with the mean $H_n$ and the spread $s_n$ and the correction $\frac12$ for the lattice, without the correction, and with $\log n$ and $\sqrt{\log n}$.
3. The exact value is $0.05635$. Which estimate is best? Use @alg:lind-cycles to explain how the exact value is computed.
:::

::: exercise exr:lind-cycles-lyapunov {level=2}
For the cycle array, let $\rho_n = \sum_{k \le n} \mathbb{E} \lvert I_k - 1/k \rvert^3 / s_n^3$, Lyapunov's sum of @def:lind-lyapunov with $\delta = 1$.

1. Show that $\rho_n \le 1/s_n$, and conclude that Lyapunov's condition holds.
2. Show that $\rho_n s_n \to 1$. The Go values of $\rho_n$ are $0.55918$ and $0.29027$ for $n = 10$ and $n = 10^5$. Compare them with $1/s_n$.
:::

::: exercise exr:lind-binary-signs {level=2}
Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent fair signs, let $a_k = 2^k$, and let $S_n = \sum_{k \le n} a_k \varepsilon_k$ with $s_n^2 = \sum_{k \le n} 4^k$.

1. Show that the share of the last term in the variance tends to $\frac34$, so Feller's condition fails.
2. Show that $S_n / 2^n$ has the law of $\sum_{j=0}^{n-1} 2^{-j} \varepsilon_{j+1}$, and that this tends in law to the uniform law on $[-2, 2]$. Use the characteristic function $\prod_j \cos(t/2^j)$ and the identity $\sin 2u = 2 \sin u \cos u$.
3. Conclude that $S_n / s_n$ tends in law to the uniform law on $[-\sqrt{3}, \sqrt{3}]$.
:::

::: exercise exr:lind-chi-squared {level=2}
Let $Z$ be standard normal in $\mathbb{R}^k$, so that $Z \sim N(0, I)$.

1. Show that $\mathbb{E} e^{s Z_1^2} = (1 - 2s)^{-1/2}$ for $s < \frac12$.
2. Use @thm:mgf-sum-independent and @thm:mgf-uniqueness to prove that $\lvert Z \rvert^2 \sim \chi^2(k)$, with @def:cl-chi-squared.
3. Let $Q$ be an orthogonal $k \times k$ matrix. Show that $\lvert QZ \rvert^2$ and $\lvert Z \rvert^2$ have the same law in two ways: from $\lvert QZ \rvert = \lvert Z \rvert$, and from the law of $QZ$.
:::

::: exercise exr:lind-sqrt-array {level=3}
Let $Y_k = \pm \sqrt{k}$ with the probability $1/(2k)$ each, and $Y_k = 0$ otherwise, independent, and let $S_n = Y_1 + \cdots + Y_n$.

1. Show that $\operatorname{Var} Y_k = 1$, that Feller's condition holds, and that $L_n(\varepsilon) \to 1 - \varepsilon^2$ for $0 < \varepsilon < 1$.
2. Conclude with @thm:lind-lindeberg-feller that $S_n / \sqrt{n}$ does not converge in law to $N(0, 1)$.
3. Prove that $\varphi_{S_n/\sqrt{n}}(t) \to \exp\big( -\int_0^1 (1 - \cos t\sqrt{u}) \, u^{-1} \, du \big)$, and compute the limit at $t = 1$ and $t = 2$. Compare with $e^{-t^2/2}$.
:::

::: exercise exr:lind-vector-lindeberg {level=3}
Let $X_{n,1}, \ldots, X_{n,k_n}$ be independent random vectors in $\mathbb{R}^d$ for each $n$, with the means $0$ and the covariance matrices $C_{n,k}$. Suppose that $\sum_k C_{n,k} \to \Sigma$ and that $\sum_k \mathbb{E}\big[\lvert X_{n,k} \rvert^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\}\big] \to 0$ for each $\varepsilon > 0$.

1. Fix $a \in \mathbb{R}^d$ with $\langle a, \Sigma a \rangle > 0$. Show that the real array $\langle a, X_{n,k} \rangle$ satisfies Lindeberg's condition after division by the spread of its row sum.
2. Prove that $\sum_k X_{n,k} \Rightarrow N(0, \Sigma)$. Treat the directions with $\langle a, \Sigma a \rangle = 0$ with Chebyshev's inequality.
:::

::: exercise exr:lind-gaussian-density {level=3}
Let $\Sigma$ be symmetric and positive definite, and let $X \sim N(\mu, \Sigma)$.

1. Write $\Sigma = A A^{\mathsf T}$ with $A$ invertible, and use $X = \mu + AZ$ and the change of variables formula to show that $X$ has the density
$$ f(x) = \frac{1}{(2\pi)^{d/2} \sqrt{\det \Sigma}} \exp\Big( -\frac12 \langle x - \mu, \Sigma^{-1} (x - \mu) \rangle \Big) . $$
2. For $d = 2$, check that this is the bivariate normal density of @def:bivariate-normal.
3. Show that the sets where $f$ is constant are ellipses, as in @fig:lind-gaussian-vector, and find their axes for the matrix of @ex:lind-correlated-pair.
:::

::: exercise exr:lind-sample-mean {level=3}
Let $X_1, \ldots, X_n$ be independent and $N(\mu, \sigma^2)$, with the mean $\bar X$.

1. Show that the vector $(\bar X, X_1 - \bar X, \ldots, X_n - \bar X)$ in $\mathbb{R}^{n+1}$ is a Gaussian vector.
2. Show that $\bar X$ is uncorrelated with each $X_i - \bar X$, and deduce from @prop:lind-uncorrelated-independent that $\bar X$ is independent of the sample variance $\frac{1}{n-1} \sum_i (X_i - \bar X)^2$.
3. With the method of the proof of @prop:lind-pearson, show that $\sum_i (X_i - \bar X)^2 / \sigma^2 \sim \chi^2(n - 1)$.
:::

::: exercise exr:lind-berry-esseen-bounded {level=3}
Let $X$ have the mean $\mu$ and the variance $\sigma^2 > 0$.

1. If $\lvert X - \mu \rvert \le M$, show that $\rho/\sigma^3 \le M/\sigma$.
2. For the Bernoulli law with $p = 0.1$, find the smallest $n$ for which the bound of @thm:lind-berry-esseen is at most $0.01$, and the same for the bound of @prop:berry-esseen.
3. The table of @ex:lind-binomial-error gives $\sqrt{n} \, d_n \approx 0.842$ for large $n$. About how large must $n$ be for $d_n \le 0.01$?
:::

::: exercise exr:lind-one-sided-pareto {level=3}
Let $X \ge 1$ with $\mathbb{P}(X > x) = x^{-\alpha}$ for $x \ge 1$, where $1 < \alpha < 2$, so that $\mathbb{E} X = \alpha/(\alpha - 1)$.

1. Let $\psi(s) = \mathbb{E}\big[e^{is(X - \mathbb{E} X)}\big]$. Show that $n \big( \psi(t/n^{1/\alpha}) - 1 \big) \to \int_0^\infty (e^{itx} - 1 - itx) \, \alpha x^{-\alpha - 1} \, dx$.
2. Accept that this integral is $\alpha \Gamma(-\alpha) \lvert t \rvert^\alpha (\cos(\pi\alpha/2) - i \operatorname{sgn}(t) \sin(\pi\alpha/2))$. For $\alpha = 3/2$, show that it is $-\sqrt{2\pi} \lvert t \rvert^{3/2} (1 + i \operatorname{sgn} t)$.
3. Conclude that $(S_n - n \mathbb{E} X)/n^{1/\alpha}$ converges in law, and that the real part of the limit exponent agrees with $c_\alpha$ of @thm:lind-stable.
:::

::: exercise exr:lind-cauchy-limit {level=2}
Let $\alpha = 1$ in @thm:lind-stable.

1. Integrate by parts and use @lem:chf-sine-integral to show that $c_1 = \int_0^\infty (1 - \cos u)/u^2 \, du = \pi/2$.
2. Conclude that $S_n/n$ tends in law to a Cauchy law, and find its quartiles.
3. Compare with the simulated value $0.2058$ of $\mathbb{E} \cos(S_n/n)$ for $n = 1000$ in @ex:lind-symmetric-pareto.
:::

::: exercise exr:lind-lindeberg-1922 {level=4 source=lindeberg1922}
Read Lindeberg's paper of 1922. Find his condition and the test function he uses in the replacement. Compare his bound for one replacement with the bound in the proof of @thm:lind-replacement, and explain why he needs three bounded derivatives.
:::

::: exercise exr:lind-feller-1936 {level=4 source=feller1936}
Read Feller's paper on the central limit theorem. Find his form of the condition that each term is small, and his proof that Lindeberg's condition is necessary. Compare it with part 2 of the proof of @thm:lind-lindeberg-feller, which uses the real parts of $1 - \varphi_{n,k}(t)$.
:::

::: exercise exr:lind-cycle-distance {level=2 compute=true}
Use the law of $K_n$ from @alg:lind-cycles and the function `KolmogorovLattice` of the Go package.

1. Compute $d_n = \sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ for $n = 10, 10^2, \ldots, 10^4$, and check the values of @ex:lind-cycles-clt.
2. Compute $d_n \sqrt{n}$ and $d_n s_n$. Which of them stays bounded? What does this say about the rate of convergence?
3. Compute the ratio $d_n/\rho_n$ and compare it with the constant $3$ of @thm:lind-berry-esseen.
:::

::: exercise exr:lind-lean {level=2 lean=true}
Mathlib proves the central limit theorem for independent real variables with the same law as `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum`. Its hypotheses are a law `HasLaw Y (gaussianReal 0 1)` for the limit, the mean $0$, the second moment $1$, independence `iIndepFun X P`, and the same law `IdentDistrib (X i) (X 0) P P`. Use it for a sequence of fair signs. You must prove that the second moment is $1$.

```lean
open MeasureTheory ProbabilityTheory Filter
open scoped Real Topology

example {Ω Ω' : Type*} {mΩ : MeasurableSpace Ω} {mΩ' : MeasurableSpace Ω'}
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    {X : ℕ → Ω → ℝ} {Y : Ω' → ℝ} (hY : HasLaw Y (gaussianReal 0 1) P')
    (hsign : ∀ i ω, X i ω = 1 ∨ X i ω = -1) (h0 : P[X 0] = 0)
    (hindep : iIndepFun X P) (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun (n : ℕ) ω ↦ (√n)⁻¹ * ∑ k ∈ Finset.range n, X k ω) atTop Y
      (fun _ ↦ P) P' := by
  sorry
```
:::
