---
title: Computing with split steps
---

The Schrödinger equation $i u_t = -u_{xx} + V u$ on the line has the solution $u(t) = e^{-itH} u(0)$ with $H = A + V$, where $A = -\frac{d^2}{dx^2}$ is the multiplier $4\pi^2 \xi^2$ and $V$ is a bounded real potential. By part 3 of @prop:sadj-sum-product, $(A + V)^* = A^* + V = A + V$, so $H$ is self-adjoint on $D(A)$, and by @thm:ston-trotter $e^{-itH} = \lim_n (e^{-itA/n} e^{-itV/n})^n$ strongly, and each factor is a multiplier, of $u$ or of its transform. On the periodic box $[-\frac L2, \frac L2)$ with $N$ points, the transform is the discrete one, as in @alg:spub-fft-calculus.

::: algorithm alg:ston-split-step (Split steps for the Schrödinger equation)
1. input: the samples $u_j = u(x_j)$ and $V_j = V(x_j)$ at $x_j = -\frac L2 + j \frac LN$, the time $t$, the number of steps $n$, and the choice of Lie or Strang
2. let $\tau = t/n$, $p_j = e^{-i\tau V_j}$ for Lie and $p_j = e^{-i\tau V_j/2}$ for Strang, and $q_k = e^{-4\pi^2 i \tau \xi_k^2}$ with $\xi_k$ as in @alg:spub-fft-calculus
3. repeat $n$ times: multiply $u_j$ by $p_j$; transform; multiply the $k$-th coefficient by $q_k$; transform back and divide by $N$; for Strang, multiply $u_j$ by $p_j$ again
4. return $u_j$
:::

The loop of step 3, from `examples/N12/stone/stone.go`:

```go file=examples/N12/stone/stone.go region=step
for j := range c {
    c[j] *= pot[j] // e^{-i h V}, with h = tau (Lie) or tau/2 (Strang)
}
_ = FFT(c, false)
for k := range c {
    c[k] *= kin[k] * scale // the multiplier e^{-i tau 4 pi^2 xi^2}
}
_ = FFT(c, true)
if s == Strang {
    for j := range c {
        c[j] *= pot[j] // the second half of the potential step
    }
}
```

Each step is unitary on the grid, since the discrete transform divided by $\sqrt N$ is unitary and the multipliers have modulus $1$. So the discrete norm is kept to rounding, and the method cannot blow up. With $P = e^{-i\tau V/2}$ and the Strang step $S = P e^{-i\tau A} P$, the Lie step is $e^{-i\tau A} P^2 = P^{-1} S P$, so
$$ (e^{-i\tau A} e^{-i\tau V})^n = P^{-1} S^n P . $$ {#eq:ston-lie-strang}
So the first-order error of the Lie step comes from the two ends, and it is $\frac{i\tau}{2} [V, e^{-itH}]$ to first order. When $V$ commutes with the exact $e^{-itH}$, the Lie step is of order $2$ as well; @exr:ston-harmonic-split meets this case.

## Tests

With $V = 0$ the only errors are those of the box. For $u = e^{-\pi x^2}$ with $L = 160$ and $N = 2048$, the solution of @eq:ston-free-gaussian at $t = 1$ and its transform are below $e^{-100}$ at the edges, and the error is below $10^{-9}$.

For the orders, the test takes the packet $e^{-x^2 + 2ix}$ in the potential $5 e^{-(x - 1)^2}$ on a box of length $40$ with $512$ points, and compares with the Strang step with $25600$ steps at $t = 1$. Doubling the steps divides the Strang error by $4.001$ (from $100$ steps) and the Lie error by $1.999$ (from $400$). @fig:ston-split-step shows a packet that hits a barrier.

::: figure fig:ston-split-step {fig=n12-ston-split-step width=0.95}
(a) $|u(t, x)|^2$ for the packet $e^{-(x + 10)^2/4 + 2ix}$ and the barrier $V = 4 e^{-x^2}$ (a quarter of it dashed) at $t = 0$, $1.5$, $2.5$, $3.5$ and $5$. (b) The squared norm, relative to $t = 0$, and its fractions on $x < 0$ and $x > 0$.
:::

## Time means

For a pure point measure $\mu = \sum_j w_j \delta_{\lambda_j}$ the time mean of Wiener's theorem has a closed form. Expanding the square, as in the proof of @thm:ston-wiener, and taking real parts,
$$ \frac1T \int_0^T | \sum_j w_j e^{-it\lambda_j} |^2 dt = \sum_{j, k} w_j w_k \operatorname{sinc}( T (\lambda_j - \lambda_k) ) , \qquad \operatorname{sinc} y = \frac{\sin y}{y} , $$ {#eq:ston-time-mean}
with $\operatorname{sinc} 0 = 1$. As $T \to \infty$ only the pairs with $\lambda_j = \lambda_k$ survive, which is @eq:ston-wiener. The other terms decay like $1/T$, so for $|\lambda_j - \lambda_k| = \delta$ the mean settles only when $T \gg 1/\delta$.

::: algorithm alg:ston-time-mean (The time mean of a pure point measure)
1. input: the weights $w_j \ge 0$, the points $\lambda_j$, and $T > 0$
2. sum $w_j w_k \operatorname{sinc}(T(\lambda_j - \lambda_k))$ over all pairs $j, k$
3. return the sum
:::

```go file=examples/N12/stone/stone.go region=mean
sum := 0.0
for j := range w {
    for k := range w {
        y := T * (lambda[j] - lambda[k])
        sinc := 1.0
        if y != 0 {
            sinc = math.Sin(y) / y
        }
        sum += w[j] * w[k] * sinc
    }
}
```

For the oscillator vector of @ex:ston-oscillator-returns the formula gives $\frac12 + \frac{\sin 4\pi T}{8\pi T}$, the mean of $\cos^2(2\pi t)$, and the test checks this to $10^{-14}$.

::: check chk:ston-computing
1. Show that the discrete transform divided by $\sqrt N$ is unitary on $\mathbb{C}^N$, and deduce that each split step keeps the discrete norm.
2. Use @eq:ston-time-mean to find the time mean over $[0, T]$ for $w = (\frac12, \frac12)$ and $\lambda = (0, \delta)$, and show that it is within $0.01$ of its limit for every $T \ge 50/\delta$.
:::
