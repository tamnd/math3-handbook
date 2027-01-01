---
title: Exact samples by coupling from the past
---

The samplers of @sec:mcmc-colourings and @sec:mcmc-hardcore stop after a fixed number of steps. Their output has a law close to $\pi$, and the error depends on a proved bound on the mixing time. Propp and Wilson [@proppwilson1996] found a way to get a sample with the law exactly $\pi$, with no bound on the mixing time at all. It is called **coupling from the past**. The cost is a random running time.

## Random maps

Let $P$ be a transition matrix on a finite set $S$. A random map for $P$ is a function $f(x, u)$ of $x \in S$ and of a random input $u$, such that $\mathbb{P}(f(x, U) = y) = P(x, y)$ for all $x, y$ when $U$ has a fixed law. Let $U_{-1}, U_{-2}, \dots$ be independent with this law, put $f_t = f(\cdot, U_t)$, and for $T \ge 1$ let
$$
F^{0}_{-T} = f_{-1} \circ f_{-2} \circ \cdots \circ f_{-T} .
$$
So $F^{0}_{-T}(x)$ is the state at the time $0$ of the chain that starts at $x$ at the time $-T$. The chain uses the input $U_t$ for the step from the time $t$ to the time $t + 1$. We write $F^{-s}_{-T}$ in the same way for the steps from $-T$ to $-s$. For the Ising model we use $U = (v, K)$ with $v$ a uniform vertex and $K$ uniform on $[0, 1)$, and the map sets the spin at $v$ to $+1$ if $K < p_v(\sigma)$ and to $-1$ otherwise.

::: algorithm alg:mcmc-cftp (Coupling from the past) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Input: a random map $f$ for $P$ and a way to draw its inputs. Output: a state of $S$.

1. Draw $U_{-1}$ and put $T = 1$.
2. Compute $F^{0}_{-T}(x)$ for all $x \in S$.
3. If $F^{0}_{-T}$ is constant, output its value and stop.
4. Draw $U_{-T-1}, \dots, U_{-2T}$, keep $U_{-1}, \dots, U_{-T}$, put $T = 2T$ and go to step 2.
:::

This is a Las Vegas algorithm: if it stops, its output has the law $\pi$, and only its running time is random. The inputs of the times near $0$ are drawn once and used in all rounds. This is essential. If each round draws new inputs, the output is biased in general [@levin2017, Remark 25.1]. To run the copies forward from the time $0$ until they meet, and to output the state where they meet, is also biased (@exr:mcmc-forward).

::: theorem thm:mcmc-cftp (Coupling from the past is exact) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $P$ be irreducible and aperiodic with the stationary law $\pi$. Suppose that $p = \mathbb{P}(F^{0}_{-L} \text{ is constant}) > 0$ for some $L \ge 1$. Then @alg:mcmc-cftp stops with the probability $1$, and its output has the law $\pi$.
:::

::: proof
*It stops.* For $k \ge 1$ let $G_k = F^{-(k-1)L}_{-kL}$, the map of the block of times from $-kL$ to $-(k-1)L$. The blocks use disjoint sets of inputs, so $G_1, G_2, \dots$ are independent, and each has the law of $F^{0}_{-L}$. If $G_k$ is constant, then for each $T \ge kL$ the map
$$
F^{0}_{-T} = F^{0}_{-(k-1)L} \circ G_k \circ F^{-kL}_{-T}
$$
is constant too, with $F^{-kL}_{-kL}$ the identity. The event that no $G_k$ with $k \le m$ is constant has the chance $(1 - p)^m$, which tends to $0$. So with the probability $1$ the maps $F^{0}_{-T}$ are constant for all large $T$, and the doubling reaches such a $T$.

*The law.* Let $M$ be the value of $T$ at the stop, and $Y$ the output. Fix $x \in S$ and $t \ge 1$. The state $F^{0}_{-t}(x)$ comes from $t$ steps of the chain from $x$ with independent inputs, so it has the law $P^t(x, \cdot)$. If $M \le t$, then $F^{0}_{-t} = F^{0}_{-M} \circ F^{-M}_{-t}$ is constant with the value $Y$, so $F^{0}_{-t}(x) = Y$. Hence, for each $y$,
$$
\big|\mathbb{P}(Y = y) - P^t(x, y)\big| \le \mathbb{P}(M > t).
$$
As $t \to \infty$, the right side tends to $0$ by the first part, and $P^t(x, y) \to \pi(y)$ by the convergence theorem (@thm:markov-convergence). So $\mathbb{P}(Y = y) = \pi(y)$.
:::

## Monotone chains

Step 2 runs one copy of the chain from each state. For the Ising model on $100$ vertices this is $2^{100}$ copies. Order helps.

::: definition def:mcmc-monotone-coupling (Monotone random map) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $\preceq$ be a partial order on $S$ with a least element $\hat 0$ and a greatest element $\hat 1$. A random map $f$ is monotone if $x \preceq y$ implies $f(x, u) \preceq f(y, u)$ for all inputs $u$. The coupling of the copies by a monotone map is a **monotone coupling**.
:::

::: proposition prop:mcmc-monotone (Two copies are enough) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
If $f$ is monotone, then each map $F^{0}_{-T}$ is monotone, and it is constant if and only if $F^{0}_{-T}(\hat 0) = F^{0}_{-T}(\hat 1)$.
:::

::: proof
If $g$ and $h$ keep the order, then $x \preceq y$ gives $h(x) \preceq h(y)$ and then $g(h(x)) \preceq g(h(y))$. By induction on $T$ the composition $F^{0}_{-T}$ keeps the order. If $F^{0}_{-T}(\hat 0) = F^{0}_{-T}(\hat 1) = z$, then for each $x$ we have $\hat 0 \preceq x \preceq \hat 1$, so $z \preceq F^{0}_{-T}(x) \preceq z$, and $F^{0}_{-T}(x) = z$ by antisymmetry. The converse is clear.
:::

So step 2 of @alg:mcmc-cftp runs only the top copy from $\hat 1$ and the bottom copy from $\hat 0$.

::: proposition prop:mcmc-ising-monotone (The Ising heat bath is monotone) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $\beta \ge 0$, and order the spin vectors by $\sigma \preceq \tau$ if $\sigma_v \le \tau_v$ for all $v$. Then the random map of Glauber dynamics for the Ising model is monotone, and @thm:mcmc-cftp applies with $L = n$.
:::

::: proof
Let $\sigma \preceq \tau$ and let the input be $(v, K)$. Each neighbour of $v$ has a spin in $\sigma$ at most its spin in $\tau$, so $s_v(\sigma) \le s_v(\tau)$. As $r = e^{2\beta} \ge 1$, the chance $p_v = 1 - 1/(r^{s} + 1)$ does not decrease in $s$. So $K < p_v(\sigma)$ implies $K < p_v(\tau)$: if $\sigma$ gets $+1$ at $v$, then so does $\tau$. The other spins do not change, so $f(\sigma, (v, K)) \preceq f(\tau, (v, K))$ (@fig:mcmc-ising).

The chain is irreducible, since each state can reach the state with all spins $-1$ and back, one spin at a time, and $P(\sigma, \sigma) > 0$, so it is aperiodic. Let $p^{*} = r^{\Delta}/(r^{\Delta} + 1) < 1$. With a positive chance the inputs of the times $-n, \dots, -1$ visit all $n$ vertices and all have $K \ge p^{*}$. Then each vertex gets $-1$ in its last visit, whatever the start, and $F^{0}_{-n}$ is constant.
:::

::: figure fig:mcmc-ising {fig=d15-mcmc-ising width=0.85}
One step of the heat bath on the path $P_6$ with $r = 2$, applied to two spin vectors $\sigma \preceq \tau$ with the same input: the vertex $3$ and $K = 20$, uniform in $\{0, \dots, 29\}$. In $\sigma$ the neighbours of $3$ have the spin sum $0$, and $3$ gets $+1$ if $K < 15$. In $\tau$ the sum is $2$, and $3$ gets $+1$ if $K < 24$. So $\sigma$ stays $-1$ at $3$, $\tau$ gets $+1$, and the order is kept.
:::

With $r = 2$ on a path the chances $p_v$ are $\frac15, \frac13, \frac12, \frac23, \frac45$, all multiples of $\frac{1}{30}$. So the program draws $K$ uniform in $\{0, \dots, 29\}$ and sets $+1$ if $K < 30 p_v$. This is the same map, and it is exact in integers.

```go file=examples/D15/mcmc/cftp.go region=cftp
// MonotoneCFTP runs coupling from the past for the heat bath: the moves of the times -1, -2, ... are drawn once
// and kept. For T = 1, 2, 4, ... it runs the top state (all +1) and the bottom state (all -1) from time -T to 0
// with the same moves, and it stops when the two agree at time 0. It returns the common value, the last T and the
// number of moves applied to the two copies together.
func MonotoneCFTP(g *Graph, d int, rng *rand.Rand) (sample, T, steps int) {
    var moves []Move
    top := 1<<g.N - 1
    for T = 1; ; T *= 2 {
        for len(moves) < T {
            moves = append(moves, Move{rng.IntN(g.N), rng.IntN(d)})
        }
        up, lo := top, 0
        for t := T; t >= 1; t-- {
            up = HeatBath(g, d, up, moves[t-1])
            lo = HeatBath(g, d, lo, moves[t-1])
        }
        steps += 2 * T
        if up == lo {
            return up, T, steps
        }
    }
}
```

::: example ex:mcmc-cftp-p4 (One run on the path with four vertices)
We run the program on $P_4$ with $r = 2$ and the generator `rand.NewPCG(2026, 92)`, in `TestNumbersCFTPPath4`. For $T = 1, 2, 4$ the top copy ends with $4$ spins $+1$ and the bottom copy with $1$ or none. For $T = 8$ the two copies meet at the time $-3$, both with all spins $-1$. The last three inputs then give the sample $(-1, -1, -1, +1)$ (@fig:mcmc-cftp).
:::

::: figure fig:mcmc-cftp {fig=d15-mcmc-cftp width=0.9}
The four rounds of @ex:mcmc-cftp-p4. In each round the upper line is the number of spins $+1$ of the top copy and the lower line that of the bottom copy, from the time $-T$ to the time $0$. The rounds with $T = 1, 2, 4$ end apart. In the round with $T = 8$ the lines meet at the time $-3$ and stay together.
:::

::: example ex:mcmc-cftp-p6 (Many runs on the path with six vertices)
On $P_6$ with $r = 2$ we have $\pi(\sigma) = \frac{16}{243} \, 2^{-d(\sigma)}$, where $d(\sigma)$ counts the edges with different spins. The program `TestNumbersCFTPPath6` makes $10^5$ runs with the generator `rand.NewPCG(2026, 91)`. The chi-squared statistic of the counts of the $64$ states against $\pi$ is $59.51$ with $63$ degrees of freedom, and the $95\%$ point of this law is $82.53$. The state with all spins $+1$ has the chance $\frac{16}{243} \approx 0.0658$, and it came out in a fraction $0.0666 \pm 0.0015$ of the runs (a $95\%$ interval). The final $T$ has the mean $36.57 \pm 0.13$ and was at most $256$. The two copies together made $144.26 \pm 0.54$ moves on average. For comparison, the exact mixing time of the chain is $t_{\mathrm{mix}}(\frac14) = 14$.
:::

How long does it take? Let $\ell$ be the length of the longest chain in the order, for example $\ell = n$ for spins. Let $T^{*}$ be the first time at which forward copies from $\hat 0$ and $\hat 1$ meet, which has the same law as the least $T$ with $F^{0}_{-T}$ constant, since the inputs are independent with one law. Propp and Wilson prove $\mathbb{P}(T^{*} > k) \le \ell \, \bar d(k)$ [@proppwilson1996, Theorem 5]. From this follows $\mathbb{E} T^{*} < 2 T_{\mathrm{mix}} \lceil 1 + \ln \ell \rceil$, where $T_{\mathrm{mix}}$ is the least $k$ with $\bar d(k) \le 1/e$ (@exr:mcmc-cftp-time). The doubling stops at a final $T$ less than twice the least such $T$, and the rounds together make less than $2T$ moves of each copy. So each copy makes less than four times the least such $T$ moves. The algorithm also needs no bound on $t_{\mathrm{mix}}$, but it can be slow when the chain is slow [@levin2017, Section 25.2].

A strong stationary time of P4 (@def:mixt-sst) also gives an exact sample: stop a forward run at this time. It also bounds the mixing time (@thm:mixt-sst-bound). But one must find such a time for each chain. Monotone coupling from the past needs a monotone update rule and a least and a greatest state. General coupling from the past needs only that the map $F^{0}_{-L}$ is constant with positive chance for some $L$.

::: check chk:mcmc-cftp

1. In @ex:mcmc-cftp-p4 the copies of the round with $T = 8$ meet at the time $-3$. Why is the output not their common state at this time?
2. Why does the algorithm keep $U_{-1}, \dots, U_{-T}$ when it doubles $T$?
:::
