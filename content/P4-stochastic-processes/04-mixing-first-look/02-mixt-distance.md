---
title: The distance to stationarity
---

In this chapter $P$ is the transition matrix of an irreducible chain on a finite set $S$ with at least two states, and $\pi$ is its [[stationary-distribution|stationary law]]. It exists, it is unique, and $\pi(x) > 0$ for each $x$ (@thm:stationary-exists-unique). Time is written $t = 0, 1, 2, \ldots$, and $\log$ is the natural logarithm. A theorem says so when it needs more, such as aperiodicity or reversibility.

Recall from P1 that for laws $\mu$ and $\nu$ on $S$
$$ d_{TV}(\mu, \nu) = \max_{B \subseteq S} |\mu(B) - \nu(B)| = \frac12 \sum_{y \in S} |\mu(y) - \nu(y)| = \sum_{y} (\mu(y) - \nu(y))^+ . $$ {#eq:mixt-tv}
We write $P^t(x, \cdot)$ for the law of $X_t$ from the start $x$, and set
$$ d(t) = \max_{x \in S} d_{TV}(P^t(x, \cdot), \pi) , \qquad \bar d(t) = \max_{x, y \in S} d_{TV}(P^t(x, \cdot), P^t(y, \cdot)) . $$ {#eq:mixt-d}
The first is the quantity that we want. The second compares two starts and does not mention $\pi$, and it has the better algebra.

::: proposition prop:mixt-submultiplicative (Two distances) {lean="none: this library has only that the distance does not increase in time"}
For all $s, t \ge 0$:

1. $d(t) \le \bar d(t) \le 2 d(t)$;
2. $\bar d(s + t) \le \bar d(s) \, \bar d(t)$;
3. $d(t + 1) \le d(t)$ and $d(s + t) \le d(s) \, \bar d(t)$.
:::

::: proof
Plan: write the difference of two laws as a mass that moves, and let the mass move for $t$ steps.

1. The second inequality is the triangle inequality through $\pi$. For the first, let $B \subseteq S$. As $\pi$ is stationary, $\pi(B) = \sum_y \pi(y) P^t(y, B)$. So $P^t(x, B) - \pi(B) = \sum_y \pi(y) (P^t(x, B) - P^t(y, B)) \le \bar d(t)$.

2. Let $\mu$ and $\nu$ be laws on $S$ with $\delta = d_{TV}(\mu, \nu) > 0$. The functions $\mu' = (\mu - \nu)^+/\delta$ and $\nu' = (\nu - \mu)^+/\delta$ are laws by @eq:mixt-tv, and $\mu - \nu = \delta(\mu' - \nu')$. Hence
$$ \mu P^t - \nu P^t = \delta \, (\mu' P^t - \nu' P^t) = \delta \sum_{x, y} \mu'(x) \nu'(y) \big( P^t(x, \cdot) - P^t(y, \cdot) \big) . $$
The value of the sum at each set $B$ is at most $\bar d(t)$, since the weights add up to 1. So
$$ d_{TV}(\mu P^t, \nu P^t) \le d_{TV}(\mu, \nu) \, \bar d(t) . $$ {#eq:mixt-contraction}
This also holds for $\delta = 0$. With $\mu = P^s(x, \cdot)$ and $\nu = P^s(y, \cdot)$ it is the second claim.

3. Take $\mu = P^s(x, \cdot)$ and $\nu = \pi$ in @eq:mixt-contraction. Since $\pi P^t = \pi$, this gives $d(s + t) \le d(s) \, \bar d(t)$. The case of one step with $\bar d(1) \le 1$ is the first claim.
:::

Part 2 is the reason why one number describes the speed of a chain. If $\bar d(s) \le e^{-1}$ for some $s$, then $\bar d(ks) \le e^{-k}$ for each $k$. So after the time $s$ the distance falls at least by the factor $e$ in each period of $s$ steps.

## The mixing time

::: definition def:mixt-mixing-time (Mixing time)
Let $0 < \varepsilon < 1$. The **mixing time** of the chain at the level $\varepsilon$ is
$$ t_{\mathrm{mix}}(\varepsilon) = \min \{ t \ge 0 : d(t) \le \varepsilon \} . $$
:::

::: lean def:mixt-mixing-time
:::

For an aperiodic chain the convergence theorem gives $d(t) \to 0$, so $t_{\mathrm{mix}}(\varepsilon)$ is finite. As $d$ does not increase, $d(t) \le \varepsilon$ for all $t \ge t_{\mathrm{mix}}(\varepsilon)$. The usual level is $\varepsilon = \frac14$. The choice matters little, because any level below $\frac12$ controls all the others:
$$ t_{\mathrm{mix}}(2^{-k}) \le k \, t_{\mathrm{mix}}(\tfrac14) \qquad (k \ge 1) . $$ {#eq:mixt-levels}
Indeed, for $t = t_{\mathrm{mix}}(\frac14)$ we have $\bar d(t) \le 2 d(t) \le \frac12$. So $d(kt) \le \bar d(kt) \le 2^{-k}$ by @prop:mixt-submultiplicative.

::: example ex:mixt-cycle-distance (The cycle of 20 states)
A walk on the cycle $\mathbb{Z}_{20}$ stays with probability $\frac12$ and steps to each of the two neighbours with probability $\frac14$. Its stationary law is uniform. The powers of the $20 \times 20$ matrix give $d(10) \approx 0.535$, $d(37) \approx 0.255$ and $d(38) \approx 0.248$. So $t_{\mathrm{mix}}(\frac14) = 38$ (@fig:mixt-distance). The second distance has $\bar d(20) \approx 0.765$ and $\bar d(40) \approx 0.469$, and $\bar d(20)^2 \approx 0.586$ is a valid but not sharp bound for $\bar d(40)$. By @eq:mixt-levels, $t_{\mathrm{mix}}(\frac1{128}) \le 7 \cdot 38 = 266$. The true value is 178.
:::

::: figure fig:mixt-distance {fig=p4-mixt-distance width=1.0 panels=2}
The lazy walk on the cycle of 20 states. In (a) the law of $X_t$ spreads from a peak to the uniform law with the value $\frac1{20}$, the middle tick of the vertical axis being $\frac1{10}$. In (b) the distance starts at $\frac{19}{20}$ and falls to $\frac14$ after 38 steps.
:::

::: algorithm alg:mixt-tv (The distance by powers of the matrix)
The function multiplies $P^t$ by $P$ in each step and takes the row that is farthest from $\pi$. For a chain with $N$ states one step costs $N^3$ multiplications, so it serves for some hundred states.

```go file=examples/P4/mixing/mixing.go region=tv
// Mul returns the matrix product PQ.
func Mul(P, Q Matrix) Matrix {
    R := zero(len(P))
    for x := range P {
        for z, p := range P[x] {
            for y, q := range Q[z] {
                R[x][y] += p * q
            }
        }
    }
    return R
}

// TV returns the total variation distance of two laws on the same finite set.
func TV(mu, nu []float64) float64 {
    s := 0.0
    for i := range mu {
        s += math.Abs(mu[i] - nu[i])
    }
    return s / 2
}

// Distance returns d(0), ..., d(T): d(t) is the largest total variation distance between a row of P^t and the
// stationary law pi.
func Distance(P Matrix, pi []float64, T int) []float64 {
    d, Pt := make([]float64, T+1), zero(len(P))
    for x := range Pt {
        Pt[x][x] = 1
    }
    for t := range d {
        for x := range Pt {
            d[t] = max(d[t], TV(Pt[x], pi))
        }
        Pt = Mul(Pt, P)
    }
    return d
}

// MixingTime returns the first t with d[t] <= eps, or -1 if there is none.
func MixingTime(d []float64, eps float64) int {
    for t, v := range d {
        if v <= eps {
            return t
        }
    }
    return -1
}
```
:::

::: lean alg:mixt-tv
:::

## Lazy chains

The walk on the cycle that always moves never comes close to the uniform law if the number $n$ of states is even. At even times it is on the states with the parity of its start, so $d(t) \ge \frac12$ for each $t$. This is the periodicity of Chapter 2, and it has a simple cure.

::: definition def:mixt-lazy (Lazy chain)
A chain is a **lazy chain** if $P(x, x) \ge \frac12$ for each state $x$. The lazy version of a transition matrix $P$ is $\frac12 (P + I)$.
:::

::: lean def:mixt-lazy
:::

The lazy version throws a fair coin before each step and stays if it shows heads. P1 and @exr:cmc-lazy have shown that it is irreducible and aperiodic if $P$ is irreducible, and that it has the same stationary law. Conversely each lazy chain is the lazy version of the chain with the matrix $2P - I$, whose entries are nonnegative. The price is a factor of 2 in time, since the lazy version makes about $t/2$ moves in $t$ steps. In return it has no periodicity, and Section 4.6 shows a second gain, that its eigenvalues are not negative.

::: pitfall pit:mixt-level (A level of one half says nothing)
The levels in this chapter are below $\frac12$. At $\varepsilon = \frac12$ the bound $\bar d(t) \le 2 d(t)$ gives only $\bar d(t) \le 1$, and @eq:mixt-levels has no analogue. The walk on an even cycle that always moves has $d(t) = \frac12$ in the limit, and it never mixes at any lower level.
:::

::: check chk:mixt-distance
1. A chain has $d(100) \le 0.1$. Bound $d(300)$.
2. The rows of $P$ are all equal. What are $\pi$, $d(1)$ and $t_{\mathrm{mix}}(\varepsilon)$?
3. Why is the maximum over the starts in $d(t)$ also a bound for a random start?
:::
