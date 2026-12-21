---
title: The length of one projected vector
---

Fix $x \ne 0$ in $\mathbb{R}^d$ and a Gaussian random projection $f$. This section finds the law of $\lVert f(x) \rVert^2 / \lVert x \rVert^2$, which depends on $k$ only, and bounds its tails.

## The chi-squared law

Let $g_1, \dots, g_k$ be the rows of $G$. Entry $i$ of $Gx$ is $g_i^{\mathsf T} x = \sum_j x_j g_{ij}$, a linear function of independent standard normal variables. By @thm:normal-affine it is normal with the mean 0 and the variance $\sum_j x_j^2 = \lVert x \rVert^2$. The rows are independent, so the $k$ entries are independent. Hence
$$ Q = \frac{\lVert Gx \rVert^2}{\lVert x \rVert^2} = \sum_{i=1}^k \Big( \frac{g_i^{\mathsf T} x}{\lVert x \rVert} \Big)^2 \sim \chi^2(k) , \qquad \frac{\lVert f(x) \rVert^2}{\lVert x \rVert^2} = \frac{Q}{k} . $$ {#eq:jll-chi}

By @prop:sdist-chi-squared-mgf, $Q$ has the mean $k$ and the variance $2k$, so $Q/k$ has the standard deviation $\sqrt{2/k}$. These are the values $0.447$, $0.224$ and $0.112$ of @fig:jll-opening, against the observed 0.399, 0.218 and 0.119. The 2000 ratios there share one matrix $G$, so they are not independent, but each has the law of $Q/k$.

## The tail of the chi-squared mean

::: theorem thm:jll-chi-squared (Tails of the chi-squared mean)
Let $Q \sim \chi^2(k)$ and $0 < \varepsilon < 1$. Then
$$ P\big( Q \ge (1 + \varepsilon) k \big) \le e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} , \qquad P\big( Q \le (1 - \varepsilon) k \big) \le e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} , $$
and so
$$ P\Big( \Big\lvert \frac{Q}{k} - 1 \Big\rvert \ge \varepsilon \Big) \le 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} . $$ {#eq:jll-chi-tail}
:::

::: proof
By @prop:sdist-chi-squared-mgf, $\operatorname{E} e^{tQ} = (1 - 2t)^{-k/2}$ for $t < \frac12$.

For the upper tail let $0 < \lambda < \frac12$. The bound of Chernoff (@thm:chernoff-bound) gives
$$ P\big( Q \ge (1 + \varepsilon) k \big) \le e^{-\lambda (1 + \varepsilon) k} (1 - 2\lambda)^{-k/2} . $$
Take $\lambda = \varepsilon / (2(1 + \varepsilon))$, so that $1 - 2\lambda = 1/(1 + \varepsilon)$. The bound becomes
$$ \big( e^{-\varepsilon} (1 + \varepsilon) \big)^{k/2} = \exp\Big( -\frac{k}{2} \big( \varepsilon - \ln(1 + \varepsilon) \big) \Big) . $$ {#eq:jll-chi-upper}
Let $h(\varepsilon) = \varepsilon - \varepsilon^2/2 + \varepsilon^3/3 - \ln(1 + \varepsilon)$. Then $h(0) = 0$ and
$$ h'(\varepsilon) = 1 - \varepsilon + \varepsilon^2 - \frac{1}{1 + \varepsilon} = \frac{\varepsilon^3}{1 + \varepsilon} \ge 0 , $$
so $h \ge 0$ for $\varepsilon \ge 0$. That is, $\varepsilon - \ln(1 + \varepsilon) \ge \varepsilon^2/2 - \varepsilon^3/3$, which gives the first bound.

For the lower tail let $\lambda > 0$. The event $Q \le (1 - \varepsilon) k$ is the event $e^{-\lambda Q} \ge e^{-\lambda (1 - \varepsilon) k}$. Markov's inequality (@thm:markov-inequality) and the moment generating function at $t = -\lambda$ give
$$ P\big( Q \le (1 - \varepsilon) k \big) \le e^{\lambda (1 - \varepsilon) k} (1 + 2\lambda)^{-k/2} . $$
Take $\lambda = \varepsilon / (2(1 - \varepsilon))$, so that $1 + 2\lambda = 1/(1 - \varepsilon)$. The bound becomes $\exp\big( \frac{k}{2} (\varepsilon + \ln(1 - \varepsilon)) \big)$. Let $h_2(\varepsilon) = -\varepsilon - \varepsilon^2/2 - \ln(1 - \varepsilon)$. Then $h_2(0) = 0$ and $h_2'(\varepsilon) = -1 - \varepsilon + 1/(1 - \varepsilon) = \varepsilon^2/(1 - \varepsilon) \ge 0$ on $[0, 1)$. So $\varepsilon + \ln(1 - \varepsilon) \le -\varepsilon^2/2 \le -(\varepsilon^2/2 - \varepsilon^3/3)$, which gives the second bound. The union bound (@thm:union-bound) adds the two.
:::

The cubic term comes from the upper tail. The exponent $\varepsilon - \ln(1 + \varepsilon)$ of @eq:jll-chi-upper is the best that this method gives (@exr:jll-chi-best), and the form $\varepsilon^2/2 - \varepsilon^3/3$ is easier to solve for $k$.

With @eq:jll-chi, the theorem bounds the failure for one fixed vector:
$$ P\Big( \big\lvert \lVert f(x) \rVert^2 - \lVert x \rVert^2 \big\rvert \ge \varepsilon \lVert x \rVert^2 \Big) \le 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} . $$ {#eq:jll-one-vector}

## The bound against the exact tail

For an even $k$ the tail of $\chi^2(k)$ is a finite sum, $P(Q > x) = e^{-x/2} \sum_{j < k/2} (x/2)^j / j!$. The function `ChiTail` computes the exact two-sided tail in this way, and @fig:jll-chi compares it with the bound.

::: figure fig:jll-chi {fig=c5-jll-chi width=1}
The exact probability $P(\lvert Q/k - 1 \rvert \ge \varepsilon)$ for $Q \sim \chi^2(k)$ and even $k$ from 2 to 400 (solid), and the bound @eq:jll-chi-tail (dashed), for $\varepsilon = 0.25$ and $\varepsilon = 0.5$, on a logarithmic scale. Each bound lies above its exact tail. On this scale each bound is close to a straight line, and the line is steeper for the larger $\varepsilon$.
:::

The table gives the tail $P(\lvert Q/k - 1 \rvert \ge 0.5)$, exact and bounded.

| $k$ | exact tail | bound @eq:jll-chi-tail |
| --- | --- | --- |
| 10 | 0.241 | 1.318 |
| 50 | 0.0138 | 0.249 |
| 100 | $9.11 \cdot 10^{-4}$ | 0.0310 |
| 200 | $5.9 \cdot 10^{-6}$ | $4.8 \cdot 10^{-4}$ |

For $\varepsilon = 0.25$ and $k = 100$ the exact tail is 0.0752 and the bound 0.544. The bound is too large by a factor that grows with $k$, but it falls at a rate close to the exact rate. The union bound of the next section needs this rate.

## Sign matrices

Let $R$ be a $k \times d$ matrix of independent random signs. For a row $r$ of $R$, $(r^{\mathsf T} x)^2 = \sum_j x_j^2 + \sum_{j \ne l} r_j r_l x_j x_l$, and the cross terms have the mean 0, so $\operatorname{E} \lVert Rx \rVert^2 = k \lVert x \rVert^2$. D. Achlioptas proved that the moment generating function of $(r^{\mathsf T} x)^2$ is at most the Gaussian one, which gives the same tail bound [@achlioptas2003].

::: proposition prop:jll-signs (Sign matrices)
Let $x_1, \dots, x_n \in \mathbb{R}^d$, $0 < \varepsilon < 1$ and $\beta > 0$, and let
$$ k \ge \frac{(4 + 2\beta) \ln n}{\varepsilon^2/2 - \varepsilon^3/3} . $$
Let $R$ be a $k \times d$ matrix of independent entries. Either each entry is a random sign, or each entry is $\sqrt{3}$ times a variable that takes the values $1$, $0$ and $-1$ with the probabilities $\frac16$, $\frac23$ and $\frac16$. Then with probability at least $1 - n^{-\beta}$ the map $x \mapsto Rx/\sqrt{k}$ satisfies @eq:jll-keep for all $i$ and $j$.
:::

@exr:jll-achlioptas goes through the proof for signs. The sparse entries are zero with probability $\frac23$, so $Rx$ costs a third of the additions. Neither kind needs a multiplication inside the sum, which is why Achlioptas called such projections friendly to databases.

::: algorithm alg:jll-signs (Sign projection)
1. draw a $k \times d$ matrix $R$ of independent signs, one random bit for each entry
2. for $i = 1, \dots, n$: $z_i \leftarrow R x_i / \sqrt{k}$
3. return $z_1, \dots, z_n$
:::

The function `Signs` takes 64 signs from each number of the generator, one for each bit.

```go file=examples/C5/sketch/sketch.go region=jll-signs
// Signs returns a k by d matrix of independent signs +1 and -1, row by row. Each call to the generator gives 64
// signs, from the highest bit down, and a set bit gives +1.
func Signs(r *cluster.Rng, k, d int) [][]float64 {
    S := make([][]float64, k)
    var w uint64
    left := 0
    for i := range S {
        S[i] = make([]float64, d)
        for j := range S[i] {
            if left == 0 {
                w, left = r.Next(), 64
            }
            left--
            if w>>uint(left)&1 == 1 {
                S[i][j] = 1
            } else {
                S[i][j] = -1
            }
        }
    }
    return S
}
```

In @fig:jll-distortion the sign matrix did a little better than the Gaussian one. One draw of each does not show which kind is better, and @exr:jll-bitmaps-draws repeats the draws.

::: check chk:jll-norm
1. What are the mean and the variance of $\lVert f(x) \rVert^2$ for a Gaussian random projection with $k$ rows?
2. Why does the bound @eq:jll-chi-tail say nothing for $k = 10$ and $\varepsilon = 0.5$?
3. Let $R$ be a sign matrix with $k$ rows and $x = (1, 1, 0, \dots, 0)$. Which values can $(r^{\mathsf T} x)^2$ take for a row $r$, and what is $\operatorname{E} \lVert Rx \rVert^2 / k$?
:::
