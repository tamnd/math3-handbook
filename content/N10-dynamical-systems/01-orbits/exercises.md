---
title: Exercises
---

::: exercise exr:orb-squaring-orbits {level=1}
Let $f(x) = x^2$ on $\mathbb{R}$. For each $x \in \mathbb{R}$, describe the forward orbit of $x$, say whether $x$ is fixed, periodic or eventually periodic, and find $\omega(x)$. Which points have no preimage, and which have two?
:::

::: exercise exr:orb-quadratic-minus-one {level=1}
Let $f(x) = x^2 - 1$.

1. Find the fixed points of $f$ and decide whether they attract or repel.
2. Show that $\{ 0, -1 \}$ is a $2$-cycle, and compute its multiplier.
3. Solve $f^2(x) = x$, and show that $f$ has no other $2$-cycle.
:::

::: exercise exr:orb-classify {level=1}
Find the fixed points of each map and classify them as attracting, repelling or neutral. Draw a cobweb from one starting point for each.

1. $x \mapsto \cos x$ on $\mathbb{R}$.
2. $x \mapsto x^3$ on $\mathbb{R}$.
3. $x \mapsto \frac12 x + \frac1x$ on $(0, \infty)$.
:::

::: exercise exr:orb-doubling-prime {level=2}
Let $P_n$ be the number of points of prime period $n$ of the doubling map.

1. Compute $P_n$ for $n \le 8$ from @eq:orb-divisor-sum.
2. Let $p$ be a prime. Show that $P_p = 2^p - 2$, and that $P_p / p$ is the number of cycles of prime period $p$.
3. Deduce that $p$ divides $2^p - 2$. This is a case of Fermat's little theorem.
:::

::: exercise exr:orb-floyd {level=2}
1. Run @alg:orb-orbit by hand for the doubling map and $x_0 = \frac{1}{10}$. Record the values of $k$, $\mu$ and $\lambda$.
2. Let $x = p/q$ in lowest terms with $q = 2^e q'$ and $q'$ odd. Show that $D^e(x)$ has an odd denominator and that $D^j(x)$ does not for $j < e$. Conclude that the preperiod of $x$ is $e$.
3. Show that the period of $x$ is the least $\lambda \ge 1$ with $2^\lambda \equiv 1 \pmod{q'}$.
:::

::: exercise exr:orb-power-conjugacy {level=2}
Let $f(x) = 2x$ and $g(x) = 3x$ on $[0, \infty)$.

1. Find $\gamma > 0$ such that $h(x) = x^\gamma$ is a conjugacy from $f$ to $g$.
2. Show that $h$ is a diffeomorphism of $(0, \infty)$, but that $h^{-1}$ is not differentiable at $0$.
3. Show that no conjugacy from $f$ to $g$ on $[0, \infty)$ is a diffeomorphism. (Hint: differentiate $h \circ f = g \circ h$ at $0$.)
:::

::: exercise exr:orb-two-cycle-born {level=2}
For the logistic map with $\mu > 3$, let $q_1 < q_2$ be the $2$-cycle of @ex:orb-logistic-two-cycle.

1. Show that $q_1$ and $q_2$ tend to the fixed point $p_3 = \frac23$ as $\mu \to 3$.
2. Show that the cycle is repelling for $\mu > 1 + \sqrt6$, and that its multiplier is $-1$ at $\mu = 1 + \sqrt6$.
3. Find the $2$-cycle and its multiplier at $\mu = 4$, and compare with the image of the $2$-cycle $\{ \frac25, \frac45 \}$ of the tent map under $h$.
:::

::: exercise exr:orb-degree-power {level=2}
Identify the circle $\mathbb{R}/\mathbb{Z}$ with the unit circle of $\mathbb{C}$ by $x \mapsto e^{2\pi i x}$.

1. Show that $z \mapsto z^d$, for an integer $d$, is the circle map $x \mapsto dx$, and find its degree.
2. Find the degree of $z \mapsto \bar z$ and of $z \mapsto z^2 \bar z^5$.
3. Show that a circle map that is not onto has degree $0$.
:::

::: exercise exr:orb-degree-minus-one {level=2}
1. Show that a continuous circle map of degree $-1$ has at least two fixed points. Find them for the reflection $x \mapsto -x$.
2. Show that a homeomorphism of degree $1$ can have no fixed point, and also infinitely many.
3. Let $f$ be a homeomorphism of degree $-1$. Show that $f^2$ has degree $1$ and at least two fixed points.
:::

::: exercise exr:orb-suspension {level=2}
1. Show that the linear flow $x' = 1$, $y' = \alpha$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$ has the Poincaré map $R_\alpha$ on the circle $x = 0$, with return time $1$.
2. Show that this flow is the suspension of $R_\alpha$.
3. Use @thm:orb-irrational-rotation to show that for irrational $\alpha$ every orbit of the flow is dense in the torus.
:::

::: exercise exr:orb-count-periodic {level=2 compute=true}
Count the points of period $n$ of the tent map and of the logistic map $L(x) = 4x(1 - x)$, for $n = 1, \ldots, 14$.

1. For the tent map, use @alg:orb-periodic-count, with the package `iterate` or your own program, and check the count $2^n$.
2. For $L$, count the sign changes of $L^n(x) - x$ on a grid of $N + 1$ equally spaced points of $[0, 1]$, for $N = 10^5$ and $N = 10^6$, and compare with $2^n$.
3. Explain the difference. Where in $[0, 1]$ are the laps of $L^n$ narrowest, and how narrow are they?
:::

::: exercise exr:orb-lean {level=2 lean=true}
Prove in Lean that $0$ is a periodic point of period $2$ of $f(x) = x^2 - 1$ on $\mathbb{R}$, in the form `Function.IsPeriodicPt f 2 0` of Mathlib, with `norm_num`. Then prove that $0$ is not fixed and that its least period `Function.minimalPeriod f 0` is $2$.
:::

::: exercise exr:orb-neutral-cases {level=3}
1. Show that $0$ is an attracting fixed point of $x \mapsto x - x^3$ and a repelling fixed point of $x \mapsto x + x^3$, and find the rate at which the orbits of the first map approach $0$.
2. Show that $0$ is attracting for $x \mapsto -x + x^3$ and repelling for $x \mapsto -x - x^3$, by studying the second iterates.
3. Let $p$ be a fixed point of a $C^1$ map of an interval. Show that if $p$ is attracting then $|f'(p)| \le 1$, and that if $p$ is repelling then $|f'(p)| \ge 1$.
:::

::: exercise exr:orb-conjugacy-keeps {level=3}
Let $h$ be a conjugacy from $f \colon X \to X$ to $g \colon Y \to Y$.

1. Prove part 3 of @thm:orb-conjugacy-keeps: $h(\omega(x)) = \omega(h(x))$.
2. Prove part 4: $p$ is attracting for $f$ if and only if $h(p)$ is attracting for $g$, and the same for repelling.
3. Let $h$ be only a semiconjugacy. Show that $h(\omega(x)) \subseteq \omega(h(x))$, with equality when $X$ is compact.
:::

::: exercise exr:orb-subgroup-rotation {level=3}
This exercise gives a second proof of the density in @thm:orb-irrational-rotation.

1. Let $G$ be a subgroup of $(\mathbb{R}, +)$ other than $\{ 0 \}$, and let $a = \inf \{ g \in G : g > 0 \}$. Show that $G = a\mathbb{Z}$ if $a > 0$, and that $G$ is dense in $\mathbb{R}$ if $a = 0$.
2. Let $\alpha$ be irrational. Show that $\mathbb{Z} + \alpha \mathbb{Z}$ is not of the form $a\mathbb{Z}$, so it is dense.
3. Deduce that the forward orbit of $0$ under $R_\alpha$ is dense, and then that every forward orbit is.
:::

::: exercise exr:orb-chebyshev {level=3}
Let $C(x) = 2x^2 - 1$ on $[-1, 1]$.

1. Show that $C(\cos \theta) = \cos 2\theta$, and that $k(x) = \cos \pi x$ is a conjugacy from the tent map to $C$.
2. Find an affine map $a(x) = sx + t$ that conjugates $C$ to the logistic map $L(x) = 4x(1 - x)$, and compose to get a second proof of @prop:orb-tent-logistic.
3. Find all points of period $3$ of $C$ in closed form, and group them into cycles.
:::

::: exercise exr:orb-newton-doubling {level=4 source=devaney2003}
Newton's method for $g(x) = x^2 + 1$ is $N(x) = \frac12 (x - 1/x)$ on $\mathbb{R} \setminus \{ 0 \}$. Devaney's textbook treats it as a dynamical system [@devaney2003].

1. Show that $h(\theta) = \cot(\pi \theta)$ is a homeomorphism from $(0, 1)$ onto $\mathbb{R}$ with $N(h(\theta)) = h(2\theta \bmod 1)$ whenever $2\theta \not\equiv 0$.
2. Extend $N$ to $\mathbb{R} \cup \{ \infty \}$ by $N(0) = N(\infty) = \infty$, and show that it is conjugate to the doubling map of the circle.
3. Deduce that the periodic points of $N$ are dense in $\mathbb{R}$, and that $N$ has a dense orbit. Find a $2$-cycle of $N$ in closed form.
4. Read Devaney's treatment of Newton's method, and compare his argument with yours.
:::

::: exercise exr:orb-poincare-torus {level=4 source=poincare1885}
In the third part of his memoir on the curves defined by differential equations [@poincare1885], Poincaré studies the integral curves on a torus.

1. Read the chapter on the torus. What section does he cut the torus along, and what does he call the image of a point of the section under the return map?
2. He shows that the return map keeps the cyclic order of the points on the section. Explain why this holds, using the fact that two solutions cannot cross.
3. He introduces a number that measures the mean rotation of the return map. Compute it for the return map $R_\alpha$ of @exr:orb-suspension, and compare his conclusions for rational and irrational values with @thm:orb-irrational-rotation.
:::
