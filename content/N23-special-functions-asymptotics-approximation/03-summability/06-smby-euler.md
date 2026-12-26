---
title: Euler's method as an accelerator
---

## Means with binomial weights

::: definition def:smby-euler (Euler's means) {lean="none: Mathlib has no Euler summation"}
Let $q > 0$ be a real number. The $(E, q)$ means of the series $\sum a_n$ with the partial sums $s_n$ are
$$ t_n = \frac{1}{(1 + q)^n} \sum_{k=0}^{n} \binom nk q^{n-k} s_k . $$ {#eq:smby-euler-means}
If $t_n \to s$, the series is *summable $(E, q)$*, and $s$ is its **Euler sum**.
:::

The name has a second use that has nothing to do with this one: number theory calls series such as $\sum_n \frac{1}{n^2} (1 + \frac12 + \dots + \frac1n)$ Euler sums.

The means are regular for each $q > 0$. The weights are $\ge 0$, and their sum is $(1 + q)^{-n} (1 + q)^n = 1$. In column $k$ the weight is at most $n^k q^{-k} \big( \frac{q}{1 + q} \big)^n$, and this tends to 0. So @thm:smby-silverman-toeplitz applies. The weights are those of the binomial distribution with $n$ trials and the probability $\frac{1}{1 + q}$. Most of the weight is near $k = \frac{n}{1 + q}$, so a large $q$ looks at early partial sums.

::: proposition prop:smby-euler-geometric (Euler's means of the geometric series) {lean="none: Mathlib has no Euler summation"}
Let $q > 0$. The series $\sum_{n \ge 0} z^n$ is summable $(E, q)$ exactly if $|z + q| < 1 + q$, and then its sum is $\frac{1}{1 - z}$.
:::

::: proof
Let $z \ne 1$. Then $s_k = \frac{1 - z^{k+1}}{1 - z}$, and the binomial theorem gives
$$ t_n = \frac{1}{1 - z} \Big( 1 - z \Big( \frac{z + q}{1 + q} \Big)^n \Big) . $$ {#eq:smby-euler-geometric}
Let $r = \frac{z + q}{1 + q}$. If $|r| < 1$, then $t_n \to \frac{1}{1 - z}$. If $|r| \ge 1$, then $z \ne 0$, and $r \ne 1$ because $z \ne 1$. So $r^n$ has no limit, and $t_n$ has none.

The point $z = 1$ is on the border of the disc $|z + q| < 1 + q$. There $s_k = k + 1$ and $t_n = 1 + \frac{n}{1 + q} \to \infty$.
:::

The disc has the center $-q$, and its border goes through 1. For $q \to 0$ it is the unit disc, and for growing $q$ the discs grow. We have $|z + q| < 1 + q$ exactly if $|z|^2 - 1 < 2q \, (1 - \operatorname{Re} z)$. So each $z$ with $\operatorname{Re} z < 1$ lies in the disc for all large $q$, and the union of the discs is Borel's half-plane. In fact each series that is summable $(E, q)$ is Borel summable to the same sum (@exr:smby-euler-borel).

For $z = -2$ and $q = 1$ we have $r = -\frac12$, and the means $t_n = \frac13 + \frac23 (-\frac12)^n$ are $1, 0, \frac12, \frac14, \dots$ For $q = 2$ we have $r = 0$, and all means with $n \ge 1$ are exactly $\frac13$.

## From partial sums to terms

Euler did not form means of partial sums. He changed the terms of a series into new terms. Let $\sum c_n$ be a series, and let
$$ b_n = \frac{1}{(1 + q)^{n+1}} \sum_{k=0}^{n} \binom nk q^{n-k} c_k , \qquad n \ge 0 . $$ {#eq:smby-euler-transform}
The series $\sum b_n$ is the *Euler transform* of $\sum c_n$ with the parameter $q$. What are its partial sums? Move the partial sums by one place: let $u_0 = 0$ and $u_k = c_0 + \dots + c_{k-1}$ for $k \ge 1$, and let
$$ T_n = \frac{1}{(1 + q)^n} \sum_{k=0}^{n} \binom nk q^{n-k} u_k . $$
Pascal's rule $\binom{n+1}{k} = \binom nk + \binom{n}{k-1}$ gives
$$ T_{n+1} = \frac{1}{(1 + q)^{n+1}} \sum_{k=0}^{n} \binom nk q^{n-k} \big( q \, u_k + u_{k+1} \big) . $$
We subtract $T_n = \frac{1}{(1 + q)^{n+1}} \sum_k \binom nk q^{n-k} (1 + q) u_k$ and use $u_{k+1} - u_k = c_k$. The result is $T_{n+1} - T_n = b_n$. Since $T_0 = 0$,
$$ b_0 + b_1 + \dots + b_{n-1} = T_n . $$ {#eq:smby-euler-partial}
So the partial sums of the transform are the $(E, q)$ means of the partial sums with a zero in front.

The zero changes nothing in the limit. The $(E, q)$ means $t_n$ of $c_0, c_0 + c_1, \dots$ are $(1 + q)^{-n} \sum_k \binom nk q^{n-k} u_{k+1}$. By the formula for $T_{n+1}$ this is
$$ t_n = (1 + q) \, T_{n+1} - q \, T_n . $$
If $T_n \to s$, then $t_n \to s$. Conversely, $T_{n+1} = \frac{q}{1 + q} T_n + \frac{1}{1 + q} t_n$. So $T_n$ is a sum of $t_j$ with the weights $\frac{1}{1 + q} \big( \frac{q}{1 + q} \big)^{n-1-j}$, $0 \le j \le n - 1$. This matrix is regular, and $t_n \to s$ gives $T_n \to s$.

## An error bound for alternating series

Now let $q = 1$ and $c_k = (-1)^k a_k$. The transform has the terms $b_m = 2^{-m-1} \delta_m$ with the differences
$$ \delta_m = \sum_{k=0}^{m} (-1)^k \binom mk a_k . $$ {#eq:smby-differences}
So $\delta_0 = a_0$, $\delta_1 = a_0 - a_1$ and $\delta_2 = a_0 - 2 a_1 + a_2$. For a slowly decreasing sequence such as $a_k = \frac{1}{k + 1}$ these numbers are small, and the factors $2^{-m-1}$ make the terms smaller still. The next theorem turns this into a bound. It is for sequences of the form $a_k = \int_0^1 x^k w(x) \, dx$ with $w \ge 0$. For $\frac{1}{k + 1}$ we take $w = 1$, and for $\frac{1}{2k + 1}$ we take $w(x) = \frac{1}{2 \sqrt x}$.

::: theorem thm:smby-euler-acceleration (The Euler transform of an alternating series) {lean="none: Mathlib has no Euler transform of a series"}
Let $w \ge 0$ be integrable on $(0, 1)$, and let $a_k = \int_0^1 x^k w(x) \, dx$ for $k \ge 0$. Then $\sum (-1)^k a_k$ converges. With its sum $s$ and $E_n = \sum_{m=0}^{n-1} 2^{-m-1} \delta_m$,
$$ 0 \le s - E_n \le \frac{a_0}{2^n} , \qquad n \ge 0 . $$ {#eq:smby-euler-bound}
The number $E_n$ uses only $a_0, \dots, a_{n-1}$.
:::

::: proof
For $0 \le x \le 1$ we have $\sum_{k < n} (-1)^k x^k = \frac{1 - (-x)^n}{1 + x}$. We multiply with $w$ and integrate:
$$ \Big| \sum_{k=0}^{n-1} (-1)^k a_k - \int_0^1 \frac{w(x)}{1 + x} \, dx \Big| \le \int_0^1 x^n w(x) \, dx = a_n . $$
On $(0, 1)$ the functions $x^n w(x)$ tend to 0, and they are at most $w$. So $a_n \to 0$ by dominated convergence (@thm:mct-dominated). The series converges, and $s = \int_0^1 \frac{w(x)}{1 + x} \, dx$.

By the binomial theorem $\delta_m = \int_0^1 (1 - x)^m w(x) \, dx$. We add the finite geometric series with the ratio $\frac{1 - x}{2}$. Since $1 - \frac{1 - x}{2} = \frac{1 + x}{2}$,
$$ E_n = \int_0^1 w(x) \sum_{m=0}^{n-1} \frac{(1 - x)^m}{2^{m+1}} \, dx = \int_0^1 \frac{w(x)}{1 + x} \Big( 1 - \Big( \frac{1 - x}{2} \Big)^n \Big) \, dx . $$
Therefore
$$ s - E_n = \int_0^1 \frac{w(x)}{1 + x} \Big( \frac{1 - x}{2} \Big)^n \, dx . $$ {#eq:smby-euler-error}
For $0 < x < 1$ the factor of $w(x)$ lies between 0 and $2^{-n}$. This gives @eq:smby-euler-bound.
:::

::: example ex:smby-ln2 (The numbers ln 2 and π/4 from eleven terms)
Take $a_k = \frac{1}{k + 1}$ and $s = \ln 2 = 0.6931471806$. The table compares the partial sum of $n$ terms with $E_n$. All errors are $s$ minus the approximation, as in Chapter 2.

| $n$ | Error of the partial sum | Error of $E_n$ | Bound $2^{-n}$ |
| --- | --- | --- | --- |
| 1 | $-0.307$ | $0.193$ | $0.5$ |
| 2 | $0.193$ | $0.0681$ | $0.25$ |
| 5 | $-0.0902$ | $4.61 \cdot 10^{-3}$ | $3.1 \cdot 10^{-2}$ |
| 8 | $0.0586$ | $3.97 \cdot 10^{-4}$ | $3.9 \cdot 10^{-3}$ |
| 11 | $-0.0434$ | $3.79 \cdot 10^{-5}$ | $4.9 \cdot 10^{-4}$ |
| 20 | $0.0244$ | $4.35 \cdot 10^{-8}$ | $9.5 \cdot 10^{-7}$ |

The partial sum of eleven terms is $0.7365$. The same eleven numbers give $E_{11} = 0.6931092$. For $\frac\pi4 = 1 - \frac13 + \frac15 - \cdots$ the partial sum of eleven terms has the error $-0.0227$, and the error of $E_{11}$ is $1.22 \cdot 10^{-4}$. @fig:smby-euler shows the errors for $\ln 2$ up to 25 terms.
:::

::: figure fig:smby-euler {fig=n23-smby-euler width=0.85}
The errors for $\ln 2 = 1 - \frac12 + \frac13 - \cdots$ on a logarithmic scale, against the number $n$ of terms, $1 \le n \le 25$. Circles: the partial sums. Dots: the Euler transform $E_n$. The dashed line is the bound $2^{-n}$.
:::

A program does not need the binomial coefficients. The numbers $T_n$ come from the partial sums by repeated means of neighbors: put $u_0 = 0, u_1, \dots, u_n$ in a row, and replace the row by the $n$ means $\frac{u_k + u_{k+1}}{2}$. After $n$ rounds one number is left, and it is $T_n = E_n$.

```go file=examples/N23/summability/euler.go region=euler
u := make([]float64, len(c)+1) // the partial sums, u[0] = 0
for k, x := range c {
    u[k+1] = u[k] + x
}
for n := len(c); n > 0; n-- {
    for k := 0; k < n; k++ {
        u[k] = (u[k] + u[k+1]) / 2
    }
}
return u[0]
```

::: pitfall pit:smby-euler-slow (The transform can slow a series down)
The gain comes from the alternating signs. For $c_k = z^k$ the terms of the transform are $b_n = \frac{1}{1 + q} \big( \frac{z + q}{1 + q} \big)^n$. Take $q = 1$. For $z = -1$ the ratio is 0, and one term is enough. For $z = \frac12$ the ratio is $\frac34$, so the transform of $1 + \frac12 + \frac14 + \cdots$ converges more slowly than the series itself.
:::

::: check chk:smby-euler
1. Compute $E_1, E_2, E_3$ for $\ln 2$ from the partial sums $0, 1, \frac12, \frac56$ by means of neighbors.
2. For which $z$ on the real line is $\sum z^n$ summable $(E, 1)$? Is $\sum (-4)^n$ summable $(E, 1)$, $(E, 2)$?
3. Use the Euler transform with $q = \frac12$ in @thm:smby-euler-acceleration. Show that the factor $\frac{1 - x}{2}$ in @eq:smby-euler-error becomes $\frac{1 - 2x}{3}$, and give the new bound.
:::
