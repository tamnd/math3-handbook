---
title: The growth rate and $R_0$
---

At the start of an epidemic the cases grow like $e^{rt}$, and the rate $r$ can be read from the counts of the first weeks. From here on $r$ is this rate, and not the recovered fraction of the sections before. The number $R_0$ cannot be counted so directly. How does $r$ determine $R_0$, and what else does it need?

## The linear equation of the start

In the model @eq:sirm-kermack the incidence is $q = s \Lambda$, and $\Lambda = \Lambda_0 + A * q$. At the start $s$ is close to $1$, so $q$ is close to $\Lambda$. If we put $s = 1$, the force of infection becomes the solution $j$ of the linear equation
$$ j(t) = \Lambda_0(t) + \int_0^t A(\tau) \, j(t - \tau) \, d\tau . $$ {#eq:sirm-linear}
This is the renewal equation of Section 3.6, with the kernel $A$ in the place of the maternity function: an infection plays the part of a birth. The kernel has a probabilistic form.

::: definition def:sirm-generation-interval (Generation interval) {lean="none: a definition of the model, with no counterpart in Mathlib"}
Let $A$ be as in @def:sirm-age-of-infection with $R_0 > 0$. The function $g = A / R_0$ is a probability density on $[0, \infty)$. It is the density of the **generation interval**, the time from the infection of a person to the infection of a person whom it infects. Its mean $T_g = \int_0^\infty \tau g(\tau) \, d\tau$ is the mean generation time.
:::

In the SIR model $A(\tau) = \beta e^{-\gamma \tau}$, so $g(\tau) = \gamma e^{-\gamma \tau}$ and $T_g = 1/\gamma$. The equation $R_0 \int_0^\infty e^{-r\tau} g(\tau) \, d\tau = 1$ is the Euler-Lotka equation @eq:popm-lotka for the kernel $A$.

::: theorem thm:sirm-growth-rate (The rate of growth at the start) {lean="none: the proof uses the key renewal theorem of P4, which has no Lean proof in this handbook"}
Let $A$ be as in @def:sirm-age-of-infection with $R_0 > 1$, and let $\Lambda_0 \ge 0$ be continuous and bounded, and not $0$ everywhere. Then:

1. The equation $R_0 \int_0^\infty e^{-r\tau} g(\tau) \, d\tau = 1$ has exactly one real root $r$, and $r > 0$.
2. The linear equation @eq:sirm-linear has exactly one measurable, locally bounded solution $j$, and
$$ e^{-rt} j(t) \to \frac{1}{\kappa} \int_0^\infty e^{-rt} \Lambda_0(t) \, dt > 0 , \qquad \kappa = \int_0^\infty \tau e^{-r\tau} A(\tau) \, d\tau < \infty . $$
:::

::: proof
Let $\psi(x) = \int_0^\infty e^{-x\tau} A(\tau) \, d\tau$. Since $A$ is integrable, $\psi(x) \le R_0 < \infty$ for $x \ge 0$, so $0$ lies in the set where $\psi$ is finite. Also $\psi(0) = R_0 > 1$, and $A$ is not $0$ almost everywhere. By parts 2 and 3 of @lem:popm-lotka-root, $\psi(r) = 1$ has exactly one root $r$, and $r > 0$. Since $0 < r$ lies in that set, part 2 also gives $\kappa < \infty$. This proves part 1.

The function $z(t) = e^{-rt} \Lambda_0(t)$ is continuous, and $\lvert z(t) \rvert \le \lVert \Lambda_0 \rVert_\infty e^{-rt}$. The bound is nonincreasing and integrable, so $z$ is directly Riemann integrable by @lem:popm-dri-bound. Now @thm:popm-renewal with $k = A$ and $G = \Lambda_0$ gives the unique solution and the limit. The function $\Lambda_0 \ge 0$ is continuous and positive at some point, so it is positive on an interval, and the limit is positive.
:::

The theorem is about the linear equation @eq:sirm-linear. It says that the solution of the linear problem grows like $e^{rt}$. It makes no claim on the model @eq:sirm-kermack for all time: there $s$ falls, and the growth stops.

## Two laws, one rate

Let a growth rate $r > 0$ be measured. Part 1 of @thm:sirm-growth-rate turns around: the number $R_0$ that a generation interval $g$ and the rate $r$ give is
$$ R_0 = \frac{1}{\int_0^\infty e^{-r\tau} g(\tau) \, d\tau} . $$ {#eq:sirm-wallinga}
Wallinga and Lipsitch derived this formula and showed how the shape of the law $g$ changes it [@wallingalipsitch2007]. It needs the whole law $g$, not only $r$.

::: corollary cor:sirm-growth-bounds (Bounds for $R_0$ from the growth rate) {lean="none: the strict form of Jensen's inequality for this density is not stated in Mathlib"}
Let $g$ be a probability density on $[0, \infty)$ with a finite mean $T_g$, let $r > 0$, and define $R_0$ by @eq:sirm-wallinga. Then
$$ 1 < R_0 < e^{r T_g} . $$
The upper bound is sharp: for the uniform law on $[T - h, T + h]$, with $0 < h \le T$, $R_0 = e^{rT} rh / \sinh(rh)$, which tends to $e^{rT}$ as $h \to 0$.
:::

::: proof
Let $m = T_g$ and $\phi(\tau) = e^{-r\tau}$. Since $\phi(\tau) < 1$ for $\tau > 0$ and $g$ is a density, $\int \phi g < \int g = 1$, so $R_0 > 1$. The function $\phi$ is strictly convex, so $\phi(\tau) \ge \phi(m) + \phi'(m)(\tau - m)$, with equality only at $\tau = m$. Integrate against $g$. The term with $\phi'(m)$ gives $0$, since $\int \tau g = m$. The difference of the two sides is positive except at one point, and a single point has the measure $0$ under a density. So $\int \phi g > \phi(m) = e^{-rm}$, that is $R_0 < e^{rm}$. For the uniform law, $\int \phi g = (e^{-r(T - h)} - e^{-r(T + h)}) / (2rh) = e^{-rT} \sinh(rh) / (rh)$.
:::

The lower bound is the limit of short generations. The upper bound is the case of a fixed generation time, which no density has. For the usual laws, @eq:sirm-wallinga has a closed form.

- Exponential law with mean $T_g$: $\int e^{-r\tau} g = 1/(1 + r T_g)$, so $R_0 = 1 + r T_g$.
- Gamma law with mean $T_g$ and shape $k$, the density $\tau^{k - 1} e^{-k\tau/T_g} (k/T_g)^k / \Gamma(k)$: then $R_0 = (1 + r T_g / k)^k$.

::: example ex:sirm-two-laws (One rate, two numbers)
Let the cases double in about one week, with $r = 0.1$ per day, and let the mean generation time be $T_g = 7$ days. These numbers are invented. The exponential law gives $R_0 = 1 + 0.7 = 1.7$. The uniform law on $[6, 8]$ days gives $R_0 = e^{0.7} \cdot 0.1 / \sinh(0.1) = 2.0104$, close to the bound $e^{0.7} = 2.0138$. Gamma laws lie between: for the shapes $k = 2, 4, 10, 100$ the formula gives $1.8225$, $1.9061$, $1.9672$ and $2.0088$. By @prop:sirm-final-equation the final sizes for $1.7$ and $2.0104$ are $0.6912$ and $0.7996$. @fig:sirm-generation shows the two laws.
:::

::: figure fig:sirm-generation {fig=c23-sirm-generation panels=2 width=1.0}
Two densities $g$ of the generation interval with the mean 7 days. (a) The exponential law. (b) The uniform law on $[6, 8]$. With the same growth rate $r = 0.1$ per day they give $R_0 = 1.7$ and $R_0 = 2.0104$. The dashed curve $R_0 e^{-r\tau} g(\tau)$ is a density too, by @eq:sirm-wallinga.
:::

::: pitfall pit:sirm-rate-not-number (The rate does not fix the number)
Two epidemics with the same rate $r$ and the same mean generation time can have different numbers $R_0$, and so different final sizes and thresholds. In @ex:sirm-two-laws the law with more spread gives the smaller $R_0$: by the convexity of $e^{-r\tau}$, early generations add more to the growth than late ones take away.
:::

::: check chk:sirm-growth-rate
1. For the SIR model, show that @eq:sirm-wallinga gives $r = \beta - \gamma$. Compare with the linearization $i' = (\beta - \gamma) i$ at $s = 1$.
2. Find $R_0$ for the gamma law of shape $2$, $T_g = 7$ days and $r = 0.1$ per day.
3. Why does the proof of @thm:sirm-growth-rate need $R_0 > 1$, and what does @lem:popm-lotka-root say for $R_0 < 1$?
:::
