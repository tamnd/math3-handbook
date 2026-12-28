---
title: Exercises
---

::: exercise exr:jkbn-cubic {level=1}
1. Compute $B_n f$ for $f(x) = x^3$. Write the result as $x^3$ plus terms with $\frac1n$ and $\frac{1}{n^2}$.
2. Compare it with Voronovskaya's theorem.
:::

::: exercise exr:jkbn-second-moduli {level=1}
Compute $\omega_2(f, \delta)$ on $[0, 1]$ for $0 < \delta \le \frac12$, for $f(x) = x^2$ and for $f(x) = \sqrt x$.
:::

::: exercise exr:jkbn-sine-bounds {level=1}
Let $f(t) = |\sin t|$.

1. Show that $\omega(f, \delta) = \sin \delta$ for $0 < \delta \le \frac\pi2$.
2. Which bounds do Jackson's theorem and Favard's inequality give for $E_4^*(f)$? Which one is better for all $n$? Compare with the true value $0.0676209$.
:::

::: exercise exr:jkbn-general-interval {level=1}
Let $p$ be a polynomial of degree at most $n$ with $|p| \le M$ on $[a, b]$.

1. Show that $|p'(x)| \le \frac{2n^2 M}{b - a}$ on $[a, b]$ and $|p'(x)| \le \frac{nM}{\sqrt{(x - a)(b - x)}}$ for $a < x < b$.
2. A polynomial of degree 3 satisfies $|p| \le 2$ on $[0, 4]$. Give bounds for $|p'(0)|$ and $|p'(2)|$.
:::

::: exercise exr:jkbn-convex {level=2}
1. Let $f$ be convex on $[0, 1]$ and $n \ge 2$. Show that $B_n f$ is convex. Compute $(B_n f)''$ with the second differences of $f$ at the points $\frac kn$.
2. Let $f(x) = |x - \frac12|$, and let $n$ be even. Show that $B_n f - f$ is largest at $\frac12$, and that its value there is $2^{-n-1} \binom{n}{n/2}$.
:::

::: exercise exr:jkbn-second-zero {level=2}
Let $f$ be continuous with $\omega_2(f, \delta) = 0$ for all $\delta > 0$. Show that $f$ is linear if the domain is $[a, b]$, and that $f$ is constant if the domain is the circle.
:::

::: exercise exr:jkbn-x-log {level=2}
Let $f$ be a function of period $2\pi$ with $f(x) = x \ln |x|$ for $0 < |x| \le 1$ and $f(0) = 0$, and let it have two continuous derivatives on $\mathbb{R}$ without the points $2\pi k$, $k \in \mathbb{Z}$. Show that $f$ is in the Zygmund class and that it is not a Lipschitz function. Hint: for $|x| \le 2h$ use $x = hu$.
:::

::: exercise exr:jkbn-quarter {level=2}
Let $f(x) = (1 - x)^{1/4}$ on $[-1, 1]$. Show that $E_n(f) = O(n^{-1/2})$, and that $E_n(f) = O(n^{-\alpha})$ is false for each $\alpha > \frac12$. Which rate does the Hölder exponent of $f$ on $[-1, 1]$ give?
:::

::: exercise exr:jkbn-jackson-kernel {level=2}
For $n \ge 1$ let
$$ J_n(t) = c_n \Big( \frac{\sin (nt/2)}{\sin (t/2)} \Big)^4 , \qquad c_n = \frac{3}{n (2n^2 + 1)} . $$
This is Jackson's kernel. We write $J_n * f(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - t) J_n(t) \, dt$.

1. Show that $J_n$ is a trigonometric polynomial of degree $2n - 2$ with the mean 1.
2. Show that $\frac{1}{2\pi} \int_{-\pi}^{\pi} |t| J_n(t) \, dt \le \frac{3\pi}{2n}$. Use a bound from @ex:jkbn-lacunary.
3. Show that $\lVert f - J_n * f \rVert \le (1 + \frac{3\pi}{2}) \, \omega(f, \frac1n)$ for each continuous $f$ of period $2\pi$.
4. Show that the error for $f(t) = \cos t$ is at most $\frac{6}{2n^2 + 1}$. What does this say in comparison with the means of Fejér?
:::

::: exercise exr:jkbn-square-mean {level=2}
Let $\lVert T \rVert_2 = \big( \frac{1}{2\pi} \int_0^{2\pi} |T|^2 \big)^{1/2}$. Show that $\lVert T' \rVert_2 \le n \lVert T \rVert_2$ for each trigonometric polynomial of degree at most $n$. When does equality hold?
:::

::: exercise exr:jkbn-net {level=3}
Let $p$ be a real or complex polynomial of degree at most $n \ge 1$, and let $\lVert p \rVert$ be the maximum of $|p|$ on $[-1, 1]$.

1. Let $S \subset [-1, 1]$ be a finite set such that each point of $[-1, 1]$ has a distance of at most $\frac{1}{2n^2}$ from $S$. Show that $\max_S |p| \ge \frac12 \lVert p \rVert$.
2. Show the same for the points $\cos \frac{j\pi}{N}$ with $0 \le j \le N$, if $N \ge \pi n$. How many points does each part need for $n = 100$?
:::

::: exercise exr:jkbn-entire {level=2}
Let $f$ be holomorphic on $\mathbb{C}$, and let $|f(z)| \le A e^{\sigma |z|}$ for all $z$, with numbers $A, \sigma > 0$.

1. Show that $E_n(f) \le 2A e^{\sigma/4} \big( \frac{e\sigma}{2n} \big)^n$ for $n \ge \sigma$. Hint: take $\rho = \frac{2n}{\sigma}$.
2. Show that a continuous function $f$ on $[-1, 1]$ is the restriction of a function that is holomorphic on $\mathbb{C}$ if and only if $E_n(f)^{1/n} \to 0$.
:::

::: exercise exr:jkbn-equality {level=2}
Let $n \ge 1$, let $T \in \mathcal{T}_n$ be real with $\lVert T \rVert = 1$, and let $|T'(t_0)| = n$ for some $t_0$. Show that $T(t) = \pm \sin n(t - t_0)$. Hint: count zeros with multiplicity.
:::

::: exercise exr:jkbn-dini-lipschitz {level=3}
Let $f$ be continuous of period $2\pi$, let $S_n f$ be the partial sums of its Fourier series, and let $L_n$ be the constants of Lebesgue (@ex:fejr-lebesgue-bounds).

1. Show that $\lVert S_n f - f \rVert \le (1 + L_n) \, E_n^*(f)$.
2. Show that $S_n f \to f$ uniformly if $\omega(f, \delta) \ln \frac1\delta \to 0$ for $\delta \to 0$.
:::

::: exercise exr:jkbn-absolute-convergence {level=3}
Let $f$ be continuous of period $2\pi$.

1. Show that $\sum_{2^j < |k| \le 2^{j+1}} |\hat f(k)| \le 2^{(j+1)/2} E_{2^j}^*(f)$ for $j \ge 0$.
2. Suppose that $\sum_{n \ge 1} n^{-1/2} E_n^*(f) < \infty$. Show that the Fourier series of $f$ converges absolutely.
3. Show that the condition on $\omega$ in @exr:ltwo-bernstein-modulus implies the condition in part 2.
:::

::: exercise exr:jkbn-bernstein-saturation {level=4 source=devorelorentz1993}
Let $f \in C[0, 1]$, and suppose that $n(B_n f - f) \to 0$ uniformly on $[0, 1]$. Show that $f$ is linear. Hint: if $f$ is not linear, subtract a line and find a parabola $m + \varepsilon x(1 - x)$ that touches the graph from above at a point of $(0, 1)$.
:::

::: exercise exr:jkbn-sine-compute {level=2 compute=true}
1. Compute $E_n^*(|\sin t|)$ for $n \le 20$ with the exchange method on the circle, or in another way.
2. Compare the numbers with $E_n(|x|)$ and explain what you see.
:::

::: exercise exr:jkbn-lean {level=1 lean=true}
Prove in Lean that $B_n f(x) \ge 0$ for $x \in [0, 1]$ if $f \ge 0$ on $[0, 1]$.
:::

## Talk about it

- A program needs a function to an error of $10^{-6}$. For $|x|$, for $\sqrt{1 - x}$ and for $\frac{1}{1 + 25 x^2}$, which degree would a polynomial need? Would you use a polynomial in each case?
- The inverse theorems say that the errors $E_n^*(f)$ know how smooth $f$ is. Can one use this to find a hidden corner in measured data? What does noise do?
- Bernstein's constant is known with 50 digits, and we found no formula for it. When would you say that a number is known?
