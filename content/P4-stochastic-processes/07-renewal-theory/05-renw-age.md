---
title: Age, residual life and the inspection paradox
---

How old is the bulb that we find at the time $t$? The gap that covers $t$ is $X_{N_t + 1}$. It splits into two parts and has the length $L_t$:
$$ A_t = t - S_{N_t} , \qquad R_t = S_{N_t + 1} - t , \qquad L_t = A_t + R_t = X_{N_t + 1} . $$ {#eq:renw-age}
The *age* $A_t$ is the time since the last renewal, and the *residual life* $R_t > 0$ is the time to the next one. @fig:renw-age shows both as functions of $t$.

::: figure fig:renw-age {fig=p4-renw-age width=1.0 panels=2}
The age (a) and the residual life (b) of the bulb in the lamp of @fig:renw-opening. The age drops to $0$ at each renewal. The residual life jumps up to the length of the new gap.
:::

::: algorithm alg:renw-simulate (Simulate a renewal process)
The gaps are drawn until the sum passes $t$. The last gap gives the age and the residual life at the time $t$.

```go file=examples/P4/renewal/renewal.go region=simulate
// Simulate returns the renewal times in (0, t], and the age and the residual life at the time t.
func Simulate(rng *rand.Rand, gap Law, t float64) (times []float64, age, residual float64) {
    last := 0.0
    for {
        next := last + gap(rng)
        if next > t {
            return times, t - last, next - t
        }
        times = append(times, next)
        last = next
    }
}
```
:::

::: lean alg:renw-simulate
:::

::: proposition prop:renw-age-limit (Limit laws of age and residual life) {lean="none: the proof rests on the key renewal theorem, which is not in Lean yet"}
Let the law of $X$ be non-arithmetic with $\mu < \infty$.

1. For $a, r \ge 0$,
$$ \mathbb{P}(A_t > a, \ R_t > r) \to \frac1\mu \int_{a + r}^{\infty} \mathbb{P}(X > s) \, ds \quad \text{as } t \to \infty . $$ {#eq:renw-joint}
So $A_t$ and $R_t$ both converge in law to the law with the density $\mathbb{P}(X > s)/\mu$ on $[0, \infty)$.
2. For $x \ge 0$, $\mathbb{P}(L_t \le x) \to \mathbb{E}\big[X \, \mathbf{1}_{\{X \le x\}}\big] / \mu$.
3. If $\mathbb{E}[X^2] < \infty$, then
$$ \mathbb{E}[A_t] \to \frac{\mathbb{E}[X^2]}{2\mu} , \qquad \mathbb{E}[R_t] \to \frac{\mathbb{E}[X^2]}{2\mu} , \qquad U(t) - \frac t\mu \to \frac{\mathbb{E}[X^2]}{2\mu^2} - 1 . $$ {#eq:renw-mean-residual}
:::

::: proof
Let $g(a, x) \ge 0$ be a measurable function of an age $a$ and the length $x > a$ of a gap, and let $Z(t) = \mathbb{E}[g(A_t, L_t)]$. Split by the number $n$ of renewals up to $t$. On $\{S_n \le t < S_{n+1}\}$ we have $A_t = t - S_n$ and $L_t = X_{n+1}$, and $X_{n+1}$ is independent of $S_n$. So
$$ Z(t) = \sum_{n=0}^{\infty} \mathbb{E}\big[z(t - S_n) \, \mathbf{1}_{\{S_n \le t\}}\big] , \qquad z(s) = \mathbb{E}\big[g(s, X) \, \mathbf{1}_{\{X > s\}}\big] , $$ {#eq:renw-age-z}
and this is @eq:renw-solution. In each case below $z$ is a difference of two functions as in @lem:renw-dri-monotone, so @thm:renw-key applies, and the limit is $\frac1\mu \int_0^\infty z(s) \, ds$.

1. Let $g(b, y) = 1$ if $b > a$ and $y - b > r$, and else $g(b, y) = 0$. Then $z(s) = \mathbf{1}_{\{s > a\}} \mathbb{P}(X > s + r)$. This is the decreasing function $\mathbb{P}(X > s + r)$ minus the decreasing function $\mathbf{1}_{\{s \le a\}} \mathbb{P}(X > s + r)$, and $\int_0^\infty \mathbb{P}(X > s) \, ds = \mu$ is finite. The integral of $z$ is $\int_{a + r}^\infty \mathbb{P}(X > s) \, ds$. The cases $r = 0$ and $a = 0$ give the two laws, since $R_t > 0$ and $\mathbb{P}(A_t > 0) \to 1$.
2. Let $g(b, y) = \mathbf{1}_{\{y \le x\}}$. Then $z(s) = \mathbb{P}(s < X \le x)$ is decreasing in $s$, and its integral is $\mathbb{E}[X \mathbf{1}_{\{X \le x\}}]$.
3. For $g = x - a$ we get $z(s) = \mathbb{E}[(X - s)^+]$, a decreasing function with the integral $\frac12 \mathbb{E}[X^2]$. For $g = x$ we get $z(s) = \mathbb{E}[X \mathbf{1}_{\{X > s\}}]$, a decreasing function with the integral $\mathbb{E}[X^2]$. So $\mathbb{E}[L_t] \to \mathbb{E}[X^2]/\mu$, and $\mathbb{E}[A_t] = \mathbb{E}[L_t] - \mathbb{E}[R_t]$ gives the first limit. The third follows from @eq:renw-count-residual.
:::

## Reading the result

The limit law of $L_t$ has a simple form. If $X$ has the density $f$, the limit has the density $x f(x)/\mu$. A gap of the length $x$ is found with a chance proportional to $x$; this is the size-biased law of $X$. By @eq:renw-joint the point $t$ then lies uniformly in the gap: given the length $x$, the age is uniform on $[0, x]$ in the limit (@exr:renw-uniform-split).

Since $\mathbb{E}[X^2] = \mu^2 + \sigma^2$, the limits in @eq:renw-mean-residual are
$$ \mathbb{E}[R_t] \to \frac\mu2 \Big( 1 + \frac{\sigma^2}{\mu^2} \Big) , \qquad \mathbb{E}[L_t] \to \mu + \frac{\sigma^2}{\mu} . $$ {#eq:renw-inspection}
This is the inspection paradox for a general law. The mean wait is more than $\mu/2$ unless the gaps are constant. It is equal to $\mu$ for exponential gaps, where $\sigma = \mu$. For more variable gaps it is longer than a whole mean gap.

::: example ex:renw-lamp-inspection (The bulb in the lamp)
For the gamma lifetimes, $\mu = 2$ and $\mathbb{E}[X^2] = 6$. The limits are $\mathbb{E}[A_t] \to \frac32$, $\mathbb{E}[R_t] \to \frac32$ and $\mathbb{E}[L_t] \to 3$, against the simulated values $1.494$, $1.501$ and their sum $2.995$ in Section 7.1. Also $U(t) - t/2 \to \frac68 - 1 = -\frac14$, the constant between $43.8$ and $43.55$.

The size-biased density is $\frac12 x \cdot x e^{-x}$, the gamma density with the shape $3$. So the bulb that we find has the life of three exponential stages, not two (@fig:renw-inspection). The limit density of the residual life is $\frac12 (1 + s) e^{-s}$.
:::

::: figure fig:renw-inspection {fig=p4-renw-inspection width=1.0 panels=2}
The typical bulb and the bulb that is found. (a) The histogram of the lives of $20000$ new bulbs, with the density $x e^{-x}$. (b) The lives of the bulbs that burn at the time $50$ in $20000$ simulated lamps, with the size-biased density $\frac12 x^2 e^{-x}$. The dashed lines mark the means $2$ and $3$.
:::

::: check chk:renw-age
1. In the limit, with which probability is the bulb in the lamp older than 1?
2. The gaps have the law $\mathbb{P}(X > x) = (1 + x)^{-3}$ with $\mu = \frac12$. Find the limit law of $R_t$. Is its mean finite?
3. Why must the law in @prop:renw-age-limit be non-arithmetic? Look at $A_t$ for whole gaps and whole $t$.
:::
