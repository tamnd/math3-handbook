---
title: Criticality
---

::: definition def:brp-offspring (Offspring distribution)
The **offspring distribution** of a branching process is the law $(p_k)_{k \ge 0}$ of the number $\xi$ of children of one individual. We write
$$ f(s) = \sum_{k=0}^{\infty} p_k s^k \quad (0 \le s \le 1) , \qquad m = f'(1) = \mathbb{E}[\xi] \in [0, \infty] , \qquad \sigma^2 = \operatorname{Var}(\xi) \text{ if } m < \infty . $$
:::

::: lean def:brp-offspring
:::

In the whole chapter the line starts with one individual, $Z_0 = 1$, and $p_1 < 1$. If $p_1 = 1$, each generation has one member, and there is nothing to study. The $n$-th iterate of $f$ is $f_n$, with $f_0(s) = s$ and $f_{n+1} = f \circ f_n$. It is the generating function of $Z_n$, and $\mathbb{E}[Z_n] = m^n$ (@prop:gf-generation-pgf). So $\mathbb{P}(Z_n = 0) = f_n(0)$, and these numbers increase to the [[extinction-probability|extinction probability]] $q$, the smallest root of $f(s) = s$ in $[0, 1]$ (@thm:extinction-probability).

The sizes form a Markov chain on $\{0, 1, 2, \ldots\}$ in which $0$ is absorbing. We use one property all the time. If generation $j$ has $k$ members, the later generations come from $k$ independent lines:
$$ \text{given } Z_j = k, \text{ the process } (Z_{j+n})_{n \ge 0} \text{ is the sum of } k \text{ independent copies of } (Z_n)_{n \ge 0} . $$ {#eq:brp-property}
So such a generation has no living descendants in the end with probability $q^k$. This is the reason for the limit in @alg:brp-simulate.

::: definition def:brp-criticality (The three cases)
A branching process is a **subcritical branching process** if $m < 1$, a **critical branching process** if $m = 1$, and a **supercritical branching process** if $m > 1$.
:::

::: lean def:brp-criticality
:::

::: theorem thm:brp-criticality (Extinction or growth to infinity) {lean="none: this library has only the smallest fixed point, not the process and its extinction"}
Let $p_1 < 1$. Almost surely, either $Z_n = 0$ for all large $n$, or $Z_n \to \infty$. The first case has the probability $q$. In the subcritical and in the critical case $q = 1$. In the supercritical case $q < 1$.
:::

::: proof
We show that each state $k \ge 1$ of the chain is transient. If $p_0 > 0$, the chain goes from $k$ to $0$ in one step with probability $p_0^k > 0$, and then it never returns to $k$. If $p_0 = 0$, each individual has at least one child, so the sizes never decrease. The chain leaves $k$ in one step with probability $1 - p_1^k > 0$, and then it stays above $k$.

A transient state is visited only finitely often, almost surely (@prop:markov-returns-geometric). Take the union of the exceptional events over $k = 1, 2, \ldots$. Almost surely, for each $K$ the chain is in $\{1, \ldots, K\}$ only finitely often. If it is never $0$, then $Z_n > K$ for all large $n$, for each $K$, which is $Z_n \to \infty$. The other statements are @thm:extinction-probability of P1.
:::

So no line lives forever at a moderate size, for any mean. In the critical case the mean size is 1 in each generation, and still the line dies out: a few large lines keep the mean at 1.

For $m < 1$ the end comes fast. As $Z_n$ is an integer, $\mathbb{P}(Z_n > 0) \le \mathbb{E}[Z_n] = m^n$.

## Computing the extinction probability

The definition of $q$ is also a method: start at $0$ and apply $f$ until nothing changes (@fig:brp-fixed-point).

::: algorithm alg:brp-extinction (Iteration for the extinction probability)

```go file=examples/P4/branching/branching.go region=extinction
// Extinction iterates s = f(s) from 0 until a step is below tol.
// It returns the last value and the number of steps.
func Extinction(f func(float64) float64, tol float64) (float64, int) {
    s := 0.0
    for n := 1; ; n++ {
        t := f(s)
        if t-s < tol {
            return t, n
        }
        s = t
    }
}
```
:::

::: lean alg:brp-extinction
:::

For $p_0 = \frac14$ and $p_2 = \frac34$ it returns $0.3333$, and the exact root is $\frac13$ (@exr:brp-one-quarter). For Lotka's law it gives $q = 0.8797$, the value in Lotka's paper. So of 100 names with one founder each, about 88 die out, even though the mean is above 1. The first steps are

| $n$ | 1 | 2 | 3 | 5 | 10 | 20 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(Z_n = 0)$ | 0.4981 | 0.6470 | 0.7187 | 0.7880 | 0.8465 | 0.8728 | 0.8796 |

::: figure fig:brp-fixed-point {fig=p4-brp-fixed-point width=1.0 panels=2}
(a) The generating function $f$ of Lotka's law and the diagonal. The steps start at $0$ and climb between the two curves to the crossing at $q = 0.8797$. (b) The upper right corner enlarged: near $q$ the gap between the curves is thin, so the steps are short.
:::

A small step does not mean that the end is near. With the tolerance $10^{-3}$ the program stops at $0.8737$, and the error is six times the tolerance. The function $f$ is convex, so on $[0, q]$ its slope is at most $c = f'(q)$. If a step goes from $s$ to $t = f(s)$, then $q - t \le c (q - s) = c (q - t) + c (t - s)$. For $c < 1$ this gives
$$ 0 \le q - t \le \frac{c}{1 - c} \, (t - s) . $$ {#eq:brp-stop}
For Lotka's law $c = 0.8712$, and the factor is $6.76$. At the critical mean $m = 1$ we have $q = 1$ and $c = 1$. There the bound says nothing, and the iteration is slow. The next section finds its speed.

@fig:brp-regimes shows $q$ for the Poisson laws. The curve leaves the value 1 at the mean 1 with a corner. A mean slightly above 1 gives a small chance of survival: for the mean $1.1$ it is $0.176$.

::: figure fig:brp-regimes {fig=p4-brp-regimes width=0.8}
The extinction probability for Poisson offspring as a function of the mean $m$. Up to $m = 1$ it is 1. Then it decreases, through $0.417$ at $m = 1.5$ and $0.203$ at $m = 2$.
:::

::: pitfall pit:brp-mean-growth (The mean does not give the probability)
Let $p_0 = 0.9$ and $p_{20} = 0.1$. Then $m = 2$, and the mean size doubles in each generation. Yet $q = 0.918$, and a line usually ends at once. For the Poisson law with the same mean, $q = 0.203$. The mean $m$ decides whether $q < 1$, if $p_1 < 1$. The value of $q$ depends on the whole law.
:::

::: check chk:brp-criticality
1. Let $p_0 = 0$ and $p_1 < 1$. What do the theorem and the definition of $q$ say?
2. A supercritical line has 10 members today, and $q = 0.8797$. What is the probability that it dies out?
3. Where does the proof of @thm:brp-criticality use $p_1 < 1$?
:::
