---
title: Feigenbaum scaling
---

The gaps between the parameters $\mu_n$ of the cascade shrink by a factor close to $4.67$ at each step. In 1975 Feigenbaum found the same factor in other families of maps with one maximum, such as $\mu \sin(\pi x)$, and he explained it [@feigenbaum1978]. This section computes the factor to many digits and states what is known about it.

## Superstable cycles

The parameters $\mu_n$ are hard to compute, since at $\mu_n$ a cycle has multiplier $-1$ and orbits approach it slowly (@pit:logi-near-flip). There is a better sequence. A cycle $\{ q_0, \ldots, q_{m-1} \}$ of $f_\mu$ is a **superstable cycle** if its multiplier $f_\mu'(q_0) \cdots f_\mu'(q_{m-1})$ is $0$.

::: proposition prop:logi-superstable (Superstable cycles)
Let $1 < \mu \le 4$.

1. A cycle of $f_\mu$ is superstable if and only if it contains $\frac12$. It attracts, and it is the only attracting cycle of $f_\mu$.
2. For each $m \ge 1$, the number $f_\mu^m(\frac12) - \frac12$ is a polynomial in $\mu$ of degree $2^m - 1$. So there are at most $2^m - 1$ parameters $\mu$ at which $\frac12$ lies on a cycle whose period divides $m$.
:::

::: proof
The product $f_\mu'(q_0) \cdots f_\mu'(q_{m-1})$ vanishes if and only if some $f_\mu'(q_j) = \mu (1 - 2 q_j)$ vanishes, that is, $q_j = \frac12$. A multiplier of $0$ lies in $(-1, 1)$, so the cycle attracts by @prop:orb-cycle-derivative, and @cor:logi-one-cycle shows that no other cycle attracts.

For part 2, let $x_0 = \frac12$ and $x_{k+1} = \mu x_k (1 - x_k)$. Then $x_1 = \frac{\mu}{4}$ has degree $1$ in $\mu$. If $x_k$ has degree $d_k$ and leading coefficient $c_k$, then $\mu x_k - \mu x_k^2$ has degree $2 d_k + 1$ and leading coefficient $-c_k^2 \ne 0$. So $d_{k+1} = 2 d_k + 1$ and $d_m = 2^m - 1$. A nonzero polynomial of degree $2^m - 1$ has at most $2^m - 1$ roots.
:::

Along the cascade, the cycle of period $2^n$ is born at $\mu_n$ with multiplier $1$, the square of the multiplier $-1$ of the cycle it comes from. It dies at $\mu_{n+1}$ with multiplier $-1$. In between, the multiplier passes through $0$, and there the cycle contains $\frac12$. We write $s_n$ for this parameter. So $s_0 = 2$, where $p_2 = \frac12$, and @exr:logi-superstable-two shows that $s_1 = 1 + \sqrt5$. For $n \ge 1$ the parameters interlace with the cascade, $\mu_n < s_n < \mu_{n+1}$, and they have the same limit $\mu_\infty$.

## Computing the superstable parameters

The parameter $s_n$ is a root of $G(\mu) = f_\mu^m(\frac12) - \frac12$ with $m = 2^n$. Newton's method finds it fast, provided that it starts close. The derivative of $G$ comes from the chain rule along the orbit: if $x_k = f_\mu^k(\frac12)$ and $x_k'$ is its derivative in $\mu$, then
$$ x_{k+1} = \mu x_k (1 - x_k) , \qquad x_{k+1}' = x_k (1 - x_k) + \mu (1 - 2 x_k) \, x_k' , $$ {#eq:logi-parameter-derivative}
with $x_0 = \frac12$ and $x_0' = 0$. For the start we use the shrinking of the gaps itself. If the next ratio of gaps is close to the last one, $\delta_{n-2}$, the next gap should be about $(s_{n-1} - s_{n-2})/\delta_{n-2}$.

::: algorithm alg:logi-superstable (Superstable parameters)
1. input: a number $k \ge 1$
2. $s_0 \leftarrow 2$; $s_1 \leftarrow 1 + \sqrt5$; $\delta \leftarrow 4$
3. for $n = 2, \ldots, k$:
4. $\quad m \leftarrow 2^n$; $\mu \leftarrow s_{n-1} + (s_{n-1} - s_{n-2})/\delta$
5. $\quad$ repeat: compute $x_m$ and $x_m'$ by @eq:logi-parameter-derivative; $\mu \leftarrow \mu - (x_m - \frac12)/x_m'$; until the step is below $10^{-15} \mu$
6. $\quad s_n \leftarrow \mu$; $\delta \leftarrow (s_{n-1} - s_{n-2})/(s_n - s_{n-1})$
7. return $s_0, \ldots, s_k$
:::

The start matters. The polynomial $G$ has degree $2^m - 1$, and beyond $\mu_\infty$ it oscillates fast, with roots at the superstable parameters of the windows. From a poor start, Newton's method can land on one of these. The function `Superstable` of the package `logistic` follows the algorithm.

```go file=examples/N10/logistic/logistic.go region=superstable
s := []float64{2, 1 + math.Sqrt(5)}
delta := 4.0
for n := 2; n <= k; n++ {
    gap := s[n-1] - s[n-2]
    mu, err := Newton(s[n-1]+gap/delta, 1<<n)
    if err != nil {
        return s, err
    }
    s = append(s, mu)
    delta = gap / (mu - s[n-1])
}
return s[:k+1], nil
```

The tests compare $s_0, \ldots, s_7$ with published values to $10^{-10}$ and check that $\frac12$ has prime period $2^n$ at $s_n$. They give the following values.

| $n$ | $s_n$ | $\delta_n = \dfrac{s_n - s_{n-1}}{s_{n+1} - s_n}$ |
| --- | --- | --- |
| $0$ | $2$ | |
| $1$ | $3.2360679775$ | $4.708943$ |
| $2$ | $3.4985616993$ | $4.680771$ |
| $3$ | $3.5546408628$ | $4.662960$ |
| $4$ | $3.5666673799$ | $4.668404$ |
| $5$ | $3.5692435316$ | $4.668954$ |
| $6$ | $3.5697952937$ | $4.669157$ |
| $7$ | $3.5699134654$ | $4.669191$ |
| $8$ | $3.5699387742$ | $4.669199$ |
| $9$ | $3.5699441946$ | |

The ratios settle at $4.6692$, as @fig:logi-feigenbaum shows. If the gaps shrink by the factor $\delta$ from some point on, the remaining gaps after $s_n$ add up to $(s_n - s_{n-1})/(\delta - 1)$. With $n = 9$ this gives $\mu_\infty \approx 3.56994567$, in agreement with @eq:logi-mu-infinity.

::: figure fig:logi-feigenbaum {fig=n10-logi-feigenbaum panels=2 width=1.0}
The superstable parameters. (a) The gaps $s_n - s_{n-1}$ for $n = 1, \ldots, 9$ on a logarithmic scale. They fall on a line of slope $-\log_{10} \delta$. (b) The ratios $\delta_n$ of consecutive gaps, which level off at $\delta = 4.6692$ (dashed).
:::

## Feigenbaum's theorem

A second number appears in the picture. At $s_n$ the critical point $\frac12$ lies on the cycle of period $2^n$. Let $d_n = f_{s_n}^{2^{n-1}}(\frac12) - \frac12$ be the distance from $\frac12$ to the point of the cycle halfway round. The values are $0.30902$, $-0.11640$, $0.045975$, $-0.018326$, $0.0073184$, and the ratios $d_n/d_{n+1}$ are $-2.6547$, $-2.5318$, $-2.5087$, $-2.5041$, $-2.5032$, $-2.5030$, and then $-2.5029$ from $n = 7$ on. At each step the picture near $\frac12$ shrinks by a factor of about $2.5$ and turns over.

::: theorem thm:logi-feigenbaum (Feigenbaum scaling)
There are constants
$$ \delta = 4.6692016091\ldots , \qquad \alpha = 2.5029078750\ldots $$ {#eq:logi-feigenbaum}
such that, for the logistic family,
$$ \frac{s_n - s_{n-1}}{s_{n+1} - s_n} \to \delta , \qquad \frac{d_n}{d_{n+1}} \to -\alpha , $$
and the same holds for $\mu_n$ in place of $s_n$. The limits are the same for every one-parameter family of smooth maps with one quadratic maximum that passes through a period-doubling cascade in the same way, such as $\mu \sin(\pi x)$.
:::

The number $\delta$ is the **Feigenbaum constant**. We do not prove the theorem, but we can say where the constants come from. @fig:logi-self-similar shows the reason: near $\mu_\infty$, the bifurcation diagram repeats itself on a smaller scale. Restricted to a suitable interval around $\frac12$, the map $f_\mu^2$ has one turning point, a minimum at $\frac12$. Turned upside down and rescaled to full size, it is a map with one maximum, like $f_\mu$. As $\mu$ runs from $s_n$ to $s_{n+1}$, it goes through roughly what $f_\mu$ went through from $s_{n-1}$ to $s_n$. This step defines an operator on maps, the *renormalization*
$$ (\mathcal{R} g)(x) = -\alpha \, g\bigl( g(-x/\alpha) \bigr) , $$ {#eq:logi-renormalization}
written for even maps $g$ of $[-1, 1]$ with maximum $g(0) = 1$, where $\alpha = -1/g(1)$. Feigenbaum observed that $\mathcal{R}$ has a fixed point
$$ g^*(x) = 1 - 1.5276330 \, x^2 + 0.1048152 \, x^4 + \cdots , $$
and that the derivative of $\mathcal{R}$ at $g^*$ has exactly one eigenvalue outside the unit circle. That eigenvalue is $\delta$, and $\alpha = -1/g^*(1)$. Neither number depends on the family. A family that goes through a cascade crosses the stable manifold of $g^*$, and the parameters $s_n$ approach the crossing at the rate set by $\delta$.

Lanford proved with the help of a computer that $g^*$ exists and that the derivative has the stated eigenvalues [@lanford1982]. A proof without the computer, and for every family of the theorem, came from work of Sullivan, McMullen and Lyubich in the 1990s, using complex analysis. Measurements of cascades in fluid convection and in electrical circuits give ratios close to $\delta$.

::: figure fig:logi-self-similar {fig=n10-logi-self-similar panels=2 width=1.0}
The scaling near $\mu_\infty$. (a) The bifurcation diagram for $3 \le \mu \le \mu_\infty$ and $0.2 \le x \le 0.95$. (b) The diagram for $\mu_\infty - (\mu_\infty - 3)/\delta \le \mu \le \mu_\infty$ around $x = \frac12$, stretched by $\delta$ across and by $\alpha$ up, and turned upside down. The two pictures nearly agree.
:::

::: check chk:logi-feigenbaum
1. Use $\mu_3 = 3.544090$, $\mu_4 = 3.564407$ and $\delta \approx 4.669$ to predict $\mu_5$.
2. Estimate $\mu_\infty$ from $s_2$, $s_3$ and $\delta$.
3. At $\mu = s_2$, what is the multiplier of the $4$-cycle, and can $f_{s_2}$ have a second attracting cycle?
:::
