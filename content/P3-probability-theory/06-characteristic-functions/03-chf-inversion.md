---
title: The inversion formula and uniqueness
---

Let $U_1$ and $U_2$ be independent and uniform on $[0, 1]$. The sum $U_1 + U_2$ has the triangle density, which rises from $0$ at $x = 0$ to $1$ at $x = 1$ and falls to $0$ at $x = 2$. By @prop:chf-basic and @prop:chf-sum, its characteristic function is
$$ \varphi(t) = \Big( \frac{e^{it} - 1}{it} \Big)^2 . $$
Can we get the triangle back from $\varphi$? Try the truncated integral
$$ f_T(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \varphi(t) \, dt . $$
The Go program computes it with the trapezoid rule and compares it with the triangle on $[-0.5, 2.5]$. The largest gap is $0.10449$ for $T = 5$, $0.03320$ for $T = 20$ and $0.00633$ for $T = 100$. The worst point is the top corner $x = 1$, where $f_{100}(1) = 0.99367$. At $x = 0.5$ and $x = 1.5$ the value is $0.5$ to five places. @fig:chf-inversion draws the triangle and $f_T$ for $T = 2$, $5$ and $20$.

::: figure fig:chf-inversion {fig=p3-chf-inversion width=0.8}
The triangle density of $U_1 + U_2$ (dashed) and the truncated inversion integrals $f_T$ for $T = 2$, $5$ and $20$. As $T$ grows, $f_T$ approaches the triangle. The small waves stay near the three corners, where the density is not smooth.
:::

The gap falls like $1/T$. Indeed $\lvert e^{it} - 1 \rvert = 2 \lvert \sin(t/2) \rvert \le 2$, so $\lvert \varphi(t) \rvert \le 4/t^2$, and the part of the integral with $\lvert t \rvert > T$ is at most $\frac{1}{2\pi} \cdot 2 \int_T^\infty 4 t^{-2} \, dt = \frac{4}{\pi T}$. This bound is $0.255$, $0.0637$ and $0.0127$ for $T = 5$, $20$ and $100$, about twice the measured gaps. This section proves that the integral always gives the law back, also for laws with no density.

## The sine integral

::: lemma lem:chf-sine-integral (The sine integral)
Let $S(T) = \int_0^T \frac{\sin x}{x} \, dx$ for $T \ge 0$. Then $\lvert S(T) \rvert \le 4$ for all $T$, and $S(T) \to \frac{\pi}{2}$ as $T \to \infty$. For real $\theta$ and $T \ge 0$,
$$ \int_0^T \frac{\sin \theta x}{x} \, dx = \operatorname{sgn}(\theta) \, S(\lvert \theta \rvert T) , $$
where $\operatorname{sgn}(\theta)$ is $1$, $0$ or $-1$ as $\theta$ is positive, zero or negative.
:::

::: proof
The limit $S(T) \to \frac{\pi}{2}$ is @exr:mct-sinc-limit. Its part 1 with $h(x) = 1/x$ gives $\lvert S(T') - S(T) \rvert \le 2/T$ for $T' > T > 0$, so $\lvert S(T) - \frac{\pi}{2} \rvert \le 2/T$. Thus $\lvert S(T) \rvert \le \frac{\pi}{2} + 2 < 4$ for $T \ge 1$. For $T < 1$, $\lvert \sin x / x \rvert \le 1$ gives $\lvert S(T) \rvert \le 1$. For $\theta > 0$, put $y = \theta x$. For $\theta < 0$, use $\sin(\theta x) = -\sin(\lvert \theta \rvert x)$. For $\theta = 0$ both sides are $0$.
:::

::: lean lem:chf-sine-integral
:::

## The inversion formula

::: theorem thm:chf-inversion (The inversion formula)
Let $\mu$ be a probability on $\mathbb{R}$ with the characteristic function $\varphi$. For real $a < b$,
$$ \lim_{T \to \infty} \frac{1}{2\pi} \int_{-T}^{T} \frac{e^{-ita} - e^{-itb}}{it} \, \varphi(t) \, dt = \mu\big((a, b)\big) + \tfrac12 \mu(\{a\}) + \tfrac12 \mu(\{b\}) . $$
At $t = 0$ the fraction has the value $b - a$, its limit.
:::

::: lean thm:chf-inversion
:::

We call this formula the **inversion formula**. Lévy proved it in 1925. The fraction is an integral over $[a, b]$:
$$ \frac{e^{-ita} - e^{-itb}}{it} = \int_a^b e^{-itu} \, du . $$
So the formula says, formally, that the mass of $(a, b)$ is the integral over $[a, b]$ of $\frac{1}{2\pi} \int e^{-itu} \varphi(t) \, dt$. The limit in $T$ and the half masses at the ends make it true for every law.

::: proof
Let $I_T$ be the integral on the left, without the factor $\frac{1}{2\pi}$, and let $k(t) = \int_a^b e^{-itu} \, du$. By @lem:chf-modulus, $\lvert k(t) \rvert \le b - a$. Write $\varphi(t) = \int e^{itx} \, d\mu(x)$. The function $(t, x) \mapsto k(t) e^{itx}$ is continuous and bounded by $b - a$ on $[-T, T] \times \mathbb{R}$. This set has the finite product measure $2T$ for the Lebesgue measure times $\mu$. So Fubini's theorem (@thm:fub-fubini), applied to the real and imaginary parts, lets us exchange the integrals:
$$ I_T = \int_{\mathbb{R}} \Big( \int_{-T}^{T} \frac{e^{it(x - a)} - e^{it(x - b)}}{it} \, dt \Big) \, d\mu(x) . $$
In the inner integral, put together the values at $t$ and $-t$. For real $c$, $\frac{e^{itc} - e^{-itc}}{it} = \frac{2 \sin tc}{t}$ by @lem:chf-complex-exp. So the inner integral is
$$ J_T(x) = 2 \int_0^T \frac{\sin t(x - a)}{t} \, dt - 2 \int_0^T \frac{\sin t(x - b)}{t} \, dt = 2 \operatorname{sgn}(x - a) S(\lvert x - a \rvert T) - 2 \operatorname{sgn}(x - b) S(\lvert x - b \rvert T) $$
by @lem:chf-sine-integral. Thus $\lvert J_T(x) \rvert \le 16$ for all $x$ and $T$, and as $T \to \infty$,
$$ J_T(x) \to \pi \big( \operatorname{sgn}(x - a) - \operatorname{sgn}(x - b) \big) = \begin{cases} 0 & x < a \text{ or } x > b , \\ \pi & x = a \text{ or } x = b , \\ 2\pi & a < x < b . \end{cases} $$
By the bounded convergence theorem (@cor:mct-bounded) along any sequence $T_n \to \infty$, $I_T \to 2\pi \mu((a, b)) + \pi \mu(\{a\}) + \pi \mu(\{b\})$. Divide by $2\pi$.
:::

## Uniqueness

::: theorem thm:chf-uniqueness (The characteristic function fixes the law)
If two probabilities $\mu$ and $\nu$ on $\mathbb{R}$ have the same characteristic function, then $\mu = \nu$. So two random variables with the same characteristic function have the same law.
:::

::: proof
A probability has fewer than $n$ points with the mass more than $1/n$. So the set $A$ of the points with $\mu(\{x\}) > 0$ or $\nu(\{x\}) > 0$ is countable. Its complement $D$ is dense in $\mathbb{R}$, since no interval is countable. For $a < b$ in $D$, the right side of @thm:chf-inversion is $\mu((a, b])$ for $\mu$ and $\nu((a, b])$ for $\nu$, and the left sides are equal. So $\mu((a, b]) = \nu((a, b])$.

Fix $b \in D$ and let $a_n \in D$ decrease to $-\infty$. By the continuity of measures from below, $\mu((-\infty, b]) = \lim_n \mu((a_n, b]) = \nu((-\infty, b])$. So the distribution functions $F_\mu$ and $F_\nu$ agree on $D$. For any $x$, choose $b_n \in D$ decreasing to $x$. Both functions are continuous from the right, so $F_\mu(x) = F_\nu(x)$. By @thm:pspace-law-unique, $\mu = \nu$.
:::

::: lean thm:chf-uniqueness
:::

So @prop:chf-sum now proves facts about laws. The sum of independent Poisson variables with the means $\lambda$ and $\kappa$ is Poisson with the mean $\lambda + \kappa$. The sum of independent normal variables $N(m_1, s_1^2)$ and $N(m_2, s_2^2)$ is $N(m_1 + m_2, s_1^2 + s_2^2)$, since $e^{itm_1 - s_1^2 t^2/2} e^{itm_2 - s_2^2 t^2/2}$ is the characteristic function of that law. Also, $\varphi$ is real if and only if $X$ and $-X$ have the same law, by part 2 of @prop:chf-basic.

## Integrable characteristic functions

::: proposition prop:chf-density (A density from an integrable characteristic function)
If $\int_{\mathbb{R}} \lvert \varphi(t) \rvert \, dt < \infty$, then $\mu$ has a bounded continuous density
$$ f(x) = \frac{1}{2\pi} \int_{\mathbb{R}} e^{-itx} \varphi(t) \, dt . $$
:::

::: proof
Let $C = \int \lvert \varphi \rvert$. The function $x \mapsto e^{-itx} \varphi(t)$ is continuous in $x$, with the envelope $\lvert \varphi(t) \rvert$. By @thm:mct-parameter-continuity, applied to the real and imaginary parts, $f$ is continuous, and $\lvert f \rvert \le C / (2\pi)$.

In @thm:chf-inversion the integrand is at most $(b - a) \lvert \varphi(t) \rvert$, an integrable function. By the dominated convergence theorem (@thm:mct-dominated), the limit is the integral over $\mathbb{R}$:
$$ \mu\big((a, b)\big) + \tfrac12 \mu(\{a\}) + \tfrac12 \mu(\{b\}) = \frac{1}{2\pi} \int_{\mathbb{R}} \Big( \int_a^b e^{-itu} \, du \Big) \varphi(t) \, dt . $$ {#eq:chf-inversion-integrable}
The right side is at most $(b - a) C / (2\pi)$. Fix $a$ and let $b$ decrease to $a$. The left side is at least $\frac12 \mu(\{a\})$, so $\mu(\{a\}) = 0$. Thus $\mu$ has no atoms. On $[a, b] \times \mathbb{R}$, the integrand $e^{-itu} \varphi(t)$ is bounded by $\lvert \varphi(t) \rvert$, which is integrable, so @thm:fub-fubini exchanges the integrals in @eq:chf-inversion-integrable:
$$ \mu\big((a, b]\big) = \int_a^b f(u) \, du . $$
The left side is real and at least $0$ for all $a < b$. Since $f$ is continuous, its imaginary part is $0$ and $f \ge 0$: otherwise a short interval would give an integral that is not real, or negative. Let $\lambda_f(B) = \int_B f \, du$. Letting $a \to -\infty$ and $b \to \infty$, by the monotone convergence theorem (@thm:mct-monotone), gives $\lambda_f(\mathbb{R}) = 1$. So $\lambda_f$ and $\mu$ are probabilities that agree on the π-system of the intervals $(a, b]$. By @thm:pspace-law-unique, $\mu = \lambda_f$.
:::

::: lean prop:chf-density
:::

The uniform law on $[-1, 1]$ has a density, but $\int \lvert \sin t / t \rvert \, dt = \infty$ (@prop:lint-sinc). So the condition is sufficient and not necessary. A density with a jump cannot have an integrable $\varphi$, since the density of @prop:chf-density is continuous.

::: example ex:chf-laplace-cauchy (The Cauchy characteristic function)
The Laplace law has the density $\frac12 e^{-\lvert x \rvert}$. It is the law of $\varepsilon E$, where $E$ is exponential with the mean $1$ and $\varepsilon = \pm 1$ is an independent fair sign. So its characteristic function is the mean of those of $E$ and $-E$:
$$ \varphi(t) = \frac12 \Big( \frac{1}{1 - it} + \frac{1}{1 + it} \Big) = \frac{1}{1 + t^2} . $$
This is integrable, with $\int \frac{dt}{1 + t^2} = \pi$. By @prop:chf-density, for all $x$,
$$ \frac12 e^{-\lvert x \rvert} = \frac{1}{2\pi} \int_{\mathbb{R}} \frac{e^{-itx}}{1 + t^2} \, dt , \qquad \text{so} \qquad e^{-\lvert s \rvert} = \int_{\mathbb{R}} e^{its} \, \frac{1}{\pi (1 + t^2)} \, dt $$
with $s = -x$. The right side is the characteristic function of the standard Cauchy law at $s$. This proves the last row of @prop:chf-table. The roles of the two laws are exchanged: each density is, up to a constant, the characteristic function of the other.
:::

## Atoms

::: proposition prop:chf-atoms (The atoms from the characteristic function)
For each real $a$,
$$ \mu(\{a\}) = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} e^{-ita} \varphi(t) \, dt . $$
:::

::: proof
By Fubini's theorem as in the proof of @thm:chf-inversion, the right side before the limit is $\int g_T(x - a) \, d\mu(x)$, where $g_T(0) = 1$ and
$$ g_T(y) = \frac{1}{2T} \int_{-T}^{T} e^{ity} \, dt = \frac{\sin Ty}{Ty} \qquad (y \ne 0) . $$
Thus $\lvert g_T \rvert \le 1$ and $g_T(y) \to 0$ for $y \ne 0$. By the bounded convergence theorem the limit is $\mu(\{a\})$.
:::

::: lean prop:chf-atoms
:::

For the Bernoulli law with $p = 0.3$ and $a = 1$, $e^{-it} \varphi(t) = 0.7 e^{-it} + 0.3$, and the mean over $[-T, T]$ is $0.3 + 0.7 \frac{\sin T}{T}$. It tends to $0.3$, the mass at $1$. For a law with a density, every limit is $0$.

## Inversion on a computer

::: algorithm alg:chf-inversion (Numerical inversion) {lean="none: checked by the Go tests"}
Given $\varphi$, a point $x$, a cut $T$ and a number $m$ of steps, return the trapezoid rule for $\frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \varphi(t) \, dt$ with the step $h = 2T/m$, keeping the real part.

```go file=examples/P3/charfn/charfn.go region=inversion
h := 2 * T / float64(m)
s := 0.0
for j := 0; j <= m; j++ {
    t := -T + h*float64(j)
    w := 1.0
    if j == 0 || j == m {
        w = 0.5
    }
    s += w * real(cmplx.Exp(complex(0, -t*x))*phi(t))
}
return s * h / (2 * math.Pi)
```
:::

The result has two errors: the cut, which is at most $\frac{1}{2\pi} \int_{\lvert t \rvert > T} \lvert \varphi \rvert$, and the trapezoid rule. For the standard normal law, $T = 10$ and $m = 2000$, the Go program gives $0.398942$, $0.241971$ and $0.053991$ at $x = 0$, $1$ and $2$. These agree with $e^{-x^2/2} / \sqrt{2\pi}$ to all six places, since $e^{-t^2/2}$ is less than $10^{-21}$ for $\lvert t \rvert > 10$.

::: check chk:chf-inversion
1. Which law has the characteristic function $\cos t$? Use @thm:chf-uniqueness.
2. Is the characteristic function of the Poisson law integrable on $\mathbb{R}$? What does @prop:chf-atoms give for it at $a = 0$?
3. The uniform law on $[-1, 1]$ has a density, but $\sin t / t$ is not integrable. Does this contradict @prop:chf-density?
:::
