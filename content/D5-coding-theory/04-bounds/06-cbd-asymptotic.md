---
title: The asymptotic picture
---

For length 100 each bound is a number. For long codes we compare rates, and each bound becomes a curve. Fix $q$ and a relative distance $\delta$ with $0 < \delta < 1$, and let
$$ \alpha_q(\delta) = \limsup_{n \to \infty} \frac{1}{n} \log_q A_q(n, \lceil \delta n \rceil) . $$ {#eq:cbd-alpha}
This is the best rate that arbitrarily long codes with relative distance at least $\delta$ can approach. As before, $\theta = 1 - 1/q$, and $h_q$ is the $q$-ary entropy function (@def:chan-entropy).

::: theorem thm:cbd-asymptotic (The bounds for long codes) {lean="none: rests on thm:chan-ball-entropy"}
Let $q \ge 2$ and $0 < \delta < \theta$.

1. For every $n \ge 1$ we have $A_q(n, \lceil \delta n \rceil) \ge q^{(1 - h_q(\delta)) n}$. If $q$ is a prime power and $\delta n > 1$, some linear code of length $n$ over $\mathbb{F}_q$ has relative distance at least $\delta$ and rate at least $1 - h_q(\delta)$.
2. The upper bounds of this chapter give
$$ \alpha_q(\delta) \le \min \Bigl\{ 1 - \delta , \; 1 - h_q\Bigl( \frac{\delta}{2} \Bigr) , \; 1 - \frac{\delta}{\theta} \Bigr\} . $$ {#eq:cbd-asymptotic-upper}

So $1 - h_q(\delta) \le \alpha_q(\delta)$, and $\alpha_q(\delta)$ is at most each of the three numbers in the bracket.
:::

::: proof
Put $d = \lceil \delta n \rceil$, so $1 \le d \le n$ and $d - 1 < \delta n \le d$.

*Lower bound.* Let $x = (d - 1)/n$. Then $0 \le x < \delta < \theta$. By @thm:chan-ball-entropy and since $h_q$ increases on $[0, \theta]$ (@prop:chan-entropy-increasing),
$$ V_q(n, d - 1) \le q^{h_q(x) n} \le q^{h_q(\delta) n} . $$ {#eq:cbd-ball-upper}
Now @thm:cbd-gv gives the first claim.

For the linear code, $\delta n > 1$ gives $d \ge 2$. The condition of @thm:cbd-varshamov holds for $k = 1$, since $d - 2 < n - 1$ and a ball of radius less than $n - 1$ is not the whole space of length $n - 1$. Let $k \le n - 1$ be the largest dimension for which it holds. Then $V_q(n - 1, d - 2) \ge q^{n - k - 1}$. For $k < n - 1$ this is because $k + 1$ fails, and for $k = n - 1$ the right side is 1. Next, sort the words of the ball of radius $d - 1$ around 0 by their last letter. If this letter is one of the $q - 1$ nonzero ones, the rest has weight at most $d - 2$. If it is 0, the rest has weight at most $d - 1$. So
$$ V_q(n, d - 1) = V_q(n - 1, d - 1) + (q - 1) V_q(n - 1, d - 2) \ge q \, V_q(n - 1, d - 2) \ge q^{n - k} . $$ {#eq:cbd-ball-split}
With @eq:cbd-ball-upper we get $q^k \ge q^n / V_q(n, d - 1) \ge q^{(1 - h_q(\delta)) n}$.

*Singleton.* By @thm:cbd-singleton, $\frac{1}{n} \log_q A_q(n, d) \le 1 - \delta + 1/n$, and $1/n \to 0$.

*Hamming.* Let $t = \lfloor (d - 1)/2 \rfloor$. Then $t \ge (d - 2)/2 \ge \delta n/2 - 1$ and $t < n/2 \le \theta n$. For $n \ge 2/\delta$ we have $0 \le \delta/2 - 1/n \le t/n \le \theta$. The lower estimate in @thm:chan-ball-entropy and the monotonicity of $h_q$ give
$$ V_q(n, t) \ge \frac{1}{n + 1} \, q^{h_q(t/n) n} \ge \frac{1}{n + 1} \, q^{h_q(\delta/2 - 1/n) n} . $$
So by @thm:cbd-hamming
$$ \frac{1}{n} \log_q A_q(n, d) \le 1 - h_q\Bigl( \frac{\delta}{2} - \frac{1}{n} \Bigr) + \frac{\log_q (n + 1)}{n} . $$ {#eq:cbd-hamming-rate}
As $n \to \infty$ the last term tends to 0, and $h_q$ is continuous, so the right side tends to $1 - h_q(\delta/2)$.

*Plotkin.* We have $(d - 1)/\theta < \delta n/\theta < n$, so @eq:cbd-plotkin-short holds with $m > (d - 1)/\theta - 1 \ge \delta n/\theta - 3$, because $d \ge \delta n$ and $1/\theta \le 2$. So $\frac{1}{n} \log_q A_q(n, d) \le 1 - \delta/\theta + (\log_q n + 3)/n$, and the last term tends to 0.
:::

@fig:cbd-asymptotic shows the bounds for $q = 2$. The lower bound is true for every length, with no error term. The upper bounds have error terms, because the rate of a short code can lie above the limit curve. The $[7, 4, 3]$ code has $\delta = 3/7$ and $R = 4/7 \approx 0.571$, while $1 - 2\delta = 1/7$.

::: figure fig:cbd-asymptotic {fig=d5-cbd-asymptotic width=1}
The bounds for long binary codes. The curve of $\alpha_2$ lies between the thick curve and the lowest of the other curves. Codes exist in the shaded region. The dashed curve and the dash-dot curve are stated below without proof.
:::

For $q = 2$ the Hamming bound is better than the Plotkin bound for small $\delta$, and the two curves cross at $\delta \approx 0.313$. The Singleton bound is above the Plotkin line for every $q$, since $\theta < 1$. For large $q$ the difference is small.

## Better upper bounds

Two more upper bounds are drawn in the figure. The first one improves the Hamming bound for every $\delta$. P. Elias and L. A. Bassalygo found it independently.

::: proposition prop:cbd-elias (The Elias-Bassalygo bound, stated) {lean="none: rests on prop:ldec-elias-bassalygo"}
Let $q \ge 2$ and $0 < \delta < \theta$. Then
$$ \alpha_q(\delta) \le 1 - h_q\bigl( \theta - \sqrt{\theta (\theta - \delta)} \bigr) . $$ {#eq:cbd-elias}
For $q = 2$ the number in the bracket is $\frac{1}{2} (1 - \sqrt{1 - 2\delta})$.
:::

Chapter 13 proves it from a bound for the number of codewords in one ball, which also limits list decoding.

::: proposition prop:cbd-mrrw (The bound of McEliece, Rodemich, Rumsey and Welch, stated) {lean="none: needs the asymptotic behaviour of the zeros of the Krawtchouk polynomials, which Mathlib does not have"}
For $0 < \delta < 1/2$,
$$ \alpha_2(\delta) \le h\Bigl( \frac{1}{2} - \sqrt{\delta (1 - \delta)} \Bigr) . $$ {#eq:cbd-mrrw}
:::

This bound of 1977 comes from linear programming, with the polynomials of Chapter 10 [@mceliece1977]. It is below the Elias-Bassalygo bound for $\delta > 0.150$, and above it for smaller $\delta$. The table compares the values for binary codes.

| $\delta$ | Gilbert-Varshamov | Singleton | Plotkin | Hamming | Elias-Bassalygo | @eq:cbd-mrrw |
|:--|:--|:--|:--|:--|:--|:--|
| $0.1$ | $0.531$ | $0.900$ | $0.800$ | $0.714$ | $0.702$ | $0.722$ |
| $0.2$ | $0.278$ | $0.800$ | $0.600$ | $0.531$ | $0.492$ | $0.469$ |
| $0.3$ | $0.119$ | $0.700$ | $0.400$ | $0.390$ | $0.312$ | $0.250$ |
| $0.4$ | $0.029$ | $0.600$ | $0.200$ | $0.278$ | $0.150$ | $0.081$ |

The next algorithm computes these numbers.

::: algorithm alg:cbd-curves (The curves of the bounds)
Input: $q \ge 2$ and $0 < \delta < \theta$. Output: the lower bound and the upper bounds for $\alpha_q(\delta)$.

1. Compute $h_q(x)$ from @def:chan-entropy, with the value 0 for the terms $0 \log_q 0$.
2. Return $1 - h_q(\delta)$ as the lower bound.
3. Return $1 - \delta$, $1 - h_q(\delta/2)$, $1 - \delta/\theta$, the right side of @eq:cbd-elias and, for $q = 2$, the right side of @eq:cbd-mrrw as upper bounds.
:::

::: lean alg:cbd-curves
:::

```go file=examples/D5/bounds/bounds.go region=curves
theta := 1 - 1/float64(q)
c := Curves{
    GV:        1 - Entropy(q, delta),
    Singleton: 1 - delta,
    Hamming:   1 - Entropy(q, delta/2),
    Plotkin:   1 - delta/theta,
    Elias:     1 - Entropy(q, theta-math.Sqrt(theta*(theta-delta))),
    MRRW:      math.NaN(),
}
if q == 2 {
    c.MRRW = Entropy(2, 0.5-math.Sqrt(delta*(1-delta)))
}
return c
```

## Asymptotically good codes

::: definition def:cbd-asymptotically-good (Asymptotically good family)
Let $C_1, C_2, \dots$ be codes over one fixed alphabet, whose lengths tend to infinity. They form an **asymptotically good family of codes** if there are numbers $R_0 > 0$ and $\delta_0 > 0$ such that every $C_i$ has rate at least $R_0$ and relative distance at least $\delta_0$.
:::

::: lean def:cbd-asymptotically-good
:::

Such codes send a fixed fraction of message symbols and correct a fixed fraction of errors at every length. By @thm:cbd-asymptotic they exist for every $q$. We can say more: most linear codes form such families.

::: proposition prop:cbd-random-good (Random linear codes are good) {lean="none: rests on prop:cbd-random-linear"}
Let $q$ be a prime power, $0 < \delta < \theta$ and $0 < \varepsilon < 1 - h_q(\delta)$. Let $n$ be so large that $k = \lfloor (1 - h_q(\delta) - \varepsilon) n \rfloor \ge 1$. Then a uniformly random $[n, k]_q$ code has relative distance at least $\delta$ with probability at least $1 - q^{-\varepsilon n}$.
:::

::: proof
Let $d_0 = \lceil \delta n \rceil$. The distance is an integer, so it is at least $\delta n$ exactly when it is at least $d_0$. Since $k \le n$, we have $(q^k - 1)/(q^n - 1) \le q^{k - n}$. By @prop:cbd-random-linear and @eq:cbd-ball-upper the probability of a smaller distance is at most
$$ q^{k - n} \, V_q(n, d_0 - 1) \le q^{k - n + h_q(\delta) n} \le q^{-\varepsilon n} . $$
:::

For large $n$ the rate $k/n$ is as near to $1 - h_q(\delta) - \varepsilon$ as we like, so these codes come close to the Gilbert-Varshamov curve. For $q = 2$, $\delta = 0.11$ and $\varepsilon = 0.05$ the rate is about $0.45$. For $n = 1000$ a random code misses the distance 110 with probability at most $2^{-50}$.

But a random code gives no fast decoder, and Chapter 2 showed that decoding a general linear code is hard. It is also hard to check that the code we drew has the promised distance.

## Large alphabets

For large $q$ the bounds come close together. Since $x \log_q (q - 1) \le x$ and the rest of $h_q(x)$ is $h(x)/\log_2 q$, we have
$$ 1 - \delta - \frac{1}{\log_2 q} \le 1 - h_q(\delta) \le \alpha_q(\delta) \le 1 - \delta . $$ {#eq:cbd-large-q}
So for every fixed $\delta$ the Singleton line is the limit of $\alpha_q(\delta)$ as $q \to \infty$ (@fig:cbd-qary). The distance to the line falls slowly. For $q = 256$ and $\delta = 1/2$ the lower bound is $0.375$ and the line is at $0.5$.

::: figure fig:cbd-qary {fig=d5-cbd-qary width=1}
The Gilbert-Varshamov curves $1 - h_q(\delta)$ for four alphabets, and the Singleton line. The curves rise to the line as $q$ grows.
:::

::: check chk:cbd-asymptotic
1. Do codes of length 1000 over $\mathbb{F}_2$ with $d = 200$ and rate $0.25$ exist? With rate $0.55$, for arbitrarily long codes with $\delta = 0.2$?
2. Are the repetition codes of length $1, 2, 3, \dots$ an asymptotically good family?
3. Why does the lower bound of @thm:cbd-asymptotic need $\delta < \theta$?
:::
