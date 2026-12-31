---
title: Any law of the infectious time
---

The SIR model gives the time of the illness an exponential law. Few illnesses behave so: most have a latent time without infectiousness, and a length that varies less. Does the final size of @sec:sirm-final-size change when the law of the infectious time changes?

## Infection by the age of the infection

Kermack and McKendrick wrote their model of 1927 for any law [@kermack1927]. Call the time since a person was infected the age of its infection. Let $A(\tau)$ be the mean rate at which one person, infected $\tau$ time units ago, infects others in a population of susceptible people. The mean includes the chance that the person has already recovered. Let $q(t) = -s'(t)$ be the incidence, the fraction of the population infected per unit of time. The people infected before time $0$ add a known force $\Lambda_0(t)$.

::: definition def:sirm-age-of-infection (Age-of-infection model) {lean="none: the model is an integro-differential equation, which has no Lean form in this handbook"}
Let $A : [0, \infty) \to [0, \infty)$ be bounded and measurable with $R_0 = \int_0^\infty A < \infty$. Let $\Lambda_0 : [0, \infty) \to [0, \infty)$ be continuous, bounded and integrable, and let $s_0 \in (0, 1]$. The **age-of-infection model** is the problem
$$ s'(t) = -s(t) \Lambda(t) , \qquad \Lambda(t) = \Lambda_0(t) + \int_0^t A(\tau) \big( {-s'(t - \tau)} \big) \, d\tau , \qquad s(0) = s_0 . $$ {#eq:sirm-kermack}
A solution is a function $s$ of class $C^1$ on $[0, \infty)$ with these properties. The function $\Lambda$ is the force of infection.
:::

The SIR model is the case $A(\tau) = \beta e^{-\gamma \tau}$ and $\Lambda_0(t) = \beta i_0 e^{-\gamma t}$. A person infected $\tau$ ago is still ill with the probability $e^{-\gamma \tau}$, and then infects at the rate $\beta$. Here $\int_0^\infty A = \beta/\gamma$ and $\int_0^\infty \Lambda_0 = R_0 i_0$. Put $i(t) = i_0 e^{-\gamma t} + \int_0^t e^{-\gamma \tau} q(t - \tau) \, d\tau$. Then $\Lambda = \beta i$ and $i' = q - \gamma i$, which is @eq:sirm-sir.

The model has an integral form. Let $s$ be a solution, let $\Phi_0(t) = \int_0^t \Lambda_0$ and let $\bar A(\tau) = \int_0^\tau A$. By @eq:sirm-kermack, $\ln(s_0/s(t)) = \int_0^t \Lambda$. Fubini's theorem gives
$$ \int_0^t \! \int_0^v A(v - u) q(u) \, du \, dv = \int_0^t q(u) \bar A(t - u) \, du = \int_0^t A(t - \sigma) \big( s_0 - s(\sigma) \big) \, d\sigma . $$
The second equality is Fubini again, with $s_0 - s(\sigma) = \int_0^\sigma q$. Hence
$$ s(t) = s_0 \exp \Big( -\Phi_0(t) - \int_0^t A(t - \sigma) \big( s_0 - s(\sigma) \big) \, d\sigma \Big) . $$ {#eq:sirm-kermack-integral}

::: theorem thm:sirm-kermack (Kermack and McKendrick) {lean="none: the proof uses Fubini's theorem and dominated convergence of N6, and the fixed point theorem of Banach, with no Lean form in this handbook"}
Let $A$, $\Lambda_0$ and $s_0$ be as in @def:sirm-age-of-infection.

1. The integral equation @eq:sirm-kermack-integral has exactly one continuous solution $s$ on $[0, \infty)$, and on each interval $[0, T]$ no other continuous solution. This $s$ is positive, nonincreasing and of class $C^1$, and it is the only solution of @eq:sirm-kermack.
2. The limit $s_\infty = \lim_{t \to \infty} s(t)$ is positive, and
$$ \ln \frac{s_0}{s_\infty} = R_0 (s_0 - s_\infty) + \int_0^\infty \Lambda_0 . $$ {#eq:sirm-kermack-final}
3. If $\int_0^\infty \Lambda_0 > 0$, then $s_\infty$ is the only root of @eq:sirm-kermack-final in $(0, s_0)$, and $R_0 s_\infty < 1$. If $\int_0^\infty \Lambda_0 = 0$, then $s(t) = s_0$ for all $t$. In this case @eq:sirm-kermack-final has the root $s_0$, and it has a second root in $(0, s_0)$ if and only if $R_0 s_0 > 1$.
:::

Plan: a map $\mathcal T$ built from the right side of @eq:sirm-kermack-integral is a contraction for a weighted norm, which gives existence; Gronwall's inequality gives uniqueness. The map keeps nonincreasing functions, so $s$ is nonincreasing. A bound on the growth of the exponent makes $s$ Lipschitz, and then Fubini's theorem makes it $C^1$. Dominated convergence gives the limit, and convexity counts the roots.

::: proof
For a bounded measurable $g$ on $[0, \infty)$ let $(A * g)(t) = \int_0^t A(t - \sigma) g(\sigma) \, d\sigma$. Extend $A$ and $g$ by $0$ to $\mathbb{R}$, so that $A \in L^1(\mathbb{R})$. Then $\lvert (A * g)(t + h) - (A * g)(t) \rvert \le \lVert g \rVert_\infty \int_{\mathbb{R}} \lvert A(x + h) - A(x) \rvert \, dx$, which tends to $0$ as $h \to 0$ by the continuity of translations in $L^1$. So $A * g$ is continuous.

*Existence.* Let $X$ be the set of continuous functions $u : [0, \infty) \to [0, s_0]$, with the distance $\lVert u - v \rVert_\theta = \sup_t e^{-\theta t} \lvert u(t) - v(t) \rvert$ for $\theta = 2 s_0 \lVert A \rVert_\infty + 1$. A Cauchy sequence in $X$ converges uniformly on each $[0, T]$ to some $u \in X$, and then also in this distance. So $X$ is complete. Let
$$ \mathcal T u(t) = s_0 \exp \big( -\Phi_0(t) - (A * (s_0 - u))(t) \big) . $$
The exponent is $\le 0$, so $\mathcal T u \in X$. For $a, b \ge 0$ we have $\lvert e^{-a} - e^{-b} \rvert \le \lvert a - b \rvert$. So for $u, v \in X$,
$$ \lvert \mathcal T u(t) - \mathcal T v(t) \rvert \le s_0 \lVert A \rVert_\infty \int_0^t \lvert u - v \rvert \le s_0 \lVert A \rVert_\infty \lVert u - v \rVert_\theta \frac{e^{\theta t}}{\theta} . $$
Hence $\lVert \mathcal T u - \mathcal T v \rVert_\theta \le \frac12 \lVert u - v \rVert_\theta$, and $\mathcal T$ is a [[contraction|contraction]]. The fixed point theorem of Banach gives a fixed point $s \in X$, a solution of @eq:sirm-kermack-integral.

*Uniqueness.* Let $u$ be a continuous solution on $[0, T]$, with $M = \max \lvert u \rvert$. Write $u = s_0 e^{-a_u}$ and $s = s_0 e^{-a_s}$ as above. Then $a_s \ge 0$ and $a_u \ge -c$ with $c = T \lVert A \rVert_\infty (M + s_0)$, and $e^{-x}$ is Lipschitz with the constant $e^{c}$ on $[-c, \infty)$. So $\lvert u(t) - s(t) \rvert \le L \int_0^t \lvert u - s \rvert$ with $L = e^{c} s_0 \lVert A \rVert_\infty$. By [[gronwall-inequality|Gronwall's inequality]], $u = s$ on $[0, T]$.

*Monotonicity.* Let $u \in X$ be nonincreasing. Then $(A * (s_0 - u))(t) = \int_0^t A(\tau) (s_0 - u(t - \tau)) \, d\tau$ has an integrand $\ge 0$ that does not decrease in $t$, over an interval that grows with $t$. Also $\Phi_0$ does not decrease. So $\mathcal T u$ is nonincreasing. The nonincreasing functions form a closed subset of $X$, so the iterates of $\mathcal T$ from $u = s_0$ stay in it, and so does their limit $s$. Also $s = \mathcal T s > 0$.

*Smoothness.* Write $s = s_0 e^{-a}$ with $a = \Phi_0 + A * (s_0 - s)$. For $h > 0$, $a(t + h) - a(t)$ is the sum of three terms $\ge 0$:
$$ \int_t^{t + h} \! \Lambda_0 + \int_t^{t + h} \! A(\tau) \big( s_0 - s(t + h - \tau) \big) d\tau + \int_0^t \! A(\tau) \big( s(t - \tau) - s(t + h - \tau) \big) d\tau . $$
The last integral is at most $\lVert A \rVert_\infty (\int_0^h s - \int_t^{t + h} s) \le \lVert A \rVert_\infty s_0 h$. So $0 \le a(t + h) - a(t) \le (\lVert \Lambda_0 \rVert_\infty + 2 s_0 \lVert A \rVert_\infty) h$. Hence $a$ and $s$ are Lipschitz. Then $s$ has a derivative almost everywhere, $q = -s'$ is bounded and measurable, and $s_0 - s(\sigma) = \int_0^\sigma q$. The computation before the theorem, read backwards, gives $a(t) = \int_0^t (\Lambda_0 + A * q)$. The integrand is continuous, so $a$ is $C^1$ with $a' = \Lambda_0 + A * q$. So $s$ is $C^1$, $q = -s'$ everywhere, and $s' = -s \Lambda$ with $\Lambda = \Lambda_0 + A * (-s')$. Every solution of @eq:sirm-kermack solves @eq:sirm-kermack-integral, so it equals $s$.

*The limit.* The function $s$ decreases to some $s_\infty \ge 0$. In $a(t) = \Phi_0(t) + \int_0^t A(\tau) (s_0 - s(t - \tau)) \, d\tau$, the integrand tends to $A(\tau)(s_0 - s_\infty)$ for each $\tau$ and stays below $s_0 A(\tau)$. Dominated convergence gives $a(t) \to \int_0^\infty \Lambda_0 + R_0 (s_0 - s_\infty)$, a finite number. So $s_\infty = s_0 e^{-a(\infty)} > 0$, and this is @eq:sirm-kermack-final.

*The roots.* Let $c_0 = \int_0^\infty \Lambda_0$ and $g(x) = \ln(s_0/x) - R_0(s_0 - x) - c_0$ on $(0, s_0]$. It is strictly convex, and $g(s_0) = -c_0$. If $c_0 > 0$, then $s_\infty \ne s_0$, and part 4 of the proof of @thm:sirm-final-size, with $g$ for $f$, gives the claims. If $c_0 = 0$, the continuous function $\Lambda_0 \ge 0$ is $0$. Then $u = s_0$ is a fixed point of $\mathcal T$, so $s = s_0$. Now $g(s_0) = 0$ and $g'(s_0) = R_0 - 1/s_0$. If $R_0 s_0 > 1$, then $g < 0$ on an interval to the left of $s_0$, and $g(x) \to +\infty$ as $x \to 0$, so $g$ has a root in $(0, s_0)$. If $R_0 s_0 \le 1$, then $g' < 0$ on $(0, s_0)$ and $g > 0$ there.
:::

So $s$ is unique among the continuous functions, and it is $C^1$ although $A$ need not be continuous. The final relation @eq:sirm-kermack-final contains $A$ only through $R_0 = \int A$. Miller reaches the same conclusion for a wide class of models: the final size depends on the chance of transmission, not on its timing [@miller2012]. For the SIR model, @eq:sirm-kermack-final with $\int \Lambda_0 = R_0 i_0$ is @eq:sirm-final-relation. For a small first infection, the proof of @prop:sirm-final-equation applies again, and gives @eq:sirm-final-size.

::: example ex:sirm-three-laws (Three laws, one final size)
Take $R_0 = 2$ and three kernels with the time unit one day. First, the SIR model with a mean illness of 7 days, $A(\tau) = \frac27 e^{-\tau/7}$. Second, an illness of exactly 7 days, $A = \frac27$ on $[0, 7)$ and $0$ after. Third, $A(\tau) = \frac{8}{49} \tau e^{-2\tau/7}$, which @sec:sirm-growth-rate calls a gamma law of shape 2 for the time between two cases. Let the fraction $i_0 = 10^{-4}$ be infected at time $0$, so $\Lambda_0 = i_0 A$ and $s_0 = 1 - i_0$. A numerical solution of @eq:sirm-kermack-integral gives $s_\infty = 0.20315$ for all three, the value of @sec:sirm-opening. The day when half of the population is infected differs:

| Kernel | exponential | fixed 7 days | gamma |
| --- | --- | --- | --- |
| day with $s = 1/2$ | 63.5 | 39.5 | 75.9 |
| $s_\infty$ | 0.20315 | 0.20315 | 0.20316 |

The last digit of the third value is an error of the numerical method.
:::

The program solves @eq:sirm-kermack-integral on a grid. The new value $s(t)$ occurs on both sides, with the weight $h A(0)/2$, so each step makes four steps of a fixed-point iteration. The test `TestThreeLaws` compares the last value for three kernels with `FinalSize`.

```go file=examples/C23/sir/sir.go region=kermack
// Kermack solves s(t) = s0 exp(-Phi0(t) - int_0^t a(t - u) (s0 - s(u)) du) on the grid t = k h
// by the trapezoid rule. Phi0 is the integral of lam0, and four steps find each new value.
func Kermack(a, lam0 func(float64) float64, s0, h float64, n int) []float64 {
    s, phi0 := make([]float64, n+1), 0.0
    s[0] = s0
    for k := 1; k <= n; k++ {
        phi0 += h / 2 * (lam0(float64(k-1)*h) + lam0(float64(k)*h))
        conv := 0.0
        for j := 1; j < k; j++ {
            conv += h * a(float64(k-j)*h) * (s0 - s[j])
        }
        s[k] = s[k-1]
        for range 4 {
            s[k] = s0 * math.Exp(-phi0-conv-h/2*a(0)*(s0-s[k]))
        }
    }
    return s
}
```

::: pitfall pit:sirm-no-seed (A root that the solution does not take)
If $\Lambda_0 = 0$ and $R_0 s_0 > 1$, @eq:sirm-kermack-final has a root below $1/R_0$, but the solution stays at $s_0$: without a first infection there is no epidemic. The root below $1/R_0$ is the limit of the final values as the first infection tends to $0$, not the final value of the model without infection.
:::

::: check chk:sirm-kermack-mckendrick
1. A person is infectious from day 2 to day 5 after the infection, and infects at the rate $\beta$ then. Find $A$ and $R_0$.
2. In which step does the proof use that $A$ is bounded, and in which step that it is integrable?
3. Why does $\int_0^\infty \Lambda_0 = 0$ force $\Lambda_0 = 0$?
:::
