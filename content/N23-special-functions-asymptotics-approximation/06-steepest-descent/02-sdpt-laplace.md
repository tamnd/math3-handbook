---
title: Laplace's method
---

## A minimum at an end point

Let $\varphi$ be real. The integral $\int_a^b g \, e^{-x\varphi} \, dt$ lives near the point where $\varphi$ is smallest. If this point is $a$, we take $u = \varphi(t) - \varphi(a)$ as a new variable. Then the integral becomes $e^{-x\varphi(a)} \int e^{-xu} f(u) \, du$, and Watson's lemma does the rest. @fig:sdpt-laplace shows what happens. This is **Laplace's method**.

::: figure fig:sdpt-laplace {fig=n23-sdpt-laplace width=1}
Left: the function $\varphi(t) = t - \ln t$ with its minimum $\varphi(1) = 1$. Right: $e^{-x(\varphi(t) - 1)}$ for $x = 5$, $20$ and $100$, from the widest to the narrowest curve. The shaded strip is $|t - 1| \le \frac{2}{\sqrt{20}}$, two units of the scale $\frac{1}{\sqrt x}$ for $x = 20$.
:::

::: theorem thm:sdpt-laplace (Laplace's method) {lean="none: Mathlib has no expansion of an integral with a large parameter"}
Let $-\infty < a < b \le \infty$. Let $\varphi \colon (a, b) \to \mathbb{R}$ be measurable, let $g \colon (a, b) \to \mathbb{C}$, and let $\int_a^b |g| \, e^{-x\varphi} \, dt < \infty$ for $x \ge x_0$. Suppose the following.

1. The limit $\varphi(a) = \lim_{t \to a+} \varphi(t)$ is finite, and $\inf_{[c, b)} \varphi > \varphi(a)$ for each $c \in (a, b)$.
2. Near $a$ the function $\varphi$ is continuously differentiable and $g$ is continuous.
3. There are $\mu > 0$, $\alpha > 0$, real numbers $p_n$ with $p_0 > 0$, and complex numbers $q_n$ such that as $t \to a+$
$$ \varphi(t) - \varphi(a) \sim \sum_{n=0}^\infty p_n (t - a)^{n+\mu} , \qquad \varphi'(t) \sim \sum_{n=0}^\infty (n + \mu) \, p_n (t - a)^{n+\mu-1} , $$
$$ g(t) \sim \sum_{n=0}^\infty q_n (t - a)^{n+\alpha-1} . $$ {#eq:sdpt-hypothesis}

Then as $x \to \infty$
$$ \int_a^b g(t) \, e^{-x\varphi(t)} \, dt \sim e^{-x\varphi(a)} \sum_{n=0}^{\infty} \Gamma \Big( \frac{n + \alpha}{\mu} \Big) \, c_n \, x^{-(n+\alpha)/\mu} , \qquad c_0 = \frac{q_0}{\mu \, p_0^{\alpha/\mu}} . $$ {#eq:sdpt-laplace}
The number $c_n$ is $\frac1\mu$ times the coefficient of $\tau^n$ in the power series
$$ \big( q_0 + q_1 \tau + q_2 \tau^2 + \cdots \big) \big( p_0 + p_1 \tau + p_2 \tau^2 + \cdots \big)^{-(n+\alpha)/\mu} . $$ {#eq:sdpt-cn}
:::

The expansion of $\varphi'$ is a hypothesis of its own, because an expansion cannot always be differentiated. In @eq:sdpt-cn the second factor is $p_0^{-(n+\alpha)/\mu}$ times a binomial series in $\frac{p_1}{p_0} \tau + \frac{p_2}{p_0} \tau^2 + \cdots$, so the coefficient of $\tau^n$ uses only $p_0, \dots, p_n$ and $q_0, \dots, q_n$. For $n = 1$ and $n = 2$ we get
$$ c_1 = \frac{1}{\mu \, p_0^{(\alpha+1)/\mu}} \Big( q_1 - \frac{\alpha + 1}{\mu} \cdot \frac{p_1 q_0}{p_0} \Big) , $$ {#eq:sdpt-c1}
$$ c_2 = \frac{1}{\mu \, p_0^{(\alpha+2)/\mu}} \Big( q_2 - \frac{\alpha + 2}{\mu} \cdot \frac{p_1 q_1 + p_2 q_0}{p_0} + \frac{(\alpha + 2)(\alpha + 2 + \mu)}{2\mu^2} \cdot \frac{p_1^2 q_0}{p_0^2} \Big) . $$ {#eq:sdpt-c2}

The proof has four steps: a bound for the part of the integral away from $a$, the new variable, its expansion, and the formula for $c_n$.

::: proof
Write $\tau = t - a$.

*Away from $a$.* Let $c \in (a, b)$ and $m = \inf_{[c, b)} \varphi - \varphi(a) > 0$. For $x \ge x_0$ and $t \in [c, b)$ we have $(x - x_0) \varphi(t) \ge (x - x_0)(\varphi(a) + m)$. So
$$ \Big| \int_c^b g \, e^{-x\varphi} \, dt \Big| \le e^{-(x - x_0)(\varphi(a) + m)} \int_c^b |g| \, e^{-x_0 \varphi} \, dt = O \big( e^{-x\varphi(a)} e^{-xm} \big) . $$ {#eq:sdpt-rest}
This is smaller than each term of @eq:sdpt-laplace, so we have to study $\int_a^c$ only. We may choose $c$ as close to $a$ as we like.

*The new variable.* By hypothesis $\tau^{1-\mu} \varphi'(t) \to \mu p_0 > 0$. So there is a $c$ such that $\varphi$ is continuously differentiable with $\varphi' > 0$, and $g$ is continuous, on $(a, c]$. Let $U = \varphi(c) - \varphi(a)$. The map $t \mapsto u = \varphi(t) - \varphi(a)$ sends $(a, c]$ onto $(0, U]$, and its inverse is continuously differentiable. We substitute (@thm:substitution) on $[a', c]$ and let $a' \to a$. With $f(u) = g(t)/\varphi'(t)$ for $u \le U$ and $f(u) = 0$ for $u > U$ this gives
$$ \int_a^c g \, e^{-x\varphi} \, dt = e^{-x\varphi(a)} \int_0^\infty e^{-xu} f(u) \, du . $$
The function $f$ is integrable, since $\int |f| \, du = \int_a^c |g| \, dt$ and $g(t) = O(\tau^{\alpha - 1})$.

*The expansion of $f$.* We use the operations of @prop:asxp-algebra for expansions in powers of $\tau \to 0+$, that is with $\tau$ in place of $\frac1z$. Let $v = u^{1/\mu}$. Then
$$ v = \tau \, \Big( \frac{u}{\tau^\mu} \Big)^{1/\mu} = p_0^{1/\mu} \, \tau \, (1 + \eta)^{1/\mu} , \qquad \eta \sim \sum_{n \ge 1} \frac{p_n}{p_0} \, \tau^n . $$
Since $\eta \to 0$, we may put $\eta$ into the Taylor polynomials of $(1 + \eta)^{1/\mu}$. So $v \sim s_0 \tau + s_1 \tau^2 + \cdots$ with $s_0 = p_0^{1/\mu} > 0$.

We invert this. Fix $N$, and let $P(\tau) = s_0 \tau + \cdots + s_{N-1} \tau^N$. There is a polynomial $B(v) = b_1 v + \cdots + b_N v^N$ with $B(P(\tau)) = \tau + O(\tau^{N+1})$: the coefficient of $\tau$ gives $b_1 = \frac{1}{s_0}$, and then the coefficient of $\tau^k$ gives $b_k$ from $b_1, \dots, b_{k-1}$. Now $v = P(\tau) + O(\tau^{N+1})$. So $B(v) = \tau + O(\tau^{N+1})$. As $\tau = O(v)$, we have $\tau = B(v) + O(v^{N+1})$, and $\tau \sim \sum_{n \ge 1} b_n v^n$.

By @eq:sdpt-hypothesis and part 3 of @prop:asxp-algebra, $f(u) = \tau^{\alpha - \mu} R(\tau)$ with $R(\tau) \sim \frac{q_0}{\mu p_0} + \cdots$ in powers of $\tau$. We put the expansion of $\tau$ into it. The quotient $\frac\tau v \to b_1 > 0$ has an expansion in powers of $v$, and so has its power with the exponent $\alpha - \mu$. So there are numbers $c_n$ with
$$ f(u) \sim v^{\alpha - \mu} \sum_{n=0}^\infty c_n v^n = \sum_{n=0}^{\infty} c_n u^{(n+\alpha)/\mu - 1} \qquad (u \to 0+) . $$
Watson's lemma (@thm:asxp-watson) with $\lambda_n = \frac{n + \alpha}{\mu}$ gives @eq:sdpt-laplace.

*The formula for $c_n$.* By the construction $c_n$ depends only on $p_0, \dots, p_n$ and $q_0, \dots, q_n$. So we may assume that $p(\tau) = \sum p_k \tau^k$ and $q(\tau) = \sum q_k \tau^k$ are polynomials with $\varphi(t) - \varphi(a) = \tau^\mu p(\tau)$ and $g(t) = \tau^{\alpha - 1} q(\tau)$. Then $v = \tau p(\tau)^{1/\mu}$ is holomorphic near $\tau = 0$ with $v'(0) \ne 0$. So $f(u) \, v^{\mu - \alpha}$ is a holomorphic function of $v$ near 0 with the convergent series $\sum c_k v^k$. From $g \, dt = f \, du$ and $du = \mu v^{\mu - 1} \, dv$ we get
$$ \tau^{\alpha - 1} q(\tau) = \mu \sum_{k \ge 0} c_k \, v^{k + \alpha - 1} \, \frac{dv}{d\tau} . $$
We divide by $v^{n + \alpha} = \tau^{n + \alpha} p(\tau)^{(n + \alpha)/\mu}$:
$$ \tau^{-n-1} q(\tau) \, p(\tau)^{-(n + \alpha)/\mu} = \mu \sum_{k \ge 0} c_k \, v^{k - n - 1} \, \frac{dv}{d\tau} . $$
We compare the residues at $\tau = 0$. For $k \ne n$ the term on the right is the derivative of $\frac{v^{k-n}}{k-n}$, so its residue is 0. For $k = n$ it is $\frac1v \frac{dv}{d\tau}$ with the residue 1 (@prop:argp-log-derivative-residues). So $\mu c_n$ is the residue on the left, and this is the coefficient of $\tau^n$ in $q \, p^{-(n+\alpha)/\mu}$. For $n = 0$ this gives $c_0$.
:::

If only the first $N$ terms of the expansions in @eq:sdpt-hypothesis are known, with errors $O(\tau^{N + \mu})$, $O(\tau^{N+\mu-1})$ and $O(\tau^{N+\alpha-1})$, then the proof gives the first $N$ terms of @eq:sdpt-laplace.

::: example ex:sdpt-one-side (One side of a peak)
Let $\varphi(t) = t - \ln(1 + t)$ on $(0, \infty)$ and $g = 1$. Here $\varphi(t) = \frac{t^2}2 - \frac{t^3}3 + \frac{t^4}4 - \cdots$ near 0. So $\mu = 2$, $\alpha = 1$, $p_0 = \frac12$, $p_1 = -\frac13$, $p_2 = \frac14$ and $q_0 = 1$, $q_1 = q_2 = 0$. The formulas give $c_0 = \frac{1}{\sqrt2}$, $c_1 = \frac23$ and $c_2 = \frac{\sqrt2}{12}$. With $\Gamma(\frac12) = \sqrt\pi$, $\Gamma(1) = 1$ and $\Gamma(\frac32) = \frac{\sqrt\pi}2$,
$$ \int_0^\infty e^{-x(t - \ln(1 + t))} \, dt = \sqrt{\frac{\pi}{2x}} + \frac{2}{3x} + \frac{\sqrt{2\pi}}{24 \, x^{3/2}} + O(x^{-2}) . $$ {#eq:sdpt-one-side}
For $x = 10$ the three terms are $0.396333$, $0.066667$ and $0.003303$ with the sum $0.466302$, and the integral is $0.466022$.
:::

## A minimum inside the interval

At an interior minimum both sides contribute. The terms of order $\frac1x$ of the two sides cancel, and the next correction has a factor $\frac1x$ against the leading term.

::: corollary cor:sdpt-interior (A minimum inside the interval) {lean="none: rests on thm:sdpt-laplace"}
Let $-\infty \le a < c < b \le \infty$. Let $\varphi \colon (a, b) \to \mathbb{R}$ be measurable, let $g \colon (a, b) \to \mathbb{C}$, and let $\int_a^b |g| \, e^{-x\varphi} \, dt < \infty$ for $x \ge x_0$. Let $\varphi$ and $g$ be smooth near $c$ with $\varphi''(c) > 0$. For each $\delta > 0$ let the infimum of $\varphi$ over the points with $|t - c| \ge \delta$ be larger than $\varphi(c)$. Then as $x \to \infty$
$$ \int_a^b g \, e^{-x\varphi} \, dt = e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x \varphi''(c)}} \Big( g(c) + \frac Ax + O \Big( \frac{1}{x^2} \Big) \Big) , $$ {#eq:sdpt-interior}
where, with $\varphi_k = \varphi^{(k)}(c)$,
$$ A = \frac{g''(c)}{2\varphi_2} - \frac{g'(c) \, \varphi_3}{2\varphi_2^2} - \frac{g(c) \, \varphi_4}{8\varphi_2^2} + \frac{5 \, g(c) \, \varphi_3^2}{24 \varphi_2^3} . $$ {#eq:sdpt-correction}
The bracket has a full expansion in powers of $\frac1x$.
:::

::: proof
Since $\varphi$ is smallest at $c$, $\varphi'(c) = 0$. We use @thm:sdpt-laplace on both sides of $c$. On $(c, b)$ we have $\mu = 2$, $\alpha = 1$, $p_n = \frac{\varphi_{n+2}}{(n+2)!}$ and $q_n = \frac{g^{(n)}(c)}{n!}$ by Taylor's formula for $\varphi$, $\varphi'$ and $g$. Let $c_n$ be the coefficients. On the other side we substitute $t = c - \tau$, and $p_n$ and $q_n$ change into $(-1)^n p_n$ and $(-1)^n q_n$. By @eq:sdpt-cn this replaces a power series in $\tau$ by its value at $-\tau$, so $c_n$ changes into $(-1)^n c_n$. In the sum the terms with odd $n$ cancel, and the integral is asymptotic to
$$ 2 \, e^{-x\varphi(c)} \sum_{k=0}^\infty \Gamma \big( k + \tfrac12 \big) \, c_{2k} \, x^{-k - 1/2} . $$ {#eq:sdpt-even}
Here $c_0 = \frac{g(c)}{2\sqrt{p_0}}$ with $p_0 = \frac{\varphi_2}2$, and $2 \, \Gamma(\frac12) \, c_0 = \sqrt{2\pi/\varphi_2} \; g(c)$. The second term is $2 \, \Gamma(\frac32) \, c_2 = \sqrt\pi \, c_2$, and we divide it by $\sqrt{2\pi/\varphi_2} = \sqrt{\pi/p_0}$. By @eq:sdpt-c2
$$ A = \sqrt{p_0} \, c_2 = \frac{1}{2p_0} \Big( q_2 - \frac32 \cdot \frac{p_1 q_1 + p_2 q_0}{p_0} + \frac{15}{8} \cdot \frac{p_1^2 q_0}{p_0^2} \Big) . $$
With $q_2 = \frac{g''(c)}2$, $q_1 = g'(c)$, $p_1 = \frac{\varphi_3}{6}$ and $p_2 = \frac{\varphi_4}{24}$ this is @eq:sdpt-correction.
:::

The number $A$ has a simple check. If we multiply $\varphi$ by a constant $\lambda > 0$, then $A$ must be divided by $\lambda$, because only $x\varphi$ enters the integral. Each of the four terms has this property. More generally, @eq:sdpt-correction satisfies $A(-\varphi) = -A(\varphi)$, and @sec:sdpt-stationary uses this.

The leading term needs less. If $\varphi$ is twice continuously differentiable near $c$ and $g$ is continuous at $c$, then the integral divided by the leading term still tends to 1 for $g(c) \ne 0$. This is the case $d = 1$ of @thm:sdpt-laplace-many.

::: check chk:sdpt-laplace
1. What are $\mu$, $\alpha$ and the first term for $\int_0^1 \sqrt t \; e^{-xt^3} \, dt$?
2. Compute $A$ for $\varphi(t) = \cosh t$ and $g(t) = 1$ at $c = 0$.
3. Why does @thm:sdpt-laplace need a condition on $\inf_{[c, b)} \varphi$? Give a $\varphi$ on $(0, \infty)$ with $\varphi(t) > \varphi(0)$ for all $t > 0$ for which the condition is false.
:::
