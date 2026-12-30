---
title: Halfspaces in Gaussian space
---

In this chapter $\gamma_n$ is the standard Gaussian measure on $\mathbb{R}^n$ of Chapter 9, $\Phi$ is the distribution function of $N(0, 1)$, and $\varphi = \Phi'$ is its density, $\varphi(u) = e^{-u^2/2}/\sqrt{2\pi}$. We put $\Phi^{-1}(0) = -\infty$ and $\Phi^{-1}(1) = +\infty$. A pair $(G, G')$ of random vectors in $\mathbb{R}^n$ is $\rho$-correlated as in @def:gsip-correlated. As Chapter 9 shows, we may take $G$ and $W$ independent with the law $\gamma_n$ and $G' = \rho G + \sqrt{1 - \rho^2} \, W$. Then $G'$ has the law $\gamma_n$ too, and for a function $f$ on $\mathbb{R}^n$ the number $\mathbb{E}[f(G) f(G')]$ is the Gaussian noise stability of $f$.

A *halfspace* is a set $H = \{ z \in \mathbb{R}^n : \langle w, z \rangle \le c \}$ with a unit vector $w$ and $c \in [-\infty, \infty]$. For $c = -\infty$ it is empty, and for $c = \infty$ it is $\mathbb{R}^n$. Its measure and its stability depend only on $c$, as we show now.

::: definition def:mjst-lambda (The quadrant function) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $-1 < \rho < 1$ and $a, b \in [0, 1]$. Let $(U, V)$ have the standard bivariate normal distribution with the correlation $\rho$ (@def:bivariate-normal). The **quadrant function** is
$$ \Lambda_\rho(a, b) = \Pr\big[ U \le \Phi^{-1}(a), \ V \le \Phi^{-1}(b) \big] . $$
We write $\varphi_\rho(s, t)$ for the density $f_\rho(s, t)$ of $(U, V)$ in @def:bivariate-normal.
:::

So $\Lambda_\rho(a, b)$ is the probability of a quadrant that is the intersection of two half-planes with the probabilities $a$ and $b$. @fig:mjst-quadrant shows two such quadrants for $\rho = \frac{1}{2}$.

::: proposition prop:mjst-lambda (Properties of the quadrant function) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $-1 < \rho < 1$, $\sigma = \sqrt{1 - \rho^2}$, $a, b \in [0, 1]$, $s = \Phi^{-1}(a)$ and $t = \Phi^{-1}(b)$.

1. Let $w$ be a unit vector in $\mathbb{R}^n$, $H = \{ \langle w, z \rangle \le s \}$ and $H' = \{ \langle w, z \rangle \le t \}$. Then $\gamma_n(H) = a$, $\gamma_n(H') = b$, and $\Pr[G \in H, \ G' \in H'] = \Lambda_\rho(a, b)$ for a $\rho$-correlated pair $(G, G')$.
2. $\Lambda_\rho(a, b) = \Lambda_\rho(b, a)$, $\Lambda_\rho(a, 0) = 0$, $\Lambda_\rho(a, 1) = a$, $\Lambda_0(a, b) = ab$, and
$$ \Lambda_\rho(a, b) = a - \Lambda_{-\rho}(a, 1 - b) . $$ {#eq:mjst-reflection}
3. $\Lambda_\rho(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin \rho}{2\pi}$.
4. For $0 < a, b < 1$,
$$ \frac{\partial}{\partial a} \Lambda_\rho(a, b) = \Phi\Big( \frac{t - \rho s}{\sigma} \Big) , \qquad \frac{\partial}{\partial \rho} \Lambda_\rho(a, b) = \varphi_\rho(s, t) . $$ {#eq:mjst-derivatives}
So $\lvert \Lambda_\rho(a, b) - \Lambda_\rho(a', b') \rvert \le \lvert a - a' \rvert + \lvert b - b' \rvert$ for all $a, a', b, b' \in [0, 1]$.
5. For $0 < a, b < 1$,
$$ \Lambda_\rho(a, b) = ab + \frac{1}{2\pi} \int_0^{\arcsin \rho} \exp\Big( -\frac{s^2 - 2st \sin u + t^2}{2 \cos^2 u} \Big) \, du . $$ {#eq:mjst-angle}
Hence $\Lambda_\rho(a, b) \ge ab$ for $\rho \ge 0$, and $\Lambda_\rho(a, b) \le ab$ for $\rho \le 0$, for all $a, b \in [0, 1]$.
:::

::: proof
*Part 1.* The vector $(G, G')$ in $\mathbb{R}^{2n}$ is $B(G, W)$ for a matrix $B$, so it is a Gaussian vector by part 2 of @prop:lind-gaussian-linear. So is the pair $(\langle w, G \rangle, \langle w, G' \rangle)$. Its covariances are $\lvert w \rvert^2 = 1$, $\rho \lvert w \rvert^2 = \rho$ and $1$, since $G$ and $W$ are independent. By part 3 of @prop:jd-bivariate-normal, $(Z_1, \rho Z_1 + \sigma Z_2)$ is a Gaussian vector with the same mean and covariances, so by @def:lind-gaussian-vector the pair has the law of $(U, V)$. Now $\gamma_n(H) = \Pr[U \le s] = \Phi(s) = a$, and the probability of the two events is $\Lambda_\rho(a, b)$ by @def:mjst-lambda.

*Part 2.* The density $f_\rho(x, y)$ is symmetric in $x$ and $y$. The event $V \le -\infty$ is empty, and $V \le \infty$ is certain. For $\rho = 0$ the density is $\varphi(x) \varphi(y)$. For @eq:mjst-reflection, write
$$ \Lambda_\rho(a, b) = \Pr[U \le s] - \Pr[U \le s, \ V > t] = a - \Pr[U \le s, \ -V < -t] . $$
By part 3 of @prop:jd-bivariate-normal, $(U, -V)$ has the law of $(Z_1, -\rho Z_1 - \sigma Z_2)$. Here $-Z_2$ is again standard normal and independent of $Z_1$, so $(U, -V)$ has the density $f_{-\rho}$. Also $\Phi(-t) = 1 - b$, so $-t = \Phi^{-1}(1 - b)$. The event $-V = -t$ has probability $0$, and the last probability is $\Lambda_{-\rho}(a, 1 - b)$.

*Part 3.* Here $s = t = 0$, and this is @lem:nstb-sheppard.

*Part 4.* By part 1 of @prop:jd-bivariate-normal,
$$ \Lambda_\rho(a, b) = \int_{-\infty}^{s} \varphi(x) \, \Phi\Big( \frac{t - \rho x}{\sigma} \Big) dx . $$ {#eq:mjst-lambda-x}
The integrand is continuous in $x$, so the derivative in $s$ is $\varphi(s) \Phi((t - \rho s)/\sigma)$. The inverse of $\Phi$ has the derivative $ds/da = 1/\varphi(s)$, and the chain rule gives the first formula.

For the second formula fix $s$ and $t$, and let $\lvert \rho \rvert \le r < 1$. Since $d\sigma/d\rho = -\rho/\sigma$,
$$ \frac{\partial}{\partial \rho} \, \frac{t - \rho x}{\sigma} = \frac{-x \sigma^2 + \rho(t - \rho x)}{\sigma^3} = \frac{\rho t - x}{\sigma^3} . $$
So the derivative of the integrand of @eq:mjst-lambda-x in $\rho$ is $\varphi(x) \varphi((t - \rho x)/\sigma) (\rho t - x)/\sigma^3$. Its absolute value is at most $\varphi(x)(\lvert t \rvert + \lvert x \rvert)/(1 - r^2)^{3/2}$, which is integrable. By @thm:mct-parameter-derivative we may differentiate under the integral. Now part 1 of @prop:jd-bivariate-normal gives $f_\rho(x, t) = \varphi(x) \varphi((t - \rho x)/\sigma)/\sigma$, and
$$ \frac{\partial}{\partial x} f_\rho(x, t) = -\frac{x - \rho t}{\sigma^2} \, f_\rho(x, t) . $$
So the derivative of the integrand is $\frac{\partial}{\partial x} f_\rho(x, t)$. Its integral from $-\infty$ to $s$ is $f_\rho(s, t)$, since $f_\rho(x, t) \to 0$ as $x \to -\infty$.

For the bound, fix $b \in (0, 1)$. The function $a \mapsto \Lambda_\rho(a, b)$ is continuous on $[0, 1]$, also at the ends by the continuity of probability, and inside its derivative lies in $[0, 1]$. By the mean value theorem (@thm:mean-value), $\lvert \Lambda_\rho(a, b) - \Lambda_\rho(a', b) \rvert \le \lvert a - a' \rvert$. For $b = 0$ and $b = 1$ this follows from part 2. The same holds in $b$ by the symmetry, and the triangle inequality joins the two steps.

*Part 5.* The function $\rho \mapsto \Lambda_\rho(a, b)$ has the continuous derivative $\varphi_\rho(s, t)$ on $(-1, 1)$, and its value at $\rho = 0$ is $ab$. So $\Lambda_\rho(a, b) = ab + \int_0^\rho \varphi_r(s, t) \, dr$. Put $r = \sin u$, so $dr = \cos u \, du$ and $\sqrt{1 - r^2} = \cos u$. Then
$$ \varphi_{\sin u}(s, t) \cos u = \frac{1}{2\pi} \exp\Big( -\frac{s^2 - 2st \sin u + t^2}{2 \cos^2 u} \Big) , $$
and this gives @eq:mjst-angle. The integrand is positive. So the integral has the sign of $\rho$, and the two inequalities hold for $0 < a, b < 1$. For $a$ or $b$ in $\{0, 1\}$, part 2 gives $\Lambda_\rho(a, b) = ab$.
:::

The book of O'Donnell has parts 1, 2 and the first formula of part 4 as exercises, with the letter $\Lambda_\rho$ [@odonnell2014, Exercise 11.19].

::: example ex:mjst-two-values (Two values at the correlation one half)
Let $\rho = \frac{1}{2}$. Part 3 gives $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{1}{12} = \frac{1}{3}$. For $a = b = \frac{1}{10}$ we have $s = t = \Phi^{-1}(0.1) = -1.28155$. A program in `examples/D9/stablest` computes @eq:mjst-angle and @eq:mjst-lambda-x by Gauss-Legendre rules, and the two agree to $10^{-12}$:
$$ \Lambda_{1/2}(0.1, 0.1) = 0.032402 . $$
This lies between $ab = 0.01$ for independent copies and $\min(a, b) = 0.1$ for equal ones.
:::

::: figure fig:mjst-quadrant {fig=d9-mjst-quadrant width=0.9 panels=2}
The event of $\Lambda_\rho(a, b)$ for $\rho = \frac{1}{2}$, shaded, with three ellipses on which the density $\varphi_\rho$ is constant. (a) $a = b = \frac{1}{2}$, the quadrant $u \le 0$, $v \le 0$, with probability $\frac{1}{3}$. (b) $a = b = \frac{1}{10}$, the quadrant $u \le -1.28155$, $v \le -1.28155$, with probability $0.03240$.
:::

So a halfspace of measure $a$ has the stability $\Lambda_\rho(a, a)$, by part 1 with $H' = H$. Other sets of the same measure do worse, and the next example shows one.

::: example ex:mjst-two-sets (A half-line and an interval)
Let $n = 1$ and $\rho = \frac{1}{2}$. The half-line $H = (-\infty, 0]$ and the interval $I = [-c, c]$ with $c = \Phi^{-1}(\frac{3}{4}) = 0.67449$ both have measure $\frac{1}{2}$. By part 1, $\Pr[G \in H, G' \in H] = \frac{1}{3}$. For the interval, the program sums $f_{1/2}$ over the square $[-c, c]^2$ and finds
$$ \Pr[G \in I, \ G' \in I] = 0.27660 < 0.33333 . $$
The interval has two ends where a point can leave it, and the half-line has one.
:::

::: check chk:mjst-halfspaces

Let $\rho = -\frac{1}{2}$. Find $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2})$ from part 3, and check the value with @eq:mjst-reflection and part 3 at $\rho = \frac{1}{2}$.
:::
