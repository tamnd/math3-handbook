---
title: Computing
---

Is the normal law good enough for the data in hand? For one parameter we can check it.

::: algorithm alg:brvm-distance (Distance of a posterior law from a normal law)
Input: the function $f = \ell_n + \ln \pi$ up to a constant, an interval $[a, b]$ that contains nearly all posterior mass, a normal law with the density $q$, and a number $m$ of cells. Output: an approximation of the distance $d_{TV}$.

1. Compute $f_i = f(x_i)$ at the middle points $x_1, \ldots, x_m$ of $m$ equal cells of the length $s$, and let $f^*$ be the largest $f_i$.
2. Let $w_i = e^{f_i - f^*}$ and $W = \sum_i w_i$.
3. Return $\frac12 ( \sum_i \lvert \frac{w_i}{W} - s \, q(x_i) \rvert + \text{normal mass outside } [a, b] )$.
:::

The table of Section 11.1 comes from this method with $m = 200{,}000$. Step 2 subtracts $f^*$, because for $n = 10{,}000$ tosses the likelihood is below $10^{-2600}$, and the machine takes it for $0$.

## A random walk

In many dimensions a grid is too large. The method of Metropolis [@metropolis1953] makes a random walk that needs only differences of $f$. From the point $x$ it proposes $y = x + c Z$ with $Z \sim N(0, \Sigma)$. It goes to $y$ with the chance $\min(1, e^{f(y) - f(x)})$, and otherwise it stays at $x$. The posterior law is stationary for this walk: if $x$ has it, then the next point has it too. By @eq:brvm-main the matrix $\Sigma = (n \hat I_n)^{-1}$ has the right shape for the steps.

```go file=examples/P7/posterior/posterior.go region=metropolis
next := logDensity(y)
if math.Log(rng.Float64()) < next-now {
    x, now = y, next
    moves++
}
points = append(points, x) // a refused step repeats the old point
```

::: example ex:brvm-two-coins (Two coins)
One coin shows $12$ heads in $20$ tosses, a second one $5$ in $20$. Let $a$ be $\ln \frac{\theta}{1 - \theta}$ for the second coin, and let $a + b$ be this number for the first one. The priors of $a$ and $b$ are independent $N(0, 4)$ laws. The maximum likelihood estimate of $b$ is $1.504$ with the standard error $0.689$. A fine grid gives the posterior mean $1.350$ and the standard deviation $0.645$. We make $100{,}000$ steps after $1000$ steps that we drop.

| $c$ | share of steps accepted | mean of $b$ | standard error |
| --- | --- | --- | --- |
| $0.1$ | $0.947$ | $1.393$ | $0.042$ |
| $1.7$ | $0.337$ | $1.341$ | $0.006$ |
| $10$ | $0.019$ | $1.332$ | $0.018$ |

The points of the walk depend on each other, so the standard error comes from the means of $50$ long blocks. For $c = 1.7$ the formula for independent values would give $0.002$, and that is too small. The posterior chance of $b > 0$ is $0.984$ on the grid and $0.982$ by this walk. The normal law without a prior gives $0.985$.
:::

## The coverage for small samples

For a coin the coverage of an interval is a finite sum over the number of heads. The table has it for the interval between the posterior quantiles $0.025$ and $0.975$ of Ann and of Carl, and for the interval of Bob.

| $\theta_0$ | Ann, $n = 20$ | Bob, $n = 20$ | Ann, $n = 100$ | Bob, $n = 100$ | Carl, $n = 100$ | Carl, $n = 1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0.05$ | $0.925$ | $0.639$ | $0.966$ | $0.878$ | $0.000$ | $0.261$ |
| $0.1$ | $0.957$ | $0.876$ | $0.936$ | $0.932$ | $0.000$ | $0.609$ |
| $0.3$ | $0.975$ | $0.947$ | $0.950$ | $0.950$ | $0.296$ | $0.870$ |
| $0.5$ | $0.959$ | $0.959$ | $0.943$ | $0.943$ | $0.758$ | $0.924$ |

All these numbers go to $0.95$ as $n \to \infty$. Near $0$ the interval of Bob is poor, since it has the length $0$ if there are no heads. For Carl even $1000$ tosses are not enough.

::: check chk:brvm-computing
1. Why does the program for the walk need no evidence $\int L_n \, d\pi$?
2. For $\theta_0 = 0.05$ and $n = 20$, how does the chance of no heads bound the coverage of Bob?
:::
