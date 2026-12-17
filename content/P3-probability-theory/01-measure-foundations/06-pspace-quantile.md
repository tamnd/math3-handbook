---
title: Making random variables
---

A program that simulates a law needs a recipe that turns uniform numbers into values of that law. P1 gave one recipe, the quantile transform. This section runs it on a table, on a formula and on the mixed law of Section 1.5. Then it shows that one uniform number is enough to make a whole independent sequence.

::: example ex:pspace-heads-table (Heads in three tosses from a table)
The number of heads in three tosses has the values $0, 1, 2, 3$ with the probabilities $1/8, 3/8, 3/8, 1/8$. The cumulative sums are $1/8, 1/2, 7/8, 1$. To draw a value, take $u$ uniform in $(0, 1)$ and output the first value whose cumulative sum reaches $u$. So $u = 0.3$ gives $1$, and $u = 0.9$ gives $3$. With $n = 100000$ draws and seed $2$, the sample has the mean $1.4947$ (exact $1.5$), the variance $0.7506$ (exact $0.75$), and the fraction $0.4968$ of values at least $2$ (exact $0.5$).
:::

## The quantile transform

Recall from P1 (@def:quantile-function) that the quantile function of a distribution function $F$ is
$$ F^{-1}(u) = \inf \{ x \in \mathbb{R} : F(x) \ge u \}, \qquad 0 < u < 1 . $$ {#eq:pspace-quantile}
It satisfies the switching rule $F^{-1}(u) \le x$ exactly when $u \le F(x)$ (P1, @prop:rv-quantile-switch). @fig:pspace-quantile shows $F^{-1}$ as the graph of $F$ turned over the diagonal. A jump of $F$ becomes a flat part of $F^{-1}$, and a flat part of $F$ becomes a jump of $F^{-1}$.

::: figure fig:pspace-quantile {fig=p3-pspace-quantile width=1.0 panels=2}
The quantile transform of the mixed law of Section 1.5. (a) Four levels $u$ go across to the graph of $F$ and down to $F^{-1}(u)$: $0.1 \mapsto 0.5$, $0.35 \mapsto 1$, $0.75 \mapsto 2 + 1/12$ and $0.95 \mapsto 2 + 11/12$. The level $0.35$ is inside the jump at $1$, so it goes to the atom. (b) The graph of $F^{-1}$: a flat part at height $1$ for $u$ in $(0.2, 0.5]$, and a staircase of jumps for $u > 0.7$.
:::

::: proposition prop:pspace-quantile-sample (Random variables with given laws)
1. Let $F$ be a distribution function and $U$ a uniform variable on $(0, 1)$. Then $F^{-1}(U)$ is a random variable with the distribution function $F$.
2. Let $\mu_1, \mu_2, \ldots$ be laws on $\mathbb{R}$. On the space $[0, 1)$ with the Borel sets and Lebesgue measure, there are independent random variables $X_1, X_2, \ldots$ such that $X_n$ has the law $\mu_n$ for each $n$.
:::

The first part is P1, @thm:quantile-transform, and N6 proves it again as @prop:omeas-quantile. Its proof is one line. The function $F^{-1}$ is nondecreasing, so it is Borel. By the switching rule, $\mathbb{P}(F^{-1}(U) \le x) = \mathbb{P}(U \le F(x)) = F(x)$. The second part needs a new idea, and we prove it after the algorithm.

::: algorithm alg:pspace-quantile (Sample a law by the quantile transform)
1. Draw $u$ uniform in $(0, 1)$. If the generator gives $u = 0$, draw again.
2. If the law is a table of values $x_1 < \cdots < x_m$ with the cumulative sums $c_1 \le \cdots \le c_m = 1$, output $x_i$ for the least $i$ with $c_i \ge u$.
3. If the law is given by a formula for $F$, take $a < b$ with $F(a) < u \le F(b)$. While $b - a$ is more than the tolerance, let $c$ be the midpoint of $[a, b]$. If $F(c) \ge u$, put $b = c$, else put $a = c$.
4. Output $b$.
:::

Step 3 keeps $F(a) < u \le F(b)$. By the switching rule, this says $a < F^{-1}(u) \le b$. So the output of step 4 is within the tolerance of $F^{-1}(u)$, even at jumps and flat parts of $F$. Here are the three steps in Go: the table search, the bisection and the draw.

```go file=examples/P3/laws/laws.go region=table
i := sort.Search(len(d.cum), func(i int) bool { return d.cum[i] >= u })
if i == len(d.cum) { // u above the last sum by rounding
    i--
}
return d.vals[i]
```

```go file=examples/P3/laws/laws.go region=bisect
for hi-lo > tol {
    mid := lo + (hi-lo)/2
    if F(mid) >= u {
        hi = mid
    } else {
        lo = mid
    }
}
return hi
```

```go file=examples/P3/laws/laws.go region=quantile
u := rng.Float64()
for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
    u = rng.Float64()
}
return q(u)
```

For the exponential law, $F(x) = 1 - e^{-x}$ for $x \ge 0$. The bisection on $[-1, 50]$ with the tolerance $10^{-12}$ agrees with the formula $F^{-1}(u) = -\log(1 - u)$ to $10^{-11}$, at $u = 0.01, 0.02, \ldots, 0.99$. With $n = 100000$ draws and seed $3$, the sample mean is $1.0036$ (exact $1$), and the fraction of values above $2$ is $0.1365$ (exact $e^{-2} = 0.1353$). The mixed law of @ex:pspace-mixed-simulation was drawn in the same way, with the tolerance $10^{-10}$. Its distribution function was computed with @alg:pspace-cantor.

## One uniform number is enough

Write a uniform $U$ in base $2$, as $U = 0.d_1 d_2 d_3 \ldots$. By @prop:pspace-three-models, its digits are independent fair coin tosses. Deal them out like cards to two players: $V$ gets the digits $d_1, d_3, d_5, \ldots$ and $W$ gets $d_2, d_4, d_6, \ldots$. For $U = 11/16 = 0.1011$ in base $2$, the player $V$ gets $0.11 = 3/4$, and $W$ gets $0.01 = 1/4$. Here is the deal in Go, for $m$ players with $k$ digits each.

```go file=examples/P3/laws/laws.go region=split
out := make([]float64, m)
w := make([]float64, m)
for j := range w {
    w[j] = 0.5
}
for i := range m * k {
    x *= 2
    d := math.Floor(x)
    x -= d
    j := i % m
    out[j] += d * w[j]
    w[j] /= 2
}
return out
```

::: example ex:pspace-split (Two uniforms from one)
With $m = 2$, $k = 26$, $n = 100000$ draws and seed $6$, the means of $V$ and $W$ are $0.5002$ and $0.4999$. The fraction of draws with $V \le 1/2$ and $W \le 1/2$ is $0.2489$, against $1/4$ for independent uniforms. The sample correlation of $V$ and $W$ is $0.0003$. The two halves of the digits behave like two independent uniform variables.
:::

::: proof (Proof of part 2 of @prop:pspace-quantile-sample)
Let $U(\omega) = \omega$ on $[0, 1)$, with the binary digits $d_1, d_2, \ldots$. Each $k \ge 1$ has exactly one form $k = 2^{n-1}(2j - 1)$ with $n, j \ge 1$. Deal the digit $d_k$ to the player $n$ as its $j$-th digit, and put
$$ U_n = \sum_{j=1}^{\infty} d_{2^{n-1}(2j - 1)} \, 2^{-j} . $$ {#eq:pspace-deal}
Each $U_n$ is a limit of finite sums of digits, so it is a random variable.

Fix $n$ and $\ell$. Take dyadic intervals $I_1, \ldots, I_n$ of length $2^{-\ell}$ in $[0, 1)$. The event $\{ U_1 \in I_1, \ldots, U_n \in I_n \}$ fixes $\ell$ digits of each of the first $n$ players. These are $n \ell$ different digits, so the event has the probability $2^{-n \ell} = \lambda(I_1) \cdots \lambda(I_n)$. The boxes $I_1 \times \cdots \times I_n$ with the empty set form a π-system that generates the Borel sets of $[0, 1)^n$. So the law of $(U_1, \ldots, U_n)$ is the product of $n$ uniform laws, by @thm:pspace-law-unique. This says that $U_1, \ldots, U_n$ are independent and uniform. As $n$ is arbitrary, the whole sequence is independent (N6, @prop:fub-independent-sequences).

Now let $F_n$ be the distribution function of $\mu_n$, and put $X_n = F_n^{-1}(U_n)$. By part 1, $X_n$ has the law $\mu_n$. The $X_n$ are functions of the independent $U_n$, each of one $U_n$, so they are independent (P1, @prop:jd-functions-independent).
:::

So the space $[0, 1)$ with Lebesgue measure carries every sequence of independent laws that we need until Chapter 13, where Brownian motion needs a whole continuum of variables. A program does the same with a stream of random bits. In both cases, the space is a tool, and the theorems are about the laws.

::: pitfall pit:pspace-split-precision (A float has only finitely many digits)
A generator returns a float with $53$ random binary digits. Split among $m$ players, each one gets $\lfloor 53/m \rfloor$ or $\lceil 53/m \rceil$ digits, so its values are multiples of about $2^{-53/m}$. For $m = 2$ this is $2^{-26} \approx 1.5 \times 10^{-8}$, which is fine. For $m = 20$, thirteen players get $3$ digits and seven get $2$ digits, so the "uniform" variables take only eight or four values. A program that needs many independent variables draws a new number for each one. The deal of @eq:pspace-deal is a proof, not a method for a computer.
:::

::: check chk:pspace-quantile
1. Use the table of @ex:pspace-heads-table to find the value drawn for $u = 0.5$ and for $u = 0.51$.
2. Let $F(x) = x^2$ on $[0, 1]$. Find $F^{-1}(u)$, and a formula that turns a uniform $U$ into a variable with the distribution function $F$.
3. In the deal to two players, which digits of $U$ does $W$ get? Find $V$ and $W$ for $U = 0.375$.
:::
