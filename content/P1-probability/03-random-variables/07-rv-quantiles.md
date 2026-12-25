---
title: Quantiles and simulation
---

A computer gives us numbers that behave like a uniform point in $(0, 1)$. In @ex:rv-exponential-from-uniform the map $u \mapsto -\ln u$ turned such a number into an exponential waiting time. Can we turn a uniform number into a random variable with any distribution function $F$ we like? If $F$ is continuous and strictly increasing, the answer is to apply the inverse function $F^{-1}$. A general $F$ can have jumps and flat parts, and then it has no inverse. This section builds a substitute that always works, and so proves the converse of @thm:cdf-properties.

## The quantile function

::: definition def:quantile-function (Quantile function)
Let $F$ be a distribution function. Its **quantile function** is the function $F^{-1} : (0, 1) \to \mathbb{R}$ with
$$ F^{-1}(u) = \inf \{ x \in \mathbb{R} : F(x) \ge u \} . $$
For a random variable $X$ we write $F_X^{-1}$. A number $m$ with $\mathbb{P}(X \le m) \ge \frac12$ and $\mathbb{P}(X \ge m) \ge \frac12$ is a **median** of $X$, and $F_X^{-1}(\frac12)$ is the smallest median.
:::

::: lean def:quantile-function
:::

The [[infimum]] is a real number. The set $\{x : F(x) \ge u\}$ is not empty, because $F(x) \to 1 > u$ as $x \to \infty$. It is bounded below, because $F(x) \to 0 < u$ as $x \to -\infty$. Here we use $0 < u < 1$, and this is why $u = 0$ and $u = 1$ are left out.

If $F$ is continuous and strictly increasing, then $F^{-1}(u)$ is the one point $x$ with $F(x) = u$, so the quantile function is the inverse function, and the notation agrees. For the waiting time with $F(t) = 1 - e^{-t}$ it is $F^{-1}(u) = -\ln(1 - u)$. @fig:rv-quantile shows the two other cases. A jump of $F$ becomes a flat part of $F^{-1}$, and a flat part of $F$ becomes a jump of $F^{-1}$.

::: figure fig:rv-quantile {fig=p1-quantile width=1.0}
A distribution function with a jump at 1 and a flat part on $[2, 3]$, and its quantile function. All $u$ in $(0.3, 0.6]$ have $F^{-1}(u) = 1$, the place of the jump. At $u = 0.8$ the quantile function jumps from 2 to 3, across the flat part. The quantile function is continuous from the left.
:::

The reason for the infimum, and for "$\ge u$" and not "$> u$", is the next result. It says that $F^{-1}$ and $F$ behave like inverse functions in inequalities, even where they are not inverse functions.

::: proposition prop:rv-quantile-switch (The switching rule)
Let $F$ be a distribution function, $u \in (0, 1)$ and $x \in \mathbb{R}$. Then
$$ F^{-1}(u) \le x \iff u \le F(x) . $$
:::

::: proof
Let $S_u = \{y : F(y) \ge u\}$, so that $F^{-1}(u) = \inf S_u$. Since $F$ is nondecreasing, $y \in S_u$ and $y' > y$ give $y' \in S_u$. So $S_u$ is an interval that goes to $\infty$.

The set $S_u$ contains its infimum $q = F^{-1}(u)$. Take $y_n \in S_u$ with $y_n \downarrow q$. Then $F(y_n) \ge u$ for each $n$, and $F(y_n) \to F(q)$ because $F$ is continuous from the right. So $F(q) \ge u$. This shows that $S_u = [q, \infty)$.

Now $u \le F(x)$ says that $x \in S_u$, and this is the same as $x \ge q$.
:::

::: lean prop:rv-quantile-switch
:::

Two facts that we use later follow at once. With $x = F^{-1}(u)$ the rule gives $F(F^{-1}(u)) \ge u$. And $F^{-1}$ is nondecreasing, since $u \le v$ gives $S_v \subseteq S_u$. @exr:rv-quantile-properties asks for more.

## Every distribution function comes from a random variable

::: theorem thm:quantile-transform (The quantile transform)
Let $F$ be a function with the properties in parts 1 to 3 of @thm:cdf-properties: nondecreasing, continuous from the right, with the limit 0 at $-\infty$ and 1 at $\infty$. Let $U$ be uniform on $(0, 1)$. Then $X = F^{-1}(U)$ is a random variable with the distribution function $F$.
:::

::: proof
Take the probability space $(0, 1)$ with the Borel sets and the uniform probability of @def:uniform-interval, and $U(\omega) = \omega$. The proof of @prop:rv-quantile-switch uses only the properties of $F$ in the hypothesis, so it applies here. It gives, for each $x$,
$$ \{X \le x\} = \{ \omega \in (0, 1) : F^{-1}(\omega) \le x \} = \{ \omega \in (0, 1) : \omega \le F(x) \} = (0, F(x)] \cap (0, 1) . $$
This is an interval, so an event, and by @prop:rv-halflines $X$ is a random variable. Its probability is the length $F(x)$ of the interval, so $F_X(x) = \mathbb{P}(X \le x) = F(x)$.
:::

::: lean thm:quantile-transform
:::

Together with @thm:cdf-properties, this answers the question of @sec:rv-distribution-functions. A function $F : \mathbb{R} \to \mathbb{R}$ is the distribution function of some random variable if and only if it is nondecreasing, continuous from the right, and goes from 0 to 1. So a distribution can be given by any such function, and we do not have to build a probability space each time. The proof built one from the uniform distribution of @thm:uniform-interval-exists.

The converse direction is also useful. If $F$ is continuous and $X$ has the distribution function $F$, then $F(X)$ is uniform on $(0, 1)$. @exr:rv-probability-integral asks for a proof, and for a counterexample when $F$ has a jump.

::: example ex:rv-quantile-traffic (A worked example: the traffic light)
The wait $W$ at the traffic light of @ex:rv-traffic-light has $F(w) = \frac{1 + w}{3}$ for $0 \le w < 2$, $F = 0$ for $w < 0$ and $F = 1$ for $w \ge 2$. Find the quantile function and the medians, and say how to simulate $W$.

For $0 < u \le \frac13$, already $F(0) = \frac13 \ge u$, while $F(x) = 0 < u$ for $x < 0$, so $F^{-1}(u) = 0$. For $\frac13 < u < 1$ we solve $\frac{1 + x}{3} = u$, which gives $F^{-1}(u) = 3u - 1$. So $F^{-1}(\frac12) = \frac12$, and $\frac12$ is the only median, because $F$ is strictly increasing near $\frac12$. To simulate $W$, draw $U$, then output 0 if $U \le \frac13$ and $3U - 1$ otherwise. This is what we would do without any theory: in a third of the cases the light is green and we do not wait, and in the other cases the wait is uniform on $[0, 2]$.
:::

A median need not be unique. For a fair die, each $m \in [3, 4]$ has $\mathbb{P}(X \le m) \ge \frac12$ and $\mathbb{P}(X \ge m) \ge \frac12$. The quantile function picks the smallest one, $F^{-1}(\frac12) = 3$, and many books use the midpoint $3.5$ instead.

## Simulation and the empirical distribution function

The quantile transform is the first method of simulation in Chapter 13. The program below draws $n$ waiting times with $F(x) = 1 - e^{-x}$ by $X_i = F^{-1}(U_i) = -\ln(1 - U_i)$.

```go file=examples/P1/ecdf/ecdf.go region=quantile
for i := range out {
    u := rng.Float64()
    for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
        u = rng.Float64()
    }
    out[i] = Finv(u)
}
```

How do we know that the points have the right distribution? Compare $F$ with the empirical distribution function of the sample $x_1, \ldots, x_n$,
$$ F_n(x) = \frac{1}{n} \cdot \#\{ i : x_i \le x \} , $$
the fraction of the points at most $x$. It is the distribution function of a point chosen uniformly from the sample, and it is a step function with a jump of $\frac1n$ at each point. @fig:rv-ecdf shows it for 20 points. The distance
$$ D_n = \sup_{x} \lvert F_n(x) - F(x) \rvert $$
measures how far the sample is from $F$. The [[supremum]] runs over all real $x$, but for a continuous $F$ it is reached next to a sample point. At the sorted point $x_{(i)}$, $F_n$ jumps from $\frac{i - 1}{n}$ to $\frac{i}{n}$, while $F$ does not move. So only these $2n$ numbers have to be checked. With the index $i$ from 0, as in Go, the code reads:

```go file=examples/P1/ecdf/ecdf.go region=distance
for i, x := range xs {
    fx := F(x)
    above := float64(i+1)/n - fx // F_n jumps up to (i+1)/n at x
    below := fx - float64(i)/n   // just left of x, F_n is i/n
    d = max(d, above, below)
}
```

::: figure fig:rv-ecdf {fig=p1-ecdf width=0.8}
The empirical distribution function $F_{20}$ of 20 waiting times made by the quantile transform, and the true $F(x) = 1 - e^{-x}$. The accent segment marks the largest gap $D_{20} \approx 0.17$.
:::

The tests of the package run the program with fixed seeds. They check the distance against a fine grid, and they check that about half of the points fall below the median $\ln 2$. For growing $n$ they gave:

| $n$ | $D_n$ | $\sqrt{n} \, D_n$ |
|---:|---:|---:|
| 10 | 0.2549 | 0.806 |
| 100 | 0.0665 | 0.665 |
| 1000 | 0.0216 | 0.683 |
| 10000 | 0.0052 | 0.518 |
| 100000 | 0.0033 | 1.033 |

The distance goes to 0, and it goes at about the speed $\frac{1}{\sqrt n}$: the last column does not grow or go to 0, and its values stay between 0.5 and 1.1. That the distance goes to 0 with probability 1 is a theorem, and $\sqrt{n} \, D_n$ has a known limit distribution. The tools for such results come in Chapters 10 and 11, and Chapter 13 uses $D_n$ to test a sampler. For now the table is a test of the program: had we used a wrong quantile function, $D_n$ would stop near a positive number.

::: pitfall pit:rv-quantile-inverse (Inverting a function that has no inverse)
To simulate the traffic light, one might try to solve $F(x) = u$ for $x$. For $u = 0.2$ there is no solution, because $F$ jumps over $0.2$ at 0. For a die and $u = \frac12$ there are many, all of $[3, 4)$. The quantile function with "$\inf$" and "$\ge$" fixes both problems at once. If you code it with "$>$" in place of "$\ge$", the flat parts move the answer to the right end, and the switching rule fails.
:::

::: check chk:rv-quantiles
1. Find the quantile function of the uniform distribution on $[a, b]$.
2. Let $X$ take the values 1, 2, 4 with the probabilities $\frac12, \frac13, \frac16$. Find $F_X^{-1}(u)$ for all $u \in (0, 1)$, and the medians of $X$.
3. A sample of size 4 is $0.1, 0.5, 0.6, 0.9$. Compute $D_4$ against the uniform distribution on $[0, 1]$.
:::
