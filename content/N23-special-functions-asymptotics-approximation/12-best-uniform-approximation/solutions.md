---
title: Solutions
---

## Check yourself

::: answer chk:chba-opening
1. The error is a convex function with the values $d$, $-d$, $d$ at $-1$, $t$, $1$. So it is equal at the two ends, and the line has the same increase over $[-1, 1]$ as $e^x$.
2. The signs alternate at three points. If a line had an error of less than $0.25$ at all three, its difference with $q$ would have the signs of the errors of $q$ there, so alternate signs at three points. So $E_1(e^x) \ge 0.25$. There is no upper bound, because we do not know the error of $q$ at other points.
:::

::: answer chk:chba-haar
1. Not on $[0, 1]$, since $x^2 - \frac12 x$ has the two zeros $0$ and $\frac12$. It is one on $[1, 2]$: $\alpha x + \beta x^2 = x (\alpha + \beta x)$ has at most one zero there.
2. $C(K)$ has dimension $n$, so $V = C(K)$. It is a Haar space, because a function with $n$ zeros is 0. The distance is 0.
3. The mean $\frac12(p + q)$ and the function $m + tv$ must be in $V$.
:::

::: answer chk:chba-alternation
1. No. A best polynomial of degree 3 needs five points with alternate signs. Here only $+$, $-$, $+$, $-$ alternate, if these are all extreme points.
2. The best approximation is 0. The error $\cos 3\theta$ takes the values $\pm 1$ with alternate signs at the $6 = 2 \cdot 2 + 2$ points $\frac{k\pi}{3}$, $0 \le k \le 5$.
3. The point $x_1 = 0$ with $\lambda_1 = 1$. The error is 1 there, and each function of $V$ is 0 there. So $k = 1 < n + 1$, and $V$ is no Haar space.
:::

::: answer chk:chba-strong
1. By the triangle inequality $\lVert f - q \rVert \le \lVert f - p \rVert + \lVert p - q \rVert$. Take a $q \ne p$.
2. No. For $q = \frac x2 \ne p$ the two errors are equal, so $\gamma \lVert p - q \rVert \le 0$.
:::

::: answer chk:chba-exchange
1. The error at $x_0$ has the other sign than at $t$, so $x_2$ goes. The new points are $t < x_0 < x_1$ with the signs $-$, $+$, $-$.
2. $0.10 \le d \le 0.16$. By @eq:chba-new-level the next level is larger than $0.10$, so even $d > 0.10$.
3. Yes, if the values of $f$ at the points are those of some $p \in V$. Then the next level is $\theta_0 M_0 > 0$, for each choice of the point that goes, because $f - p$ is 0 at all points except $t$.
:::

::: answer chk:chba-growth
1. With $x = 1 + s$ the interval $[0, 2]$ becomes $-1 \le s \le 1$, and $2.5$ becomes $s = 1.5$. So $|p(2.5)| \le 0.01 \cdot T_5(1.5) = 0.615$.
2. It is $\frac{1}{a^2 - 1}$. The function is monotone on $[-1, 1]$, so the best constant has the error $\frac12 \big( \frac{1}{a - 1} - \frac{1}{a + 1} \big) = \frac{1}{a^2 - 1}$.
3. No. $T_n$ has zeros in $(-1, 1)$, and the constant 1 is not 0 there.
:::

::: answer chk:chba-duality
1. The conditions are $\sum c_i = 0$ and $\sum |c_i| = 1$ with at most two points. So $c_1 = \frac12$, $c_2 = -\frac12$, and $E_0(f) = \frac12 \max (f(x_1) - f(x_2)) = \frac12 (\max f - \min f)$.
2. The set $\{ f = p \}$ has at most one point. So the condition is $\int \operatorname{sgn}(f - p) \, dx = 0$: the error is positive on one half of the interval. The best constant is $f(0)$.
3. The zeros of $U_3$ are $0$ and $\pm \frac{1}{\sqrt2}$, and $f''' = 6$. The interpolating polynomial is $\frac x2$.
:::

::: answer chk:chba-rational
1. The first is $\frac1x$, of the type $(0, 1)$. The second is in lowest terms, of the type $(1, 2)$. Its defect in the type $(3, 3)$ is $\min(3 - 1, 3 - 2) = 1$.
2. $p(-\xi^k) = 0$, so $r(\xi^k) = \xi^k \frac{p(\xi^k)}{p(\xi^k)} = \xi^k$, and $r$ is even.
3. We need $\sqrt n \ge \ln (3 \cdot 10^6) = 14.914$, so $n \ge 223$.
:::

::: answer chk:chba-computing
1. The factor cancels. By @prop:dual-lagrange for the constant 1, the sum is $\frac{1}{\ell(t)}$.
2. By at most $\frac{3}{1.4} < 2.2$.
3. The number $M$ is then too small, and $M \le (1 + \tau) |h|$ can hold although the true maximum is larger.
:::

::: answer chk:chba-link-numerical-approximation
1. $a_{n+1} = c_{n+1} = 1$ and all other coefficients are 0. So the numbers are $1$, $\frac\pi4$, $E_n(f) = 1$ and $1$. The lower bound with $\frac\pi4$ is not sharp here. For functions with other coefficients $a_{3(n+1)}, a_{5(n+1)}, \dots$ the number $|a_{n+1}|$ can be larger than $E_n(f)$, so some factor less than 1 is needed.
2. $E_n(f) \le \sum_{k > n} 2 \rho^{-k} = \frac{2 \rho^{-n}}{\rho - 1} = 4 \cdot 1.5^{-n}$. This is at most $10^{-6}$ for $n \ge 38$.
:::

## Exercises

::: solution exr:chba-constant
1. $f' = 3x^2 - 1$ is 0 at $\pm \frac{1}{\sqrt3}$. The values are $f(-1) = 0$, $f \big( -\frac{1}{\sqrt3} \big) = 0.384900$, $f \big( \frac{1}{\sqrt3} \big) = -0.384900$ and $f(2) = 6$. So the best constant is $\frac12 (6 - 0.384900) = 2.807550$, with the error $3.192450$ and the alternation points $\frac{1}{\sqrt3}$ and $2$.
2. These two points with $\lambda_1 = \lambda_2 = \frac12$. The signs of the error are $-$ and $+$, so the sum in @eq:chba-certificate is $\frac12 (-v + v) = 0$ for each constant $v$.
:::

::: solution exr:chba-cubic-line
The chord is $x$, and $x^3 - x$ is 0 at 0 and 1 and has the minimum $-\frac{2}{3\sqrt3}$ at $\frac{1}{\sqrt3}$. For $p(x) = x - \frac{1}{3\sqrt3} = x - 0.192450$ the error is $\frac{1}{3\sqrt3}$ at 0 and 1 and $-\frac{1}{3\sqrt3}$ at $\frac{1}{\sqrt3}$, and it stays between these values. So $p$ is best, with the error $0.192450$.
:::

::: solution exr:chba-next-degree
1. $T_{n+1}$ takes the values $\pm 1$ with alternate signs at the $n + 2$ points $\cos \frac{i\pi}{n+1}$, and $\lVert T_{n+1} \rVert = 1$. By @thm:chba-alternation 0 is the best polynomial.
2. For $n \ge m$ it is 0. For $n < m$ it is 1, because the $m + 1 \ge n + 2$ alternation points are enough.
:::

::: solution exr:chba-even-span
1. $\alpha + \beta x^2$ with $(\alpha, \beta) \ne 0$ has at most one zero in $[0, 1]$. The error $x - x^2 - \frac18$ has the values $-\frac18$, $\frac18$, $-\frac18$ at $0$, $\frac12$, $1$ and stays between them. So $x^2 + \frac18$ is best, with the distance $\frac18$.
2. $x^2 - \frac14$ has two zeros. Each $u \in V$ is even, so $(f - u)(1) - (f - u)(-1) = 2$, and $\lVert f - u \rVert \ge 1 = \lVert f - 0 \rVert$. So the distance is 1. If $u$ is best, then $1 - u(1) \le 1$ and $-1 - u(1) \ge -1$, so $u(1) = 0$ and $u = \alpha (1 - x^2)$. The error $e = x - \alpha (1 - x^2)$ has $e(\pm 1) = \pm 1$ and $e' = 1 + 2 \alpha x$. For $|\alpha| \le \frac12$ it is increasing, so $|e| \le 1$. For $|\alpha| > \frac12$ we have $e' < 0$ at $1$ or at $-1$, so $e$ is larger than 1 near $1$ or less than $-1$ near $-1$. So the best approximations are $\alpha (1 - x^2)$ with $|\alpha| \le \frac12$.
:::

::: solution exr:chba-trigonometric
1. Let $z = e^{i\theta}$. Then $z^m t(\theta)$ is a polynomial $Q(z)$ of degree at most $2m$ with the coefficients $a_0$ at $z^m$ and $\frac12 (a_k \mp i b_k)$ at $z^{m \pm k}$. If $t = 0$ as a function, then $Q$ has infinitely many zeros, so $Q = 0$ and all $a_k$, $b_k$ are 0. So the dimension is $2m + 1$. If $t \ne 0$, then $Q \ne 0$ has at most $2m$ zeros, and different $\theta$ on the circle give different $z$.
2. $a \cos \theta + b \sin \theta = \rho \cos(\theta - \theta_0)$ has two zeros on the circle, at the distance $\pi$. So the span is no Haar space there. On $[0, 3]$ there is at most one zero, because $3 < \pi$. So it is one there.
:::

::: solution exr:chba-exponentials
1. We use induction on the number $n$ of terms. For $n = 1$ there is no zero. Let $n \ge 2$ and $g = \sum a_i e^{\lambda_i x}$. If some $a_i = 0$, there are fewer terms. If all $a_i \ne 0$, let $h = e^{-\lambda_n x} g$, which has the same zeros. Its derivative $h' = \sum_{i < n} a_i (\lambda_i - \lambda_n) e^{(\lambda_i - \lambda_n) x}$ has $n - 1$ terms with nonzero coefficients and different exponents. So $h'$ has at most $n - 2$ zeros, and by Rolle's theorem $h$ has at most $n - 1$.
2. With $x = e^t$ we have $x^{\lambda_i} = e^{\lambda_i t}$ on $[\ln a, \ln b]$. By part 1 a sum whose coefficients are not all 0 has at most $n - 1$ zeros, so the functions are linearly independent, and they span a Haar space.
:::

::: solution exr:chba-symmetry
1. Let $f \circ \varphi = \varepsilon f$ with $\varepsilon = \pm 1$, and $q = \varepsilon \, (Pf \circ \varphi) \in V$. Then $\lVert f - q \rVert = \lVert \varepsilon f - Pf \circ \varphi \rVert = \lVert (f - Pf) \circ \varphi \rVert = \lVert f - Pf \rVert$, since $\varphi$ maps $K$ onto $K$. So $q$ is a best approximation, and $q = Pf$ by @thm:chba-haar.
2. Take $\varphi(x) = -x$ and $V = \mathcal{P}_{2m}$. By part 1 the best polynomial is odd, so its degree is at most $2m - 1$.
3. Take $\varphi(\theta) = \theta + \pi$. For the best polynomial $t$ we get $t(\theta + \pi) = -t(\theta)$. The terms with $\cos k\theta$ and $\sin k\theta$ get the factor $(-1)^k$, so only odd $k$ can occur.
:::

::: solution exr:chba-convex-line
1. The function $g(x) = f(x) - sx$ is strictly convex with $g(a) = g(b)$. So it has exactly one minimum point $t$, $a < t < b$, and its maximum is $g(a) = g(b)$. Let $c = \frac12 (g(a) + g(t))$ and $d = \frac12 (g(a) - g(t))$. The error $f - (sx + c) = g - c$ takes the values $d$, $-d$, $d$ at $a$, $t$, $b$ and stays between them. By @thm:chba-alternation the line $sx + c$ is best, with the error $d$.
2. The strictly convex function $g$ is less than $g(a) = g(b)$ in $(a, b)$ and has only one minimum point. So $|g - c| = d$ only at $a$, $t$, $b$.
3. $s = -\frac12$ and $t = \sqrt2$. With $g(1) = \frac32$ and $g(\sqrt2) = \sqrt2$ the line is $\frac34 + \frac{\sqrt2}{2} - \frac x2 = 1.457107 - 0.5 x$, and the error is $\frac34 - \frac{\sqrt2}{2} = 0.0428932$. For $x = \frac{y + 3}{2}$, $-1 \le y \le 1$, we have $\frac1x = \frac{2}{y + 3}$. The proposition with $a = 3$ gives $2 \cdot \frac{3 - 2\sqrt2}{8}$, the same number.
:::

::: solution exr:chba-cosine-bound
1. The points $\cos \frac{j\pi}{4}$ are $\pm 1$, $\pm \frac{1}{\sqrt2}$ and $0$. For $n = 3$ the bound @eq:chba-chebyshev-bound is $\frac14 \big| \frac12 \cos 1 - \cos \frac{1}{\sqrt2} + 1 - \cos \frac{1}{\sqrt2} + \frac12 \cos 1 \big|$.
2. Let $g(s) = \cos \sqrt s$. With $v = \sqrt s$ we have $g'' = \frac{\sin v - v \cos v}{4v^3} > 0$ for $0 < v \le 1$, since $\tan v > v$. So $g$ is strictly convex, and its best line $q$ has three alternation points $0$, $t$, $1$. The error of $q(x^2)$ for $\cos x$ then alternates at the five points $-1$, $-\sqrt t$, $0$, $\sqrt t$, $1$. So $q(x^2)$ is best of degree 3. The slope is $\cos 1 - 1 = -0.459698$. The equation $\frac{\sin v}{2v} = 0.459698$ gives $v = \sqrt t = 0.704112$ and $t = 0.495773$. The error is $\frac12 \big( 1 - \cos v - 0.459698 \, t \big) = 0.00495363$.
:::

::: solution exr:chba-leading
1. For $k = n$ and $x = 1$ the theorem says $n! \, |\alpha| \le T_n^{(n)}(1) = n! \, 2^{n-1}$, because $T_n = 2^{n-1} x^n + \cdots$.
2. Let the interval be $[c - 2, c + 2]$ and $M$ the largest value of $|p|$ there. Then $M > 0$, and $\frac1M p(c + 2y) = \frac{2^n}{M} y^n + \cdots$ satisfies the condition of part 1. So $2^n \le 2^{n-1} M$ and $M \ge 2$.
:::

::: solution exr:chba-gamma-constants
1. Let $f$ be not constant. With $d = \frac12 (\max f - \min f)$ and $p = \frac12 (\max f + \min f)$ we have $\lVert f - q \rVert = d + |q - p|$ for each constant $q$. For constant $f$ this holds with $d = 0$. So the largest $\gamma$ is 1.
2. $|1 - \lambda x|$ is $|1 - \lambda|$ and $|1 - 2\lambda|$ at the ends. The best $\lambda$ is $\frac23$, with the errors $\frac13$ and $-\frac13$ at 1 and 2. For $\lambda = \frac23 + \mu$ and small $\mu$ the errors at the ends are $\frac13 - \mu$ and $-\frac13 - 2\mu$. So $\lVert f - \lambda x \rVert = \frac13 + 2\mu$ for $\mu > 0$ and $\frac13 + |\mu|$ for $\mu < 0$. For larger $|\mu|$ the norm is at least as large as these numbers. The norm of $\mu x$ is $2|\mu|$. So the largest $\gamma$ is $\frac12$.
:::

::: solution exr:chba-mean-power
1. $U_{n+1} = 2^{n+1} x^{n+1} + \cdots$, because $U_{k+1} = 2x U_k - U_{k-1}$. So $p = x^{n+1} - 2^{-n-1} U_{n+1}$ has degree at most $n$, and $x^{n+1} - p$ changes its sign exactly at the zeros of $U_{n+1}$. By @cor:chba-canonical $p$ is best. The error is
$$ 2^{-n-1} \int_{-1}^1 |U_{n+1}| \, dx = 2^{-n-1} \int_0^\pi |\sin (n+2) \theta| \, d\theta = 2^{-n-1} \cdot 2 = 2^{-n} . $$
2. $x^m - p$ has degree at most $m - 1$. So part 1 with $n = m - 1$ gives $\int |p| \, dx \ge 2^{-(m-1)}$.
:::

::: solution exr:chba-root
1. We multiply by $1 + 2u y^2$. The first left side becomes
$$ y (1 + 2u y^2) - d - (u + 2) y^2 - d (1 + 2u y^2) = 2u y^3 - (u + 2 + 2ud) y^2 + y - 2d . $$
The right side is $2u y^3 - 2u (2u - 1) y^2 + 2u (u^2 - 1) y - 2u (u - 1)^2$. By the equation for $u$, $2u(u^2 - 1) = 1$. So $\frac{1}{u + 1} = 2u (u - 1)$ and $d = u (u - 1)^2$. This gives the last coefficient. For the second one we need $u + 2 + 2u^2 (u - 1)^2 = 4u^2 - 2u$. Here $2u^2 (u - 1)^2 = \frac{u (u - 1)}{u + 1}$, and after multiplication by $u + 1$ the claim is $2u^2 + 2u + 2 = 4u^3 + 2u^2 - 2u$, that is, $4 (u^3 - u) = 2$.

   In the same way the second left side becomes $y \big( 2u y^2 - (u + 2 - 2ud) y + 1 \big)$. The right side is $y (2u y^2 - 2 \sqrt{2u} \, y + 1)$. We need $(u + 2 - 2ud)^2 = 8u$. Now $u + 2 - 2ud = u + 2 - \frac{u(u - 1)}{u + 1} = \frac{2(2u + 1)}{u + 1}$, and $(2u + 1)^2 = 2u (u + 1)^2$ is again $2u^3 - 2u = 1$.
2. The first formula shows $\sqrt x - r \le d$ on $[0, 1]$, with equality for $y = u - 1$ and $y = 1$. The second shows $\sqrt x - r \ge -d$, with equality for $y = 0$ and $y = y_2$. So the error is $-d$, $d$, $-d$, $d$ at $x = 0$, $(u - 1)^2 = 0.036668$, $\frac{1}{2u} = 0.419643$ and $1$. These are $m + n + 2 = 4$ points. The numerator is not a multiple of the denominator, because the error is not that of a constant. So the defect is 0, and $r$ is best by @exr:chba-rational-alternation.
3. $r(x^2)$ has the type $(2, 2)$, and its error for $|x| = \sqrt{x^2}$ alternates at the 7 points $0$, $\pm (u - 1)$, $\pm y_2$, $\pm 1$. Six are enough, so it is best, with the error $0.0436890$. The best polynomial of degree 4 also has five coefficients, and its error is $1.55$ times as large.
:::

::: solution exr:chba-large-exponents
Let $L = b - a$ and $d = \lVert f - p \rVert$. Since $p \in V$,
$$ \lVert f - p_s \rVert_s \le \lVert f - p \rVert_s \le L^{1/s} \, d . $$
By Hölder's inequality $\lVert f - p_s \rVert_1 \le L^{1 - 1/s} \lVert f - p_s \rVert_s \le L d$. So the $p_s$ are bounded in the norm $\lVert \cdot \rVert_1$, and also in the maximum norm, because all norms on $V$ are equivalent.

Suppose that $p_s$ does not tend to $p$. Then there are $s_k \to \infty$ with $\lVert p_{s_k} - p \rVert \ge \varepsilon > 0$, and by compactness we may assume $p_{s_k} \to q$ uniformly, with $q \in V$ and $q \ne p$. The best approximation is unique, so $\lVert f - q \rVert > d$. So there are $\eta > 0$ and an interval $J \subseteq [a, b]$ of length $l > 0$ with $|f - q| \ge d + 2\eta$ on $J$. For large $k$ we have $|f - p_{s_k}| \ge d + \eta$ on $J$, and
$$ l^{1/s_k} (d + \eta) \le \lVert f - p_{s_k} \rVert_{s_k} \le L^{1/s_k} \, d . $$
As $k \to \infty$ this gives $d + \eta \le d$, a contradiction.
:::

::: solution exr:chba-disc
1. $D(x, y) = 0$ if and only if the linear equations $\alpha v_1(x) + \beta v_2(x) = 0$ and $\alpha v_1(y) + \beta v_2(y) = 0$ have a solution $(\alpha, \beta) \ne 0$. This says that a function $v \ne 0$ in $V$ has the zeros $x$ and $y$.
2. $D$ is continuous, and $D(y, x) = -D(x, y)$. Suppose that two points can move continuously, $x(t)$ and $y(t)$ for $0 \le t \le 1$, with $x(t) \ne y(t)$ for all $t$, $x(1) = y(0)$ and $y(1) = x(0)$. Then $D(x(t), y(t))$ changes its sign, so it is 0 for some $t$, and $V$ is no Haar space. On a circle around $m$, and in a disc around $m$ too, take two opposite points on a circle around $m$ and turn them by the angle $\pi t$.
3. Call the segments $A$, $B$, $C$ and the common point $o$. Let $x$ begin in $A$ and $y$ in $B$, both not in $o$. First $x$ goes through $o$ to a point of $C$, while $y$ waits in $B$. Then $y$ goes through $o$ to the old place of $x$ in $A$. Then $x$ goes from $C$ through $o$ to the old place of $y$ in $B$. The two points never meet, and they have changed places. So part 2 applies.
:::

::: solution exr:chba-rational-alternation
Let $d = \lVert f - r \rVert$, and let $x_1 < \dots < x_N$ be the points, with $f(x_i) - r(x_i) = \sigma (-1)^i d$. Let $r_1 = \frac{p_1}{q_1}$ have the type $(m, n)$, no pole in $[a, b]$ and $\lVert f - r_1 \rVert \le d$. We show $r_1 = r$. We may take $r_1$ in lowest terms and $q, q_1 > 0$ on $[a, b]$.

At $x_i$ we have $r_1 - r = (f - r) - (f - r_1)$. Since $|f - r_1| \le d$, this gives $\sigma (-1)^i (r_1 - r)(x_i) \ge 0$. The polynomial $g = p_1 q - p q_1 = (r_1 - r) \, q \, q_1$ then satisfies $\sigma (-1)^i g(x_i) \ge 0$ for all $i$.

*The degree of $g$.* If $r \ne 0$, then $\deg p \le m - \delta$ and $\deg q \le n - \delta$, so $\deg g \le m + n - \delta = N - 2$. If $r = 0$, then $\delta = n$, $p = 0$, $q$ is a constant, and $\deg g \le m = N - 2$.

*The end.* $\mathcal{P}_{N-2}$ is a Haar space of dimension $N - 1$. By @lem:chba-weights there are weights $c_1, \dots, c_N$ with alternate signs, all different from 0, and $\sum_i c_i g(x_i) = 0$. All terms of this sum have the same sign or are 0, so $g(x_i) = 0$ for all $i$. So $g$ has $N$ zeros and a degree of at most $N - 2$. Then $g = 0$ and $r_1 = r$.
:::

::: solution exr:chba-absolute-compute
1. The best polynomial $q$ of degree 5 for $\sqrt t$ has an alternation at 7 points of $[0, 1]$. The program of @sec:chba-computing, with a grid that is finer near 0, gives them as $0$, $0.014202$, $0.131525$, $0.375967$, $0.671397$, $0.909262$, $1$ and the error $0.0278451186$. With $t = x^2$ the error of $q(x^2)$ for $|x|$ alternates at the 13 points $\pm \sqrt{t_i}$. Since $13 \ge 12$, the polynomial $q(x^2)$ is best of degree 10 and also of degree 11.
2. The 12 points are symmetric to 0, and 0 is not one of them. By the symmetry $x \to -x$ and the change of sign, the weights satisfy $c_{11-i} = -c_i$. For an even $f$ the sum $\sum c_i f(x_i)$ is 0. The first polynomial is then the interpolation at the 12 points. The algorithm uses the signs $(-1)^i$, puts in the point with the largest error and takes one neighbor out. The next points are no longer symmetric, the level is positive, and the method converges to the same number.
:::

::: solution exr:chba-lean
At $x$ and $z$ the line would be positive and at $y$ negative. The product terms in the last step say that the value at $y$ lies between the values at $x$ and $z$.

```lean
import Mathlib.Tactic

theorem three_points {f : ℝ → ℝ} {δ x y z : ℝ} (hxy : x < y) (hyz : y < z)
    (hx : δ ≤ f x) (hy : f y ≤ -δ) (hz : δ ≤ f z) (α β : ℝ) :
    ¬ (|f x - (α * x + β)| < δ ∧ |f y - (α * y + β)| < δ ∧
      |f z - (α * z + β)| < δ) := by
  rintro ⟨h1, h2, h3⟩
  rw [abs_lt] at h1 h2 h3
  have a : 0 < α * x + β := by linarith [h1.2]
  have b : α * y + β < 0 := by linarith [h2.1]
  have c : 0 < α * z + β := by linarith [h3.2]
  nlinarith [mul_pos (sub_pos.2 hyz) a, mul_pos (sub_pos.2 hxy) c,
    mul_pos (sub_pos.2 (hxy.trans hyz)) (neg_pos.2 b)]
```
:::
