---
title: Unknown constants
---

In Bayesian work the target is a posterior, and its density is known only up to a constant: $\pi = \pi_u/c$ with $\pi_u$ known and $c = \int \pi_u \, d\lambda$ unknown. Then the weight $w = \pi/q$ cannot be computed, but $w_u = \pi_u/q = c \, w$ can. Dividing by the sum of the weights removes the constant.

## The estimator

::: definition def:imps-self-normalized (Self-normalized importance sampling) {lean="none: Mathlib has no name for this estimator"}
Let $w_u = c \, w$ for a constant $c > 0$ that need not be known, and let $X_1, X_2, \dots$ be independent with the density $q$. The **self-normalized importance sampling** estimator of $\theta = \pi(f)$ is

$$ \tilde{\theta}_n = \frac{\sum_{i=1}^{n} w_u(X_i) f(X_i)}{\sum_{i=1}^{n} w_u(X_i)} , $$

with $\tilde{\theta}_n = 0$ when the denominator is 0.
:::

The estimator does not change when $w_u$ is multiplied by a constant, so we may compute it with any multiple of $w$. It is a weighted mean of the values $f(X_i)$, with the normalized weights $\bar{w}_i = w_u(X_i)/\sum_j w_u(X_j)$. The program also returns the standard error that the next theorem justifies.

```go file=examples/C13/impsamp/impsamp.go region=selfnorm
var sw, swf float64
for i, w := range ws {
    sw += w
    swf += w * fs[i]
}
est = swf / sw
var s2 float64
for i, w := range ws {
    d := w * (fs[i] - est)
    s2 += d * d
}
se = math.Sqrt(s2) / sw
```

## Consistency and the limit law

::: theorem thm:imps-self-normalized (Self-normalized importance sampling) {lean="none: the strong law is ProbabilityTheory.strong_law_ae; the statement is not in Mathlib"}
Let $q(x) > 0$ for $\lambda$-almost every $x$ with $\pi(x) > 0$.

1. If $\pi(\lvert f \rvert) < \infty$, then $\tilde{\theta}_n \to \theta$ almost surely.
2. If $\mathbb{E}_q[w^2(1 + f^2)] < \infty$, then $\sqrt{n}(\tilde{\theta}_n - \theta)$ converges in law to $\mathcal{N}(0, \tau^2)$ with

   $$ \tau^2 = \frac{\mathbb{E}_q[w_u^2 (f - \theta)^2]}{(\mathbb{E}_q w_u)^2} = \int_{\{q > 0\}} \frac{(f - \theta)^2 \pi^2}{q} \, d\lambda . $$ {#eq:imps-sn-variance}
:::

::: proof
*Plan.* Write the error as a ratio of two means, use the strong law for the denominator and the central limit theorem for the numerator, and join them by Slutsky's lemma.

*The ratio.* Let $A_i = w_u(X_i)(f(X_i) - \theta)$ and $B_i = w_u(X_i)$, with the means $\bar{A}_n$ and $\bar{B}_n$. The hypothesis on $q$ is the hypothesis of @prop:imps-unbiased for every $f$. With $f = 1$ it gives $\mathbb{E} B_1 = c \int \pi \, d\lambda = c$. With $f$ and $1$ it gives $\mathbb{E} A_1 = c(\theta - \theta) = 0$, and $\mathbb{E} \lvert A_1 \rvert \le c(\pi(\lvert f \rvert) + \lvert \theta \rvert) < \infty$. On the event $\{\bar{B}_n > 0\}$,

$$ \tilde{\theta}_n - \theta = \frac{\sum_i w_u(X_i)(f(X_i) - \theta)}{\sum_i w_u(X_i)} = \frac{\bar{A}_n}{\bar{B}_n} . $$

*Part 1.* The $A_i$ are independent with one law, and so are the $B_i$. By the strong law (@prop:slaw-iid-truncation), $\bar{A}_n \to 0$ and $\bar{B}_n \to c > 0$ almost surely. So almost surely $\bar{B}_n > 0$ for all large $n$, and then $\tilde{\theta}_n - \theta = \bar{A}_n/\bar{B}_n \to 0$.

*Part 2.* Now $\mathbb{E} A_1^2 = c^2 \mathbb{E}_q[w^2 (f - \theta)^2] \le 2c^2 \mathbb{E}_q[w^2 (f^2 + \theta^2)] < \infty$. If $\mathbb{E} A_1^2 > 0$, the central limit theorem (@thm:chf-clt) gives $\sqrt{n}\bar{A}_n \Rightarrow \mathcal{N}(0, \mathbb{E} A_1^2)$. If $\mathbb{E} A_1^2 = 0$, then $A_i = 0$ almost surely and $\sqrt{n}\bar{A}_n = 0$, so the same holds with the point mass $\mathcal{N}(0, 0)$ at 0. Let $Y_n = \bar{B}_n$ on $\{\bar{B}_n > 0\}$ and $Y_n = c$ elsewhere. Then $Y_n \to c$ almost surely, so in probability. Slutsky's lemma (@thm:wconv-slutsky) gives

$$ \frac{\sqrt{n}\bar{A}_n}{Y_n} \Rightarrow \mathcal{N}\Big(0, \frac{\mathbb{E} A_1^2}{c^2}\Big) . $$

The variable $D_n = \sqrt{n}(\tilde{\theta}_n - \theta) - \sqrt{n}\bar{A}_n/Y_n$ is 0 outside $\{\bar{B}_n = 0\}$, and $\mathbb{P}(\bar{B}_n = 0) \to 0$ by part 1. So $D_n \to 0$ in probability, and Slutsky's lemma again gives $\sqrt{n}(\tilde{\theta}_n - \theta) \Rightarrow \mathcal{N}(0, \mathbb{E} A_1^2/c^2)$. Finally $\mathbb{E} A_1^2/c^2 = \mathbb{E}_q[w^2(f - \theta)^2]$, which is the integral in @eq:imps-sn-variance by the density $q$ of $X_1$.
:::

The proof needs no joint limit of $(\bar{A}_n, \bar{B}_n)$: the denominator tends to a constant, and Slutsky's lemma does the rest. @exr:imps-joint-limit computes the joint limit by simulation. The program estimates $\tau^2$ by $n \sum_i w_u(X_i)^2 (f(X_i) - \tilde{\theta}_n)^2/(\sum_i w_u(X_i))^2$, and its standard error is $\tau/\sqrt{n}$ with this estimate in place of $\tau$.

The support hypothesis here is stronger than in @prop:imps-unbiased. The denominator estimates $\int \pi \, d\lambda$, so $q$ must cover all of the support of $\pi$, also where $f = 0$.

## The bias

The ratio of two unbiased means is not unbiased. @exr:imps-bias-two gives an example with $n = 2$. The bias is of order $1/n$, which is small against the error $\tau/\sqrt{n}$.

::: proposition prop:imps-bias (The bias of the self-normalized estimator) {lean="none: not in Mathlib"}
Let $q > 0$ wherever $\pi > 0$, and let $\lvert f \rvert \le K$ and $w \le M$ on $\{q > 0\}$. Then

$$ \lvert \mathbb{E} \tilde{\theta}_n - \theta \rvert \le \frac{\lvert \mathbb{E}_q[w^2(f - \theta)] \rvert + 2K \operatorname{Var}_q w}{n} \le \frac{2K(2M - 1)}{n} . $$
:::

::: proof
The estimator does not change if $w_u$ is replaced by $w$, so take $c = 1$. Then $\mathbb{E} B_1 = 1$, and $1 \le \mathbb{E}_q w^2 \le M$. Let $R = \tilde{\theta}_n - \theta$. We claim that

$$ R = \bar{A}_n - \bar{A}_n (\bar{B}_n - 1) + R \, (\bar{B}_n - 1)^2 . $$

On $\{\bar{B}_n > 0\}$, $R = \bar{A}_n/\bar{B}_n$, and the right side is $\bar{A}_n (\bar{B}_n - \bar{B}_n(\bar{B}_n - 1) + (\bar{B}_n - 1)^2)/\bar{B}_n = \bar{A}_n/\bar{B}_n$. On $\{\bar{B}_n = 0\}$ all $w(X_i)$ are 0, so $\bar{A}_n = 0$, and both sides equal $R$.

Take means. $\mathbb{E}\bar{A}_n = 0$. Since the pairs $(A_i, B_i)$ are independent and $\mathbb{E} A_i = 0$, only the terms with $i = j$ remain in

$$ \mathbb{E}[\bar{A}_n(\bar{B}_n - 1)] = \frac{1}{n^2} \sum_{i, j} \mathbb{E}[A_i (B_j - 1)] = \frac{1}{n} \mathbb{E}[A_1 B_1] = \frac{1}{n} \mathbb{E}_q[w^2(f - \theta)] . $$

The estimator $\tilde{\theta}_n$ is a weighted mean of values in $[-K, K]$, or 0, so $\lvert R \rvert \le 2K$, and $\mathbb{E}(\bar{B}_n - 1)^2 = \operatorname{Var}_q w/n$. This gives the first bound. For the second, $\lvert \mathbb{E}_q[w^2(f - \theta)] \rvert \le 2K \mathbb{E}_q w^2 \le 2KM$ and $\operatorname{Var}_q w = \mathbb{E}_q w^2 - 1 \le M - 1$.
:::

## The mean of a posterior

Let the parameter $t$ have the Cauchy prior, with a density proportional to $1/(1 + t^2)$, and let one observation $y = 3$ have the law $\mathcal{N}(t, 1)$. The posterior density is proportional to $\varphi(3 - t)/(1 + t^2)$, and its constant is not known in closed form. Take the proposal $q = \mathcal{N}(3, 1)$. Then $w_u(t) = 1/(1 + t^2)$, which is at most 1, and the normalized weight is $w = w_u/0.136301$. The program computes the exact posterior mean $2.285139$ by quadrature, and $\tau = 1.67509$ from @eq:imps-sn-variance.

| $n$ | $\tilde{\theta}_n$ | standard error | error over standard error |
| --- | --- | --- | --- |
| $10^2$ | $2.09929$ | $0.16977$ | $1.09$ |
| $10^4$ | $2.28365$ | $0.01653$ | $0.09$ |

The runs used the seed $(2026, 6)$. The estimated standard error at $n = 10^4$ is close to $\tau/\sqrt{n} = 0.01675$. The prior pulls the mean from $y = 3$ toward 0, and the weights $1/(1 + t^2)$ do this pulling.

::: pitfall pit:imps-sn-error-bar (The wrong error bar)
The sample standard deviation of the terms $w_u(X_i) f(X_i)$ is not the right error bar for $\tilde{\theta}_n$. It ignores the random denominator and depends on the unknown scale of $w_u$. Use $\tau$ of @eq:imps-sn-variance, which centres $f$ at $\theta$ inside the weights.
:::

::: check chk:imps-self-normalized

1. Show that $\tilde{\theta}_n$ is exact for constant $f$, for every $n$ with $\sum_i w_u(X_i) > 0$.
2. When $q = \pi$, what is $\tau^2$?
3. In the posterior example, why is $\mathbb{E}_q[w^2(1 + f^2)]$ finite?
:::
