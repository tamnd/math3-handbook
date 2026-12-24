---
title: The law of the iterated logarithm
---

Now fix the starting point and let the time grow. Put
$$ \psi(t) = \sqrt{2 t \log \log t} , \qquad t > e . $$ {#eq:bpth-psi}
For one fixed time $t$ the probability that $B_t$ exceeds $\psi(t)$ is small, but the path has many chances. P3 states the answer for sums of i.i.d. variables without a proof (@prop:slaw-lil). We prove it for Brownian motion. First we need the maximum over an interval of time.

::: lemma lem:bpth-maximal (Lévy's inequality for the path) {lean="none: the proof needs the reflection principle or Doob's inequality in continuous time, which are not in Lean yet"}
For $T > 0$ and $\lambda > 0$,
$$ \mathbb{P}\Big( \sup_{0 \le s \le T} B_s \ge \lambda \Big) \le 2 \, \mathbb{P}(B_T \ge \lambda) . $$
:::

::: proof
Let $0 < \mu < \lambda$. The grid values $B(kT 2^{-j})$, $1 \le k \le 2^j$, are sums of independent symmetric variables. By @prop:slaw-levy-inequality, their maximum is at least $\mu$ with a probability of at most $2 \, \mathbb{P}(B_T \ge \mu)$. By the continuity of the path, the events that the maximum over the grid $j$ is larger than $\mu$ increase to the event $\{\sup_{s \le T} B_s > \mu\}$ as $j \to \infty$. So
$$ \mathbb{P}\Big( \sup_{s \le T} B_s \ge \lambda \Big) \le \mathbb{P}\Big( \sup_{s \le T} B_s > \mu \Big) \le 2 \, \mathbb{P}(B_T \ge \mu) , $$
and the right side tends to $2 \, \mathbb{P}(B_T \ge \lambda)$ as $\mu \uparrow \lambda$.
:::

::: theorem thm:bpth-lil (Law of the iterated logarithm for Brownian motion) {lean="none: the law of the iterated logarithm for Brownian motion has a long proof that is not in Lean yet"}
Almost surely
$$ \limsup_{t \to \infty} \frac{B_t}{\sqrt{2 t \log \log t}} = 1 \qquad \text{and} \qquad \liminf_{t \to \infty} \frac{B_t}{\sqrt{2 t \log \log t}} = -1 . $$
:::

::: proof
*The upper bound.* Let $\varepsilon > 0$, and choose $q > 1$ with $(1 + \varepsilon)^2 > q$. By @lem:bpth-maximal and @lem:bpth-tails, for all large $n$,
$$ \mathbb{P}\Big( \sup_{s \le q^n} B_s \ge (1 + \varepsilon) \psi(q^{n-1}) \Big) \le 2 \, \mathbb{P}\Big( Z \ge (1 + \varepsilon) \sqrt{\tfrac{2}{q} \log \log q^{n-1}} \Big) \le \big((n - 1) \log q\big)^{-(1 + \varepsilon)^2 / q} . $$
The exponent is less than $-1$, so these numbers have a finite sum. By the first Borel-Cantelli lemma, almost surely for all large $n$ and all $t \in [q^{n-1}, q^n]$ we have $B_t \le (1 + \varepsilon) \psi(q^{n-1}) \le (1 + \varepsilon) \psi(t)$, since $\psi$ increases. So the upper limit is at most $1 + \varepsilon$ almost surely. Take $\varepsilon = \frac1k$ for $k = 1, 2, \ldots$

*The lower bound.* Let $q \ge 2$ be a whole number, and let $D_n = B_{q^n} - B_{q^{n-1}}$. These increments are independent, and $D_n \sim N(0, \theta^2 q^n)$ with $\theta = \sqrt{1 - 1/q}$. Put $x_n = \sqrt{2 \log(n \log q)}$. For all large $n$, @lem:bpth-tails gives
$$ \mathbb{P}\big( D_n \ge \theta \, \psi(q^n) \big) = \mathbb{P}(Z \ge x_n) \ge \frac{\varphi(x_n)}{2 x_n} = \frac{1}{2 \sqrt{2\pi} \, x_n \, n \log q} . $$
The sum of $1 / (n \sqrt{\log n})$ is infinite, so by the second Borel-Cantelli lemma (@thm:borel-cantelli-second), almost surely $D_n \ge \theta \psi(q^n)$ for infinitely many $n$. The upper bound for the Brownian motion $-B$ gives $B_{q^{n-1}} \ge -2 \psi(q^{n-1}) \ge -2 \psi(q^n) / \sqrt q$ for all large $n$, almost surely. So for infinitely many $n$
$$ B_{q^n} = D_n + B_{q^{n-1}} \ge \Big( \sqrt{1 - \tfrac1q} - \tfrac{2}{\sqrt q} \Big) \psi(q^n) . $$
Almost surely this holds for every whole $q \ge 2$, and the bracket tends to $1$ as $q \to \infty$. So the upper limit is at least $1$. The statement on the lower limit is the one on the upper limit for $-B$.
:::

The times $q^n$ are far apart. This makes the increments $D_n$ almost as large as the values $B_{q^n}$, so the values behave like independent trials. At the time $q^n$ there have been $n$ trials, and $\log n$ is about $\log \log q^n$. This is where the double logarithm comes from.

::: corollary cor:bpth-local-lil (The law at time 0) {lean="none: the proof rests on the law of the iterated logarithm for Brownian motion, which is not in Lean yet"}
Let $s \ge 0$. Almost surely
$$ \limsup_{h \downarrow 0} \frac{B_{s+h} - B_s}{\sqrt{2 h \log \log(1/h)}} = 1 \qquad \text{and} \qquad \liminf_{h \downarrow 0} \frac{B_{s+h} - B_s}{\sqrt{2 h \log \log(1/h)}} = -1 . $$
:::

::: proof
By the shift of @thm:brown-invariance, we may take $s = 0$. By time inversion $X_0 = 0$, $X_t = t B_{1/t}$ is a Brownian motion. With $t = 1/h$ we have $X_{1/h} = B_h / h$, and
$$ \frac{X_{1/h}}{\psi(1/h)} = \frac{B_h}{h \sqrt{(2/h) \log \log(1/h)}} = \frac{B_h}{\sqrt{2 h \log \log(1/h)}} . $$
As $h \downarrow 0$, @thm:bpth-lil for $X$ gives both limits.
:::

@fig:bpth-inversion shows the map $B \mapsto X$ for one path.

::: figure fig:bpth-inversion {fig=p4-bpth-inversion width=1.0 panels=2}
Time inversion of one simulated path, from numpy seed $6$. (a) The path $B$ on $[0, 4]$. (b) The path $X_t = t B_{1/t}$ on $[0, 4]$, from the same values. The piece of $B$ over $[1, 4]$ gives the piece of $X$ over $[\frac14, 1]$ in the same colour, and the other way round. The values at the time $1$ agree.
:::

The null event in the corollary depends on $s$. The three sizes of an increment over the time $h$ are now clear. At a fixed time $s$ and for a fixed $h$ it is $\sqrt h$. At a fixed $s$, the largest one along $h \downarrow 0$ is larger by the factor $\sqrt{2 \log \log(1/h)}$. For the worst $s$ the factor is $\sqrt{2 \log(1/h)}$. For $h = 2^{-20}$ the two factors are $2.29$ and $5.27$.

## A limit that no simulation shows {#sec:bpth-lil-slow}

The double logarithm grows so slowly that an ordinary simulation covers a tiny range of it. At $t = 10^6$ the bound is $\psi(t) = 2.29 \sqrt t$, and $B_t$ exceeds it with the probability $0.011$. At $t = 10^{100}$ we have $\psi(t) = 3.30 \sqrt t$. To go further, @alg:bpth-lil simulates $B_t / \sqrt t$ at the times $t = e^{kd}$. The steps have the exact Gaussian law.

::: algorithm alg:bpth-lil (The quotient of the law on a logarithmic clock) {lean="none: this library has only one identity, not the law of the path and the program"}
```go file=examples/P4/bmpaths/bmpaths.go region=lil
// LogPath returns B(t)/sqrt(t) at the times t = e^(kd) for k = 0, ..., n.
// From t to t' the value is multiplied by sqrt(t/t'), and the increment
// B(t') - B(t) adds a normal variable with the variance 1 - t/t'.
func LogPath(rng *rand.Rand, n int, d float64) []float64 {
    keep, sd := math.Exp(-d/2), math.Sqrt(-math.Expm1(-d))
    x := make([]float64, n+1)
    x[0] = rng.NormFloat64()
    for k := 1; k <= n; k++ {
        x[k] = keep*x[k-1] + sd*rng.NormFloat64()
    }
    return x
}

// Peaks returns, for each j = 1, 2, ..., the largest B(t)/sqrt(2 t log log t)
// over the times of the path with 2^j <= log t < 2^(j+1).
func Peaks(x []float64, d float64) []float64 {
    var out []float64
    end := float64(len(x)-1) * d
    for lo := 2.0; 2*lo <= end; lo *= 2 {
        top := math.Inf(-1)
        for k := int(math.Ceil(lo / d)); float64(k)*d < 2*lo; k++ {
            top = max(top, x[k]/math.Sqrt(2*math.Log(float64(k)*d)))
        }
        out = append(out, top)
    }
    return out
}
```
:::

With $d = \frac1{16}$ and $2^{21}$ steps the clock reaches $\log t = 2^{17}$. The largest quotients $B_t / \psi(t)$ over the blocks $2^j \le \log t < 2^{j+1}$ are, from the Go seed $1$, for $j = 4, 8, 12$ and $16$:
$$ 0.833 , \quad 0.964 , \quad 0.855 , \quad 0.981 . $$
The block $j = 7$ of the same path gives $1.183$. Other seeds also give values above $1$ in some blocks, and @fig:bpth-lil shows one of them. The last block ends at $t = e^{131072}$, where $\log \log t$ is only $11.8$. These numbers have the right size. They are no evidence for the limit $1$, and the theorem does not need them.

::: figure fig:bpth-lil {fig=p4-bpth-lil width=1.0 panels=2}
Two simulated paths and the curves $\pm \psi(t)$, dashed. (a) A path with $2^{20}$ steps of length $1$, from numpy seed $5$. (b) The quotient $B_t / \psi(t)$ on a logarithmic clock from $\log t = 8$ to $2^{17}$, from numpy seed $4$. The path crosses the level $1$ in some blocks and stays below it in others, and the figure cannot show the upper limit.
:::

Chapter 13 embeds a sum of i.i.d. variables into a Brownian motion and carries @thm:bpth-lil over to the sums, as P3 promised.

::: check chk:bpth-lil
1. Compute $\psi(10^6)$, and compare it with the standard deviation of $B_{10^6}$.
2. Where does the proof of the lower bound use the upper bound?
3. Find $\limsup_{t \to \infty} B_t / \sqrt{t \log t}$ and $\limsup_{t \to \infty} B_t / \sqrt t$, almost surely.
:::
