---
title: Two ways to compute one mean
---

A mean can be computed in two places: on the sample space, where the random variable is a function, or on the line, where it has a law. This section computes one mean both ways and proves that the two ways always agree.

::: example ex:pexp-two-ways (The mean of the square of an exponential variable)
Take the sample space $\Omega = (0, 1)$ with Lebesgue measure, and $X(\omega) = -\log(1 - \omega)$. By the quantile transform of Chapter 1, $X$ is exponential with mean $1$. On the sample space, $\mathbb{E}[X^2]$ is the area under $\omega \mapsto X(\omega)^2$. Against the law, it is the area under $x \mapsto x^2 e^{-x}$ on $[0, \infty)$. @fig:pexp-two-ways shows the two areas.

The midpoint rule with $n$ cells gives these values:

| $n$ | over $\Omega$ | against the law, on $[0, 40]$ |
| --- | --- | --- |
| $100$ | $1.952938$ | $2.000184$ |
| $1000$ | $1.993698$ | $2.000000$ |
| $100\,000$ | $1.999905$ | $2.000000$ |

Both tend to $2$, and integration by parts twice gives $\int_0^\infty x^2 e^{-x} \, dx = 2$. A simulation with seed $1$ and $200\,000$ draws gives the sample mean $2.0009$ of $X^2$, with the standard error $0.0100$.
:::

::: figure fig:pexp-two-ways {fig=p3-pexp-two-ways width=1.0 panels=2}
The mean $\mathbb{E}[X^2] = 2$ of an exponential variable as two areas. (a) Over the sample space $(0, 1)$, the area under $X(\omega)^2$ with $X(\omega) = -\log(1 - \omega)$; the graph is cut at height $6$, and the part above the cut, near $\omega = 1$, also counts. (b) Against the law, the area under $x^2 e^{-x}$.
:::

The rule over $\Omega$ converges more slowly, because $X(\omega)^2$ is unbounded near $\omega = 1$ and the last cells miss part of the area. Here are the two sums in Go.

```go file=examples/P3/integrability/integrability.go region=omega
s := 0.0
for i := range n {
    w := (float64(i) + 0.5) / float64(n) // the midpoint of the cell i
    s += g(q(w))
}
return s / float64(n)
```

```go file=examples/P3/integrability/integrability.go region=law
h := b / float64(n)
s := 0.0
for i := range n {
    x := (float64(i) + 0.5) * h
    s += g(x) * f(x) * h
}
return s
```

## The expectation is an integral

In P1 the expectation of a random variable came in three steps: for discrete variables, for variables with a density, and in general (@def:expectation-general). With N6 the three steps become one. A random variable $X$ on $(\Omega, \mathcal{F}, \mathbb{P})$ is a measurable function, and its [[expectation]] is its integral against the probability,
$$ \mathbb{E}[X] = \int_\Omega X \, d\mathbb{P} . $$ {#eq:pexp-expectation}
For $X \ge 0$ the integral is defined as in N6, Chapter 5, as the supremum of the integrals of simple functions below $X$, and it can be $+\infty$. A random variable $X$ is integrable when $\mathbb{E}|X| < \infty$, and then $\mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-]$. So linearity, monotonicity and the convergence theorems of N6 hold for expectations at once. P1, @thm:exp-general-agrees showed that the general definition agrees with the two special cases.

The next theorem moves a mean from the sample space to the law. It is the general form of P1's law of the unconscious statistician (@thm:lotus).

::: theorem thm:pexp-change-variables (Change of variables)
Let $X$ be a random element of a measurable space $(E, \mathcal{E})$ with the law $\mu_X$, and let $g \colon E \to \mathbb{R}$ be measurable.

1. If $g \ge 0$, then $\mathbb{E}[g(X)] = \int_E g \, d\mu_X$, where both sides can be $+\infty$.
2. The variable $g(X)$ is integrable if and only if $g$ is integrable against $\mu_X$, and then $\mathbb{E}[g(X)] = \int_E g \, d\mu_X$.
:::

The proof uses a pattern that comes back many times in this volume. We prove the claim for indicators, then for simple functions by linearity, then for nonnegative functions by monotone convergence, and last for integrable functions by taking the positive and negative parts. This pattern is the standard machine.

::: proof
Let $g = \mathbf{1}_B$ for a set $B \in \mathcal{E}$. Then $g(X) = \mathbf{1}\{X \in B\}$, so $\mathbb{E}[g(X)] = \mathbb{P}(X \in B) = \mu_X(B) = \int_E \mathbf{1}_B \, d\mu_X$. Both sides are linear in $g$, so the formula holds for each simple function $g = \sum_i a_i \mathbf{1}_{B_i}$ with $a_i \ge 0$.

Let $g \ge 0$ be measurable. By N6, @thm:mfn-simple-approx, there are simple functions $0 \le g_k \uparrow g$. Then $g_k(X) \uparrow g(X)$ at each point of $\Omega$. By the monotone convergence theorem (N6, @thm:mct-monotone), used once on $\Omega$ and once on $E$,
$$ \mathbb{E}[g(X)] = \lim_k \mathbb{E}[g_k(X)] = \lim_k \int_E g_k \, d\mu_X = \int_E g \, d\mu_X . $$
This proves part 1. For part 2, apply part 1 to $|g|$: $\mathbb{E}|g(X)| = \int_E |g| \, d\mu_X$, so one side is finite exactly when the other one is. Then apply part 1 to $g^+$ and to $g^-$, and subtract.
:::

Two facts follow. First, a mean depends only on the law: if $X$ and $Y$ have the same law, then $\mathbb{E}[g(X)] = \mathbb{E}[g(Y)]$ for each $g \ge 0$, even if $X$ and $Y$ live on different spaces. Second, the formulas of P1 come back. If $\mu_X$ has a [[density]] $f$, then $\int g \, d\mu_X = \int g f \, dx$, by the same machine applied to the measure $f \, dx$ (@exr:pexp-density-machine). If $\mu_X$ is discrete, the integral is a sum over the atoms.

The theorem also holds for random vectors. If $(X, Y)$ has the joint law $\mu_{(X, Y)}$ on $\mathbb{R}^2$, then $\mathbb{E}[XY] = \int xy \, \mu_{(X, Y)}(dx, dy)$. When $X$ and $Y$ are independent, the joint law is a product measure, and Tonelli's theorem splits the integral. This is how Chapter 3 proves $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ in general.

::: pitfall pit:pexp-symmetric-not-integrable (A symmetric law need not have a mean)
The Cauchy law has the density $\frac{1}{\pi (1 + x^2)}$, which is symmetric about $0$. It is tempting to say that its mean is $0$, and indeed $\int_{-n}^{n} x \, \frac{dx}{\pi (1 + x^2)} = 0$ for each $n$. But $\mathbb{E}|X| = \int \frac{|x| \, dx}{\pi (1 + x^2)} = \infty$, so $X$ is not integrable and $\mathbb{E}[X]$ is not defined. The integral of N6 does not take symmetric limits. A Cauchy sample shows the effect: its running mean does not settle, as P1, Chapter 10 showed.
:::

::: check chk:pexp-two-ways
1. Let $U$ be uniform on $(0, 1)$. Compute $\mathbb{E}[U^2]$ as an integral over $\Omega = (0, 1)$ with $X(\omega) = \omega$, and as an integral against the law of $V = U^2$, which has the density $\frac{1}{2\sqrt{v}}$ on $(0, 1)$.
2. In the proof of @thm:pexp-change-variables, which step needs the monotone convergence theorem, and why are the simple functions taken nonnegative?
3. Is $X^2$ integrable for a Cauchy variable $X$?
:::
