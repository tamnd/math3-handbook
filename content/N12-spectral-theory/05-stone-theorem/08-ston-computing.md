---
title: Computing with split steps
---

The Schrödinger equation $i u_t = -u_{xx} + V u$ on the line has the solution $u(t) = e^{-itH} u(0)$ with $H = A + V$, where $A = -\frac{d^2}{dx^2}$ is the multiplier $4\pi^2 \xi^2$ and $V$ is a bounded real potential. Then $H$ is self-adjoint on $H^2(\mathbb{R})$ by @prop:sadj-sum-product, and @thm:ston-trotter, with $t$ replaced by $-t$, gives $e^{-itH} = \lim_n (e^{-itA/n} e^{-itV/n})^n$ strongly. Each factor is easy on a computer: $e^{-i\tau V}$ multiplies the values of $u$ by $e^{-i\tau V(x)}$, and $e^{-i\tau A}$ multiplies the transform by $e^{-4\pi^2 i \tau \xi^2}$. On the periodic box $[-\frac L2, \frac L2)$ with $N$ points, the transform is the discrete one, as in @alg:spub-fft-calculus.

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

Each step is unitary on the grid, since the discrete transform divided by $\sqrt N$ is unitary and the multipliers have modulus $1$. So the discrete norm $(h \sum_j |u_j|^2)^{1/2}$, with $h = L/N$, is kept to rounding, and the method cannot blow up. The two steps are close relatives: with $P = e^{-i\tau V/2}$ and the Strang step $S = P e^{-i\tau A} P$, the Lie step is $e^{-i\tau A} P^2 = P^{-1} S P$, so
$$ (e^{-i\tau A} e^{-i\tau V})^n = P^{-1} S^n P . $$ {#eq:ston-lie-strang}
The Lie product is the Strang product conjugated by an operator within $O(\tau)$ of $I$. So the error of order $1$ of the Lie step comes from the two ends, and it is $\frac{i\tau}{2} [V, e^{-itH}]$ to first order. When $V$ commutes with the exact $e^{-itH}$, the Lie step is of order $2$ as well; @exr:ston-harmonic-split meets this case.

## Tests

With $V = 0$ both steps are the exact multiplier of the box, and the only errors are those of the box itself. For $u = e^{-\pi x^2}$ on a box of length $L = 160$ with $N = 2048$ points, the solution at $t = 1$ has the width $(1 + 16\pi^2)^{1/2} \approx 12.6$ of @eq:ston-free-gaussian, so it is below $e^{-100}$ at the ends of the box, and its transform $e^{-\pi(1 + 4\pi i)\xi^2}$ is below $e^{-100}$ at the largest frequency $N/2L = 6.4$. The test of the package finds a maximum error below $10^{-9}$ against the exact formula.

For the orders, the test takes the packet $e^{-x^2 + 2ix}$ in the potential $5 e^{-(x - 1)^2}$ on a box of length $40$ with $512$ points, and compares with the Strang step with $25600$ steps at $t = 1$. The Strang errors in the discrete norm are $1.125 \cdot 10^{-4}$ with $100$ steps and $2.812 \cdot 10^{-5}$ with $200$, a ratio of $4.001$. The Lie errors are $3.568 \cdot 10^{-3}$ with $400$ steps and $1.785 \cdot 10^{-3}$ with $800$, a ratio of $1.999$. The test asks for the ratios $4$ and $2$ within $5$ percent. @fig:ston-split-step shows a packet that hits a barrier, computed in the same way.

::: figure fig:ston-split-step {fig=n12-ston-split-step width=0.95}
(a) The density $|u(t, x)|^2$ of the packet $e^{-(x + 10)^2/4 + 2ix}$ in the barrier $V = 4 e^{-x^2}$ (dashed), at $t = 0$, $1.5$, $2.5$, $3.5$ and $5$: the packet splits into a reflected and a transmitted part. (b) The norm of the computed solution, constant to rounding, and the masses on $x < 0$ and $x > 0$.
:::

## Time means

For a pure point measure $\mu = \sum_j w_j \delta_{\lambda_j}$ the time mean of Wiener's theorem has a closed form. Expanding the square, as in the proof of @thm:ston-wiener, and taking real parts,
$$ \frac1T \int_0^T \Big| \sum_j w_j e^{-it\lambda_j} \Big|^2 dt = \sum_{j, k} w_j w_k \operatorname{sinc}\big( T (\lambda_j - \lambda_k) \big) , \qquad \operatorname{sinc} y = \frac{\sin y}{y} , $$ {#eq:ston-time-mean}
with $\operatorname{sinc} 0 = 1$. As $T \to \infty$ only the pairs with $\lambda_j = \lambda_k$ survive, which is @eq:ston-wiener. The terms with $\lambda_j \ne \lambda_k$ decay like $1/T$, so close eigenvalues make the convergence slow: for $|\lambda_j - \lambda_k| = \delta$ the mean has not settled until $T \gg 1/\delta$.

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
