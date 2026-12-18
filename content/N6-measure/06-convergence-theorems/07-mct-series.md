---
title: Series of functions
---

@prop:mct-series integrates a series of nonnegative functions term by term, with no condition. For a series with terms of both signs, dominated convergence gives the same rule under one condition.

::: corollary cor:mct-series-signed
Let $g_1, g_2, \dots$ be measurable with $\sum_k \int |g_k| \, d\mu < \infty$. Then the series $\sum_k g_k(x)$ converges absolutely for almost every $x$, its sum is integrable, and
$$ \int \sum_{k=1}^{\infty} g_k \, d\mu = \sum_{k=1}^{\infty} \int g_k \, d\mu . $$
:::

::: proof
Let $G = \sum_k |g_k|$. By @prop:mct-series, $\int G = \sum_k \int |g_k| < \infty$, so $G$ is integrable and finite almost everywhere (@prop:lint-finite-ae). Where $G(x) < \infty$, the series converges absolutely. Its partial sums $\sum_{k \le n} g_k$ have the envelope $G$, so @thm:mct-dominated lets us exchange the limit and the integral.
:::

## The dream of a sophomore

A student who thinks that $(a + b)^n = a^n + b^n$ makes an error. A sum that looks like the same error is in fact true:
$$ \int_0^1 x^{-x} \, dx = \sum_{n=1}^{\infty} n^{-n} = 1 + \frac14 + \frac1{27} + \frac1{256} + \cdots . $$
It is called the dream of a sophomore. @fig:mct-sophomore shows both sides.

::: figure fig:mct-sophomore {fig=n6-mct-sophomore width=0.95}
Left: the graph of $x^{-x}$ on $(0, 1]$. It starts at $1$, has its maximum $e^{1/e} \approx 1.44$ at $x = \frac1e$, and returns to $1$. The area under it is $1.29129$. Right: the partial sums of $\sum_n n^{-n}$, which come within $2 \cdot 10^{-6}$ of this area after six terms.
:::

::: proposition prop:mct-sophomore
$$ \int_0^1 x^{-x} \, dx = \sum_{n=1}^{\infty} \frac{1}{n^n} \approx 1.2912859971 . $$ {#eq:mct-sophomore}
:::

::: proof
On $(0, 1]$, $x^{-x} = e^{-x \ln x}$, and $-x \ln x \ge 0$. The exponential series gives
$$ x^{-x} = \sum_{k=0}^{\infty} \frac{(-x \ln x)^k}{k!} , $$
a series of nonnegative continuous functions. So @prop:mct-series gives
$$ \int_0^1 x^{-x} \, dx = \sum_{k=0}^{\infty} \frac{1}{k!} \int_0^1 (-x \ln x)^k \, dx . $$
Put $x = e^{-u}$, with $u$ from $\infty$ to $0$ and $dx = -e^{-u} \, du$. Then $-x \ln x = u e^{-u}$, and the integrals are improper Riemann integrals of nonnegative continuous functions, so they agree with Lebesgue integrals (@thm:lint-improper). With $v = (k + 1) u$ and the gamma function,
$$ \int_0^1 (-x \ln x)^k \, dx = \int_0^\infty u^k e^{-(k + 1) u} \, du = \frac{\Gamma(k + 1)}{(k + 1)^{k + 1}} = \frac{k!}{(k + 1)^{k + 1}} . $$
So the sum is $\sum_{k \ge 0} (k + 1)^{-(k + 1)} = \sum_{n \ge 1} n^{-n}$.
:::

The series converges fast. For $n > N$ we have $n^{-n} \le (N + 1)^{-n}$, so the tail after $N$ terms is at most a geometric sum:
$$ \sum_{n > N} \frac{1}{n^n} \le \sum_{n > N} \frac{1}{(N + 1)^n} = \frac{1}{N (N + 1)^N} . $$ {#eq:mct-sophomore-tail}

::: algorithm alg:mct-sophomore (Both sides of the dream of a sophomore)
1. given the number of terms $N$ and the number of strips $M$
2. set $S = \sum_{n=1}^{N} n^{-n}$ and $T = \frac{1}{N (N + 1)^N}$
3. set $h = \frac1M$ and $Q = h \sum_{i=0}^{M - 1} x_i^{-x_i}$ with the midpoints $x_i = (i + \frac12) h$
4. return $S$, the bound $T$ on $\sum_n n^{-n} - S$, and the midpoint sum $Q$
:::

```go file=examples/N6/limits/limits.go region=sophomore
for k := 1; k <= n; k++ {
	sum += math.Pow(float64(k), -float64(k))
}
tail = math.Pow(float64(n+1), -float64(n)) / float64(n)
h := 1 / float64(m)
for i := 0; i < m; i++ {
	x := (float64(i) + 0.5) * h
	quad += math.Pow(x, -x) * h
}
```

The partial sums for $N = 1, \dots, 6$ are $1$, $1.25$, $1.287037$, $1.290943$, $1.291263$ and $1.291285$. With $N = 12$ the bound $T$ is below $10^{-14}$. The midpoint sums are slower: their errors for $M = 10, 100, 1000$ are about $2.0 \cdot 10^{-3}$, $2.9 \cdot 10^{-5}$ and $3.8 \cdot 10^{-7}$. The derivative of $x^{-x}$ has a logarithmic singularity at $0$, so the error falls by a factor near $70$ for each factor $10$ in $M$, not $100$. The tests of the package check both sides against $1.2912859970626636$.

## The first lemma of Borel and Cantelli

Integrating a series of indicators gives a short proof of a result of P1 (@thm:borel-cantelli-first). For sets $A_1, A_2, \dots$, the set $\limsup_n A_n$ is the set of points that lie in infinitely many $A_n$.

::: proposition prop:mct-borel-cantelli
Let $A_1, A_2, \dots \in \mathcal{A}$ with $\sum_n \mu(A_n) < \infty$. Then $\mu(\limsup_n A_n) = 0$: almost every point lies in only finitely many $A_n$.
:::

::: proof
Let $C = \sum_n \mathbf{1}_{A_n}$. Then $C(x)$ counts the sets $A_n$ that contain $x$, and $\limsup_n A_n = \{C = \infty\}$. By @prop:mct-series, $\int C \, d\mu = \sum_n \mu(A_n) < \infty$. So $C < \infty$ almost everywhere, by @prop:lint-finite-ae.
:::

The proof gives more than P1 did: the mean number of sets that contain a point is $\sum_n \mu(A_n)$. @fig:mct-borel-cantelli shows the count for two sequences of arcs laid end to end around the circle $[0, 1)$.

::: figure fig:mct-borel-cantelli {fig=n6-mct-borel-cantelli width=0.95}
The count $C_K(x) = \sum_{n \le K} \mathbf{1}_{A_n}(x)$ for arcs $A_n$ laid end to end around $[0, 1)$, the first from $0$. Left: arcs of length $\frac{1}{n^2}$. Their total length is $\frac{\pi^2}{6} \approx 1.64$, so they go once around and stop, and $C_K \le 2$ for every $K$. Right: arcs of length $\frac1n$. Their total length is infinite, so they go around again and again, and $C_K$ grows like $\ln K$ at every point.
:::

::: check chk:mct-series
1. Use @cor:mct-series-signed to find $\int_0^1 \sum_{k \ge 1} \frac{(-1)^k x^k}{k^2} \, dx$ as a series.
2. How many terms of $\sum n^{-n}$ does the bound @eq:mct-sophomore-tail need for an error below $10^{-9}$?
3. Let $A_n = [0, \frac1n]$ in $[0, 1]$. Is $\sum_n m(A_n)$ finite? Find $\limsup_n A_n$ and its measure.
:::
