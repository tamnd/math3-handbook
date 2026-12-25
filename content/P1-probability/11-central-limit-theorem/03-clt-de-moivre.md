---
title: The theorem of de Moivre and Laplace
---

The first case of the central limit theorem was the binomial law. In 1733, Abraham de Moivre found the normal curve as the limit of the binomial probabilities for $p = \frac12$, and he printed the result in the second edition of his book [@demoivre1738]. Laplace extended it to each $p$ in 1812 [@laplace1812]. The proof needs no new tools: it is Stirling's formula (@thm:stirling) and a Taylor expansion of the logarithm. It also gives more than the general theorem, because it describes each single probability $\mathbb{P}(S_n = k)$.

Fix $0 < p < 1$ and put $q = 1 - p$. Let $S_n$ be binomial with the parameters $n$ and $p$ (@def:binomial), with the mean $np$ and the variance $npq$. Write $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ for the standard normal density, and
$$ x_k = \frac{k - np}{\sqrt{npq}} $$
for the standardized value of $k$. Neighbouring values $x_k$ and $x_{k+1}$ have the distance $h = \frac{1}{\sqrt{npq}}$.

::: theorem thm:de-moivre-laplace (de Moivre and Laplace)
Let $S_n$ be binomial with the parameters $n$ and $p \in (0, 1)$, let $q = 1 - p$, and let $Z_n = \frac{S_n - np}{\sqrt{npq}}$.

1. Local form. For each $A > 0$,
$$ \max_{k \,:\, |x_k| \le A} \Big| \frac{\sqrt{npq} \; \mathbb{P}(S_n = k)}{\varphi(x_k)} - 1 \Big| \to 0 \quad \text{as } n \to \infty . $$ {#eq:clt-local}
2. Integral form. For all $a < b$, $\mathbb{P}(a \le Z_n \le b) \to \Phi(b) - \Phi(a)$. For each real $x$, $\mathbb{P}(Z_n \le x) \to \Phi(x)$.
:::

::: lean thm:de-moivre-laplace
:::

The local form says that $\mathbb{P}(S_n = k) \approx \frac{1}{\sqrt{npq}} \varphi(x_k)$: the bar at $k$ has nearly the height of the normal density with the mean $np$ and the variance $npq$. The ratio of the two tends to 1, uniformly for $k$ within $A$ standard deviations of the mean.

::: proof
Local form. In this proof, $o(1)$ is a quantity that tends to 0 as $n \to \infty$, uniformly in the $k$ with $|x_k| \le A$. Let $x = x_k$, so $k = np + x\sqrt{npq}$ and $n - k = nq - x\sqrt{npq}$. Both $\frac kn \to p$ and $\frac{n - k}{n} \to q$ uniformly, because $|x| \le A$. In particular, $k$ and $n - k$ tend to infinity.

Stirling's formula gives $m! = \sqrt{2\pi m} \, (m/e)^m (1 + o(1))$ as $m \to \infty$. Apply it to $n!$, $k!$ and $(n - k)!$ in $\mathbb{P}(S_n = k) = \frac{n!}{k! \, (n-k)!} p^k q^{n-k}$. The powers of $e$ cancel, since $k + (n - k) = n$, and
$$ \mathbb{P}(S_n = k) = \sqrt{\frac{n}{2\pi k (n - k)}} \; \Big(\frac{np}{k}\Big)^k \Big(\frac{nq}{n - k}\Big)^{n-k} (1 + o(1)) . $$
The square root is $\frac{1}{\sqrt{2\pi npq}} (1 + o(1))$, because $\frac{k(n - k)}{n^2} \to pq$ uniformly.

For the two powers, write $k = np(1 + u)$ and $n - k = nq(1 + v)$, with
$$ u = x \sqrt{\frac{q}{np}} , \qquad v = -x \sqrt{\frac{p}{nq}} . $$
Both $|u|$ and $|v|$ are at most $\frac{c}{\sqrt n}$ with a constant $c$ that depends on $A$, $p$ and $q$. The logarithm of the powers is
$$ L = -np(1 + u) \ln(1 + u) - nq(1 + v) \ln(1 + v) . $$
The function $g(u) = (1 + u)\ln(1 + u)$ has $g(0) = 0$, $g'(0) = 1$, $g''(0) = 1$ and a bounded third derivative on $[-\frac12, \frac12]$. By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), $g(u) = u + \frac{u^2}{2} + r(u)$ with $|r(u)| \le C|u|^3$ for $|u| \le \frac12$. Now collect the terms:

1. The linear terms cancel: $np \, u + nq \, v = x\sqrt{npq} - x\sqrt{npq} = 0$.
2. The quadratic terms give $\frac12 (np \, u^2 + nq \, v^2) = \frac12 (x^2 q + x^2 p) = \frac{x^2}{2}$.
3. The remainders are at most $C(np|u|^3 + nq|v|^3) \le \frac{2Cc^3}{\sqrt n}$.

So $L = -\frac{x^2}{2} + o(1)$, and $e^L = e^{-x^2/2}(1 + o(1))$. Together with the square root, $\mathbb{P}(S_n = k) = \frac{1}{\sqrt{npq}} \varphi(x_k) (1 + o(1))$, which is @eq:clt-local.

Integral form. The event $a \le Z_n \le b$ is the event that $S_n = k$ for a $k$ with $a \le x_k \le b$. Take $A = \max(|a|, |b|)$. By the local form,
$$ \mathbb{P}(a \le Z_n \le b) = \sum_{a \le x_k \le b} h \, \varphi(x_k) \, (1 + o(1)) . $$
The points $x_k$ in $[a, b]$ are a grid with the step $h \to 0$. So $\sum h\varphi(x_k)$ is a Riemann sum for $\int_a^b \varphi$, and it tends to $\Phi(b) - \Phi(a)$. The factor $1 + o(1)$ changes the sum by at most $o(1)$ times a bounded quantity.

For $\mathbb{P}(Z_n \le x)$, let $A > |x|$. Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(Z_n < -A) \le \frac{1}{A^2}$, and $\Phi(-A) \le \frac{1}{A^2}$ for the same reason. Thus
$$ |\mathbb{P}(Z_n \le x) - \Phi(x)| \le |\mathbb{P}(-A \le Z_n \le x) - (\Phi(x) - \Phi(-A))| + \frac{2}{A^2} . $$
The first term tends to 0, so the limit superior of the left side is at most $\frac{2}{A^2}$. Since $A$ is arbitrary, the left side tends to 0.
:::

The proof also shows the size of the error. The remainder in step 3 is of the order $\frac{|x|^3}{\sqrt n}$. Its sign follows the sign of $x^3(q - p)$, and the remainder is 0 to this order when $p = \frac12$. So the approximation is better for symmetric coins, and better near the mean than in the tails. @fig:clt-de-moivre compares the two for $p = 0.3$.

::: figure fig:clt-de-moivre {fig=p1-de-moivre width=1}
The binomial probabilities $\mathbb{P}(S = k)$ for $p = 0.3$ as bars, with the normal density with the mean $np$ and the variance $np(1 - p)$. Left: $n = 10$; the largest gap between a bar and the curve is $0.0168$, and the ratio of bar to curve at the mean is $0.969$. Right: $n = 100$; the gap is $0.0018$ and the ratio is $0.997$. The bars of $n = 10$ are skewed to the right; at $n = 100$ the skew is small.
:::

::: example ex:clt-tosses (Ten thousand tosses)
Toss a fair coin 10000 times. The number $S$ of heads has the mean 5000 and the standard deviation $\sqrt{10000 \cdot \frac14} = 50$. The integral form gives
$$ \mathbb{P}(4950 \le S \le 5050) = \mathbb{P}(-1 \le Z \le 1) \approx \Phi(1) - \Phi(-1) \approx 0.6827 . $$
The exact value is $0.6875$. The difference comes from the two end values 4950 and 5050: each has the probability $\frac{1}{50}\varphi(1) \approx 0.0048$, and the integral counts only half of each. @sec:clt-uses repairs this with the continuity correction. In @ex:lln-poll the weak law needed thousands of tosses for a crude bound. Here one value of $\Phi$ gives three correct digits.
:::

## The Galton board

In 1889, Francis Galton described a machine that shows the theorem [@galton1889]. Balls fall through a triangle of pins. At each pin a ball goes left or right with the probability $\frac12$, and after $n$ rows it falls into one of $n + 1$ bins. A ball lands in bin $k$ when it goes right $k$ times, so its bin is binomial with the parameters $n$ and $\frac12$. The heights of the piles in the bins follow the curve of the local form. A **Galton board** is such a machine, or its simulation.

::: algorithm alg:galton-board (Galton board)
Input: the number $n$ of rows and the number $m$ of balls. Output: the counts $c_0, \ldots, c_n$ of the bins.
1. set $c_k = 0$ for $k = 0, \ldots, n$
2. for $b = 1, \ldots, m$:
3. | set $k = 0$
4. | for $r = 1, \ldots, n$: with the probability $\frac12$, set $k = k + 1$
5. | set $c_k = c_k + 1$
6. return $c_0, \ldots, c_n$
:::

::: lean alg:galton-board
:::

The Go function `Board` of `examples/P1/galton` is the algorithm. A call `rng.IntN(2)` is a fair coin.

```go file=examples/P1/galton/galton.go region=board
counts := make([]int, rows+1)
for b := 0; b < balls; b++ {
    k := 0 // the number of steps to the right
    for r := 0; r < rows; r++ {
        if rng.IntN(2) == 1 {
            k++
        }
    }
    counts[k]++
}
return counts
```

Each count $c_k$ is binomial with the parameters $m$ and $\binom{n}{k}2^{-n}$, so its mean is $m\binom nk 2^{-n}$. @fig:clt-galton-board shows a board with 12 rows and 1000 balls. The test of the package drops 10000 balls through 12 rows and compares the counts with their means by the chi-squared statistic $\sum_k \frac{(c_k - e_k)^2}{e_k}$. The value is $14.68$, well below $32.9$, the level that a correct board exceeds with the probability $0.001$.

::: figure fig:clt-galton-board {fig=p1-galton-board width=1}
(a) A Galton board with 12 rows of pins. The path drawn goes right 5 times and lands in bin 5. (b) The counts of 1000 simulated balls as bars, the expected counts $1000 \binom{12}{k} 2^{-12}$ as dots, and 1000 times the normal density with the mean 6 and the variance 3. Bin 6 has 231 balls against the expected $225.6$, and bin 5 has 203 against $193.4$.
:::

::: pitfall pit:clt-small-p (A small p needs a large n)
The approximation is poor when $np$ or $nq$ is small, even for a large $n$. Let $n = 1000$ and $p = 0.002$, so the mean is 2 and the standard deviation is $1.413$. The normal curve puts a large mass below 0, where the binomial law has none. The normal approximation gives $\mathbb{P}(S \ge 8) \approx 4.95 \cdot 10^{-5}$, but the exact value is $0.00108$, larger by a factor of 22. The Poisson law with the mean 2 (@thm:poisson-limit) gives $0.00110$. A common rule asks for $npq \ge 10$ before one uses the normal curve for the binomial law.
:::

::: check chk:clt-de-moivre
1. Use the local form to approximate the probability of exactly 50 heads in 100 tosses of a fair coin.
2. For which $p$ does the remainder in step 3 of the proof vanish to the order $\frac{1}{\sqrt n}$, and why?
3. A Galton board has 20 rows. Between which two bins do about 95 % of the balls land?
:::
