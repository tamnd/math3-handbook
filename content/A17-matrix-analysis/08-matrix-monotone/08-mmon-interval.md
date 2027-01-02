---
title: Operator monotone functions on an interval
---

Loewner's theorem of @sec:mmon-loewner treats positive functions on $(0, \infty)$. In this section we move it to the interval $(-1, 1)$, and so to every bounded open interval. There the integrand becomes $t/(1 - \kappa t)$, and the formula gives a power series at once. At the end we see the complex form of the theorem, in which operator monotone functions are functions that map the upper half plane into itself.

## The theorem on $(-1, 1)$

For $\kappa \in [-1, 1]$ and $-1 < t < 1$ we have $\lvert \kappa t \rvert < 1$, so $1 - \kappa t > 0$. The function $t/(1 - \kappa t)$ is operator monotone on $(-1, 1)$. For $\kappa = 0$ it is $t$. For $\kappa \ne 0$,
$$ \frac{t}{1 - \kappa t} = \frac1\kappa\Bigl(\frac{1}{1 - \kappa t} - 1\Bigr) = \frac1\kappa\Bigl(-\frac{1}{\kappa t - 1}\Bigr) - \frac1\kappa . $$ {#eq:mmon-kappa}
The function $-1/u$ is operator monotone on $(-\infty, 0)$ by part 1 of @prop:mmon-examples, and $u = \kappa t - 1$ lies in $(-\infty, 0)$ for $t \in (-1, 1)$. If $\kappa > 0$, part 4 of @lem:mmon-rules shows that $-1/(\kappa t - 1)$ is operator monotone in $t$, and the factor $1/\kappa$ is positive. If $\kappa < 0$, the same part shows that $+1/(\kappa t - 1)$ is operator monotone, and @eq:mmon-kappa writes our function as $-1/\kappa > 0$ times it, minus $1/\kappa$. In both cases part 1 of @lem:mmon-rules finishes the argument.

::: theorem thm:mmon-interval (Loewner's theorem on $(-1, 1)$) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f : (-1, 1) \to \mathbb{R}$ be operator monotone. Then $f$ is differentiable at $0$, $f'(0) \ge 0$, and there is a nondecreasing function $\mu$ on $[-1, 1]$ with $\mu(-1) = 0$ and $\mu(1) = 1$ such that
$$ f(t) = f(0) + f'(0)\int_{-1}^{1} \frac{t}{1 - \kappa t} \, d\mu(\kappa) \qquad (-1 < t < 1) . $$ {#eq:mmon-interval}
Conversely, for each nondecreasing $\mu$ on $[-1, 1]$ and all numbers $a$ and $b \ge 0$, the function $a + b\int_{-1}^1 t/(1 - \kappa t) \, d\mu(\kappa)$ is operator monotone on $(-1, 1)$.
:::

::: proof
Step 1: a function on $(0, \infty)$. Fix $r$ with $0 < r < 1$. The map
$$ \psi_r(s) = r\,\frac{s - 1}{s + 1} = r - \frac{2r}{s + 1} \qquad (s > 0) $$
is operator monotone on $(0, \infty)$, by part 1 of @prop:mmon-examples and parts 1 and 4 of @lem:mmon-rules. It increases from $-r$ to $r$, and it maps $(0, \infty)$ onto $(-r, r)$, with $\psi_r(1) = 0$. The restriction of $f$ to $(-r, r)$ is operator monotone, since $H_n((-r, r)) \subseteq H_n((-1, 1))$. By part 5 of @lem:mmon-rules, the function
$$ F_r(s) = f(\psi_r(s)) - f(-r) + 1 \qquad (s > 0) $$
is operator monotone on $(0, \infty)$. Since $f$ is nondecreasing and $\psi_r(s) > -r$, we have $F_r(s) \ge 1 > 0$. By @thm:mmon-loewner there is a nondecreasing $\alpha_r$ on $[0, 1]$ with $\alpha_r(0) = 0$, $\alpha_r(1) = 1$ and
$$ F_r(s) = F_r(1)\int_0^1 \frac{s}{\lambda + (1 - \lambda)s} \, d\alpha_r(\lambda) \qquad (s > 0) . $$

Step 2: back to $t$. Let $-r < t < r$ and put $s = (r + t)/(r - t)$, so that $\psi_r(s) = t$. Then
$$ \lambda + (1 - \lambda)s = \frac{\lambda(r - t) + (1 - \lambda)(r + t)}{r - t} = \frac{r - \kappa t}{r - t} , \qquad \kappa = 2\lambda - 1 , $$
and so
$$ \frac{s}{\lambda + (1 - \lambda)s} = \frac{r + t}{r - \kappa t} = 1 + \frac{(1 + \kappa)t}{r - \kappa t} . $$
Here $\kappa$ runs over $[-1, 1]$ when $\lambda$ runs over $[0, 1]$. The map $\lambda(\kappa) = (\kappa + 1)/2$ sends $[-1, 1]$ onto $[0, 1]$, and it is continuous and strictly increasing. Put $\beta_r(\kappa) = \alpha_r(\lambda(\kappa))$. It is nondecreasing, with $\beta_r(-1) = 0$ and $\beta_r(1) = 1$. By @prop:bv-change-variables, and since $F_r(1) = f(0) - f(-r) + 1$,
$$ f(t) - f(0) = F_r(s) - F_r(1) = F_r(1)\int_{-1}^{1} \frac{(1 + \kappa)t}{r - \kappa t} \, d\beta_r(\kappa) \qquad (-r < t < r) . $$ {#eq:mmon-interval-r}

Step 3: the derivative at $0$. For $t \ne 0$ we divide @eq:mmon-interval-r by $t$. For $\lvert t \rvert \le r/2$ and all $\kappa \in [-1, 1]$,
$$ \Bigl\lvert \frac{1 + \kappa}{r - \kappa t} - \frac{1 + \kappa}{r} \Bigr\rvert = \frac{(1 + \kappa)\lvert \kappa t \rvert}{r(r - \kappa t)} \le \frac{4\lvert t \rvert}{r^2} . $$
By part 1 of @prop:bv-rs-bound, the integral of the left side is at most $4\lvert t \rvert/r^2$ in absolute value. So $(f(t) - f(0))/t$ tends to a limit as $t \to 0$, and
$$ rf'(0) = F_r(1)V_r , \qquad V_r = \int_{-1}^{1} (1 + \kappa) \, d\beta_r(\kappa) . $$
By part 2 of @prop:bv-rs-bound, $V_r \ge 0$, and so $f'(0) \ge 0$.

Step 4: a new integrator. Let first $f'(0) = 0$. Then $V_r = 0$, since $F_r(1) \ge 1$. Let $\lvert t \rvert < r$ and put $M = \max_\kappa \lvert t/(r - \kappa t) \rvert$. Then $-M(1 + \kappa) \le (1 + \kappa)t/(r - \kappa t) \le M(1 + \kappa)$, and part 2 of @prop:bv-rs-bound shows that the integral in @eq:mmon-interval-r lies between $-MV_r$ and $MV_r$. So $f(t) = f(0)$ for $\lvert t \rvert < r$. This holds for each $r < 1$, so $f$ is constant, and @eq:mmon-interval holds with every $\mu$.

Let now $f'(0) > 0$. For $h \in C[-1, 1]$ put
$$ \Lambda_r(h) = \frac{F_r(1)}{rf'(0)}\int_{-1}^{1} h(\kappa)(1 + \kappa) \, d\beta_r(\kappa) . $$
This is a positive linear functional on $C[-1, 1]$, by part 2 of @prop:bv-rs-bound, and $\Lambda_r(1) = F_r(1)V_r/(rf'(0)) = 1$. By @prop:bv-riesz-positive there is a nondecreasing $\mu_r$ on $[-1, 1]$ with $\mu_r(-1) = 0$, $\mu_r(1) = 1$ and $\Lambda_r(h) = \int_{-1}^1 h \, d\mu_r$. For fixed $t$ with $\lvert t \rvert < r$ we take $h(\kappa) = t/(r - \kappa t)$, which is continuous on $[-1, 1]$. Then @eq:mmon-interval-r says
$$ f(t) - f(0) = rf'(0)\int_{-1}^{1} \frac{t}{r - \kappa t} \, d\mu_r(\kappa) = f'(0)\int_{-1}^{1} \frac{t}{1 - \kappa t/r} \, d\mu_r(\kappa) \qquad (\lvert t \rvert < r) . $$ {#eq:mmon-interval-mu}

Step 5: the limit $r \to 1$. Take $r_j = 1 - 1/j$ for $j \ge 2$. By @lem:mmon-selection, a subsequence $(\mu_{r_{j_i}})$ and a nondecreasing $\mu$ with $\mu(-1) = 0$ and $\mu(1) = 1$ satisfy $\int h \, d\mu_{r_{j_i}} \to \int h \, d\mu$ for each $h \in C[-1, 1]$. Fix $t \in (-1, 1)$. Put $h_j(\kappa) = t/(1 - \kappa t/r_j)$ for $r_j > \lvert t \rvert$, and $h(\kappa) = t/(1 - \kappa t)$. Then
$$ \lvert h_j(\kappa) - h(\kappa) \rvert = \frac{\lvert t \rvert\,\lvert \kappa t \rvert\,(1/r_j - 1)}{(1 - \kappa t/r_j)(1 - \kappa t)} \le \frac{(1/r_j - 1)}{(1 - \lvert t \rvert/r_j)(1 - \lvert t \rvert)} , $$
and the right side tends to $0$. By part 1 of @prop:bv-rs-bound,
$$ \Bigl\lvert \int h_j \, d\mu_{r_j} - \int h \, d\mu \Bigr\rvert \le \lVert h_j - h \rVert_\infty + \Bigl\lvert \int h \, d\mu_{r_j} - \int h \, d\mu \Bigr\rvert , $$
and along the subsequence both terms tend to $0$. So @eq:mmon-interval-mu gives @eq:mmon-interval in the limit.

Step 6: the converse. The function $\kappa \mapsto t/(1 - \kappa t)$ is continuous on $[-1, 1]$ for each $t \in (-1, 1)$, so the integral exists by @thm:bv-rs-exists. As in the proof of @thm:mmon-loewner, the Riemann-Stieltjes sums with the partitions into $j$ equal parts are combinations of the functions $t/(1 - \kappa t)$ with coefficients at least $0$. These functions are operator monotone by @eq:mmon-kappa, and the sums converge at each $t$. Parts 1 and 2 of @lem:mmon-rules finish the proof.
:::

@thm:mmon-interval gives all operator monotone functions on every bounded open interval $(c - \rho, c + \rho)$ with $\rho > 0$. If $f$ is operator monotone there, then $u \mapsto f(c + \rho u)$ is operator monotone on $(-1, 1)$ by part 4 of @lem:mmon-rules. So
$$ f(c + \rho u) = f(c) + \rho f'(c)\int_{-1}^1 \frac{u}{1 - \kappa u} \, d\mu(\kappa) \qquad (-1 < u < 1) . $$

::: example ex:mmon-interval-examples (The logarithm and the inverse hyperbolic tangent)
Let $\mu(\kappa) = \kappa + 1$ for $-1 \le \kappa \le 0$ and $\mu(\kappa) = 1$ for $0 \le \kappa \le 1$. By @prop:bv-rs-additive and @prop:bv-smooth-integrator, on $[-1, 0]$ with $\mu' = 1$ and on $[0, 1]$ with the constant $\mu$,
$$ \int_{-1}^1 \frac{t}{1 - \kappa t} \, d\mu(\kappa) = \int_{-1}^0 \frac{t}{1 - \kappa t} \, d\kappa = \Bigl[-\log(1 - \kappa t)\Bigr]_{\kappa = -1}^{\kappa = 0} = \log(1 + t) . $$
So $\log(1 + t)$ has the form @eq:mmon-interval with $f(0) = 0$ and $f'(0) = 1$. This is in agreement with @exr:mmon-log-integral, which proves that $\log$ is operator monotone on $(0, \infty)$.

With $\mu(\kappa) = (\kappa + 1)/2$ on $[-1, 1]$ we get in the same way
$$ \int_{-1}^1 \frac{t}{1 - \kappa t} \, \frac{d\kappa}{2} = \frac12\log\frac{1 + t}{1 - t} , $$
the inverse hyperbolic tangent. By the converse part of @thm:mmon-interval it is operator monotone on $(-1, 1)$.
:::

## Power series

For $\lvert t \rvert < 1$ and $\kappa \in [-1, 1]$ the geometric series gives
$$ \frac{t}{1 - \kappa t} = \sum_{n = 0}^\infty \kappa^nt^{n + 1} , \qquad \Bigl\lvert \frac{t}{1 - \kappa t} - \sum_{n = 0}^{N} \kappa^nt^{n + 1} \Bigr\rvert = \frac{\lvert \kappa t \rvert^{N + 1}\lvert t \rvert}{1 - \kappa t} \le \frac{\lvert t \rvert^{N + 2}}{1 - \lvert t \rvert} . $$
The bound does not depend on $\kappa$. We integrate with part 1 of @prop:bv-rs-bound and let $N \to \infty$.

::: corollary cor:mmon-series (The power series of an operator monotone function) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f$ be operator monotone on $(-1, 1)$, with the integrator $\mu$ of @thm:mmon-interval, and put $m_n = \int_{-1}^1 \kappa^n \, d\mu(\kappa)$. Then
$$ f(t) = f(0) + f'(0)\sum_{n = 0}^\infty m_nt^{n + 1} \qquad (-1 < t < 1) . $$ {#eq:mmon-series}
Here $m_0 = 1$, $\lvert m_n \rvert \le 1$, and the matrices $[m_{i + j}]_{i, j = 0}^N$ are positive semidefinite for every $N$.
:::

::: proof
The series was derived above. Part 1 of @prop:bv-rs-bound gives $\lvert m_n \rvert \le 1$, and $m_0 = \mu(1) - \mu(-1) = 1$. For real numbers $c_0, \dots, c_N$,
$$ \sum_{i, j = 0}^N c_ic_jm_{i + j} = \int_{-1}^1 \Bigl(\sum_{i = 0}^N c_i\kappa^i\Bigr)^2 d\mu(\kappa) \ge 0 $$
by part 2 of @prop:bv-rs-bound. A real symmetric matrix with this property is positive semidefinite.
:::

So an operator monotone function on $(-1, 1)$ is the sum of a power series with the radius of convergence at least $1$. On a bounded open interval it is the sum of a power series at the center. Every derivative exists at $0$, and $f^{(n + 1)}(0) = (n + 1)!\,f'(0)m_n$ by @cor:ps-uniqueness and the termwise derivatives of power series. This is a strong condition. Let $f(t) = 0$ for $t \le 0$ and $f(t) = e^{-1/t}$ for $t > 0$. This function is nondecreasing, and it has derivatives of all orders, all equal to $0$ at $t = 0$. If it were operator monotone on an interval $(-\rho, \rho)$, then @eq:mmon-series, moved to this interval, would make it constant there. So it is operator monotone on no such interval.

::: example ex:mmon-cubic-fails (The function $t + t^3$)
Let $a > 0$ and let $f(t) = t + t^3$ on $(-a, a)$. Suppose that $f$ is operator monotone there. Then $F(u) = f(au) = a(u + a^2u^3)$ is operator monotone on $(-1, 1)$, with $F(0) = 0$ and $F'(0) = a$. By @eq:mmon-series and @cor:ps-uniqueness, its moments are $m_0 = 1$, $m_1 = 0$, $m_2 = a^2$ and $m_n = 0$ for $n \ge 3$. The matrix
$$ \bigl[m_{i + j}\bigr]_{i, j = 0}^2 = \begin{pmatrix} 1 & 0 & a^2 \\ 0 & a^2 & 0 \\ a^2 & 0 & 0 \end{pmatrix} $$
has the determinant $-a^6 < 0$, so it is not positive semidefinite. This contradicts @cor:mmon-series. So $t + t^3$ is operator monotone on no interval $(-a, a)$. By @exr:mmon-gap, it is monotone of order $2$ on $(-a, a)$ for $a \le 1/\sqrt6$. So the classes of order $2$ and of all orders differ.
:::

## The complex form

The integral formula @eq:mmon-interval makes sense also for complex numbers $z$. For $\kappa \in [-1, 1]$ the number $1 - \kappa z$ is $0$ only if $z = 1/\kappa$ is real with $\lvert z \rvert \ge 1$. So for $z$ in the set $\Omega = \mathbb{C} \setminus \bigl((-\infty, -1] \cup [1, \infty)\bigr)$ we can put
$$ F(z) = f(0) + f'(0)\int_{-1}^1 \frac{z}{1 - \kappa z} \, d\mu(\kappa) , $$
where we integrate the real part and the imaginary part of the integrand separately. Then $F = f$ on $(-1, 1)$. For $z = x + iy$ with $y > 0$,
$$ \frac{z}{1 - \kappa z} = \frac{z(1 - \kappa\bar z)}{\lvert 1 - \kappa z \rvert^2} = \frac{z - \kappa\lvert z \rvert^2}{\lvert 1 - \kappa z \rvert^2} , \qquad \operatorname{Im}\frac{z}{1 - \kappa z} = \frac{y}{\lvert 1 - \kappa z \rvert^2} > 0 . $$
So part 2 of @prop:bv-rs-bound gives
$$ \operatorname{Im} F(z) = f'(0)\,y\int_{-1}^1 \frac{d\mu(\kappa)}{\lvert 1 - \kappa z \rvert^2} \ge 0 \qquad (\operatorname{Im} z > 0) . $$ {#eq:mmon-pick}
So $F$ maps the upper half plane into its closure. One can show that $F$ is analytic on $\Omega$. Functions that are analytic on the upper half plane with values of imaginary part at least $0$ are called Pick functions. Loewner stated his theorem in this language. A real function $f$ on an open interval $(a, b)$ is operator monotone if and only if it extends to a Pick function that continues analytically across $(a, b)$ into the lower half plane, by reflection. We proved the direction from operator monotone to Pick function for $(-1, 1)$. We do not prove the converse here. The notes at the end of the chapter name a whole book on this theorem.

@fig:mmon-plane shows this for the square root on $(0, \infty)$. Its extension $\sqrt z$, with the values in the right half plane, maps the upper half plane onto the quarter plane $\{w : \operatorname{Re} w > 0, \operatorname{Im} w > 0\}$.

::: figure fig:mmon-plane {fig=a17-mmon-plane width=0.9}
Left: lines in the upper half plane, the horizontal lines $\operatorname{Im} z = 0.5, 1, 1.5$ and the vertical lines $\operatorname{Re} z = -2, -1, 0, 1, 2$. Right: their images under $\sqrt z$, the branch with $\operatorname{Re}\sqrt z > 0$. All images lie in the quarter plane $\operatorname{Re} w > 0$, $\operatorname{Im} w > 0$, inside the upper half plane. This is the Pick property @eq:mmon-pick for the square root. The function $z^2$ fails it: it maps the point $-1 + i$ to $-2i$.
:::

::: check chk:mmon-interval
1. Find the integrator $\mu$ of @thm:mmon-interval for $f(t) = t$ and for $f(t) = t/(1 - t/2)$.
2. Use @eq:mmon-series to compute $m_1$ and $m_2$ for $f(t) = \log(1 + t)$, and check them with the integrator of @ex:mmon-interval-examples.
3. Show that $\operatorname{Im}(z^2) < 0$ for $z = -1 + i$. Why does this agree with the fact that $t^2$ is not operator monotone on $(-1, 1)$?
:::
