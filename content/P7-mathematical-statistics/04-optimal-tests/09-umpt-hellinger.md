---
title: How well can two laws be told apart?
---

We now fix two laws and ask how small the errors of a test can be, first for a given number of data and then as this number grows.

## The best sum of the errors

Let $P$ and $Q$ have the densities $p$ and $q$ for a σ-finite measure $\mu$, for example $\mu = P + Q$. A test $\phi$ of $P$ against $Q$ has the two errors $E_P \phi$ and $E_Q (1 - \phi)$. As in @eq:pexp-total-variation let $d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert = \frac12 \int \lvert p - q \rvert \, d\mu$.

::: proposition prop:umpt-error-sum (The best sum of the two errors) {lean="none: Mathlib has no randomized tests with two errors"}
The least value of $E_P \phi + E_Q (1 - \phi)$ over all tests is
$$ \int \min(p, q) \, d\mu = 1 - d_{TV}(P, Q) , $$ {#eq:umpt-overlap}
and the test that rejects $P$ for $q > p$ has this sum.
:::

::: proof
The sum is $1 + \int \phi \, (p - q) \, d\mu$. It is least for $\phi = 1$ where $p < q$ and $\phi = 0$ where $p > q$. The value is $\int q \, d\mu - \int_{\{p < q\}} (q - p) \, d\mu = \int \min(p, q) \, d\mu$. Since $\min(p, q) = \frac12 (p + q - \lvert p - q \rvert)$, this is $1 - \frac12 \int \lvert p - q \rvert \, d\mu$.
:::

For $n$ independent data the overlap of the two product densities is hard to compute. The next quantity is easy for products.

::: definition def:umpt-hellinger (Hellinger distance and affinity)
The **affinity** of $P$ and $Q$ and their **Hellinger distance** $H(P, Q) \ge 0$ are given by
$$ \rho(P, Q) = \int \sqrt{p q} \, d\mu , \qquad H^2(P, Q) = \int \big( \sqrt p - \sqrt q \big)^2 \, d\mu = 2 - 2 \rho(P, Q) . $$ {#eq:umpt-hellinger}
:::

Neither number depends on $\mu$: for another measure the densities change by a common factor. Some authors put a factor $\frac12$ before the integral for $H^2$. Let $D(P \Vert Q) = \int p \ln \frac pq \, d\mu$ be the [[relative-entropy|relative entropy]] (@def:ldev-relative-entropy), with the value $\infty$ if $P$ has mass where $q = 0$.

::: proposition prop:umpt-affinity-bounds (Bounds with the affinity) {lean="none: Mathlib has relative entropy, but no Hellinger distance"}
1. If $P = P_1 \otimes P_2$ and $Q = Q_1 \otimes Q_2$, then $\rho(P, Q) = \rho(P_1, Q_1) \, \rho(P_2, Q_2)$. For $n$ independent data the affinity is $\rho^n$.
2. With $\rho = \rho(P, Q)$ we have
$$ \tfrac12 \rho^2 \le 1 - \sqrt{1 - \rho^2} \le 1 - d_{TV}(P, Q) \le \rho . $$ {#eq:umpt-affinity-bounds}
3. $\rho^2 \ge e^{-D(P \Vert Q)}$. So $1 - d_{TV}(P, Q) \ge \frac12 e^{-D(P \Vert Q)}$.
:::

::: proof
*Part 1* is Tonelli's theorem for $\sqrt{p_1 q_1} \sqrt{p_2 q_2}$.

*Part 2.* From $\min(p, q) \le \sqrt{pq}$ we get the last inequality. The Cauchy-Schwarz inequality gives
$$ d_{TV}(P, Q)^2 = \frac14 \Big( \int \lvert \sqrt p - \sqrt q \rvert \, \big( \sqrt p + \sqrt q \big) \, d\mu \Big)^2 \le \frac14 (2 - 2 \rho)(2 + 2 \rho) = 1 - \rho^2 . $$
This is the second inequality. The first one is $\sqrt{1 - u} \le 1 - \frac u2$ with $u = \rho^2$.

*Part 3.* If $D(P \Vert Q) = \infty$, there is nothing to prove. Otherwise $q > 0$ holds $P$-almost surely, and $\rho = E_P \exp \big( -\frac12 \ln \frac pq \big) \ge \exp \big( -\frac12 D(P \Vert Q) \big)$ by Jensen's inequality (@prop:lsp-jensen).
:::

For $n$ data and laws $P_n$, $Q_n$ of one observation that may depend on $n$, let $H_n = H(P_n, Q_n)$. The affinity is $(1 - \frac12 H_n^2)^n$. So by @eq:umpt-affinity-bounds the best sum of errors tends to $1$ if $n H_n^2 \to 0$, and to $0$ if $n H_n^2 \to \infty$. The distance at which $n$ data begin to separate two laws is $H \approx 1/\sqrt n$.

::: figure fig:umpt-error-sum {fig=p7-umpt-error-sum width=0.8}
The densities $p$ (solid) and $q$ (dashed) of the mean of $100$ values from $N(0, 1)$ and from $N(0.2, 1)$. The area under both curves (tinted) is the best sum of errors, $0.3173$. The dotted curve is $\sqrt{pq}$. The area under it is the affinity $0.6065$.
:::

::: example ex:umpt-two-normal (A shift by 0.2 with 100 data)
The affinity of $N(0, 1)$ and $N(h, 1)$ is $e^{-h^2/8}$ (@exr:umpt-normal-affinity). For $h = 0.2$ and $n = 100$ the affinity of the samples is $e^{-0.5} = 0.6065$. The mean $\bar X$ is sufficient, and the best test rejects for $\bar X > 0.1$. Its errors are $0.1587$ each, with the sum $0.3173$ (@fig:umpt-error-sum). The bounds of @eq:umpt-affinity-bounds give the values $0.1839$, $0.2049$ and $0.6065$ around it. Here $D(P \Vert Q) = \frac{n h^2}{2} = 2$, so part 3 is an equality.
:::

## Stein's lemma

Now let the size stay at $\alpha$ and let $n$ grow. How fast does the error of the second kind go to $0$? Let $P^n$ and $Q^n$ be the laws of $n$ independent data. For $0 < \alpha < 1$ let
$$ \beta_n(\alpha) = \min \{E_{Q^n} (1 - \phi) : E_{P^n} \phi \le \alpha\} . $$ {#eq:umpt-second-error}
The minimum exists by @thm:hyt-neyman-pearson.

::: theorem thm:umpt-stein (Stein's lemma) {lean="none: Mathlib has relative entropy and the strong law, but no errors of tests"}
For every $\alpha$ with $0 < \alpha < 1$
$$ - \frac1n \ln \beta_n(\alpha) \to D(P \Vert Q) , \qquad n \to \infty . $$ {#eq:umpt-stein}
This is also true if $D(P \Vert Q)$ is $0$ or $\infty$, with $-\ln 0 = \infty$.
:::

The limit does not depend on $\alpha$. In the proof the mean of $\ln \frac pq$ over the data is near $D$ with a large chance under $P$, and there the density of $Q^n$ is about $e^{-nD}$ times that of $P^n$.

::: proof
Suppose first that $q > 0$ holds $P$-almost surely. Let $l(x) = \ln \frac{p(x)}{q(x)}$. Under $P$ it is finite, and its negative part is integrable, because $E_P (e^{-l}) \le 1$ and $l^- \le e^{-l}$. So $E_P l = D(P \Vert Q) = D$ exists in $[0, \infty]$. Let $L_n = \frac1n \sum_{i \le n} l(X_i)$.

*The error is not smaller.* Let $D < \infty$ and $\delta > 0$, and let $B_n$ be the event $L_n \le D + \delta$. By the law of large numbers (@prop:slaw-iid-truncation) $P^n(B_n) \to 1$. On $B_n$ the density of $Q^n$ is at least $e^{-n(D + \delta)}$ times the density of $P^n$. So for each test with $E_{P^n} \phi \le \alpha$
$$ E_{Q^n} (1 - \phi) \ge e^{-n(D + \delta)} E_{P^n} \big[ (1 - \phi) \, ; \, B_n \big] \ge e^{-n(D + \delta)} \big( P^n(B_n) - \alpha \big) . $$
The last factor tends to $1 - \alpha > 0$. Hence $\limsup_n -\frac1n \ln \beta_n(\alpha) \le D + \delta$ for every $\delta > 0$. For $D = \infty$ there is nothing to prove.

*The error is that small.* Let $d < D$ be a real number, and let $\phi$ reject $P$ for $L_n < d$. For a finite $D$ the law of large numbers gives $P^n(L_n < d) \to 0$. For $D = \infty$ take $M$ such that $E_P \min(l, M) > d$, which exists by monotone convergence. Since $L_n$ is at least the mean of the numbers $\min(l(X_i), M)$, the same conclusion holds. So the size is at most $\alpha$ for all large $n$. Where $\phi$ accepts, the density of $Q^n$ is at most $e^{-nd}$ times the density of $P^n$, or some $x_i$ has $p(x_i) = 0$. In the second case let $\phi$ reject. This does not change the size. So $\beta_n(\alpha) \le e^{-nd}$ for all large $n$.

*The remaining case.* Let $P(q = 0) = \varepsilon > 0$. Then $D = \infty$. Accept $P$ if some $x_i$ has $q(x_i) = 0$. This never happens under $Q^n$, and under $P^n$ it fails with the chance $(1 - \varepsilon)^n$. So $\beta_n(\alpha) = 0$ for all large $n$.
:::

::: figure fig:umpt-stein {fig=p7-umpt-stein width=0.8}
The number $-\frac1n \ln \beta_n(0.05)$ for $n$ tosses of a coin, with the chance $0.5$ of heads under $P$ and $0.6$ under $Q$. The horizontal line is the limit $0.0204$. The points come close to it only slowly.
:::

::: example ex:umpt-coin (A fair coin against a chance of 0.6)
For two coins $D(P \Vert Q) = p \ln \frac{p}{q} + (1 - p) \ln \frac{1 - p}{1 - q}$, where $p$ and $q$ are the chances of heads. With $0.5$ under $P$ and $0.6$ under $Q$ this is $0.0204$. In the other direction it is $0.0201$: if the coin with $0.6$ is the hypothesis, the errors fall a little more slowly. For the size $0.05$ the exact value of $-\frac1n \ln \beta_n$ is $0.0103$ for $n = 100$, where $\beta_n = 0.359$, and $0.0151$ for $n = 2000$ (@fig:umpt-stein). So $e^{-nD}$ is a poor approximation of the error itself.
:::

The two errors have different roles here: only the second one goes to $0$. If both go to $0$ and we want their sum small, the exponent is another number, $-\ln \min_{0 \le s \le 1} \int p^{1 - s} q^s \, d\mu$ (@sec:ldev-uses). Section 2.8 of P5 proves a form of the lemma for information theory.

::: check chk:umpt-hellinger
1. What are $\rho$, $H$ and $d_{TV}$ for $P = Q$, and for two laws that live on disjoint sets?
2. Which of the four inequalities in part 2 and part 3 of @prop:umpt-affinity-bounds are equalities for $P = Q$?
3. In the proof of @thm:umpt-stein, where would $\alpha = 1$ fail?
:::
