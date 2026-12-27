---
title: "First passage with a drift"
---

Let $B$ be a Brownian motion from $0$, let $\mu \in \mathbb{R}$ and $a > 0$, and let $T_a = \inf\{t : B_t + \mu t = a\}$ and $S_a = \inf\{t : B_t = a\}$. P4 found the law of $S_a$ by the reflection principle (@prop:ctm-first-passage): it has the density $a (2 \pi t^3)^{-1/2} e^{-a^2/(2t)}$ and the Laplace transform $\mathbb{E} \, e^{-\lambda S_a} = e^{-a \sqrt{2 \lambda}}$. A change of measure turns the law of $S_a$ into the law of $T_a$, as in Section 7.1.

::: proposition prop:girs-inverse-gaussian (The passage time of a Brownian motion with drift)
For every $\mu \in \mathbb{R}$, $a > 0$ and $s \ge 0$,
$$ \mathbb{P}(T_a \le s) = \mathbb{E}\big[ \mathbf{1}\{S_a \le s\} \, e^{\mu a - \mu^2 S_a/2} \big] = \int_0^s \frac{a}{\sqrt{2 \pi t^3}} \exp\Big( -\frac{(a - \mu t)^2}{2t} \Big) \, dt . $$ {#eq:girs-inverse-gaussian}
:::

::: proof
Fix $t \ge s$ and let $\mathbb{Q} = \mathcal{E}(\mu B)_t \cdot \mathbb{P}$, with $\mathcal{E}(\mu B)_t = e^{\mu B_t - \mu^2 t/2}$, a probability by @prop:itof-exp-bm. By @cor:girs-brownian, $B_r - \mu r$ is a Brownian motion on $[0, t]$ under $\mathbb{Q}$, so the law of $(B_r)_{r \le t}$ under $\mathbb{Q}$ is the law of $(B_r + \mu r)_{r \le t}$ under $\mathbb{P}$. The event $\{T_a \le s\}$ depends only on the path on $[0, s]$, so
$$ \mathbb{P}(T_a \le s) = \mathbb{Q}(S_a \le s) = \mathbb{E}\big[ \mathbf{1}\{S_a \le s\} \, \mathcal{E}(\mu B)_t \big] . $$
The event $\{S_a \le s\}$ lies in $\mathcal{F}_{S_a \wedge t}$, and optional stopping (@thm:ctm-optional-stopping) at the bounded time $S_a \wedge t$ gives $\mathbb{E}[\mathcal{E}(\mu B)_t \mid \mathcal{F}_{S_a \wedge t}] = \mathcal{E}(\mu B)_{S_a \wedge t}$. On $\{S_a \le s\}$ this is $e^{\mu a - \mu^2 S_a/2}$, since $B_{S_a} = a$. This is the first equality. For the second, integrate against the density of $S_a$ and combine the exponents:
$$ \mu a - \frac{\mu^2 t}{2} - \frac{a^2}{2t} = -\frac{a^2 - 2 \mu a t + \mu^2 t^2}{2t} = -\frac{(a - \mu t)^2}{2t} . $$
:::

For $\mu \ge 0$ the integrand of @eq:girs-inverse-gaussian is a probability density on $(0, \infty)$, by the next proposition. For $\mu > 0$ it is the **inverse Gaussian distribution** with the parameters $a$ and $\mu$. Its mean is $a/\mu$ and its variance $a/\mu^3$ (@exr:girs-ig-moments): the time to cover the distance $a$ at the speed $\mu$, with a spread that grows as the speed falls. @fig:girs-inverse-gaussian compares the densities for three drifts.

::: figure fig:girs-inverse-gaussian {fig=p6-girs-inverse-gaussian width=0.95}
The densities of $T_1$ from @eq:girs-inverse-gaussian on $(0, 6]$ for the drifts $\mu = 0$ (dotted), $0.5$ (dashed) and $1$ (solid). For $\mu = 0$ the density decays like $t^{-3/2}$ and the mean is infinite; for $\mu = 0.5$ and $\mu = 1$ the means are $2$ and $1$.
:::

::: proposition prop:girs-negative-drift (Will the level be reached?)
For $a > 0$, $\mathbb{P}(T_a < \infty) = 1$ if $\mu \ge 0$, and $\mathbb{P}(T_a < \infty) = e^{-2 \lvert \mu \rvert a}$ if $\mu < 0$.
:::

::: proof
Let $s \to \infty$ in the first form of @eq:girs-inverse-gaussian. By monotone convergence, and since $S_a < \infty$ almost surely,
$$ \mathbb{P}(T_a < \infty) = e^{\mu a} \, \mathbb{E} \, e^{-\mu^2 S_a/2} = e^{\mu a} e^{-a \sqrt{\mu^2}} = e^{\mu a - \lvert \mu \rvert a} , $$
by the Laplace transform of @prop:ctm-first-passage with $\lambda = \mu^2/2$. This is $1$ for $\mu \ge 0$ and $e^{-2 \lvert \mu \rvert a}$ for $\mu < 0$.
:::

For $\mu < 0$ this is a second proof of @eq:ctm-sup-drift. P4 proves it by optional stopping for the martingale $e^{-2 \mu X_t}$, through the exit of an interval (@prop:ctm-wald). Here the exit of an interval plays no part: the drift enters only through the weight $e^{\mu a - \mu^2 S_a/2}$, which is $e^{-1/2 - S_1/8}$ for the numbers of Section 7.1. The same weight bounded by $e^{\mu a}$ gives a sampler.

::: example ex:girs-inverse-gaussian-sample (Sampling the inverse Gaussian law)
Let $\mu > 0$. Propose $S_a = a^2/Z^2$ with a standard normal $Z$, and accept it with the probability $e^{-\mu^2 S_a/2}$, the weight divided by its bound $e^{\mu a}$. The accepted values have the density of $S_a$ times $e^{\mu a - \mu^2 t/2}$, normalized, which is the inverse Gaussian density by @eq:girs-inverse-gaussian. A proposal is accepted with the probability $\mathbb{E} \, e^{-\mu^2 S_a/2} = e^{-\mu a}$, which is $e^{-1/2} = 0.6065$ for $a = 1$ and $\mu = 0.5$. The function `InverseGaussian` of `examples/P6/girsanov` draws $100000$ values for these parameters. Their mean is $1.9989$ with the standard error $0.0090$, against $a/\mu = 2$, and their variance is $8.0399$, against $a/\mu^3 = 8$.
:::

::: algorithm alg:girs-inverse-gaussian (A rejection sampler for the passage time)
The function `InverseGaussian` draws $T_a$ for the drift $\mu > 0$ from passage times without drift.

```go file=examples/P6/girsanov/girsanov.go region=ig
for {
    z, _ := s.Normals()
    tau := a * a / (z * z)
    if s.Uniform() < math.Exp(-mu*mu*tau/2) {
        return tau
    }
}
```
:::

::: check chk:girs-first-passage
1. For $\mu = -\frac12$ and $a = 1$, what is the integral of the density @eq:girs-inverse-gaussian over $(0, \infty)$?
2. The sampler of @ex:girs-inverse-gaussian-sample is run with $\mu < 0$. What is the law of the values it returns?
:::
