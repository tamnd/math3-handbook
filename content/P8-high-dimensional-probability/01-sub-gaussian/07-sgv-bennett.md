---
title: Rare events
---

A sum of many independent indicators of rare events has nearly a Poisson law. Its upper tail falls like $k^{-k}$, which is between $e^{-k}$ and $e^{-k^2}$. Bernstein's inequality gives only $e^{-3t/(2M)}$ for large $t$. A more exact estimate of the same moment generating function gives the right tail.

## Bennett's inequality

The function of this section is
$$ h(u) = (1 + u)\log(1 + u) - u , \qquad u \ge 0 . $$ {#eq:sgv-h}
It has $h(0) = h'(0) = 0$ and $h''(u) = \frac{1}{1 + u}$. So $h(u)$ is close to $\frac{u^2}{2}$ for small $u$, and it grows like $u\log u$ for large $u$.

::: theorem thm:sgv-bennett (Bennett's inequality)
Let $X_1, \ldots, X_n$ be independent with mean 0 and $X_i \le M$ almost surely for some $M > 0$. Suppose that $\sigma^2 = \sum_i \mathbb{E}[X_i^2]$ is finite and positive. Then for each $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{\sigma^2}{M^2}\,h\Big(\frac{Mt}{\sigma^2}\Big)\Big) . $$ {#eq:sgv-bennett}
:::

This is **Bennett's inequality**. It needs a bound from above only. The proof compares $e^x$ with a parabola that touches it at 0, and it uses that the ratio is largest at the largest possible $x$.

::: proof
The function $\varphi(x) = (e^x - 1 - x)/x^2$, with $\varphi(0) = \frac{1}{2}$, is increasing on $\mathbb{R}$. Indeed Taylor's formula gives $\varphi(x) = \int_0^1 (1 - s)e^{sx}\,ds$, and the integrand increases with $x$. So for $\lambda \ge 0$ we have $\varphi(\lambda X_i) \le \varphi(\lambda M)$, and
$$ e^{\lambda X_i} = 1 + \lambda X_i + \lambda^2X_i^2\,\varphi(\lambda X_i) \le 1 + \lambda X_i + X_i^2\,\frac{e^{\lambda M} - 1 - \lambda M}{M^2} . $$
Take means and use $1 + x \le e^x$. The product over $i$ gives
$$ \mathbb{E}\Big[e^{\lambda\sum_i X_i}\Big] \le \exp\Big(\frac{\sigma^2}{M^2}\big(e^{\lambda M} - 1 - \lambda M\big)\Big) . $$ {#eq:sgv-bennett-mgf}
Let $u = Mt/\sigma^2$. By Chernoff's bound the probability is at most $\exp\big(\frac{\sigma^2}{M^2}(e^{\lambda M} - 1 - \lambda M - \lambda Mu)\big)$. The minimum is at $\lambda M = \log(1 + u)$. There the bracket is $u - (1 + u)\log(1 + u) = -h(u)$.
:::

Bennett's inequality contains @thm:sgv-bernstein-bounded, because
$$ h(u) \ge \frac{u^2}{2(1 + u/3)} \qquad (u \ge 0) . $$ {#eq:sgv-h-lower}
To see this, let $f(u) = (6 + 2u)h(u) - 3u^2$. Then $f(0) = f'(0) = 0$, and $f''(u) = 4\log(1 + u) - \frac{4u}{1 + u} \ge 0$, so $f \ge 0$.

## The Poisson law

For a centred Poisson variable the bound for the moment generating function is an equality. So the Poisson law is the test case for the theorem.

::: proposition prop:sgv-poisson (The tail of the Poisson law)
Let $X$ have the Poisson law with mean $\mu > 0$, and let $k \ge \mu$ be an integer with $k \ge 1$. Then
$$ \frac{1}{e\sqrt{k}}\exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) \le \mathbb{P}(X \ge k) \le \exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) . $$
:::

::: proof
The moment generating function is $\mathbb{E}[e^{\lambda(X - \mu)}] = \exp(\mu(e^\lambda - 1 - \lambda))$. This is @eq:sgv-bennett-mgf with $\sigma^2 = \mu$ and $M = 1$, so the end of the last proof gives the upper bound with $u = \frac{k - \mu}{\mu}$. For the lower bound, one term is enough. By @thm:stirling the ratio $k!/(\sqrt{2\pi k}\,(k/e)^k)$ decreases in $k$. So it is at most its value $e/\sqrt{2\pi}$ at $k = 1$, and $k! \le e\sqrt{k}\,(k/e)^k$. Therefore
$$ \mathbb{P}(X = k) = \frac{e^{-\mu}\mu^k}{k!} \ge \frac{1}{e\sqrt{k}}\exp\Big(k - \mu - k\log\frac{k}{\mu}\Big) = \frac{1}{e\sqrt{k}}\exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) . $$
:::

So for the Poisson law Bennett's bound has the exact exponent. It loses at most the factor $e\sqrt{k}$.

::: example ex:sgv-poisson (Half as many again)
A server gets on average 100 requests in a second, with a Poisson law. How often does it get 150 or more? Bennett gives $e^{-100h(1/2)} = 2.0 \cdot 10^{-5}$. Bernstein's bound with $\sigma^2 = 100$ and $M = 1$ gives $e^{-2500/(2 \cdot 116.7)} = 2.2 \cdot 10^{-5}$. The exact probability is $1.9 \cdot 10^{-6}$, and the Gaussian tail with the same variance is $2.9 \cdot 10^{-7}$, which is too small. So a design with the bell curve would underestimate the risk by a factor of about 7.

The two bounds differ little here, because $u = \frac{1}{2}$ is small. For the mean 1 and the threshold 10 we have $u = 9$. Bennett gives $8.1 \cdot 10^{-7}$, Bernstein gives $4.0 \cdot 10^{-5}$, and the exact value is $1.1 \cdot 10^{-7}$. @fig:sgv-bennett shows both cases.
:::

::: figure fig:sgv-bennett {fig=p8-sgv-bennett width=1.0 panels=2}
The tail $\mathbb{P}(X \ge k)$ of a Poisson variable (dots), Bennett's bound (solid) and Bernstein's bound (dashed) on a logarithmic scale. (a) The mean 100 and $k$ up to 200, with a Gaussian tail of the same variance (dotted). (b) The mean 1 and $k$ up to 16. The gap between the two bounds grows with $k/\mu$.
:::

## The degrees of a random graph

In a random network, each pair of $n$ people is connected with probability $p$, independently. We write $G(n, p)$ for this random graph. The degree $D_i$ of person $i$ is the number of its connections. It is a binomial variable with $n - 1$ trials, and its mean is $d = (n - 1)p$. Do all people have nearly the same degree?

::: proposition prop:sgv-degrees (Dense and sparse graphs)
1. For $0 < \delta \le 1$,
$$ \mathbb{P}\Big(\max_{i \le n}|D_i - d| \ge \delta d\Big) \le 2n\,e^{-\delta^2d/3} . $$
So if $d \ge 6\delta^{-2}\log n$, then with a probability of at least $1 - \frac{2}{n}$ all degrees are between $(1 - \delta)d$ and $(1 + \delta)d$.
2. Let $\mu > 0$ be fixed and $p = \mu/(n - 1)$, so that $d = \mu$. For each fixed integer $k \ge 0$, the probability that some vertex has the degree $k$ tends to 1 as $n \to \infty$.
:::

::: proof
1. The variable $D_i - d$ is a sum of $n - 1$ independent variables with mean 0 and values in $[-1, 1]$, with the total variance $d(1 - p) \le d$. By @thm:sgv-bernstein-bounded with $t = \delta d$ and $M = 1$, each of its two tails is at most
$$ \exp\Big(-\frac{\delta^2d^2}{2(d + \delta d/3)}\Big) \le \exp\Big(-\frac{3\delta^2d}{8}\Big) \le \exp\Big(-\frac{\delta^2d}{3}\Big) . $$
The union bound over $n$ vertices and two tails gives the claim. The degrees are not independent, and the union bound does not ask for it. If $d \ge 6\delta^{-2}\log n$, then the bound is at most $2n \cdot n^{-2}$.

2. @exr:sgv-sparse-degrees proves this with Chebyshev's inequality for the number of vertices with degree $k$.
:::

So the degrees are nearly equal when $d$ is large against $\log n$. For a constant $d$ they are not: there are isolated vertices, and vertices with ten times the mean degree, if $n$ is large. For $n = 1000$ and $d = 5$ the mean number of isolated vertices is $1000\,(1 - p)^{999} = 6.65$, and the mean number of vertices with a degree of at least 13 is $1.96$. @fig:sgv-degrees compares two graphs with 1,000 vertices.

::: figure fig:sgv-degrees {fig=p8-sgv-degrees width=1.0 panels=2}
The degrees of two random graphs with 1,000 vertices, divided by the mean $d$. Each dot is one vertex. (a) $p = \frac{1}{2}$, so $d = 499.5$: all degrees are within 15 percent of the mean. (b) $d = 5$: the degrees run from 0 to more than twice the mean.
:::

::: check chk:sgv-bennett
1. A page has on average one misprint, with a Poisson law. Bound the probability of at least 5 misprints with @prop:sgv-poisson. The exact value is $3.7 \cdot 10^{-3}$.
2. Why is Bennett's bound for $\mathbb{P}(X \ge \mu + t)$ close to $e^{-t^2/(2\mu)}$ for $t$ much smaller than $\mu$?
3. In a graph with $n = 10^6$ vertices, how large must $d$ be so that all degrees are within 10 percent of $d$ with a probability of at least $1 - 2 \cdot 10^{-6}$, by the proposition?
:::
