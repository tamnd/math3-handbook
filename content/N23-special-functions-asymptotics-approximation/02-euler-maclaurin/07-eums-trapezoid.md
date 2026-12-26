---
title: The trapezoidal rule for periodic functions
---

## When all corrections vanish

Let $f$ be smooth on $\mathbb{R}$ with the period 1. We apply the trapezoidal rule on $[0, 1]$ with the step $\frac1n$. Since $f(0) = f(1)$, the rule is the mean of $n$ values. In @eq:eums-step every correction contains a difference $f^{(2j-1)}(1) - f^{(2j-1)}(0)$, and this is 0. So the error is $O(n^{-2m})$ for every $m$. It does not follow that the error is 0. The formula of Euler and Maclaurin only says that the error is smaller than every power of the step.

If $f$ is holomorphic in a strip around the real axis, we can find the true size. The tool is a function with poles at the nodes. For $n \ge 1$ the function $\frac{1}{e^{2\pi i n z} - 1}$ has simple poles at the points $\frac kn$, $k \in \mathbb{Z}$, and each residue is $\frac{1}{2\pi i n}$. In the lower half-plane $|e^{2\pi i n z}| = e^{-2\pi n \operatorname{Im} z}$ is large, and the function is small. In the upper half-plane we use the identity
$$ \frac{1}{w - 1} = -1 - \frac{1}{w^{-1} - 1} , \qquad w \ne 0, 1 , $$ {#eq:eums-two-sides}
with $w = e^{2\pi i n z}$, and there the last fraction is small. The number $-1$ in between gives the integral.

::: theorem thm:eums-trapezoid-periodic (The trapezoidal rule for a periodic function) {lean="none: Mathlib has only the bound with the second derivative, trapezoidal_error_le_of_c2"}
Let $a > 0$ and $M \ge 0$. Let $f$ be holomorphic in the strip $|\operatorname{Im} z| < a$, with $f(z + 1) = f(z)$ and $|f(z)| \le M$ there. Then for each integer $n \ge 1$
$$ \Big| \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) - \int_0^1 f(x) \, dx \Big| \le \frac{2M}{e^{2\pi a n} - 1} . $$ {#eq:eums-trapezoid-periodic}
:::

::: proof
Let $0 < b < a$, and let $R$ be the rectangle with the vertical sides on $\operatorname{Re} z = -\frac{1}{2n}$ and $\operatorname{Re} z = 1 - \frac{1}{2n}$ and the horizontal sides on $\operatorname{Im} z = \pm b$. The $n$ nodes $\frac kn$ with $0 \le k \le n - 1$ lie inside, and no node lies on the boundary. By the residue theorem (@thm:res-residue-theorem),
$$ \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) = \oint_{\partial R} \frac{f(z)}{e^{2\pi i n z} - 1} \, dz . $$
The integrand has the period 1, so the two vertical sides cancel. Let $\ell_-$ and $\ell_+$ be the lower and the upper side, both from left to right. On $\ell_+$ we use @eq:eums-two-sides, and we get
$$ \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) = \int_{\ell_-} \frac{f(z)}{e^{2\pi i n z} - 1} \, dz + \int_{\ell_+} f(z) \, dz + \int_{\ell_+} \frac{f(z)}{e^{-2\pi i n z} - 1} \, dz . $$
The integral of $f$ over $\ell_+$ is $\int_0^1 f(x) \, dx$, by Cauchy's theorem and the period. In the two other integrals the absolute value of the denominator is at least $e^{2\pi b n} - 1$, and the paths have the length 1. So the difference is at most $2M / (e^{2\pi b n} - 1)$. Let $b \to a$.
:::

The number of correct digits is proportional to $n$. If $n$ is doubled, the bound is about squared. In the variable $w = e^{2\pi i z}$ the strip is a ring around the unit circle, and the nodes are the $n$-th roots of unity. For functions that are holomorphic in a disc, N5 has a similar statement in @prop:cif-trapezoid-error.

::: example ex:eums-periodic-cosine (A fast and a slow case)
Let $f(x) = \frac{1}{2 + \cos 2\pi x}$. Its integral over $[0, 1]$ is $\frac{1}{\sqrt 3} = 0.5773502692$. The poles are at $\cos 2\pi z = -2$, that is $z = \frac12 + k \pm i a$ with $k \in \mathbb{Z}$ and $a = \frac{\ln(2 + \sqrt 3)}{2\pi} = 0.2096$. The rule exceeds the integral by the following amounts.

| $n$ | Rule | Rule minus integral |
| --- | --- | --- |
| 4 | $0.5833333333$ | $6.0 \cdot 10^{-3}$ |
| 8 | $0.5773809524$ | $3.1 \cdot 10^{-5}$ |
| 16 | $0.5773502700$ | $8.2 \cdot 10^{-10}$ |

The number $e^{-2\pi a}$ is $q = 2 - \sqrt 3 = 0.268$, and for even $n$ the difference is $\frac{2}{\sqrt 3} \cdot \frac{q^n}{1 - q^n}$. This follows from the Fourier series $f(x) = \frac{1}{\sqrt 3} \sum_k (-q)^{|k|} e^{2\pi i k x}$. The rule with $n$ points cannot tell $e^{2\pi i k x}$ from 1 if $n$ divides $k$, so it adds the coefficients of all these $k$. The strip ends at the poles, where $f$ is not bounded. So the theorem applies for each smaller $a$, and the exact size $q^n$ shows that no larger $a$ is possible.
:::

@fig:eums-trapezoid compares this function with $e^x$ on $[0, 1]$. The rule for $e^x$ has the correction $\frac{1}{12 n^2} (e - 1)$, and its error decreases only by the factor 4 when $n$ is doubled.

::: figure fig:eums-trapezoid {fig=n23-eums-trapezoid width=0.8}
The absolute error of the trapezoidal rule with $n$ intervals on $[0, 1]$ for $1/(2 + \cos 2\pi x)$ (dots) and for $e^x$ (circles). The scale of the error is logarithmic, and $n$ goes from 2 to 24. The points of the first function are close to a line. The errors at $n = 24$ are $2.2 \cdot 10^{-14}$ and $2.5 \cdot 10^{-4}$.
:::

## The rule on the whole line

For an integral over $\mathbb{R}$ there are no ends, and again there are no corrections. The proof is the same, but the rectangle in @fig:eums-contour becomes long, and the vertical sides must disappear for another reason.

::: figure fig:eums-contour {fig=n23-eums-contour width=0.9}
The contour in the proof of the trapezoidal rule. The function $f$ is holomorphic between the dashed lines $\operatorname{Im} z = \pm a$. The horizontal sides of the rectangle are on $\operatorname{Im} z = \pm b$ with $b < a$. The poles of $1/(e^{2\pi i z/h} - 1)$ are at the nodes $kh$, and the vertical sides pass in the middle between two nodes.
:::

::: theorem thm:eums-trapezoid-line (The trapezoidal rule on the line) {lean="none: Mathlib has only the bound with the second derivative, trapezoidal_error_le_of_c2"}
Let $a > 0$ and $M \ge 0$, and let $f$ be holomorphic in the strip $|\operatorname{Im} z| < a$. For each $b \in (0, a)$ let $f(x + iy) \to 0$ as $|x| \to \infty$, uniformly for $|y| \le b$. For each real $b$ with $|b| < a$ let $\int_{-\infty}^{\infty} |f(x + ib)| \, dx \le M$. Then for each $h > 0$ the sums $\sum_{k=-K}^{L} f(kh)$ have a limit as $K, L \to \infty$, and
$$ \Big| h \sum_{k=-\infty}^{\infty} f(kh) - \int_{-\infty}^{\infty} f(x) \, dx \Big| \le \frac{2M}{e^{2\pi a / h} - 1} . $$ {#eq:eums-trapezoid-line}
:::

::: proof
Let $0 < b < a$, and let $R$ be the rectangle with the vertical sides on $\operatorname{Re} z = -(K + \frac12) h$ and $\operatorname{Re} z = (L + \frac12) h$ and the horizontal sides on $\operatorname{Im} z = \pm b$. The function $g(z) = \frac{1}{e^{2\pi i z/h} - 1}$ has the residue $\frac{h}{2\pi i}$ at each node $kh$. So
$$ h \sum_{k=-K}^{L} f(kh) = \oint_{\partial R} f(z) \, g(z) \, dz . $$
*The vertical sides.* There $e^{2\pi i z/h} = -e^{-2\pi \operatorname{Im} z / h}$ is negative, so $|g(z)| \le 1$. The length is $2b$, and $f \to 0$ uniformly. So these integrals tend to 0 as $K, L \to \infty$.

*The horizontal sides.* On the lower side $|g(z)| \le \frac{1}{e^{2\pi b/h} - 1}$. On the upper side we use @eq:eums-two-sides again. The integrals over the full lines converge absolutely by hypothesis. So the limit exists, and
$$ h \sum_{k=-\infty}^{\infty} f(kh) = \int_{\operatorname{Im} z = -b} f(z) g(z) \, dz + \int_{\operatorname{Im} z = b} f(z) \, dz + \int_{\operatorname{Im} z = b} \frac{f(z)}{e^{-2\pi i z/h} - 1} \, dz . $$
The first and the last integral are at most $\frac{M}{e^{2\pi b/h} - 1}$ in absolute value. The middle one is $\int_{-\infty}^{\infty} f(x) \, dx$. By Cauchy's theorem for the upper half of $R$, the difference of the two is the limit of the integrals of $f$ over two short vertical sides, and these tend to 0. Let $b \to a$.
:::

::: remark rem:eums-line-hypotheses (The hypotheses)
The bound for the integrals already contains the first hypothesis, and it makes the sum converge absolutely. Let $|b| < a$ and $0 < \rho < a - |b|$. The value $f(z)$ at a point with $\operatorname{Im} z = b$ is the mean of $f$ over the disc with center $z$ and radius $\rho$. So $|f(z)|$ is at most $\frac{1}{\pi \rho^2}$ times the integral of $|f|$ over this disc, and the integral of $|f|$ over the whole strip is at most $2aM$. In applications both hypotheses are easy to check, so we keep them.
:::

::: example ex:eums-gauss-rule (The Gaussian)
Let $f(z) = e^{-z^2}$. We have $|f(x + ib)| = e^{b^2 - x^2}$, so $\int |f(x + ib)| \, dx = \sqrt\pi \, e^{b^2}$, and each $a > 0$ is allowed with $M = \sqrt\pi \, e^{a^2}$. The bound is about $2 \sqrt\pi \, e^{a^2 - 2\pi a/h}$, and the best choice is $a = \frac\pi h$. Then
$$ \Big| h \sum_{k=-\infty}^{\infty} e^{-k^2 h^2} - \sqrt\pi \Big| \le \frac{2 \sqrt\pi \, e^{-\pi^2/h^2}}{1 - e^{-2\pi^2/h^2}} . $$ {#eq:eums-gauss-rule}
For $h = 1$ the sum is $1.7726372048$, and $\sqrt\pi = 1.7724538509$. The rule exceeds the integral by $1.83354 \cdot 10^{-4}$, and $2 \sqrt\pi \, e^{-\pi^2} = 1.83354 \cdot 10^{-4}$ too. Seven terms, with $|k| \le 3$, give this result to seven digits. For $h = \frac12$ the difference is $2.5 \cdot 10^{-17}$.
:::

The agreement in the example has a reason. By the Poisson summation formula (@thm:psum-poisson) for the function $x \mapsto h f(hx)$, the sum $h \sum_k f(kh)$ is $\sum_k \hat f(k/h)$, where $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} dx$. The term $k = 0$ is the integral. So the error comes from the Fourier transform at $\pm\frac1h, \pm\frac2h, \dots$ For the Gaussian $\hat f(\xi) = \sqrt\pi \, e^{-\pi^2 \xi^2}$, and the two terms with $k = \pm 1$ give $2\sqrt\pi \, e^{-\pi^2/h^2}$. A function that is holomorphic in a wide strip has a Fourier transform that decreases fast, and this is a second way to see the theorem.

For a function on $\mathbb{R}$ that decreases slowly, a change of the variable often helps. With $x = \sinh u$ the integral of $\frac{1}{1 + x^2}$ becomes the integral of $\frac{1}{\cosh u}$, which decreases exponentially, and the rule can be used with few nodes. Many programs for numerical integration use this idea [@trefethenweideman2014].

::: check chk:eums-trapezoid
1. Which value does the rule with $n = 3$ give for $f(x) = \cos^2 3\pi x$ on $[0, 1]$? Why does this not contradict @thm:eums-trapezoid-periodic?
2. For $f(x) = \frac{1}{\cosh x}$ find the largest strip in which $f$ is holomorphic. What size of the error do you expect for $h = \frac12$?
3. Explain why the vertical sides in @fig:eums-contour must not pass near a node.
:::
