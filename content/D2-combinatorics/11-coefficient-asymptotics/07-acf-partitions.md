---
title: The growth of the partition numbers
---

The partition numbers $p(n)$ of Chapter 5 grow faster than any power of $n$ and more slowly than any $K^n$ with $K > 1$. Their generating function $P(z) = \prod_m 1/(1 - z^m)$ has the radius 1, so the growth rate is 1, and every point of the unit circle where some $z^m = 1$ is a singularity. The methods of @sec:acf-poles and @sec:acf-singularity do not apply. The saddle point bound of @sec:acf-saddle-bound gave the upper bound $\log p(n) \le \pi\sqrt{2n/3}$, and this section shows that it has the right order and the right constant.

## A lower bound

::: proposition prop:acf-partition-lower (A lower bound for partitions) {lean="none: an explicit lower bound for `p(n)`, long"}
For all $n \ge 1$, $\log p(n) \ge 2\sqrt n - 2 \log n - 6$.
:::

::: proof
For $n < 4$ the right side is negative, and $p(n) \ge 1$. Let $n \ge 4$ and $k = \lfloor \sqrt n \rfloor \ge 2$. A [[composition-of-integer|composition]] of $n$ into $k$ parts gives a partition with $k$ parts when its parts are sorted, and at most $k!$ compositions give the same partition. There are $\binom{n-1}{k-1}$ such compositions, so
$$ p(n) \ge \frac{1}{k!} \binom{n-1}{k-1} \ge \frac{(n - k)^{k-1}}{k! \, (k - 1)!} \ge \frac{(n - k)^{k-1}}{(k!)^2} . $$
Compare the sum $\log 2 + \dots + \log(k - 1)$ with the integral of $\log x$ from 1 to $k$: this gives $\log k! \le \log k + k \log k - k + 1$. Since $n \ge k^2$, we have $n - k \ge k^2 (1 - 1/k)$, and $\log(1 - u) \ge -2u$ for $0 \le u \le \tfrac12$ gives $\log(n - k) \ge 2 \log k - 2/k$. So
$$ \log p(n) \ge (k - 1)(2\log k - 2/k) - 2 \bigl( (k + 1) \log k - k + 1 \bigr) \ge 2k - 4 \log k - 4 . $$
With $k > \sqrt n - 1$ and $\log k \le \tfrac12 \log n$, this is at least $2\sqrt n - 2\log n - 6$.
:::

So $\log p(n)$ lies between $2\sqrt n - O(\log n)$ and $2.565\sqrt n$. The lower bound counts only the partitions with about $\sqrt n$ parts, and a partition of $n$ typically has about $\frac{\sqrt{6n}}{2\pi} \log n$ parts, which is why it loses the constant. A finer count gives the full result.

::: theorem thm:acf-partition-log (The logarithm of p(n)) {lean="none: rests on the two bounds"}
$\log p(n) \sim \pi \sqrt{2n/3}$.
:::

The upper half is @prop:acf-partition-bound. P. Erdős gave an elementary proof of the lower half in 1942 [@erdos1942]. He started from the identity $n \, p(n) = \sum_{k=1}^{n} \sigma(k) \, p(n - k)$, where $\sigma(k)$ is the sum of the divisors of $k$, and proved $p(n) \ge e^{(c - \varepsilon)\sqrt n}$ with $c = \pi\sqrt{2/3}$ by induction on $n$. We do not reproduce the proof. The convergence in @thm:acf-partition-log is slow: the quotient $\log p(n) / \bigl(\pi\sqrt{2n/3}\bigr)$ is $0.74$ at $n = 100$ and $0.89$ at $n = 1000$. The reason is the factor $1/n$ in the next theorem, whose logarithm is not small beside $\sqrt n$ for these $n$.

## The formula of Hardy and Ramanujan

::: theorem thm:acf-hardy-ramanujan (Hardy and Ramanujan) {lean="none: the circle method, long"}
$$ p(n) \sim \frac{1}{4\sqrt3 \, n} \, e^{\pi \sqrt{2n/3}} . $$ {#eq:acf-hardy-ramanujan}
:::

G. H. Hardy and S. Ramanujan proved this in 1918 [@hardyramanujan1918], and we state it without proof. Their method is a saddle point method on the circle, with a new feature. The function $P(r e^{i\theta})$ is large not only near $\theta = 0$ but near each angle $2\pi h/k$, since $P$ has singularities at all roots of unity. The largest contribution comes from $\theta = 0$, and it gives @eq:acf-hardy-ramanujan. The contributions of the other roots of unity are exponentially smaller, and Hardy and Ramanujan added them as a series. Each term comes from a functional equation of $P$ under the maps $z \mapsto e^{2\pi i h/k} z$, which belongs to the theory of modular forms. The table compares the formula with the exact values, which the recurrence of @thm:ptid-euler-recurrence computes.

| $n$ | $p(n)$ | @eq:acf-hardy-ramanujan | ratio |
| --- | --- | --- | --- |
| 10 | 42 | 48.10 | 1.145 |
| 50 | 204226 | $2.176 \cdot 10^{5}$ | 1.065 |
| 100 | 190569292 | $1.993 \cdot 10^{8}$ | 1.046 |
| 200 | 3972999029388 | $4.100 \cdot 10^{12}$ | 1.032 |
| 1000 | $2.406 \cdot 10^{31}$ | $2.440 \cdot 10^{31}$ | 1.014 |

The ratio tends to 1 like $1 + c/\sqrt n$, with $c \approx 0.44$. @fig:acf-partitions shows the logarithms. The bound $\pi\sqrt{2n/3}$ of @prop:acf-partition-bound stays above $\log p(n)$ by about $\log(4\sqrt3 \, n)$, and the logarithm of @eq:acf-hardy-ramanujan is hard to tell apart from $\log p(n)$.

::: figure fig:acf-partitions {fig=d2-acf-partitions width=0.9}
The logarithm of $p(n)$, as points, for $n$ up to 1000, against three curves: the upper bound $\pi\sqrt{2n/3}$, the logarithm of the formula of Hardy and Ramanujan, coloured, and the lower bound $2\sqrt n - 2\log n - 6$, dashed. The formula of Hardy and Ramanujan lies on the points.
:::

The same steps work for many products. The partitions into distinct parts have the generating function $\prod_m (1 + z^m)$, and a comparison of $\sum_m \log(1 + e^{-mt})$ with an integral gives $\log q(n) \le \pi\sqrt{n/3}$ for their number $q(n)$, in @exr:acf-distinct-parts.

The function `Compare` in `examples/D2/asymptotics` prints the exact counts of this chapter beside their asymptotic forms. It computes the exact values with the series of `examples/D2/series` and the partitions of `examples/D2/partitions`, and the forms in `float64` with logarithms:

::: algorithm alg:acf-compare (Exact values against asymptotic forms)
1. input: a sequence $a_n$ of exact integers and a function $\ell(n)$, the logarithm of its asymptotic form
2. for each $n$ in a list of sizes:
3. | $\lambda \gets \log a_n$, from the bits of the integer $a_n$
4. | print $n$ and $\exp\bigl(\ell(n) - \lambda\bigr)$, the ratio of the form to $a_n$
:::

```go file=examples/D2/asymptotics/compare.go region=compare
for _, n := range ns {
    lambda := LogBig(a[n])
    ratio := Ratio(a[n], logForm(n))
    fmt.Fprintf(w, "%5d  log a_n = %10.4f  form/a_n = %.6f\n", n, lambda, ratio)
}
```

::: check chk:acf-partitions
1. Check @prop:acf-partition-bound and @prop:acf-partition-lower for $n = 10$, with $p(10) = 42$.
2. Compute the ratio of @eq:acf-hardy-ramanujan to $p(n)$ for $n = 5$, with $p(5) = 7$.
3. How many decimal digits has $p(1000)$, by @eq:acf-hardy-ramanujan?
:::
