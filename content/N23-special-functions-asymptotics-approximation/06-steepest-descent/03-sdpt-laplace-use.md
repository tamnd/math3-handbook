---
title: Uses, and several variables
---

## Three integrals

::: example ex:sdpt-stirling (Stirling's formula again)
For $x > 0$ we put $t = xs$ in Euler's integral:
$$ \Gamma(x + 1) = \int_0^\infty t^x e^{-t} \, dt = x^{x+1} \int_0^\infty e^{-x(s - \ln s)} \, ds . $$ {#eq:sdpt-gamma}
The function $\varphi(s) = s - \ln s$ has its minimum at $s = 1$, with $\varphi(1) = 1$, $\varphi_2 = 1$, $\varphi_3 = -2$ and $\varphi_4 = 6$. By @eq:sdpt-correction with $g = 1$, $A = -\frac68 + \frac{20}{24} = \frac1{12}$. So @cor:sdpt-interior gives
$$ \Gamma(x + 1) = \sqrt{2\pi x} \; x^x e^{-x} \Big( 1 + \frac{1}{12x} + O \Big( \frac1{x^2} \Big) \Big) \qquad (x \to \infty) . $$ {#eq:sdpt-stirling}
This agrees with the first terms of Stirling's series (@thm:eums-stirling). For $x = 10$ the quotient of $10!$ and $\sqrt{20\pi} \, 10^{10} e^{-10}$ is $1.00836536$, and $1 + \frac{1}{120} = 1.00833333$.
:::

::: example ex:sdpt-binomial (The middle binomial coefficient)
The number $\binom{2n}{n}$ is the constant term of $(e^{i\theta} + e^{-i\theta})^{2n} = (2 \cos\theta)^{2n}$. We integrate over a period. The function $\cos^{2n} \theta$ has the period $\pi$, so
$$ \binom{2n}{n} = \frac{4^n}{\pi} \int_{-\pi/2}^{\pi/2} \cos^{2n} \theta \, d\theta . $$ {#eq:sdpt-binomial}
Here $x = n$ and $\varphi(\theta) = -2 \ln \cos\theta = \theta^2 + \frac{\theta^4}6 + \cdots$, so $\varphi_2 = 2$, $\varphi_3 = 0$ and $\varphi_4 = 4$. Then $A = -\frac{4}{32} = -\frac18$, and
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \Big( 1 - \frac{1}{8n} + O \Big( \frac{1}{n^2} \Big) \Big) . $$ {#eq:sdpt-binomial-form}
For $n = 50$ the quotient of $\binom{100}{50}$ and $\frac{4^{50}}{\sqrt{50\pi}}$ is $0.99750316$, and $1 - \frac{1}{400} = 0.9975$.
:::

::: example ex:sdpt-cos-integral (A minimum at an end point with a symmetry)
Let $B(x) = \int_0^\pi e^{x \cos t} \, dt$. The minimum of $\varphi(t) = -\cos t$ is at the end point 0. The integrand is even, so $B(x)$ is half of the integral over $(-\pi, \pi)$. There $\varphi_2 = 1$, $\varphi_3 = 0$ and $\varphi_4 = -1$, so $A = \frac18$ and
$$ \int_0^\pi e^{x \cos t} \, dt = \sqrt{\frac{\pi}{2x}} \; e^x \Big( 1 + \frac{1}{8x} + O \Big( \frac{1}{x^2} \Big) \Big) . $$ {#eq:sdpt-cos-integral}
At $x = 10$ the quotient of $B(10)$ and $\sqrt{\frac{\pi}{20}} \, e^{10}$ is $1.013291$, and one correction gives $1.0125$. The next term of the bracket is $\frac{9}{128x^2} = 0.000703$. In Chapter 9 the function $\frac1\pi B(x)$ is a Bessel function.
:::

## Laplace's integral for the Legendre polynomials

Laplace's method needs an integral with a large exponent. The [[legendre-polynomial-ode|Legendre polynomials]] $P_n$ (@def:frob-legendre-poly) are given by derivatives of order $n$. Cauchy's formula makes an integral of them.

::: proposition prop:sdpt-legendre-integral (Laplace's integral for the Legendre polynomials) {lean="none: Mathlib has the polynomials but not this integral"}
Let $n \ge 0$ and $x \in \mathbb{C}$, and let $r$ be one of the two numbers with $r^2 = x^2 - 1$. Then
$$ P_n(x) = \frac1\pi \int_0^\pi \big( x + r \cos\theta \big)^n \, d\theta . $$ {#eq:sdpt-legendre-integral}
:::

::: proof
For $x = \pm 1$ we have $r = 0$, and both sides are $x^n$, since $P_n(-1) = (-1)^n$. Let $x \ne \pm 1$. By Rodrigues' formula (@prop:frob-rodrigues) and Cauchy's formula for derivatives (@thm:cif-derivative-formula) on the circle $|t - x| = |r|$
$$ P_n(x) = \frac{1}{2^n} \cdot \frac{1}{2\pi i} \oint \frac{(t^2 - 1)^n}{(t - x)^{n+1}} \, dt . $$
We write $t = x + r e^{i\theta}$ with $-\pi \le \theta \le \pi$. This runs once around the circle in the positive direction, and $\frac{dt}{t - x} = i \, d\theta$. With $x^2 - 1 = r^2$ we get
$$ t^2 - 1 = r^2 + 2xr e^{i\theta} + r^2 e^{2i\theta} = 2r e^{i\theta} \big( x + r \cos\theta \big) , $$
so $\frac{t^2 - 1}{2(t - x)} = x + r \cos\theta$. The integral is $\frac{1}{2\pi} \int_{-\pi}^\pi (x + r \cos\theta)^n \, d\theta$, and the integrand is even in $\theta$.
:::

The two values of $r$ give the same integral, because $\theta \mapsto \pi - \theta$ changes the sign of $\cos\theta$. For $x = \cosh a > 1$ and $r = \sinh a$ the integrand is positive with its maximum at $\theta = 0$, and Laplace's method applies. @exr:sdpt-legendre-large does this. For $x = \cos\alpha \in (-1, 1)$ the number $x + r\cos\theta$ is complex, and its modulus $\sqrt{\cos^2 \alpha + \sin^2 \alpha \cos^2 \theta}$ is at most 1. So $|P_n(x)| \le 1$ on $[-1, 1]$.

## Several variables

In $\mathbb{R}^d$ the peak becomes a Gaussian function of $d$ variables. We ask only for the leading term. In return the hypotheses on $\varphi$ and $g$ are weak. The [[hessian-matrix|Hessian matrix]] of $\varphi$ is the matrix of its second partial derivatives.

::: theorem thm:sdpt-laplace-many (Laplace's method in several variables) {lean="none: Mathlib has the Gaussian integral of a quadratic form but no method of Laplace"}
Let $\varphi \colon \mathbb{R}^d \to \mathbb{R}$ and $g \colon \mathbb{R}^d \to \mathbb{C}$ be measurable with $\int |g| \, e^{-x\varphi} \, dt < \infty$ for $x \ge x_0$, and let $c \in \mathbb{R}^d$. Suppose the following.

1. For each $\delta > 0$ the infimum of $\varphi$ over $|t - c| \ge \delta$ is larger than $\varphi(c)$.
2. Near $c$ the function $\varphi$ is twice continuously differentiable, and its Hessian matrix $H$ at $c$ is positive definite.
3. The function $g$ is continuous at $c$.

Then
$$ x^{d/2} \, e^{x\varphi(c)} \int_{\mathbb{R}^d} g(t) \, e^{-x\varphi(t)} \, dt \to \frac{(2\pi)^{d/2}}{\sqrt{\det H}} \, g(c) \qquad (x \to \infty) . $$ {#eq:sdpt-many}
:::

::: proof
We may take $c = 0$ and $\varphi(0) = 0$. By the first condition 0 is a minimum of $\varphi$, so the gradient of $\varphi$ at 0 is 0. Let $\lambda > 0$ be the smallest eigenvalue of $H$. By Taylor's formula $\varphi(t) = \frac12 t^{\mathsf T} H t + o(|t|^2)$ as $t \to 0$, and $t^{\mathsf T} H t \ge \lambda |t|^2$. So there is a $\delta > 0$ with
$$ \varphi(t) \ge \tfrac14 \lambda |t|^2 \quad \text{and} \quad |g(t)| \le |g(0)| + 1 \qquad \text{for } |t| \le \delta . $$

*Outside the ball.* Let $m = \inf_{|t| \ge \delta} \varphi > 0$. For $x \ge x_0$ the integral over $|t| \ge \delta$ is at most $e^{-(x - x_0) m} \int |g| \, e^{-x_0 \varphi} \, dt$. Times $x^{d/2}$ this tends to 0.

*Inside the ball.* We put $t = \frac{s}{\sqrt x}$:
$$ x^{d/2} \int_{|t| \le \delta} g(t) \, e^{-x\varphi(t)} \, dt = \int_{|s| \le \delta \sqrt x} g \Big( \frac{s}{\sqrt x} \Big) \, e^{-x \varphi(s/\sqrt x)} \, ds . $$
For a fixed $s$ the integrand tends to $g(0) \, e^{-s^{\mathsf T} H s / 2}$, and its modulus is at most $(|g(0)| + 1) \, e^{-\lambda |s|^2/4}$. By @thm:mct-dominated the limit is $g(0) \int e^{-s^{\mathsf T} H s/2} \, ds$.

*The Gaussian integral.* Let $H = O^{\mathsf T} \Lambda O$ with an orthogonal matrix $O$ and the diagonal matrix $\Lambda$ of the eigenvalues $\lambda_1, \dots, \lambda_d$. The substitution $s \mapsto O^{\mathsf T} s$ does not change the volume. So by @thm:fub-tonelli the integral is $\prod_j \int_{-\infty}^\infty e^{-\lambda_j s^2/2} \, ds = \prod_j \sqrt{2\pi/\lambda_j} = \frac{(2\pi)^{d/2}}{\sqrt{\det H}}$.
:::

::: example ex:sdpt-trinomial (Three equal parts)
Euler's beta integral has a form for the triangle $D$ of the points $(u, v)$ with $u, v > 0$ and $u + v < 1$. With $w = 1 - u - v$,
$$ \iint_D (uvw)^n \, du \, dv = \frac{(n!)^3}{(3n + 2)!} . $$
To see this, put $v = (1 - u) s$ and use @prop:gz-beta-gamma two times. Outside $D$ we put $g = 0$. Here $\varphi = -\ln(uvw)$ is smallest at $u = v = w = \frac13$, with $\varphi = 3 \ln 3$. The second derivatives there are $\varphi_{uu} = \varphi_{vv} = \frac{1}{u^2} + \frac{1}{w^2} = 18$ and $\varphi_{uv} = \frac{1}{w^2} = 9$. So $\det H = 243$, and the integral is asymptotic to $27^{-n} \, \frac{2\pi}{9\sqrt3 \, n}$. Since $(3n + 2)(3n + 1) \sim 9n^2$,
$$ \frac{(3n)!}{(n!)^3} \sim \frac{\sqrt 3}{2\pi n} \, 27^n . $$ {#eq:sdpt-trinomial}
For $n = 10$ the left side is $5550996791340$, and the right side is larger by $2.2\%$.
:::

::: check chk:sdpt-laplace-use
1. Use @eq:sdpt-stirling three times to get @eq:sdpt-binomial-form with its first correction.
2. Check @eq:sdpt-legendre-integral for $n = 2$.
3. What does @thm:sdpt-laplace-many give for $\iint e^{-x(u^2 + uv + v^2)} \, du \, dv$ over $\mathbb{R}^2$? Is it exact?
:::
