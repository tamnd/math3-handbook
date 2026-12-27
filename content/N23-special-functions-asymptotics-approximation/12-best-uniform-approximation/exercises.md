---
title: Exercises
---

::: exercise exr:chba-constant {level=1}
1. Find the best constant for $f(x) = x^3 - x$ on $[-1, 2]$, the error and the alternation points.
2. Which points and numbers $\lambda_i$ of @prop:chba-certificate show that it is the best one?
:::

::: exercise exr:chba-cubic-line {level=1}
Find the best line for $x^3$ on $[0, 1]$ and its error.
:::

::: exercise exr:chba-next-degree {level=1}
1. Show that $E_n(T_{n+1}) = 1$, and that 0 is the best polynomial of degree at most $n$.
2. Let $m \ge 1$. What is $E_n(T_m)$ for all $n \ge 0$?
:::

::: exercise exr:chba-even-span {level=1}
Let $V$ be the span of $1$ and $x^2$, and let $f(x) = x$.

1. Show that $V$ is a Haar space on $[0, 1]$. Find the best approximation of $f$ there.
2. Show that $V$ is not a Haar space on $[-1, 1]$. Find the distance from $f$ to $V$ there, and all best approximations.
:::

::: exercise exr:chba-trigonometric {level=2}
1. Show that the real trigonometric polynomials $t(\theta) = a_0 + \sum_{k=1}^m (a_k \cos k\theta + b_k \sin k\theta)$ form a Haar space of dimension $2m + 1$ on the circle.
2. The span of $\cos \theta$ and $\sin \theta$ has dimension 2. Is it a Haar space on the circle? Is it one on $[0, 3]$?
:::

::: exercise exr:chba-exponentials {level=2}
1. Let $\lambda_1, \dots, \lambda_n$ be different real numbers. Show that a sum $\sum_i a_i e^{\lambda_i x}$ whose coefficients are not all 0 has at most $n - 1$ real zeros. Use Rolle's theorem.
2. Show that $x^{\lambda_1}, \dots, x^{\lambda_n}$ span a Haar space of dimension $n$ on $[a, b]$ for $0 < a < b$.
:::

::: exercise exr:chba-symmetry {level=2}
Let $V$ be a Haar space on $K$, and let $\varphi \colon K \to K$ be a homeomorphism such that $v \circ \varphi \in V$ for all $v \in V$. Let $f \in C(K)$.

1. Show that $f \circ \varphi = f$ gives $Pf \circ \varphi = Pf$, and that $f \circ \varphi = -f$ gives $Pf \circ \varphi = -Pf$.
2. Let $f \in C[-1, 1]$ be odd and $m \ge 1$. Show that $E_{2m}(f) = E_{2m-1}(f)$.
3. Let $f$ be continuous on the circle with $f(\theta + \pi) = -f(\theta)$. Which frequencies can occur in its best trigonometric polynomial of degree at most $m$?
:::

::: exercise exr:chba-convex-line {level=2}
Let $f \in C[a, b]$ be strictly convex.

1. Show that the best line for $f$ has the slope $s = \frac{f(b) - f(a)}{b - a}$ of the chord. Let $t$ be the point where $f(x) - sx$ is least. Find the best line and its error in terms of $a$ and $t$.
2. Show that there are exactly three points where the error is extreme.
3. Find the best line for $\frac1x$ on $[1, 2]$, and compare the error with @prop:chba-pole.
:::

::: exercise exr:chba-cosine-bound {level=2}
1. Show with five points that $E_3(\cos x) \ge \frac14 \big( \cos 1 - 2 \cos \frac{1}{\sqrt2} + 1 \big) = 0.00495328$ on $[-1, 1]$.
2. Find $E_3(\cos x)$ to six digits with @exr:chba-convex-line and the function $\cos \sqrt s$ on $[0, 1]$.
:::

::: exercise exr:chba-leading {level=2}
1. Let $p(x) = \alpha x^n + \cdots$ have degree at most $n \ge 1$ and $|p| \le 1$ on $[-1, 1]$. Derive $|\alpha| \le 2^{n-1}$ from @thm:chba-growth.
2. Show that each polynomial $x^n + \cdots$ with real coefficients and $n \ge 1$ takes a value of absolute value at least 2 on each closed interval of length 4.
:::

::: exercise exr:chba-gamma-constants {level=2}
1. Let $V$ be the space of constants on a compact $K$ with at least two points. Find the largest $\gamma$ in @thm:chba-strong for each $f$.
2. Let $V$ be the space of the multiples of $x$ on $[1, 2]$ and $f = 1$. Find the best approximation and the largest $\gamma$.
:::

::: exercise exr:chba-mean-power {level=2}
1. Find the best approximation of $x^{n+1}$ in the mean by polynomials of degree at most $n$ on $[-1, 1]$, and show that the error is $2^{-n}$.
2. Show that $\int_{-1}^1 |p| \, dx \ge 2^{1-m}$ for each polynomial $p(x) = x^m + \cdots$ with real coefficients and $m \ge 1$.
:::

::: exercise exr:chba-root {level=3}
Let $u = 1.191488$ be the real solution of $u^3 - u = \frac12$, let $d = \frac{u - 1}{2(u + 1)} = 0.0436890$ and
$$ r(x) = \frac{d + (u + 2) x}{1 + 2u x} . $$

1. Show with $y = \sqrt x$ that
$$ \sqrt x - r(x) - d = \frac{2u (y - 1)(y - u + 1)^2}{1 + 2u y^2} , \qquad \sqrt x - r(x) + d = \frac{2u y (y - y_2)^2}{1 + 2u y^2} , \quad y_2 = \frac{1}{\sqrt{2u}} . $$
2. Show that $r$ is the best approximation of $\sqrt x$ on $[0, 1]$ of the type $(1, 1)$.
3. Which function of the type $(2, 2)$ is best for $|x|$ on $[-1, 1]$? Compare the error with $E_4(|x|) = 0.0676209$.
:::

::: exercise exr:chba-large-exponents {level=3}
Let $V$ be a Haar space on $[a, b]$ and $f \in C[a, b]$, with the best approximation $p$. For $s \ge 1$ let $\lVert g \rVert_s = \big( \int_a^b |g|^s \, dx \big)^{1/s}$, and let $p_s \in V$ be such that $\lVert f - p_s \rVert_s$ is as small as possible. Show that $p_s \to p$ uniformly as $s \to \infty$.
:::

::: exercise exr:chba-disc {level=3}
Let $V \subseteq C(K)$ be a linear space of dimension 2 with the basis $v_1$, $v_2$. For $x, y \in K$ let $D(x, y) = v_1(x) v_2(y) - v_2(x) v_1(y)$.

1. Show that $V$ is a Haar space if and only if $D(x, y) \ne 0$ for all $x \ne y$.
2. Show that no space $V$ of dimension 2 is a Haar space if $K$ is a disc or a circle.
3. Let $K$ consist of three segments with one common end point and no other common points. Show the same for this $K$.
:::

::: exercise exr:chba-rational-alternation {level=4 source=trefethen2019}
Let $r = \frac pq$ in lowest terms have the type $(m, n)$ with the defect $\delta$ and no pole in $[a, b]$, and let $f \in C[a, b]$. Suppose that $f - r$ takes the values $\pm \lVert f - r \rVert$ with alternate signs at $N = m + n + 2 - \delta$ points. Show that each function $r_1 \ne r$ of the type $(m, n)$ without a pole in $[a, b]$ satisfies $\lVert f - r_1 \rVert > \lVert f - r \rVert$. Use @lem:chba-weights.
:::

::: exercise exr:chba-absolute-compute {level=2 compute=true}
1. Compute $E_{10}(|x|)$ to ten digits with the exchange method for $\sqrt t$ on $[0, 1]$ and the degree 5. Why does this give the same number?
2. Run the method for $|x|$ itself on $[-1, 1]$ with $n = 10$, from the 12 extreme points of $T_{11}$. Why is the first level 0, and what does @alg:chba-exchange do then?
:::

::: exercise exr:chba-lean {level=1 lean=true}
Let $f \colon \mathbb{R} \to \mathbb{R}$, $x < y < z$ and $\delta \in \mathbb{R}$ with $f(x) \ge \delta$, $f(y) \le -\delta$ and $f(z) \ge \delta$. Prove in Lean that no line $\alpha t + \beta$ satisfies $|f(t) - (\alpha t + \beta)| < \delta$ at all three points $t = x, y, z$. This is the smallest case of @prop:chba-lower-bound.
:::

## Talk about it

- The best polynomial depends on $f$ in a way that is not linear, and interpolation is linear. Where does each property help, and where is it a problem?
- The best approximation in the mean ignores what happens on a small set, and the best uniform one looks only at the worst points. Which would you choose for a sound signal, for the sine function of a pocket calculator, and for measured data with a few wrong values?
- A Haar space of dimension 2 or more exists only on parts of a circle. How would you define a good approximation for functions on a square, if the best one is not unique?
