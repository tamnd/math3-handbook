---
title: The heat equation on the circle
---

N2 derived the [[heat-equation|heat equation]] $\kappa T_t = k \Delta T$ (@eq:sg-heat) for the temperature $T$ of a body. In a thin ring of radius $1$ the temperature depends only on the angle $\theta$ and the time $t$, and the Laplacian becomes the second derivative in $\theta$. A choice of the unit of time makes $k/\kappa = 1$. So the temperature $u(\theta, t)$ obeys @eq:fser-heat, $u_t = u_{\theta\theta}$, and it has period $2\pi$ in $\theta$. This is the problem from which Fourier started [@fourier1822].

## Separation of variables

Fourier looked for solutions of the form $u = a(t) b(\theta)$. Then $a' b = a b''$, so $a'/a = b''/b$ wherever neither vanishes. The left side depends only on $t$ and the right side only on $\theta$, so both equal a constant $-\lambda$. A solution of $b'' = -\lambda b$ with period $2\pi$ exists only for $\lambda = n^2$ with $n$ an integer, and then $b = e^{in\theta}$ and $e^{-in\theta}$ span the solutions. Then $a = e^{-n^2 t}$. These are the eigenvalues $n^2$ of $-\frac{d^2}{d\theta^2}$ from Section 4.2. A sum of solutions is a solution, and the initial values $u(\theta, 0) = f(\theta)$ require the coefficients $\hat f(n)$. This gives the series @eq:fwrk-heat-series.

The argument guesses the form of the solution. The next theorem proves that the series is a solution, and that there is no other.

::: theorem thm:fwrk-heat (The heat equation on the circle)
Let $f$ be continuous on $\mathbb{T}$ with $\sum_n |\hat f(n)| < \infty$. Define $u$ by @eq:fwrk-heat-series for $t > 0$, and put $u(\theta, 0) = f(\theta)$.

1. The function $u$ has partial derivatives of all orders on $\mathbb{T} \times (0, \infty)$, obtained term by term, and $u_t = u_{\theta\theta}$ there.
2. $u(\cdot, t) \to f$ uniformly as $t \to 0$, and $u$ is continuous on $\mathbb{T} \times [0, \infty)$.
3. If $f$ is real, then $\min f \le u \le \max f$.
4. Let $v$ be continuous on $\mathbb{T} \times [0, \infty)$ with $v(\cdot, 0) = f$, and let $v_t$, $v_\theta$ and $v_{\theta\theta}$ be continuous on $\mathbb{T} \times (0, \infty)$ with $v_t = v_{\theta\theta}$. Then $v = u$.
:::

::: proof
Part 1. Fix $t_0 > 0$ and integers $j, l \ge 0$. Differentiating the term $\hat f(n) e^{-n^2 t} e^{in\theta}$ $j$ times in $t$ and $l$ times in $\theta$ gives $\hat f(n) (-n^2)^j (in)^l e^{-n^2 t} e^{in\theta}$. By @eq:fser-coefficient-bound its absolute value is at most $\lVert f \rVert_1 |n|^{2j + l} e^{-n^2 t_0}$ for $t \ge t_0$, and these bounds have a finite sum. By the M-test (@thm:weierstrass-m-test), every differentiated series converges uniformly on $\mathbb{T} \times [t_0, \infty)$. Applying @thm:uniform-limit-derivative one variable at a time, $u$ has these partial derivatives, given by the differentiated series, and they are continuous. Each term solves the equation, since both sides give the factor $-n^2$, so $u$ does.

Part 2. By @thm:fser-absolute-convergence, $f(\theta) = \sum_n \hat f(n) e^{in\theta}$ for every $\theta$. So
$$ |u(\theta, t) - f(\theta)| \le \sum_n |\hat f(n)| \big( 1 - e^{-n^2 t} \big) . $$
Let $\varepsilon > 0$, and choose $K$ with $\sum_{|n| > K} |\hat f(n)| < \varepsilon$. The terms with $|n| \le K$ add up to at most $(1 - e^{-K^2 t}) \sum_n |\hat f(n)|$, which is below $\varepsilon$ for small $t$. So $|u(\cdot, t) - f| < 2\varepsilon$ for small $t$. Continuity at a point $(\theta_0, 0)$ follows from $|u(\theta, t) - f(\theta_0)| \le \sup |u(\cdot, t) - f| + |f(\theta) - f(\theta_0)|$, and part 1 gives continuity for $t > 0$.

Part 3. Let $M = \max f$, and let $\varepsilon, T > 0$. The function $v = u - \varepsilon t$ is continuous on the compact set $\mathbb{T} \times [0, T]$, so it has a largest value, at some $(\theta_1, t_1)$. Suppose $t_1 > 0$. As a function of $\theta$, $v(\cdot, t_1)$ has its maximum at $\theta_1$, so $v_{\theta\theta}(\theta_1, t_1) \le 0$. As a function of $t$ on $(0, T]$, $v(\theta_1, \cdot)$ has its maximum at $t_1$, so its difference quotients from the left are at least $0$, and $v_t(\theta_1, t_1) \ge 0$. Then $0 \le v_t - v_{\theta\theta} = u_t - u_{\theta\theta} - \varepsilon = -\varepsilon$ at this point, a contradiction. So $t_1 = 0$, and $u - \varepsilon t \le M$ on $\mathbb{T} \times [0, T]$. Letting $\varepsilon \to 0$ gives $u \le M$, and the same argument for $-f$ gives $u \ge \min f$.

Part 4. Fix $n$ and let $a(t) = \frac{1}{2\pi} \int_{-\pi}^{\pi} v(\theta, t) e^{-in\theta} \, d\theta$. For $t$ in a bounded open interval $J$ whose closure lies in $(0, \infty)$, $v_t$ is bounded on $\mathbb{T} \times J$ by continuity. So @thm:mct-parameter-derivative lets us differentiate under the integral. Then @prop:fser-derivative, used twice for the function $v(\cdot, t)$ of class $C^2$, gives
$$ a'(t) = \frac{1}{2\pi} \int_{-\pi}^{\pi} v_{\theta\theta}(\theta, t) e^{-in\theta} \, d\theta = -n^2 a(t) . $$
So $e^{n^2 t} a(t)$ is constant on $(0, \infty)$, and $a(t) = e^{-n^2 (t - \tau)} a(\tau)$ for $0 < \tau \le t$. The function $v$ is uniformly continuous on $\mathbb{T} \times [0, 1]$, so $a(\tau) \to \hat f(n)$ as $\tau \to 0$. Hence $a(t) = e^{-n^2 t} \hat f(n)$, which is the coefficient of $u(\cdot, t)$ by part 1. By @thm:fser-uniqueness, $v(\cdot, t) = u(\cdot, t)$.
:::

Part 1 settles the first part of @exr:fser-heat-ring, since it uses only the bound $|\hat f(n)| \le \lVert f \rVert_1$, which holds for every $f \in L^1(\mathbb{T})$. Part 3 is the maximum principle: the temperature never rises above the hottest initial point. Part 4 shows that Fourier's guess was the only possible answer. Section 4.6 extends parts 2 and 3 to every continuous $f$, with the heat kernel on the circle. Each wave decays at the rate $e^{-n^2 t}$, so the high frequencies die first, and @exr:fwrk-energy measures the decay in $L^2$.

## The square wave

The square wave $w$ of Chapter 2 has the coefficients $\frac{2}{\pi i n}$ for odd $n$ and $0$ for even $n$. Their sum is infinite, so @thm:fwrk-heat does not apply as stated. Part 1 does apply, since its proof used only the bound $|\hat w(n)| \le 1$. So the temperature that starts as $w$ is smooth for every $t > 0$:
$$ u(\theta, t) = \frac{4}{\pi} \sum_{k \text{ odd}, \, k > 0} \frac{e^{-k^2 t}}{k} \sin k\theta . $$ {#eq:fwrk-heat-square}
@fig:fwrk-heat draws it. The jumps are gone at once, the profile flattens, and for large $t$ only the first wave $\frac{4}{\pi} e^{-t} \sin\theta$ is left.

::: figure fig:fwrk-heat {fig=n8-fwrk-heat panels=1 width=0.8}
The temperature @eq:fwrk-heat-square that starts as the square wave $w$ (thin), at $t = 0.01$, $0.1$ and $1$. At $\theta = \frac{\pi}{2}$ the values are $1.00000$, $0.99911$ and $0.46835$. Every curve stays between $-1$ and $1$.
:::

## The program

The program replaces the series by a finite sum over sampled values. Let $M$ be even and $\theta_j = 2\pi j/M$. The discrete Fourier transform of the samples $f(\theta_j)$ approximates $\hat f(n)$ for $|n| < M/2$, and the factors $e^{-n^2 t}$ make the neglected terms tiny.

::: algorithm alg:fwrk-heat (The heat equation by the discrete Fourier transform)
1. input: samples $f_j = f(\theta_j)$ for $j = 0, \dots, M - 1$, with $M$ even, and a time $t > 0$
2. for $-M/2 < n \le M/2$: $c_n \leftarrow \frac1M \sum_{j} f_j e^{-in\theta_j}$
3. for $j = 0, \dots, M - 1$: $u_j \leftarrow \sum_{-M/2 < n \le M/2} e^{-n^2 t} c_n e^{in\theta_j}$
4. return $u_0, \dots, u_{M-1}$
:::

```go file=examples/N8/heat/heat.go region=heat
c := dft(f)
for k := range c {
    n := k
    if k > m/2 {
        n = k - m
    }
    c[k] *= complex(math.Exp(-float64(n*n)*t), 0)
}
u := idft(c)
```

The square wave is sampled with the value $0$ at its jumps $\theta = 0$ and $\theta = \pi$. The discrete coefficients then differ from $\hat w(n)$ by a relative error of about $(\pi n)^2/(3M^2)$ for small $n$. For $M = 1024$ the tests of the package find the values of @fig:fwrk-heat at $\theta = \frac{\pi}{2}$ to within $10^{-5}$.

::: check chk:fwrk-heat
1. Solve the heat equation on the circle with $f(\theta) = 2 + \sin\theta$. What is the limit as $t \to \infty$?
2. In part 3 of the proof, why is the function $u - \varepsilon t$ used instead of $u$?
3. Show from @eq:fwrk-heat-series that the mean $\hat u(0, t)$ does not change with $t$. What does this say about heat?
:::
