---
title: Measures of smoothness
---

## Two moduli

From now on a function lives on an interval $[a, b]$ or on the circle. A function on the circle is a function on $\mathbb{R}$ of period $2\pi$, and for it $x$ is any real number. We write $\lVert f \rVert$ for the maximum of $|f|$. The modulus of continuity compares two points. A second one compares the middle of an interval with its ends.

::: definition def:jkbn-second-modulus (The second modulus) {lean="none: Mathlib has no modulus of smoothness; the definition comes with the Lean file of the volume"}
Let $f$ be continuous on $[a, b]$ or on the circle. The **second modulus of continuity** of $f$ is
$$ \omega_2(f, \delta) = \sup_{0 < h \le \delta} \ \sup_x \ | f(x + h) - 2 f(x) + f(x - h) | \qquad (\delta > 0) , $$
where $x$ is such that $x - h$ and $x + h$ are in the domain.
:::

On $[a, b]$ only $h \le \frac{b - a}{2}$ is possible. N3 shows that $\omega(f, \delta) \to 0$ for $\delta \to 0$ if $f$ is continuous (@prop:mcont-modulus). It also shows that $f$ is [[holder-continuous|Hölder continuous]] with the exponent $\alpha$ exactly if $\omega(f, \delta) \le C \delta^\alpha$. For $\alpha = 1$ such a function is a Lipschitz function.

::: proposition prop:jkbn-moduli-rules (Rules for the moduli) {lean="none: Mathlib has no modulus of continuity as a function; the proof comes with the Lean file of the volume"}
Let $f$ be continuous on $[a, b]$ or on the circle, and let $\delta, \delta', \lambda > 0$.

1. The functions $\omega(f, \cdot)$ and $\omega_2(f, \cdot)$ do not decrease, and $\omega(f, \delta + \delta') \le \omega(f, \delta) + \omega(f, \delta')$.
2. $\omega(f, \lambda \delta) \le (1 + \lambda) \, \omega(f, \delta)$.
3. $\omega_2(f, \delta) \le 2 \, \omega(f, \delta)$.
4. If $\omega(f, \delta_j) / \delta_j \to 0$ for a sequence $\delta_j \to 0$, then $f$ is constant.
:::

::: proof
1. The first part is clear from the definition. If $|x - y| \le \delta + \delta'$, there is a point $z$ between $x$ and $y$ with $|x - z| \le \delta$ and $|z - y| \le \delta'$. So $|f(x) - f(y)| \le \omega(f, \delta) + \omega(f, \delta')$.
2. Let $m$ be the integer with $m - 1 < \lambda \le m$. By part 1, $\omega(f, \lambda \delta) \le \omega(f, m \delta) \le m \, \omega(f, \delta)$, and $m \le 1 + \lambda$.
3. The second difference is $(f(x + h) - f(x)) - (f(x) - f(x - h))$.
4. Let $x, y$ be two points with the distance $\lambda \delta_j$. By part 2, $|f(x) - f(y)| \le (1 + \lambda) \, \omega(f, \delta_j) = (\delta_j + |x - y|) \, \omega(f, \delta_j) / \delta_j \to 0$.
:::

Part 4 says that no function that is not constant has a modulus smaller than the size of $\delta$. The second modulus goes further, down to $\delta^2$ for smooth functions. It is 0 for linear functions. In @fig:jkbn-moduli the two moduli have different sizes for one of the three functions.

::: figure fig:jkbn-moduli {fig=n23-jkbn-moduli width=1}
The moduli $\omega$ (solid) and $\omega_2$ (dashed) near 0 on logarithmic scales. (a) For $\sqrt{|t|}$ they are $\sqrt\delta$ and $2 \sqrt\delta$. (b) For $|t|$ they are $\delta$ and $2\delta$. (c) For $t \ln |t|$ they are $\delta \ln \frac2\delta$ and $1.763 \, \delta$. In (c) the solid curve and the dashed line are not parallel, and $\omega / \delta$ is not bounded.
:::

## Means of Steklov

To approximate a rough function, we first make it smooth. The mean over a short interval does this, and the moduli measure what it costs.

::: lemma lem:jkbn-steklov (Steklov means) {lean="none: Mathlib has no such means; the lemma comes with the Lean file of the volume"}
Let $f$ be continuous with period $2\pi$, let $h > 0$, and let
$$ f_h(x) = \frac1h \int_{-h/2}^{h/2} f(x + t) \, dt , \qquad f_{hh} = (f_h)_h . $$

1. The function $f_h$ has a continuous derivative, and $\lVert f - f_h \rVert \le \omega(f, \frac h2)$ and $\lVert f_h' \rVert \le \frac1h \, \omega(f, h)$.
2. The function $f_{hh}$ has a continuous second derivative, and $\lVert f - f_{hh} \rVert \le \frac12 \, \omega_2(f, h)$ and $\lVert f_{hh}'' \rVert \le \frac{1}{h^2} \, \omega_2(f, h)$.
:::

::: proof
*Part 1.* The first bound holds because $|t| \le \frac h2$ in the integral. Since $f_h(x) = \frac1h \int_{x - h/2}^{x + h/2} f$, the fundamental theorem of calculus gives
$$ f_h'(x) = \frac1h \Big( f \Big( x + \frac h2 \Big) - f \Big( x - \frac h2 \Big) \Big) . $$ {#eq:jkbn-steklov-derivative}

*Part 2.* We apply @eq:jkbn-steklov-derivative to $f_h$ and then to $f$:
$$ f_{hh}''(x) = \frac1h \Big( f_h' \Big( x + \frac h2 \Big) - f_h' \Big( x - \frac h2 \Big) \Big) = \frac{f(x + h) - 2 f(x) + f(x - h)}{h^2} . $$
Two means of length $h$ make one mean with a weight in the form of a triangle. Indeed the function
$$ g(x) = \frac{1}{h^2} \int_{-h}^{h} (h - |t|) \, f(x + t) \, dt $$
satisfies $g(x) = \frac{1}{h^2} \int_{-h/2}^{h/2} \int_{-h/2}^{h/2} f(x + s + t) \, ds \, dt = f_{hh}(x)$, because the set of $(s, t)$ with $s + t = u$ has the length $h - |u|$ in $t$. We join the parts with $t$ and $-t$ and use $\int_0^h (h - t) \, dt = \frac{h^2}{2}$:
$$ f_{hh}(x) - f(x) = \frac{1}{h^2} \int_0^h (h - t) \, \big( f(x + t) - 2 f(x) + f(x - t) \big) \, dt . $$
So $|f_{hh}(x) - f(x)| \le \frac12 \, \omega_2(f, h)$.
:::

## The class of Zygmund

::: definition def:jkbn-zygmund (Zygmund's class) {lean="none: Mathlib has no Zygmund class; the definition comes with the Lean file of the volume"}
A continuous function $f$ of period $2\pi$ is in the **Zygmund class** if there is a $C$ with $\omega_2(f, h) \le C h$ for all $h > 0$.
:::

Each Lipschitz function is in this class, by part 3 of @prop:jkbn-moduli-rules. The converse is false. The next function shows how far the class goes. It is the case $ab = 1$ of the sums $\sum a^k \cos b^k t$, and @thm:fwrk-nowhere needs $ab > 1$.

::: example ex:jkbn-lacunary (A function of the class without a derivative)
Let $f(t) = \sum_{k=0}^\infty 2^{-k} \cos 2^k t$. The series converges uniformly, so $f$ is continuous.

*The function is in the Zygmund class.* The second difference of $\cos 2^k t$ is $2 \cos 2^k t \, (\cos 2^k h - 1)$. Its absolute value is at most $4$ and at most $4^k h^2$. Let $0 < h \le 1$, and let $m \ge 0$ be the integer with $2^m \le \frac1h < 2^{m+1}$. Then
$$ \omega_2(f, h) \le \sum_{k=0}^{m} 2^k h^2 + \sum_{k > m} 4 \cdot 2^{-k} \le 2^{m+1} h^2 + 4 \cdot 2^{-m} \le 2h + 8h = 10 h . $$
For $h > 1$ we have $\omega_2(f, h) \le 4 \lVert f \rVert \le 8 < 10h$.

*The function has no finite derivative at any point.* Suppose that $f'(t_0)$ exists and is finite. Then
$$ r(t) = f(t_0 + t) - f(t_0) - f'(t_0) \sin t = t \, \eta(t) , \qquad \eta(t) \to 0 \ \text{ for } t \to 0 , $$
and $\eta$ is bounded on $[-\pi, \pi]$. Let $k \ge 3$ and $M = 2^{k-2}$. We test $r$ with $e^{-i 2^k t} J(t)$, where $J = F_{M-1}^2$ is the square of a [[fejer-kernel|Fejér kernel]] (@prop:fejr-fejer-formula). This is a trigonometric polynomial of degree $2M - 2 = 2^{k-1} - 2$ with $J \ge 0$. So the product has only frequencies $-2^k + l$ with $|l| \le 2^{k-1} - 2$. The integral over $[-\pi, \pi]$ of the product with $1$ or $\sin t$ is 0. In the series of $f(t_0 + t)$ only the term with $2^k$ remains, because $2^{k-1}$ and $2^{k+1}$ are too far from $2^k$. So
$$ \int_{-\pi}^{\pi} r(t) \, e^{-i 2^k t} J(t) \, dt = 2^{-k-1} e^{i 2^k t_0} \int_{-\pi}^{\pi} J . $$
By Parseval's formula $\int J = 2\pi \sum_{|l| < M} (1 - \frac{|l|}{M})^2 \ge 2\pi \cdot \frac{2M}{3}$. So the left side has an absolute value of at least $2^{-k-1} \cdot \frac{4\pi M}{3} = \frac{\pi}{6}$ for each $k$.

On the other hand $J(t) \le \min(M^2, \frac{\pi^4}{M^2 t^4})$ by the bounds for $F_{M-1}$. This gives
$$ \int_{-\pi}^{\pi} |t| J(t) \, dt \le 2 \int_0^{\pi/M} M^2 t \, dt + 2 \int_{\pi/M}^\infty \frac{\pi^4}{M^2 t^3} \, dt = 2 \pi^2 . $$
Let $\varepsilon > 0$, and choose $\delta$ with $|\eta(t)| \le \varepsilon$ for $|t| \le \delta$. The part of $\int |r| J$ with $|t| \le \delta$ is at most $2 \pi^2 \varepsilon$. The rest is at most a constant times $M^{-2}$, where the constant depends on $\delta$. So the left side tends to 0 for $k \to \infty$, a contradiction.

In particular $f$ is not Lipschitz. A Lipschitz function is differentiable at almost every point (@thm:ldiff-ftc).
:::

::: check chk:jkbn-moduli
1. What is $\omega_2(f, \delta)$ for $f(x) = 3x + 2$ on $[0, 1]$?
2. Let $\omega(f, 0.1) = 0.02$. Give a bound for $\omega(f, 0.25)$.
3. Which of the functions $|\sin t|$, $\sqrt{|\sin t|}$ is in the Zygmund class?
:::
