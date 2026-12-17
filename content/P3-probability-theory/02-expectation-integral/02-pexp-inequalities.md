---
title: Inequalities
---

A mean is one number, and it controls the probabilities of large values. This section collects the inequalities that do this and the inequalities between moments. Each one comes with a case where it is sharp, so that you can see that it cannot be improved in general.

::: example ex:pexp-sharp-cases (When Markov and Chebyshev are sharp)
Fix $a > 0$ and $0 < m \le a$. Let $X$ take the value $a$ with the probability $m/a$ and the value $0$ otherwise. Then $\mathbb{E}[X] = m$ and $\mathbb{P}(X \ge a) = m/a = \mathbb{E}[X]/a$, so Markov's bound is an equality. For Chebyshev, fix $k \ge 1$ and let $Y$ take the values $\pm k$ with the probability $\frac{1}{2k^2}$ each and $0$ otherwise. Then $\mathbb{E}[Y] = 0$, $\operatorname{Var}(Y) = 1$ and $\mathbb{P}(|Y| \ge k) = 1/k^2$, which is the bound. In both cases the variable puts all its mass at $0$ and at the threshold.
:::

## Markov, Chebyshev and Jensen

Markov's inequality of P1 (@thm:markov-inequality) holds for each random variable $X \ge 0$, and N6 proves it as @prop:lint-markov: for $a > 0$,
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$ {#eq:pexp-markov}
The proof is one line: $a \mathbf{1}\{X \ge a\} \le X$, and expectation keeps the order. Apply it to $\varphi(|X|)$ for a nondecreasing $\varphi \ge 0$ with $\varphi(a) > 0$. Then $\mathbb{P}(|X| \ge a) \le \mathbb{E}[\varphi(|X|)] / \varphi(a)$. With $\varphi(x) = x^2$ and $X - \mathbb{E}[X]$ in place of $X$, this is Chebyshev's inequality (@thm:chebyshev-inequality). With $\varphi(x) = e^{\theta x}$, it is the Chernoff bound of P1, which Chapter 8 makes sharp.

Jensen's inequality of P1 (@thm:jensen) says that $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ for a convex $\varphi$ and an integrable $X$. N6 proves it for each probability measure as @prop:lsp-jensen, by a line of support of $\varphi$ at the point $\mathbb{E}[X]$. If $\varphi$ is strictly convex, equality holds only when $X$ is constant almost surely. For example $(\mathbb{E}[X])^2 \le \mathbb{E}[X^2]$, with equality only for a constant, and the gap is the variance.

## Hölder and Lyapunov

Let $1 < p < \infty$ and let $q$ be the conjugate exponent, with $\frac1p + \frac1q = 1$. Hölder's inequality (N6, @thm:lsp-holder) reads, for random variables,
$$ \mathbb{E}|XY| \le \big(\mathbb{E}|X|^p\big)^{1/p} \big(\mathbb{E}|Y|^q\big)^{1/q} . $$ {#eq:pexp-holder}
For $p = q = 2$ it is the Cauchy-Schwarz inequality $\mathbb{E}|XY| \le \sqrt{\mathbb{E}[X^2] \, \mathbb{E}[Y^2]}$. On a probability space we can take $Y = 1$, and then Hölder's inequality compares the moments of one variable. This gives **Lyapunov's inequality**.

::: proposition prop:pexp-lyapunov (Lyapunov's inequality)
Let $X$ be a random variable and $0 < p < q < \infty$. Then
$$ \big(\mathbb{E}|X|^p\big)^{1/p} \le \big(\mathbb{E}|X|^q\big)^{1/q} , $$
in $[0, \infty]$. So $p \mapsto (\mathbb{E}|X|^p)^{1/p}$ is nondecreasing, and a random variable with a finite moment of order $q$ has finite moments of each order $p < q$.
:::

::: proof
Put $r = q/p > 1$ and apply @eq:pexp-holder with the exponent $r$ to the variables $|X|^p$ and $1$:
$$ \mathbb{E}|X|^p = \mathbb{E}\big[|X|^p \cdot 1\big] \le \big(\mathbb{E}|X|^{pr}\big)^{1/r} \big(\mathbb{E}[1]\big)^{1 - 1/r} = \big(\mathbb{E}|X|^q\big)^{p/q} . $$
Take the power $1/p$ of both sides. If $\mathbb{E}|X|^q = \infty$ there is nothing to prove.
:::

@fig:pexp-lyapunov shows the function $p \mapsto (\mathbb{E}|X|^p)^{1/p}$ for three laws, with the exact values from the gamma function. A simulation with seed $3$ and $400\,000$ draws of each law gives these values, with the exact ones in brackets:

| $p$ | uniform on $[0, 1]$ | exponential | standard normal |
| --- | --- | --- | --- |
| $0.5$ | $0.4448$ ($0.4444$) | $0.7852$ ($0.7854$) | $0.6785$ ($0.6760$) |
| $1$ | $0.5005$ ($0.5000$) | $0.9998$ ($1.0000$) | $0.8005$ ($0.7979$) |
| $2$ | $0.5779$ ($0.5774$) | $1.4140$ ($1.4142$) | $1.0028$ ($1.0000$) |
| $4$ | $0.6692$ ($0.6687$) | $2.2151$ ($2.2134$) | $1.3190$ ($1.3161$) |

Each column increases, as the proposition says. For the uniform law the values tend to $1$, the largest value of the variable. For the exponential law they grow without bound, roughly like $p/e$, because the law has no largest value.

::: figure fig:pexp-lyapunov {fig=p3-pexp-lyapunov width=0.8}
The norms $(\mathbb{E}|X|^p)^{1/p}$ against $p$ for the uniform law on $[0, 1]$, the standard normal law and the exponential law of mean $1$. Each curve is nondecreasing. The dots mark the mean $\frac12$ of the uniform law, the standard deviation $1$ of the normal law and the mean $1$ of the exponential law.
:::

::: pitfall pit:pexp-lyapunov-needs-probability (Lyapunov's inequality needs a finite measure)
The proof used $\mathbb{E}[1] = 1$. On the line with Lebesgue measure there is no such inequality. The function $f(x) = 1/x$ on $[1, \infty)$ has $\int f^2 < \infty$ and $\int f = \infty$, so it is in $L^2$ and not in $L^1$. The inclusions $L^q \subseteq L^p$ for $p < q$ hold on a probability space (N6, @prop:lsp-inclusions), and on the line they fail.
:::

## The tail formula

P1 proved that $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt$ for a variable $X \ge 0$ with a density, and the sum form for a variable with values in $\{0, 1, 2, \ldots\}$ (@prop:tail-formula). With Tonelli's theorem the formula holds for each $X \ge 0$, and N6 proves it as @prop:fub-tail-formula. The proof writes $X$ as an integral of indicators, $X(\omega) = \int_0^\infty \mathbf{1}\{X(\omega) > t\} \, dt$, and exchanges the two integrals:
$$ \mathbb{E}[X] = \mathbb{E} \int_0^\infty \mathbf{1}\{X > t\} \, dt = \int_0^\infty \mathbb{P}(X > t) \, dt . $$ {#eq:pexp-tail}
In the same way $\mathbb{E}[X^p] = \int_0^\infty p t^{p - 1} \, \mathbb{P}(X > t) \, dt$ for $p > 0$. @fig:pexp-tail-formula shows the formula as an area. The mean is the area between the distribution function and the level $1$.

::: figure fig:pexp-tail-formula {fig=p3-pexp-tail-formula width=1.0 panels=2}
The mean as the area above the distribution function $F$ and below the level $1$. (a) A fair die: six strips of the heights $\mathbb{P}(X > k) = 1, \frac56, \ldots, \frac16$ for $k = 0, \ldots, 5$, of total area $3.5$. (b) The exponential law of mean $1$: the area under $e^{-t}$, which is $1$.
:::

The formula holds for each law, so it holds for the empirical law of a sample. Then it is an identity that a program can test. The integral of the fraction of the sample above $t$ is a sum over the sorted sample, and it equals the sample mean.

```go file=examples/P3/integrability/integrability.go region=tail
a := append([]float64(nil), xs...)
sort.Float64s(a)
n := float64(len(a))
s, prev := 0.0, 0.0
for i, x := range a {
    s += (x - prev) * (n - float64(i)) / n // n - i points lie above t in (prev, x)
    prev = x
}
return s
```

For $100\,000$ draws of the geometric law with the success probability $\frac14$ and seed $4$, the sample mean and the tail integral are both $3.9935$, and the exact mean is $4$.

::: check chk:pexp-inequalities
1. Let $X$ be exponential with mean $1$. Compare $\mathbb{P}(X \ge 3)$ with Markov's bound and with Chebyshev's bound for $\mathbb{P}(|X - 1| \ge 2)$.
2. Use Lyapunov's inequality to show that $\mathbb{E}|X| \le \sqrt{\mathbb{E}[X^2]}$.
3. Let $X$ be uniform on $\{1, 2, 3\}$. Compute $\sum_{k \ge 0} \mathbb{P}(X > k)$.
:::
