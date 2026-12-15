---
title: Rejection sampling
---

The inverse transform needs the quantile function, and many laws do not have one in a usable form. The density of the $\operatorname{Beta}(2, 4)$ law is the polynomial $20 x (1 - x)^3$, but its distribution function is a polynomial of degree 5, and its inverse has no formula. Rejection sampling needs only the density, and a simpler law above it. The idea is old: John von Neumann described it in 1951, in the same paper as his middle-square generator [@vonneumann1951].

## The sampler

Let $f$ be the density that we want, the target, and $g$ a density that we can sample, the proposal. Assume that there is a constant $M$ with
$$ f(x) \le M g(x) \quad \text{for all } x . $$ {#eq:sim-envelope}
The function $M g$ is the envelope. Since $f$ and $g$ both integrate to 1, $M \ge 1$, with $M = 1$ only when $f = g$.

::: definition def:rejection-sampler (Rejection sampler)
Let $f$, $g$ and $M$ satisfy @eq:sim-envelope. The **rejection sampler** for $f$ with the proposal $g$ repeats these steps: draw $Y$ with the density $g$ and $V$ uniform on $[0, 1]$, independent of $Y$ and of all earlier draws. If $V M g(Y) \le f(Y)$, the sampler accepts and returns $X = Y$. Otherwise it rejects and starts again. Its cost $N$ is the number of rounds up to the first acceptance.
:::

The picture behind the method is the area under a graph. The point $(Y, V M g(Y))$ is uniform under the graph of $M g$: its first coordinate has the density $g$, and given the first coordinate, its height is uniform up to $M g(Y)$. The test keeps the points under the graph of $f$. These points are uniform under $f$, and the first coordinate of a uniform point under the graph of $f$ has the density $f$. @fig:rejection shows the points.

::: figure fig:rejection {fig=p1-rejection width=1}
Rejection sampling of $\operatorname{Beta}(2, 4)$, with $f(x) = 20 x (1 - x)^3$, from the uniform density $g = 1$ on $[0, 1]$ with $M = 2.109375$, the largest value of $f$. (a) 600 proposals $(Y, V M)$. The 279 points under $f$ are accepted (filled), the others are rejected (hollow). The expected number of acceptances is $600 / M \approx 284$. (b) The histogram of the accepted values of $10^4$ proposals, against $f$.
:::

## Correctness and cost

::: theorem thm:rejection-correct (Rejection sampling is correct)
Let $f$, $g$ and $M$ satisfy @eq:sim-envelope, and run the rejection sampler. Then:

1. Each round accepts with the probability $\frac1M$, and $N$ is geometric with the parameter $\frac1M$. So $\mathbb{E}[N] = M$.
2. The output $X$ has the density $f$.
3. $X$ and $N$ are independent.
:::

::: proof
Take one round with the draws $Y$ and $V$. Let $a(y) = f(y) / (M g(y))$ where $g(y) > 0$, and $a(y) = 0$ where $g(y) = 0$. By @eq:sim-envelope, $0 \le a(y) \le 1$, and $f(y) = 0$ where $g(y) = 0$. The round accepts when $V \le a(Y)$. By @thm:independence-product-density, the pair $(Y, V)$ has the joint density $g(y)$ for $y \in \mathbb{R}$ and $0 \le v \le 1$. So for each $x$,
$$ \mathbb{P}(Y \le x, \ V \le a(Y)) = \int_{-\infty}^{x} \int_0^{a(y)} g(y) \, dv \, dy = \int_{-\infty}^{x} g(y) a(y) \, dy = \frac1M \int_{-\infty}^{x} f(y) \, dy = \frac{F(x)}{M} , $$ {#eq:sim-accept-joint}
where $F$ is the distribution function of $f$. As $x \to \infty$, the probability of acceptance in one round is $\frac1M$.

The rounds use independent draws, so they are independent trials, each a success with the probability $\frac1M$. The cost $N$ is the number of the first success, a geometric variable with the parameter $\frac1M$ (@def:geometric), with the mean $M$ (@prop:dl-geometric-mean-variance). This is part 1.

For parts 2 and 3, the event $\{N = k, X \le x\}$ says that rounds $1$ to $k - 1$ reject and round $k$ accepts with $Y_k \le x$. By independence and @eq:sim-accept-joint,
$$ \mathbb{P}(N = k, \ X \le x) = \Big( 1 - \frac1M \Big)^{k-1} \frac{F(x)}{M} = \mathbb{P}(N = k) \, F(x) . $$
Sum over $k \ge 1$: $\mathbb{P}(X \le x) = F(x)$, which is part 2. Then the last display reads $\mathbb{P}(N = k, X \le x) = \mathbb{P}(N = k) \mathbb{P}(X \le x)$, and this is the independence of $N$ and $X$ (@thm:jd-independence-criterion).
:::

Part 3 has a use. The time that a rejection sampler takes says nothing about the value that it returns, so a slow round does not bias the sample.

::: algorithm alg:rejection (Rejection sampling)
Input: the target density $f$, a proposal density $g$ with a sampler, and $M$ with $f \le M g$. Output: one sample of $f$, and the number of rounds.

1. For $k = 1, 2, \dots$:
2. | Draw $Y$ from $g$ and $V$ uniform on $[0, 1)$.
3. | If $V M g(Y) \le f(Y)$, return $Y$ and $k$.
:::

The Go function `Reject` takes the two densities, the sampler of $g$ and $M$.

```go file=examples/P1/sampling/sampling.go region=reject
for tries := 1; ; tries++ {
    y := draw(rng)
    if rng.Float64()*M*g(y) <= f(y) {
        return y, tries
    }
}
```

The test is written as $V M g(Y) \le f(Y)$, with no division. So it also works where $g(Y)$ is small or 0.

## The best envelope

By part 1, the mean cost is $M$ rounds. So the best constant is the smallest one, $M = \sup_x f(x)/g(x)$, and a good proposal has a shape close to the shape of $f$.

::: example ex:sim-beta-rejection (A worked example: the Beta(2, 4) law)
Take $f(x) = 20 x (1 - x)^3$ on $[0, 1]$ and $g = 1$ on $[0, 1]$. Then $f'(x) = 20 (1 - x)^2 (1 - 4x)$, which is zero at $x = \frac14$, and the largest value is
$$ M = f\big(\tfrac14\big) = 20 \cdot \frac14 \cdot \frac{27}{64} = \frac{135}{64} = 2.109375 . $$
Each round accepts with the probability $\frac{64}{135} \approx 0.474$, and a sample needs $2.11$ rounds on average, with two uniform numbers in each round. The test of `examples/P1/sampling` draws $10^5$ samples. Their mean is $0.3335$ and their variance $0.03182$, against the true $\frac13$ and $\frac{2}{63} \approx 0.03175$ of @prop:cl-beta-moments. The samples used $2.1121$ rounds each on average.
:::

::: example ex:sim-normal-rejection (A worked example: normal samples from exponential ones)
The half-normal density $f(x) = \sqrt{2/\pi} \, e^{-x^2/2}$ on $x \ge 0$ is the law of $|Z|$ for a standard normal $Z$. Take the proposal $g(x) = e^{-x}$ on $x \ge 0$, which the inverse transform samples. The ratio
$$ \frac{f(x)}{g(x)} = \sqrt{\frac2\pi} \, e^{x - x^2/2} = \sqrt{\frac2\pi} \, e^{\frac12} \, e^{-(x - 1)^2/2} $$
is largest at $x = 1$, so $M = \sqrt{2e/\pi} \approx 1.3155$. The test is $V \le e^{-(Y - 1)^2/2}$. Then a random sign, $+$ or $-$ with the probability $\frac12$ each, turns $|Z|$ into $Z$. The acceptance rate is $1/M \approx 0.760$. The test of the package finds $0.7590$ in $10^5$ samples, and the samples pass the test of @sec:sim-testing against $\Phi$.
:::

Rejection also works when $f$ is known only up to a constant. Let $\tilde f = c f$ with an unknown $c > 0$, and let $\tilde f \le \tilde M g$. The test $V \tilde M g(Y) \le \tilde f(Y)$ is the test of @def:rejection-sampler with $M = \tilde M / c$, so the sampler is correct. Only the cost $\tilde M / c$ is unknown, and a run measures it. Bayesian statistics meets such densities all the time: the density of a parameter given the data is a known function divided by an integral that is hard to compute. @sec:sim-metropolis treats them with Markov chains.

## Uniform points and the cost of dimension

To draw a uniform point in a region $A$ inside a box $B$, draw uniform points in $B$ until one lies in $A$. This is rejection with $f$ and $g$ the uniform densities of $A$ and $B$, and $M = \operatorname{vol}(B) / \operatorname{vol}(A)$. For the unit disk in the square $[-1, 1]^2$, the acceptance rate is $\frac{\pi}{4} \approx 0.785$.

In high dimension the same idea fails. The unit ball of $\mathbb{R}^d$ has the volume $\pi^{d/2} / \Gamma(\frac d2 + 1)$ and the cube $[-1, 1]^d$ has the volume $2^d$. For $d = 10$ the acceptance rate is $\frac{\pi^5 / 120}{1024} \approx 0.0025$, and for $d = 20$ it is about $2.5 \cdot 10^{-8}$. Most of the volume of a cube in high dimension lies in its corners, far from the ball. A good proposal has to follow the target closely, and in high dimension this is hard. The Metropolis algorithm of @sec:sim-metropolis is the usual way out.

::: pitfall pit:sim-wrong-envelope (An envelope that is too low)
If $f(x) > M g(x)$ at some points, the sampler still runs and still returns numbers, but their law is wrong. At such points the acceptance probability is capped at 1, and the output has the density proportional to $\min(f, M g)$. No error message warns of it. Check @eq:sim-envelope by a proof, or at least by a computation of $\sup f / g$ on a fine grid, and test the output as in @sec:sim-testing.
:::

::: check chk:sim-rejection
1. A rejection sampler accepts 4 of 10 proposals on average. What is $M$, and what is the probability that a sample needs more than 3 rounds?
2. Find the best $M$ for $f(x) = 6x(1 - x)$ on $[0, 1]$ with the uniform proposal.
3. Why can the sampler not use $V \le f(Y)$ with $V$ uniform on $[0, 1]$ when $f$ takes values above 1?
:::
