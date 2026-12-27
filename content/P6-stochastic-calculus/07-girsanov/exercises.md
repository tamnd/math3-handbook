---
title: Exercises
---

::: exercise exr:girs-drift-density {level=1}
Let $\theta \in \mathbb{R}$ and $0 < t_1 < \cdots < t_n = t$. Compare the joint densities of $(B_{t_1} + \theta t_1, \ldots, B_{t_n} + \theta t_n)$ and of $(B_{t_1}, \ldots, B_{t_n})$, and show that their ratio is $e^{\theta x_n - \theta^2 t/2}$. Conclude with @thm:salg-pi-lambda that $e^{\theta B_t - \theta^2 t/2}$ is the density of the law of $(B_s + \theta s)_{s \le t}$ with respect to the law of $(B_s)_{s \le t}$.
:::

::: exercise exr:girs-drift-two {level=1}
Show with @prop:girs-negative-drift that a Brownian motion with drift $-1$ from $0$ ever reaches $2$ with probability $e^{-4} = 0.0183$. Which levels does it reach with probability at least $\frac12$?
:::

::: exercise exr:girs-bayes-check {level=1}
Let $\mathbb{Q} = \mathcal{E}(\theta B)_T \cdot \mathbb{P}$ for a constant $\theta$. Use the formula of Bayes (@prop:girs-bayes) to show that $\mathbb{E}_{\mathbb{Q}}[B_t \mid \mathcal{F}_s] = B_s + \theta (t - s)$ for $s \le t \le T$. Check the answer with @cor:girs-brownian.
:::

::: exercise exr:girs-novikov-bounded {level=1}
Let $\theta$ be progressive with $\lvert \theta_s \rvert \le K$, and $L = \int \theta \, dB$. Show that Novikov's condition @eq:girs-novikov holds on every $[0, T]$, and so that $\mathcal{E}(L)$ is a martingale.
:::

::: exercise exr:girs-singular {level=2}
Let $\mu \ne 0$, and let $\mathbb{P}_\mu$ be the law of $(B_t + \mu t)_{t \ge 0}$ on $C[0, \infty)$. Show that $\mathbb{P}_\mu$ and $\mathbb{P}_0$ are equivalent on each $\mathcal{C}_t$ but singular on $\mathcal{C}$. Use that $B_t/t \to 0$ almost surely. Show also that the densities $e^{\mu X_t - \mu^2 t/2}$ of $\mathbb{P}_\mu$ on $\mathcal{C}_t$ tend to $0$ almost surely under $\mathbb{P}_0$, so that they form a martingale that is not uniformly integrable.
:::

::: exercise exr:girs-ito-proof {level=2}
Let $\theta$ be bounded and progressive, $Z = \mathcal{E}(\int \theta \, dB)$, $\mathbb{Q} = Z_T \cdot \mathbb{P}$ and $W_t = B_t - \int_0^{t \wedge T} \theta_s \, ds$, in dimension one. Without @thm:girs-girsanov, show with the product rule that $WZ$ and $(W^2 - t) Z$ are $\mathbb{P}$-local martingales on $[0, T]$. Conclude with the lemma in the proof of @thm:girs-girsanov and @thm:bdg-levy that $W$ is a Brownian motion on $[0, T]$ under $\mathbb{Q}$.
:::

::: exercise exr:girs-ig-moments {level=2}
Let $\mu > 0$ and $a > 0$. Show with the first form of @eq:girs-inverse-gaussian and @prop:ctm-first-passage that $\mathbb{E} \, e^{-\lambda T_a} = e^{a (\mu - \sqrt{\mu^2 + 2 \lambda})}$ for $\lambda \ge 0$. Deduce that $\mathbb{E} \, T_a = a/\mu$ and $\operatorname{Var} T_a = a/\mu^3$.
:::

::: exercise exr:girs-quadratic-lambda {level=2}
Let $\lambda > 0$. Repeat the proof of @prop:girs-quadratic-functional with $\theta = -\sqrt{2 \lambda} \, B$, using @exr:girs-benes to see that $\mathcal{E}(-\sqrt{2 \lambda} \int B \, dB)$ is a martingale on $[0, 1]$ when $\lambda > \frac12$, to show that $\mathbb{E} \exp(-\lambda \int_0^1 B_s^2 \, ds) = (\cosh \sqrt{2 \lambda})^{-1/2}$. Evaluate it for $\lambda = 1$.
:::

::: exercise exr:girs-kazamaki {level=2}
Assume Novikov's condition @eq:girs-novikov. Show that $L^T$ is a martingale, that $e^{L/2}$ is a submartingale on $[0, T]$, and, with the inequality of Step 1 of the proof of @thm:girs-novikov applied to $\mathbb{E}[e^{L_S/2} \mathbf{1}_A]$, that it is uniformly integrable. So Novikov's condition implies Kazamaki's.
:::

::: exercise exr:girs-max-drift {level=2}
Let $a > 0$, $\mu \in \mathbb{R}$, $t > 0$ and $\bar\Phi(x) = \mathbb{P}(N > x)$ for a standard normal $N$. Show that
$$ \mathbb{P}\Big( \max_{s \le t} (B_s + \mu s) \ge a \Big) = \bar\Phi\Big( \frac{a - \mu t}{\sqrt t} \Big) + e^{2 \mu a} \, \bar\Phi\Big( \frac{a + \mu t}{\sqrt t} \Big) . $$
Write the left side as $\mathbb{E}[\mathbf{1}\{\max_{s \le t} B_s \ge a\} \, e^{\mu B_t - \mu^2 t/2}]$ and use the joint law of the maximum and $B_t$ from the reflection principle. Check the value $0.1803$ of Section 7.1 for $a = 1$, $\mu = -\frac12$ and $t = 1$.
:::

::: exercise exr:girs-mle {level=2}
Show that the estimator $\hat\theta = X_T/T$ of @eq:girs-mle is unbiased with variance $1/T$, and that $\hat\theta \to \theta$ almost surely as $T \to \infty$. Show that the estimator built from the grid values $X_{kT/n}$, $k \le n$, by maximum likelihood is again $X_T/T$, for every $n$.
:::

::: exercise exr:girs-sgn-stationary {level=2}
For $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$ the generator is $\mathcal{L} f = -\operatorname{sgn} f' + \frac12 f''$. Show that $p(y) = e^{-2 \lvert y \rvert}$ is a probability density with $\int \mathcal{L} f(y) \, p(y) \, dy = 0$ for every $f \in C_c^\infty(\mathbb{R})$. Find the density $p$ with the same property for $dX_t = -c \operatorname{sgn}(X_t) \, dt + dB_t$, $c > 0$, and its variance.
:::

::: exercise exr:girs-bridge {level=3}
Let $X_t = B_t - t B_1$ be the Brownian bridge of @def:gpr-bridge and $t < 1$. Show that the law of $(X_s)_{s \le t}$ has the density
$$ (1 - t)^{-1/2} \exp\Big( -\frac{B_t^2}{2 (1 - t)} \Big) $$
with respect to the law of $(B_s)_{s \le t}$. Show that this density process is $\mathcal{E}(L)_t$ with $L_t = -\int_0^t B_s/(1 - s) \, dB_s$, and that under the new measure $B$ solves $dB_t = -B_t/(1 - t) \, dt + dW_t$. Why does the density have no limit in $L^1$ as $t \to 1$?
:::

::: exercise exr:girs-uniqueness-time {level=3}
Let $b \colon [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^d$ be Borel and bounded. Adapt the proof of @thm:girs-weak-existence to show that $dX_t = b(t, X_t) \, dt + dB_t$ has a weak solution from each $x$, with uniqueness in law. Two steps of the proof use that $b$ does not depend on $t$. Replace the step through @thm:wsol-equivalence by a direct check that $X_t - x - \int_0^t b(s, X_s) \, ds$ is a Brownian motion under $\mathbb{Q}$, and apply @lem:wsol-law to the process $(t, X_t)$ in $\mathbb{R}^{1 + d}$.
:::

::: exercise exr:girs-entropy {level=3}
For $h \in H$ show that the relative entropy of $\mathbb{W}_h$ with respect to $\mathbb{W}$ is
$$ \int \log \frac{d\mathbb{W}_h}{d\mathbb{W}} \, d\mathbb{W}_h = \frac12 \int_0^1 h'(s)^2 \, ds . $$
Use that $I_h$ has the law $N(\lVert h \rVert_H^2, \lVert h \rVert_H^2)$ under $\mathbb{W}_h$. Compare with the divergence $(\theta - \theta')^2 T/2$ between the laws of $\theta t + B$ and $\theta' t + B$ on $[0, T]$.
:::

::: exercise exr:girs-benes {level=4}
Let $b \colon [0, T] \times \mathbb{R} \to \mathbb{R}$ be Borel with $\lvert b(t, x) \rvert \le K (1 + \lvert x \rvert)$. Show that $\mathcal{E}(\int b(s, B_s) \, dB_s)$ is a martingale on $[0, T]$. Cut $[0, T]$ into intervals of length $\delta$ so small that Novikov's condition holds for the increments of the integral on each, with the bound $\mathbb{E} \, e^{c \sup_{s \le T} B_s^2} < \infty$ for $c < 1/(2T)$, and join the pieces with the tower rule. This is Beneš's criterion [@benes1971].
:::

::: exercise exr:girs-compute {level=2 compute=true}
Estimate $\mathbb{P}(\max_{s \le 20} (B_s - s/2) \ge 1)$ in the two ways of @ex:girs-opening-weights: by plain simulation of $10000$ paths with the bridge test of @eq:ctm-bridge, and by the weights of @alg:girs-weights. Report both estimates with their standard errors, compare them with the exact value from @exr:girs-max-drift, and find how many paths the plain method needs to reach the standard error of the weights.
:::

::: exercise exr:girs-lean {level=2 lean=true}
Prove in Lean with Mathlib that $\int_{\mathbb{R}} e^{\theta x - \theta^2/2} \, (2 \pi)^{-1/2} e^{-x^2/2} \, dx = 1$ for every real $\theta$. Complete the square, shift the variable with `integral_sub_right_eq_self`, and finish with `integral_gaussian`.
:::

## Talk about it

- A change of measure can add a drift but cannot change the bracket. What does this say about a model in which one wants to move from the real probability of a market to a pricing probability, and which parameter of the model stays the same?
- The weights of @ex:girs-opening-weights gave a smaller error than plain simulation. When would weights do worse? Think of a reference measure whose paths rarely do what the target paths do.
- @thm:girs-weak-existence builds a solution for any bounded Borel drift, while Chapter 5 needed a Lipschitz drift. What does the weak solution lack that the strong solution of Chapter 5 has, and what do Zvonkin and Veretennikov give back?
- Project: change `InverseGaussian` of `examples/P6/girsanov` to sample $T_a$ for $B_t + \mu t$ with $\mu < 0$, conditioned on $T_a < \infty$. Check that the acceptance rate is $e^{-\lvert \mu \rvert a}$ and that the sample mean is $a/\lvert \mu \rvert$, and explain the answer with @eq:girs-inverse-gaussian.
