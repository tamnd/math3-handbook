---
title: A bet on a random number
---

A friend chooses $\xi$ in $[0, 1)$ at random. You win if $\lvert\xi - \frac pq\rvert < \frac1{q^2\log q}$ for infinitely many fractions $\frac pq$ with $q \geq 2$. Do you take the bet? And with $q^2(\log q)^2$ in place of $q^2\log q$? The error $\frac1{q^2}$ is possible for every irrational number, by Dirichlet's theorem (T1, @prop:cfr-dirichlet). The bet asks for a little more.

In this chapter $\alpha$, $\beta$, $\gamma$ and $\xi$ are real numbers, and no letter stands for an algebraic number. A function $\psi$ gives a number $\psi(q) \geq 0$ for each integer $q \geq 1$. We write $\operatorname{leb}(E)$ for the Lebesgue measure of $E$, and $\varphi(q)$ for the number of the integers from $1$ to $q$ that are prime to $q$.

::: definition def:dmet-approximable (The set $W(\psi)$) {lean="none: Mathlib has this set on the circle as AddCircle.addWellApproximable"}
For $q \geq 1$ let $A_q$ be the set of all $\xi \in [0, 1)$ for which there is an integer $a$ prime to $q$ with
$$ \Bigl\lvert\xi - \frac aq\Bigr\rvert < \frac{\psi(q)}q . $$ {#eq:dmet-approximable}
Let $W(\psi)$ be the set of all $\xi$ that lie in $A_q$ for infinitely many $q$. The numbers in it are called $\psi$-approximable. In the case $\psi(q) = q^{1-\tau}$ we write $W(\tau)$.
:::

For given $\xi$ and $q$ only finitely many $a$ satisfy @eq:dmet-approximable. So $W(\psi)$ is the set of the $\xi$ with infinitely many reduced fractions $\frac aq$ with @eq:dmet-approximable. The integer $a$ may be negative or larger than $q$. Join the ends of $[0, 1)$ to a circle. Then $A_q$ is the union of $\varphi(q)$ intervals of length $2\psi(q)/q$, one round each reduced fraction (@fig:dmet-intervals). The centers have distances of at least $\frac1q$. So for $\psi(q) \leq \frac12$ the intervals are disjoint, and
$$ \operatorname{leb}(A_q) = \frac{2\psi(q)\varphi(q)}q . $$ {#eq:dmet-measure}
For $\psi(q) > \frac12$ they may overlap, and then the right side is only an upper bound.

::: figure fig:dmet-intervals {fig=t8-dmet-intervals width=0.95}
The sets $A_q$ for $3 \leq q \leq 12$, one row for each $q$. Left: $\psi(q) = \frac1{q\log q}$. Right: $\psi(q) = \frac1{q(\log q)^2}$. A number wins the bet if its vertical line meets infinitely many rows in an interval.
:::

::: proposition prop:dmet-convergence (The convergent half) {lean="none: Mathlib has the first Borel-Cantelli lemma behind it as MeasureTheory.measure_limsup_atTop_eq_zero; the tie is not made yet"}
If $\sum_q \psi(q)\frac{\varphi(q)}q < \infty$, then $\operatorname{leb}(W(\psi)) = 0$.
:::

::: proof
By @eq:dmet-measure the sum of the measures $\operatorname{leb}(A_q)$ is finite. So by the lemma of Borel and Cantelli (N6, @prop:mct-borel-cantelli) almost every $\xi$ lies in only finitely many $A_q$.
:::

::: example ex:dmet-bet (The two sums of the bet)
For the second bet $\psi(q) = \frac1{q(\log q)^2}$. Since $\varphi(q) \leq q$, the sum in @prop:dmet-convergence is at most $\sum\frac1{q(\log q)^2} < \infty$. Do not take this bet: almost every $\xi$ loses.

For the first bet the sum is $\sum\frac{\varphi(q)}{q^2\log q}$. The factor $\frac{\varphi(q)}q$ is small for some $q$, but not on average. Let $\Phi(x) = \sum_{n\leq x}\varphi(n)$. Since $\Phi(x) = \frac3{\pi^2}x^2 + O(x\log x)$ (T1, @prop:arf-phi-sum), we have
$$ \Phi(2n) - \Phi(n) \geq \frac{n^2}2 \quad \text{for all large } n, $$ {#eq:dmet-phi-block}
because $\frac9{\pi^2} = 0.91\ldots$. So the $q$ with $2^k < q \leq 2^{k+1}$ add at least $\frac{4^k}2 \cdot \frac1{4^{k+1}(k+1)\log2}$, which is a constant times $\frac1{k+1}$. The sum diverges. The proposition says nothing now.

Here are the sums of the lengths from $q = 10$ to $Q$, and the measure of the union of the intervals. The program below gives a lower and an upper bound, and they agree in all printed digits.

| $Q$ | sum, first | union, first | sum, second | union, second |
| --- | --- | --- | --- | --- |
| $10$ | $0.0347\ldots$ | $0.0347\ldots$ | $0.0150\ldots$ | $0.0150\ldots$ |
| $30$ | $0.4989\ldots$ | $0.4864\ldots$ | $0.1808\ldots$ | $0.1808\ldots$ |
| $100$ | $0.8649\ldots$ | $0.7254\ldots$ | $0.2735\ldots$ | $0.2711\ldots$ |
| $300$ | $1.1250\ldots$ | $0.8260\ldots$ | $0.3244\ldots$ | $0.3150\ldots$ |
| $1000$ | $1.3578\ldots$ | $0.8833\ldots$ | $0.3615\ldots$ | $0.3442\ldots$ |

```go file=examples/T8/metric/dmet_union.go region=union
// UnionBounds returns a lower and an upper bound for the measure of the union
// of A_q for from <= q <= to. All ends are integers in units of 2^-52, rounded
// inwards for the lower bound and outwards for the upper bound. The intervals
// must lie in (0, 1).
func UnionBounds(from, to int, psi func(int) float64) (lo, hi float64) {
    const unit = 1 << 52
    var in, out [][2]int64
    for q := from; q <= to; q++ {
        w := psi(q) / float64(q) * unit
        less, more := int64(w*(1-1e-12)), int64(w*(1+1e-12))+1
        for a := 1; a < q; a++ {
            if gcd(a, q) == 1 {
                floor := int64(a) * unit / int64(q)
                in = append(in, [2]int64{floor + 1 - less, floor + less})
                out = append(out, [2]int64{floor - more, floor + 1 + more})
            }
        }
    }
    return float64(length(in)) / unit, float64(length(out)) / unit
}

// length returns the length of a union of intervals: sort them by their left
// ends, and add what each interval has to the right of all earlier ones.
func length(v [][2]int64) (sum int64) {
    slices.SortFunc(v, func(x, y [2]int64) int { return cmp.Compare(x[0], y[0]) })
    end := int64(math.MinInt64)
    for _, x := range v {
        sum += max(0, x[1]-max(x[0], end))
        end = max(end, x[1])
    }
    return sum
}
```
:::

The first union seems to fill the circle. This is what we have to prove, and a divergent sum is not enough for it. If all $A_q$ were the same set of measure $\frac12$, the sum would diverge, and half of the numbers would lose. Two facts help. The measure of $W(\psi)$ can only be $0$ or $1$ (@sec:dmet-zero-one), and the sets $A_q$ and $A_r$ do not overlap much on average (@sec:dmet-duffin-schaeffer).

::: check chk:dmet-opening
1. Let $\psi(q) = 1$ for all $q$. Find $W(\psi)$.
2. Does $\frac12$ lie in $W(\psi)$ for $\psi(q) = \frac1{q\log q}$, $q \geq 2$?
3. Let $\psi(q) = \frac1{100}$ if $q$ is a power of $2$ and $\psi(q) = 0$ otherwise. Does the sum of @prop:dmet-convergence converge?
:::
