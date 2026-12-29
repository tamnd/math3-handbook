---
title: The low-degree algorithm
---

In this section a hidden function $f$ is not given by a table. We only see random examples: points $x$, chosen uniformly and independently, with the values $f(x)$. Each coefficient $\hat{f}(S) = \mathbb{E}[f(x) \chi_S(x)]$ is a mean, so we can estimate it by an average over the examples. If $f$ is concentrated on a small family of sets, a small number of estimates gives a good approximation of $f$.

::: definition def:tlrn-learning (Learning under the uniform distribution) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $\mathcal{C}$ be a set of functions $\{-1, 1\}^n \to \{-1, 1\}$, and let $0 < \varepsilon < 1$ and $0 < \eta < 1$. A *random example* of $f$ is a pair $(x, f(x))$ with $x$ uniform on $\{-1, 1\}^n$. An algorithm *learns $\mathcal{C}$ under the uniform distribution* with error $\varepsilon$ and failure probability $\eta$ if, for every $f \in \mathcal{C}$, it gets independent random examples of $f$ and outputs a function $h$ that satisfies

$$ \Pr[\operatorname{dist}(f, h) \le \varepsilon] \ge 1 - \eta . $$

The probability is over the examples and the random choices of the algorithm. If the algorithm may also ask for $f(x)$ at points $x$ of its choice, it *learns with queries*. The function $h$ is the *hypothesis*. The algorithm knows $n$, $\varepsilon$, $\eta$ and the numbers that define the class, such as a width $w$, a tree size $s$ or a junta size $k$, but nothing else about $f$. This model is **learning under the uniform distribution**.
:::

We count the cost in a model with unit costs. Reading one example, asking one query, drawing one fair bit and doing one operation on real numbers each take one step. The hypothesis is given as a program that we can evaluate. We do not count its size separately. In a time bound such as $n^{O(k)} \log(1/\eta)$ we assume $n \ge 2$ and $\eta \le \frac{1}{2}$.

## One coefficient

::: lemma lem:tlrn-one-coefficient (Estimate of one coefficient) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$, $S \subseteq [n]$, $\gamma > 0$ and $0 < \eta < 1$. Let $(x^1, f(x^1)), \dots, (x^m, f(x^m))$ be independent random examples, and let

$$ a_S = \frac{1}{m} \sum_{j=1}^{m} f(x^j) \chi_S(x^j) . $$

Then $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le 2 \exp(-m \gamma^2 / 2)$. So $m \ge (2/\gamma^2) \ln(2/\eta)$ gives $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le \eta$.
:::

::: proof
The numbers $f(x^j) \chi_S(x^j)$ are independent, each has the value $1$ or $-1$, and each has the mean $\mathbb{E}[f \chi_S] = \hat{f}(S)$. The bound of Hoeffding [@hoeffding1963] for values $\pm 1$ (@thm:hoeffding) gives the first claim. For the second, $m \gamma^2 / 2 \ge \ln(2/\eta)$ gives $2 \exp(-m\gamma^2/2) \le \eta$.
:::

For $\gamma = 0.1$ and $\eta = 0.01$ the lemma asks for $m \ge 200 \ln 200 = 1059.7$, so $1060$ examples. The number does not depend on $n$. It is the number of examples for one set $S$, fixed before the examples are drawn.

## The algorithm

::: theorem thm:tlrn-low-degree (The low-degree algorithm) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $\mathcal{F}$ be a family of $N \ge 1$ subsets of $[n]$, let $0 < \varepsilon < \frac{1}{2}$ and $0 < \eta < 1$, and let

$$ m = \Big\lceil \frac{2N}{\varepsilon} \ln \frac{2N}{\eta} \Big\rceil . $$

The **low-degree algorithm** draws $m$ random examples of $f$, computes $a_S$ for each $S \in \mathcal{F}$ as in @lem:tlrn-one-coefficient, puts $g = \sum_{S \in \mathcal{F}} a_S \chi_S$, and outputs $h = \operatorname{sgn} g$, with $\operatorname{sgn} 0 = 1$. If $f \colon \{-1, 1\}^n \to \{-1, 1\}$ is $\varepsilon$-concentrated on $\mathcal{F}$, then with probability at least $1 - \eta$,

$$ \operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2] < 2\varepsilon . $$

The algorithm runs in $O(m N n)$ steps. For the family of the sets of size at most $d$, $N \le (n + 1)^d$.
:::

::: proof
Plan: the union bound makes all $N$ estimates good at once. Parseval's identity turns good estimates into a small mean square error. A pointwise inequality turns the mean square error into a bound on the distance.

*All estimates are good.* Let $\gamma^2 = \varepsilon / N$. By the choice of $m$, $m \gamma^2 / 2 \ge \ln(2N/\eta)$. So by @lem:tlrn-one-coefficient, for each $S \in \mathcal{F}$, $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le 2 \exp(-\ln(2N/\eta)) = \eta / N$. The probability of a union of events is at most the sum of their probabilities. This union bound follows from @thm:probability-properties by induction on the number of events. So with probability at least $1 - \eta$, every $S \in \mathcal{F}$ has $\lvert a_S - \hat{f}(S) \rvert < \gamma$.

*Mean square error.* On this event, the function $f - g$ has the coefficient $\hat{f}(S) - a_S$ at $S \in \mathcal{F}$ and $\hat{f}(S)$ at $S \notin \mathcal{F}$. By Parseval's identity and the concentration,

$$ \mathbb{E}[(f - g)^2] = \sum_{S \in \mathcal{F}} (\hat{f}(S) - a_S)^2 + \sum_{S \notin \mathcal{F}} \hat{f}(S)^2 < N \gamma^2 + \varepsilon = 2\varepsilon . $$

*Distance.* Let $x$ be a point with $f(x) \ne h(x)$. If $f(x) = 1$, then $h(x) = -1$, so $g(x) < 0$ and $f(x) - g(x) > 1$. If $f(x) = -1$, then $g(x) \ge 0$ and $g(x) - f(x) \ge 1$. In both cases $(f - g)(x)^2 \ge 1$. So $\mathbf{1}[f(x) \ne h(x)] \le (f(x) - g(x))^2$ at every point, and the mean gives $\operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2]$.

*Time.* One value $\chi_S(x)$ is a product of at most $n$ signs. So each $a_S$ costs $O(mn)$ steps, and all of them cost $O(mNn)$. The bound $N \le (n + 1)^d$ is the count of @sec:tlrn-concentration.
:::

The theorem asks for $\varepsilon < \frac{1}{2}$ only because a bound $2\varepsilon \ge 1$ on a distance says nothing. To learn with error $\varepsilon$, run the algorithm with $\frac{\varepsilon}{2}$ in the place of $\varepsilon$; then $f$ must be $\frac{\varepsilon}{2}$-concentrated on $\mathcal{F}$. The heart of the program is short:

```go file=examples/D9/learn/learn.go region=lowdegree
g := map[int]float64{}
for _, s := range SetsUpTo(n, d) {
    g[s] = Estimate(ex, s)
}
```

For $n = 10$ and $d = 2$, $N = 1 + 10 + 45 = 56$, and for $n = 100$ and $d = 2$, $N = 5051$. With $d$ fixed, the number of examples and the time are polynomial in $n$, $1/\varepsilon$ and $\log(1/\eta)$.

## An example

::: example ex:tlrn-low-degree (A halfspace on ten bits)
Let $f = \operatorname{sgn}(2x_1 + x_2 + \dots + x_{10})$, the increasing function of @sec:tlrn-opening. The sum is odd, so it is never $0$. Its exact coefficients are $\hat{f}(\emptyset) = 0$, $\hat{f}(\{1\}) = \frac{63}{128}$ and $\hat{f}(\{i\}) = \frac{7}{32}$ for $i \ge 2$, so $W^1[f] = \frac{11025}{16384} \approx 0.6729$. We draw $200$ examples with the seed $(2026, 5)$ and run the algorithm with $\mathcal{F}$ the $11$ sets of size at most $1$. The estimates are $0.070$ at $\emptyset$, $0.460$ at $\{1\}$, and

$$ 0.120, \ 0.190, \ 0.210, \ 0.150, \ 0.180, \ 0.190, \ 0.270, \ 0.320, \ 0.310 $$

at $\{2\}, \dots, \{10\}$. The hypothesis $\operatorname{sgn} g$ is wrong at $68$ of the $1024$ points, a distance of $0.0664$. The mean square error is $\mathbb{E}[(f - g)^2] = 0.3719$.
:::

@fig:tlrn-examples shows the estimates against the true values. Three points about the example are worth a note.

- The distance is much smaller than the mean square error. The function $f$ is only $0.3271$-concentrated up to degree $1$. So the theorem can promise at best a distance below $0.6542$, which is worse than a coin, and it asks for more than $200$ examples. But the true degree-one part $\sum_{\lvert S \rvert \le 1} \hat{f}(S) \chi_S$ has the same sign as $f$ at every point, with a mean square error of $0.3271$. The sign can forgive a large error in mean square.
- The algorithm needs the concentration. On a random table on $12$ bits, the weight up to degree $5$ is only $0.39$ (@fig:tlrn-tail). So whatever the estimates are, $g$ misses the weight above degree $5$, and $\mathbb{E}[(f - g)^2] \ge 0.6069$. The theorem then gives no bound.
- One estimate from $200$ examples has an error below $\sqrt{(2/200) \ln 40} = 0.1921$ with probability at least $0.95$, by @lem:tlrn-one-coefficient. For all $11$ estimates at once with total failure probability $0.05$, the union bound gives only $\sqrt{(2/200) \ln 440} = 0.2467$.

::: figure fig:tlrn-examples {fig=d9-tlrn-examples width=0.7}
The $11$ estimates of @ex:tlrn-low-degree from $200$ examples, as dots with bars of half length $0.1921$, against the exact coefficients as short lines. The set $\{1\}$ has the exact value $\frac{63}{128}$, the sets $\{2\}, \dots, \{10\}$ have $\frac{7}{32}$, and $\emptyset$ has $0$.
:::

::: check chk:tlrn-low-degree

1. How many examples does @lem:tlrn-one-coefficient ask for with $\gamma = 0.05$ and $\eta = 0.01$?
2. Why does the proof of @thm:tlrn-low-degree use $\gamma^2 = \varepsilon / N$, and not $\gamma = \varepsilon$?
3. Let $g(x) = 0$ at a point where $f(x) = -1$. Is $(f - g)(x)^2 \ge 1$?
:::
