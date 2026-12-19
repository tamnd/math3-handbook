---
title: Exercises
---

::: exercise exr:jul-escape-3i {level=1}
Let $c = 3i$. Find the escape radius $R$, the first $n$ with $|f^n(0)| > R$, and decide whether $3i \in M$. What does @thm:jul-dichotomy say about $K_{3i}$? Repeat for $c = -2.1$.
:::

::: exercise exr:jul-orbit-i {level=1}
Compute the orbit of $0$ under $z \mapsto z^2 + i$, and decide whether $0 \in K_i$ and whether $i \in M$. Then find the fixed points of $z \mapsto z^2 + i$ from $z = \frac12 \pm \sqrt{\frac14 - i}$, and decide whether they attract or repel.
:::

::: exercise exr:jul-fixed-chebyshev {level=1}
Find the fixed points of $z \mapsto z^2 - 2$ and their multipliers. Show by @prop:jul-repelling that both lie in $J_{-2}$, and find $t \in [0, \pi]$ with $2\cos t$ equal to each of them.
:::

::: exercise exr:jul-conjugacy {level=2}
1. Show that $z \mapsto z^2 + az + b$ is conjugate to $z \mapsto z^2 + c$ with $c = b + a/2 - a^2/4$.
2. Use @prop:jul-normal-form to show that the logistic map $x \mapsto \mu x(1 - x)$ is conjugate to $f_c$ with $c = \mu/2 - \mu^2/4$, as in @eq:jul-logistic-parameter.
3. For which $\mu$ do two logistic maps give the same $c$? Explain the answer by a conjugacy.
4. Find $c$ for $\mu = 3.2$, and check that it lies in the disc $|c + 1| < 1/4$ of @sec:jul-mandelbrot. What does this say about the logistic map with $\mu = 3.2$?
:::

::: exercise exr:jul-period-two {level=2}
1. Verify $f^2(z) - z = (z^2 - z + c)(z^2 + z + c + 1)$.
2. Find the cycle of period $2$ for $c = -1$ and for $c = 0$.
3. For which $c$ do the points of the second factor coincide with fixed points? Find the multiplier of the fixed point there.
4. Find the points of period $2$ for $c = -2$, and show that they lie in $[-2, 2]$.
:::

::: exercise exr:jul-disc-boundary {level=2}
Show that on the circle $|c + 1| = 1/4$ the cycle of period $2$ has the multiplier $e^{i\theta}$ when $c = -1 + e^{i\theta}/4$. Which points of the circle lie on the real line, and what happens to the cycle there?
:::

::: exercise exr:jul-real-steps {level=2}
Let $c > 1/4$ be real. Show that the orbit of $0$ leaves $[-2, 2]$ after at most $2/(c - \frac14) + 1$ steps. Compare the bound with the $30$ steps of @pit:jul-slow for $c = 0.26$, and with the $312$ steps for $c = \frac14 + 10^{-4}$.
:::

::: exercise exr:jul-cardioid-third {level=2}
Find the point $c$ on the boundary of the main cardioid where the attracting fixed point has the multiplier $e^{2\pi i/3}$. Compare it with the rabbit $c = -0.1226 + 0.7449i$ and with the argument $0.333176$ of a turn of the multiplier of $\alpha$ in @sec:jul-basins.
:::

::: exercise exr:jul-misiurewicz {level=2}
Let $c = i$. Show that the orbit of $0$ lands on a cycle of period $2$, find the multiplier of that cycle, and deduce from @rem:jul-one-cycle that $f_i$ has no attracting cycle.
:::

::: exercise exr:jul-escape-sharp {level=3}
Let $r_0 = \frac12 + \sqrt{\frac14 + |c|}$.

1. Show that $|z| > r_0$ implies $f^n(z) \to \infty$, so that $K_c \subseteq D_{r_0}$.
2. Show that $r_0 \le \max(2, |c|)$, with equality only for $|c| = 2$.
3. Show that $r_0$ is the least radius that works for every $c$ of a given modulus, by the case $c = -|c|$.
4. For $c = i$, compare $r_0$ with $R = 2$.
:::

::: exercise exr:jul-chebyshev-cycles {level=3}
Let $f(z) = z^2 - 2$. Use @thm:jul-chebyshev to show that the $2^n$ solutions of $f^n(z) = z$ are $2\cos(2\pi k/(2^n - 1))$ and $2\cos(2\pi k/(2^n + 1))$, and that $|(f^n)'(z)| = 2^n$ at each of them except $z = 2$. So all cycles of $f$ repel, and they are dense in $J_{-2}$.
:::

::: exercise exr:jul-circle-two {level=3}
Show that $M$ meets the circle $|c| = 2$ only at $c = -2$. Hint: for $|c| = 2$, compare $|c^2 + c| = 2|c + 1|$ with $2$.
:::

::: exercise exr:jul-cantor-extend {level=3}
Let $|c| > (5 + 2\sqrt5)/4 = 2.368034$. Show that there is an $r$ with $r^2 - r \ge |c|$ and $|c| - r > \frac14$, and that the proof of @thm:jul-cantor then works with $\kappa = 1/(2\sqrt{|c| - r}) < 1$. Check the numbers $r = 2.2$ and $\kappa = 0.9129$ of @fig:jul-cantor.
:::

::: exercise exr:jul-area-compute {level=2 compute=true}
Run the function `Area` of the Go package `julia` for $h = 0.01, 0.005, 0.0025$ and $n_{\max} = 100, 10^3, 10^4$. Why do the estimates fall as $n_{\max}$ grows, and why does the border term not shrink with $n_{\max}$? How small must $h$ be for the border term to fall below $0.01$, if it is proportional to $h$?
:::

::: exercise exr:jul-two-methods-compute {level=3 compute=true}
Draw $J_{-1}$ and the Julia set of the rabbit in two ways: as the boundary cells of an escape-time grid (@alg:jul-escape), and by inverse iteration (@alg:jul-inverse) with $10^5$ points. Count, for each method, the share of the boundary cells of the grid that it reaches. Which parts of $J_c$ does inverse iteration reach last?
:::

::: exercise exr:jul-lean {level=2 lean=true}
In Lean with Mathlib, define $g(z) = z^2 - 2$ on $\mathbb{C}$. Prove that $2$ is a fixed point of $g$ (`Function.IsFixedPt`) and that $\lVert g^{[n]}(0) \rVert \le 2$ for every $n$.
:::

::: exercise exr:jul-dense-cycles {level=4 source=julia1918}
Julia proved that $J_c$ is the closure of its periodic points. Prove it in three steps. Let $U$ be an open disc that meets $J_c$, does not contain $c$, and is small enough that $f^{-1}$ has two continuous branches $g_1 \ne g_2$ on $U$.

1. Suppose that $f^n(z) \ne g_1(z)$ and $f^n(z) \ne g_2(z)$ for all $z \in U$ and $n \ge 1$. Show that $h_n = (f^n - g_1)/(g_2 - g_1)$ omits $0$ and $1$ on $U$.
2. Deduce from Montel's theorem on omitted values (see the last section of the chapter) that $f^n$ is normal on $U$, which is false.
3. Conclude that $U$ contains a periodic point.
:::

::: exercise exr:jul-full {level=4 source=douady1982}
Douady and Hubbard proved that $M$ is connected. A first step is that $M$ has no holes: $\mathbb{C} \setminus M$ is connected. Prove it.

1. Show that a polynomial $P$ satisfies $P(c_0) = \frac{1}{2\pi}\int_0^{2\pi} P(c_0 + re^{it})\,dt$, and deduce that on the closure of a bounded open set $W$ the largest value of $|P|$ is taken on $\partial W$.
2. Let $W$ be a bounded component of $\mathbb{C} \setminus M$. Apply step 1 to $P_n(c) = f_c^n(0)$ on $W$, and get a contradiction with @thm:jul-mandelbrot-disc.
:::
