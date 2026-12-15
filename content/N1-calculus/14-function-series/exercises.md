---
title: Exercises
---

::: exercise exr:fs-decide {level=1}
Find the pointwise limit on the given set, and decide whether the convergence is uniform.

1. $f_n(x) = x^2/n$ on $[0, 2]$.
2. $f_n(x) = \dfrac{1}{1 + nx}$ on $[0, 1]$, and on $[1, 2]$.
3. $f_n(x) = x^n - x^{n+1}$ on $[0, 1]$.
4. $f_n(x) = x/n$ on $\mathbb{R}$.
:::

::: exercise exr:fs-norms {level=1}
Compute the uniform norm.

1. $\lVert x - x^3 \rVert_{[0, 1]}$.
2. $\lVert 1/(1 + x^2) \rVert_{\mathbb{R}}$.
3. $\lVert x^2 - x \rVert_{[-1, 1]}$.
:::

::: exercise exr:fs-two-limits {level=1}
1. Let $a_{m,n} = \dfrac{m}{m + n}$. Compute $\lim_{m \to \infty} \lim_{n \to \infty} a_{m,n}$ and $\lim_{n \to \infty} \lim_{m \to \infty} a_{m,n}$.
2. Let $f_n(x) = \dfrac{nx}{1 + nx}$ on $(0, \infty)$. Compute $\lim_{n \to \infty} \lim_{x \to 0^+} f_n(x)$ and $\lim_{x \to 0^+} \lim_{n \to \infty} f_n(x)$. What does the answer say about uniform convergence on $(0, 1]$?
:::

::: exercise exr:fs-tent-heights {level=1}
For $c_n > 0$ let $G_n$ be the tent on $[0, 1/n]$ with its peak $c_n$ at $1/(2n)$, and $G_n = 0$ on $[1/n, 1]$.

1. Show that $G_n \to 0$ pointwise on $[0, 1]$ for every choice of $(c_n)$, and compute $\int_0^1 G_n$ and $\lVert G_n \rVert_{[0, 1]}$.
2. For which $c_n$ does $\int_0^1 G_n \to 0$? For which $c_n$ is the convergence uniform? Use $c_n = \sqrt n$ to show that the integrals can tend to 0 without uniform convergence.
:::

::: exercise exr:fs-m-test-apply {level=1}
Use the M-test to prove uniform convergence on the given set, and give a bound for the error of the partial sum $s_n$.

1. $\sum_{k \ge 1} x^k/k^3$ on $[-1, 1]$. Show that $\dfrac{1}{k^3} < \dfrac12\left( \dfrac{1}{(k-1)k} - \dfrac{1}{k(k+1)} \right)$ for $k \ge 2$, and deduce the bound $1/(2n^2)$.
2. $\sum_{k \ge 1} (x/2)^k$ on $[-1, 1]$.
3. $\sum_{k \ge 1} \dfrac{x^k}{k\,3^k}$ on $[-2, 2]$.
:::

::: exercise exr:fs-sum-product {level=2}
Let $f_n \to f$ and $g_n \to g$ uniformly on $D$.

1. Prove that $f_n + g_n \to f + g$ uniformly on $D$.
2. Let $f_n(x) = g_n(x) = x + 1/n$ on $\mathbb{R}$. Show that $f_n g_n$ does not converge uniformly to $x^2$.
3. Prove that $f_n g_n \to fg$ uniformly when $f$ and $g$ are bounded on $D$.
:::

::: exercise exr:fs-dini-apply {level=2}
Let $f_n(x) = \dfrac{nx}{1 + nx}$.

1. Show that $f_n(x) \le f_{n+1}(x)$ for $x \ge 0$, and use @prop:fs-dini to prove that $f_n \to 1$ uniformly on $[1, 2]$.
2. Compute $\lVert f_n - 1 \rVert_{[1, 2]}$ directly.
3. On $[0, 1]$ the sequence is still increasing. Which hypothesis of @prop:fs-dini fails there?
:::

::: exercise exr:fs-sqrt-bound {level=2}
Let $p_n$ be the polynomials of @eq:fs-sqrt-iteration.

1. Compute $p_3$, and check that $p_3(1) = \tfrac{127}{128}$.
2. Prove that $0 \le \sqrt x - p_n(x) \le \sqrt x \left(1 - \tfrac{\sqrt x}{2}\right)^n$ for $x \in [0, 1]$.
3. Prove that $y(1 - y/2)^n \le 2/(n + 1)$ for $y \in [0, 1]$, and deduce $\lVert \sqrt x - p_n \rVert_{[0, 1]} \le 2/(n + 1)$. This proves the uniform convergence without Dini's theorem.
4. Deduce that $\lVert |t| - p_n(t^2) \rVert_{[-1, 1]} \le 2/(n + 1)$.
:::

::: exercise exr:fs-integral-limit {level=2}
Let $f_n(x) = nx(1 - x^2)^n$ on $[0, 1]$.

1. Show that $f_n \to 0$ pointwise on $[0, 1]$.
2. Compute $\int_0^1 f_n$ with the antiderivative $-\dfrac{n(1 - x^2)^{n+1}}{2(n+1)}$ and @thm:ftc-second, and find its limit.
3. Explain why this does not contradict @thm:uniform-limit-integral. Use Bernoulli's inequality to show $f_n(1/n) \ge 1 - 1/n$, and so confirm it.
:::

::: exercise exr:fs-termwise {level=2}
Start from $\sum_{k \ge 1} k x^{k-1} = 1/(1 - x)^2$ for $|x| < 1$, from @ex:fs-m-test.

1. Prove that $\sum_{k \ge 1} k^2 x^{k-1} = \dfrac{1 + x}{(1 - x)^3}$ for $|x| < 1$, with @cor:fs-termwise on $[-r, r]$.
2. Deduce $\sum_{k \ge 1} k/2^k = 2$ and $\sum_{k \ge 1} k^2/2^k = 6$.
:::

::: exercise exr:fs-takagi-values {level=2}
Let $T$ be Takagi's function of @def:fs-takagi.

1. Prove that $T(1 - x) = T(x)$ for all $x$.
2. Prove that $T(x/2) = x/2 + T(x)/2$ for $x \in [0, 1]$.
3. Compute $T(\tfrac16)$, $T(\tfrac38)$ and $T(\tfrac23)$.
:::

::: exercise exr:fs-one-sided-chords {level=2}
Let $f(x) = x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$, with $\sin$ from Chapter 16. Let $u_n = 1/(2\pi n + \pi/2)$ and $v_n = 1/(2\pi n - \pi/2)$.

1. Prove that $f'(0) = 0$.
2. Show that $f(u_n) = u_n^2$ and $f(v_n) = -v_n^2$.
3. Prove that $\dfrac{f(v_n) - f(u_n)}{v_n - u_n} \to -\dfrac{2}{\pi}$. Why does this not contradict @lem:fs-straddle?
:::

::: exercise exr:fs-bernstein-errors {level=2 compute=true}
Use the package `examples/N1/bernstein`, or your own program of @alg:bernstein.

1. For $f(x) = |x - \tfrac12|$ compute $\lVert f - B_n f \rVert_{[0, 1]}$ on a grid for $n = 10, 40, 160, 640$. Compare with $1/\sqrt{2\pi n}$, and check that four times the degree halves the error.
2. For $f(x) = x^2$ compare the computed error with $1/(4n)$ of @ex:fs-bernstein-small.
3. Which $n$ does the bound @eq:fs-bernstein-bound ask for, to get $\lVert f - B_n f \rVert < 0.01$ for $f(x) = |x - \tfrac12|$? Use $M = \tfrac12$, $\varepsilon = 0.01$ and $\delta = 0.005$. Compare with the $n$ that the computation shows is enough.
:::

::: exercise exr:fs-integrable-limit {level=3}
Let $f_n$ be Riemann integrable on $[a, b]$ (@def:riemann-integral), and let $f_n \to f$ uniformly on $[a, b]$. Prove that $f$ is Riemann integrable and that $\int_a^b f_n \to \int_a^b f$. Use the criterion @thm:riemann-criterion with upper and lower sums.
:::

::: exercise exr:fs-derivative-mvt {level=3}
Prove @thm:uniform-limit-derivative without the continuity of $f_n'$: let each $f_n$ be differentiable on $[a, b]$, let $f_n' \to g$ uniformly, and let $(f_n(c))$ converge for some $c \in [a, b]$.

1. Apply @thm:mean-value to $f_n - f_m$ to prove that $(f_n)$ converges uniformly to some $f$.
2. Fix $x$, and show that the difference quotients $\dfrac{f_n(y) - f_n(x)}{y - x}$ converge uniformly in $y \ne x$ as $n \to \infty$. Deduce $f'(x) = g(x)$.
:::

::: exercise exr:fs-takagi-modulus {level=3}
Let $T$ be Takagi's function, and let $|x - y| \le 2^{-m}$ with $m \ge 1$. Prove that
$$ |T(x) - T(y)| \le m|x - y| + 2^{-m} \le (m + 1)\,2^{-m} . $$
Deduce a $\delta$ for each $\varepsilon$ in @def:uniformly-continuous. Show that no bound $|T(x) - T(y)| \le K|x - y|$ holds for all $x, y$.
:::

::: exercise exr:fs-bernstein-lipschitz {level=3}
Let $|f(x) - f(y)| \le K|x - y|$ for $x, y \in [0, 1]$. Prove that $\lVert f - B_n f \rVert_{[0, 1]} \le \dfrac{K}{2\sqrt n}$. Compare this with the errors of $|x - \tfrac12|$ in @sec:fs-approximation.
:::

::: exercise exr:fs-polynomials-on-r {level=3}
Let $p_n$ be polynomials that converge uniformly on $\mathbb{R}$ to a function $f$. Prove that $f$ is a polynomial. Deduce that the Weierstrass approximation theorem fails on $\mathbb{R}$ for $f(x) = |x|$.
:::

::: exercise exr:fs-weierstrass-nowhere {level=4 source=duboisreymond1875}
Let $0 < a < 1$, let $b$ be an odd integer, and let $ab > 1 + \tfrac{3\pi}{2}$. Prove that $W(x) = \sum_{k \ge 0} a^k \cos(b^k \pi x)$ is continuous on $\mathbb{R}$ and has no derivative at any point. This is the original example of Weierstrass of 1872. Hardy proved the same result for $ab \ge 1$ [@hardy1916].
:::

## Talk about it

- The definitions of pointwise and uniform convergence use the same words in another order. Write both with quantifiers, and discuss with a partner which choice depends on which variable. Compare with continuity and uniform continuity in Chapter 6.
- Cauchy believed in 1821 that a convergent series of continuous functions has a continuous sum. Find the step of his argument that needs uniform convergence, and discuss how a careful reader of 1821 could have found the gap.
- Explain to a friend, with @fig:fs-uniform-band, why a sequence of continuous functions that stays in every band around its limit cannot converge to a function with a jump.
- A small project: write a program that draws the partial sums of Takagi's function and computes the slopes $D_n$ of @thm:fs-takagi-nowhere at a point $x$ of your choice. Try $x = \tfrac13$, $x = \tfrac15$ and a random $x$, print $D_1, \dots, D_{20}$, and describe what you see.
