---
title: Two uniqueness theorems
---

## Functions with a convex logarithm

::: definition def:gmfn-log-convex (Log-convex function) {lean="none: Mathlib has no name for this property and states it as ConvexOn for the composition of Real.log with the function"}
Let $I$ be an interval. A function $f \colon I \to (0, \infty)$ is a **log-convex function** if $\ln f$ is convex on $I$. This means that
$$ f\big( \lambda x + (1 - \lambda) y \big) \le f(x)^\lambda f(y)^{1 - \lambda} \qquad \text{for all } x, y \in I \text{ and } 0 \le \lambda \le 1 . $$ {#eq:gmfn-log-convex}
:::

The right side is a weighted geometric mean. It is at most the arithmetic mean $\lambda f(x) + (1 - \lambda) f(y)$, by the convexity of the exponential function (@prop:jensen-finite). So a log-convex function is convex. The converse is false: $f(x) = x$ is convex on $(0, \infty)$, and $\ln x$ is concave.

If $f$ is twice differentiable on an open interval, then $(\ln f)'' = (f'' f - f'^2) / f^2$. So $f$ is log-convex exactly when $f'' f \ge f'^2$, by @prop:convex-second-derivative.

::: proposition prop:gmfn-gamma-log-convex (The gamma function is log-convex) {lean="none: Mathlib has this as Real.convexOn_log_Gamma, and the tie comes with the Lean module of the chapter"}
The function $\Gamma$ is log-convex on $(0, \infty)$.
:::

::: proof
Let $x, y > 0$ and $0 < \lambda < 1$. In Euler's integral we split the integrand into two factors:
$$ \Gamma\big( \lambda x + (1 - \lambda) y \big) = \int_0^\infty \big( t^{x - 1} e^{-t} \big)^\lambda \big( t^{y - 1} e^{-t} \big)^{1 - \lambda} \, dt . $$
We apply Hölder's inequality (@thm:lsp-holder) with the conjugate exponents $\frac1\lambda$ and $\frac{1}{1 - \lambda}$. The right side is at most $\Gamma(x)^\lambda \Gamma(y)^{1 - \lambda}$. For $\lambda = 0$ and $\lambda = 1$ there is nothing to prove.
:::

## The theorem of Bohr and Mollerup

For $n \ge 1$ and $x > 0$ let
$$ L_n(x) = \frac{n^x \, n!}{x (x + 1) \cdots (x + n)} . $$ {#eq:gmfn-gauss-quotient}
This is the quotient in the limit formula of Gauss (@eq:gz-gauss). The next proof finds it again, from convexity only.

::: theorem thm:gmfn-bohr-mollerup (Bohr and Mollerup) {lean="none: Mathlib has this as Real.eq_Gamma_of_log_convex, and the tie comes with the Lean module of the chapter"}
Let $f \colon (0, \infty) \to (0, \infty)$ be a log-convex function with $f(1) = 1$ and $f(x + 1) = x f(x)$ for all $x > 0$. Then $f = \Gamma$ on $(0, \infty)$.
:::

This is the **Bohr-Mollerup theorem**. N5 has it as @exr:gz-bohr-mollerup. We give the full proof here, because the chapter uses the theorem and the inequalities in its proof.

The plan is this. On an interval between two integers, the slopes of $\ln f$ lie between two slopes that only the factorials determine. We take the interval far to the right, where the two slopes are almost equal. Then the rule $f(x + 1) = x f(x)$ carries the result back to $(0, 1]$. @fig:gmfn-chords shows the two slopes for the first case, $n = 1$.

::: figure fig:gmfn-chords {fig=n23-gmfn-chords width=0.72}
The function $\ln \Gamma$ on $[1, 3]$ (thick) and the two lines that enclose it on $[2, 3]$. The lower line goes through the points at $1$ and $2$, and its slope is $\ln 1 = 0$. The upper line goes through the points at $2$ and $3$, and its slope is $\ln 2$. At $x = 2.4$ the values are $0$, $\ln \Gamma(2.4) = 0.2169$ and $0.4 \ln 2 = 0.2773$.
:::

::: proof
Let $g = \ln f$. The rule gives $f(m) = (m - 1)!$ for each integer $m \ge 1$, and so $g(m + 1) - g(m) = \ln m$. Fix $n \ge 1$ and $0 < x \le 1$.

*Two slopes.* All the points $n$, $n + 1$, $n + 1 + x$ and $n + 2$ are positive. The slopes of the chords of the convex function $g$ increase (@lem:mvt-three-chords), first for the points $n < n + 1 < n + 1 + x$ and then for $n + 1 < n + 1 + x \le n + 2$. So
$$ \ln n \le \frac{g(n + 1 + x) - g(n + 1)}{x} \le \ln (n + 1) . $$
For $x = 1$ the second inequality is an equality. We multiply by $x$, add $g(n + 1) = \ln n!$ and take the exponential:
$$ n^x \, n! \le f(n + 1 + x) \le (n + 1)^x \, n! . $$ {#eq:gmfn-two-slopes}

*Back to $(0, 1]$.* The rule, used $n + 1$ times, gives $f(n + 1 + x) = x (x + 1) \cdots (x + n) f(x)$. We divide by the product:
$$ L_n(x) \le f(x) \le L_n(x) \Big( 1 + \frac1n \Big)^x . $$ {#eq:gmfn-gauss-bounds}

*The limit.* Since $(1 + \frac1n)^x \to 1$ as $n \to \infty$, the numbers $L_n(x)$ converge, and $f(x) = \lim_{n \to \infty} L_n(x)$ for $0 < x \le 1$. The limit does not depend on $f$. The function $\Gamma$ satisfies all the hypotheses, by @prop:gmfn-gamma-log-convex, so $f = \Gamma$ on $(0, 1]$. The rule then gives $f = \Gamma$ on $(1, 2]$, on $(2, 3]$, and so on.
:::

The proof gives more than the theorem. We may take $f = \Gamma$ in @eq:gmfn-gauss-bounds.

::: corollary cor:gmfn-gauss-bounds (Bounds for the gamma function) {lean="none: Mathlib has bounds of this kind inside the proof of Real.eq_Gamma_of_log_convex, and no statement with these two sides"}
For $0 < x \le 1$ and each integer $n \ge 1$,
$$ L_n(x) \le \Gamma(x) \le L_n(x) \Big( 1 + \frac1n \Big)^x . $$
:::

::: example ex:gmfn-gamma-half (Bounds for the value at one half)
Let $x = \frac12$. For $n = 1$, $L_1(\frac12) = \frac{1}{\frac12 \cdot \frac32} = \frac43$, and the upper bound is $\frac43 \sqrt2 = 1.8856$. For $n = 10$ the bounds are $1.70928$ and $1.79270$, and for $n = 100$ they are $1.76584$ and $1.77465$. The exact value is $\Gamma(\frac12) = \sqrt\pi = 1.7724539$. The two bounds differ by the factor $(1 + \frac1n)^{1/2} \approx 1 + \frac{1}{2n}$. So 100 factors give about two correct decimals. The bounds are good for proofs and slow for numbers. @sec:gmfn-computing has better methods.
:::

::: pitfall pit:gmfn-convex-not-enough (Convexity of the function itself is not enough)
It is not enough that $f$ is convex. Let $f(x) = \Gamma(x) (1 + \varepsilon \sin 2\pi x)$ with $\varepsilon > 0$. Then
$$ \frac{f''}{\Gamma} = \frac{\Gamma''}{\Gamma} \, (1 + \varepsilon \sin 2\pi x) + 4\pi \varepsilon \, \frac{\Gamma'}{\Gamma} \cos 2\pi x - 4\pi^2 \varepsilon \sin 2\pi x . $$
For $\varepsilon = 0.005$ this is positive for all $x > 0$, as @exr:gmfn-digamma-shape shows. So $f$ is convex, $f(1) = 1$ and $f(x + 1) = x f(x)$, but $f \ne \Gamma$. By the theorem, $\ln f$ is not convex. In a proof with the theorem, check the logarithm.
:::

## The theorem of Wielandt

In the complex plane there is no convexity. A bound takes its place.

::: theorem thm:gmfn-wielandt (Wielandt) {lean="none: Mathlib has no theorem that characterizes the complex gamma function by a bound in a strip"}
Let $F$ be holomorphic on the half-plane $\operatorname{Re} z > 0$ with $F(z + 1) = z F(z)$ there, and let $F$ be bounded on the strip $1 \le \operatorname{Re} z < 2$. Then $F(z) = F(1) \Gamma(z)$ for $\operatorname{Re} z > 0$.
:::

The plan is to look at the difference $v = F - F(1) \Gamma$. Its value at 1 is 0, and this removes all the poles that $\Gamma$ has. So $v$ is entire. Then we build from $v$ an entire function that is bounded on the whole plane, and Liouville's theorem finishes the proof. @fig:gmfn-strip shows how the bound moves from strip to strip.

::: figure fig:gmfn-strip {fig=n23-gmfn-strip width=0.8}
The strip $1 \le \operatorname{Re} z < 2$ of the hypothesis (dark) and the strips on its two sides. The rule $v(z) = v(z + 1)/z$ carries the bound one step to the left. In the strip $0 \le \operatorname{Re} z \le 1$ the half-disc $|z| < 1$ needs its own argument, since $1/z$ is large there. The dots are the points $0, -1, -2$, where $\Gamma$ has poles and $v$ has none.
:::

::: proof
*A bounded difference.* Let $v(z) = F(z) - F(1) \Gamma(z)$ for $\operatorname{Re} z > 0$. Then $v(z + 1) = z v(z)$ and $v(1) = 0$. For $1 \le \operatorname{Re} z \le 2$ we have $|\Gamma(z)| \le \int_0^\infty e^{-t} t^{\operatorname{Re} z - 1} \, dt = \Gamma(\operatorname{Re} z)$, and this is bounded, because $\Gamma$ is continuous on $[1, 2]$. So there is a number $M$ with $|v(z)| \le M$ for $1 \le \operatorname{Re} z < 2$, and by continuity also for $\operatorname{Re} z = 2$.

*The difference is entire.* We extend $v$ step by step. Suppose that $v$ is holomorphic for $\operatorname{Re} z > -n$ with an integer $n \ge 0$, that $v(1) = 0$, and that $v(z + 1) = z v(z)$ for $\operatorname{Re} z > -n$. For $\operatorname{Re} z > -n - 1$ and $z \ne 0$ put $w(z) = v(z + 1)/z$. This is holomorphic, and it is equal to $v$ for $\operatorname{Re} z > -n$ and $z \ne 0$. At the point $z = 0$ the numerator $v(z + 1)$ has the value $v(1) = 0$, so $v(z + 1)/z$ stays bounded near 0. The singularity is removable (@thm:laur-riemann-removable). So $v$ extends to a holomorphic function for $\operatorname{Re} z > -n - 1$, and the rule holds there by the identity theorem (@thm:cif-identity). By induction, $v$ extends to an entire function with $v(z + 1) = z v(z)$ for all $z \in \mathbb{C}$.

*A bound for $0 \le \operatorname{Re} z \le 1$.* If $|z| \ge 1$ in this strip, then $|v(z)| = |v(z + 1)| / |z| \le M$. The points of the strip with $|z| \le 1$ form a compact set, and $v$ is continuous. So $|v| \le M'$ on the strip $0 \le \operatorname{Re} z \le 1$ with some number $M'$.

*A periodic product.* Let $S(z) = v(z) \, v(1 - z)$. This function is entire. If $0 \le \operatorname{Re} z \le 1$, then also $0 \le \operatorname{Re}(1 - z) \le 1$, so $|S(z)| \le M'^2$ there. The rule at $z$ is $v(z + 1) = z v(z)$, and the rule at $-z$ is $v(1 - z) = -z v(-z)$. So
$$ S(z + 1) = v(z + 1) \, v(-z) = z v(z) \, v(-z) = -v(z) \, v(1 - z) = -S(z) . $$
Hence $|S|$ has the period 1, and $|S| \le M'^2$ on $\mathbb{C}$. By Liouville's theorem (@thm:cif-liouville) $S$ is constant. The equation $S(z + 1) = -S(z)$ then gives $S = 0$.

*The end.* If $v$ were not the zero function, then the zeros of the entire functions $v(z)$ and $v(1 - z)$ would be isolated (@prop:cif-zeros-isolated), and so would be the zeros of their product. But $S = 0$ everywhere. So $v = 0$, and $F = F(1) \Gamma$.
:::

The hypothesis asks for a bound in one strip of width 1, and it must hold for all $\operatorname{Im} z$. The function $G(z) = \Gamma(z) (1 + 0.1 \sin 2\pi z)$ satisfies the rule for $\operatorname{Re} z > 0$, but it is not bounded there: @exr:gz-gamma-critical gives $|\Gamma(\frac12 + iy)| \sim \sqrt{2\pi} \, e^{-\pi |y|/2}$, and $|\sin 2\pi (\frac12 + iy)| = \sinh 2\pi |y|$. So $|G(\frac32 + iy)| = |\frac12 + iy| \, |G(\frac12 + iy)|$ grows like a constant times $|y| e^{3\pi |y|/2}$.

::: example ex:gmfn-wielandt-euler (Two integrals of Euler, compared with the theorem)
Let $\operatorname{Re} b > 0$ be fixed. For $\operatorname{Re} z > 0$ put $F(z) = B(z, b) \, \Gamma(z + b)$ with the [[beta-function]]. Integration by parts gives $B(z + 1, b) = \frac{z}{z + b} B(z, b)$, so $F(z + 1) = z F(z)$. For $1 \le \operatorname{Re} z < 2$ we have $|B(z, b)| \le \int_0^1 (1 - t)^{\operatorname{Re} b - 1} \, dt = \frac{1}{\operatorname{Re} b}$. The factor $|\Gamma(z + b)| \le \Gamma(\operatorname{Re} z + \operatorname{Re} b)$ is bounded too. By @thm:gmfn-wielandt, $F(z) = F(1) \Gamma(z)$. Since $B(1, b) = \frac1b$, $F(1) = \frac{\Gamma(1 + b)}{b} = \Gamma(b)$. This is $B(z, b) = \Gamma(z) \Gamma(b) / \Gamma(z + b)$, the formula of @prop:gz-beta-gamma, without any double integral. The function $B(z, b)$ is holomorphic in $z$: the integrals over $[\frac1n, 1 - \frac1n]$ are (@prop:cif-integral-holomorphic), and they converge to it locally uniformly for $\operatorname{Re} z > 0$ (@thm:cif-weierstrass).
:::

::: check chk:gmfn-bohr-mollerup
1. Is $f(x) = 2^{x - 1} \Gamma(x)$ log-convex on $(0, \infty)$? Which hypothesis of @thm:gmfn-bohr-mollerup fails?
2. Compute the two bounds of @cor:gmfn-gauss-bounds for $x = 1$. Which one is the exact value?
3. In the proof of @thm:gmfn-wielandt, where is $v(1) = 0$ used?
:::
