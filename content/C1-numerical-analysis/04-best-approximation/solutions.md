---
title: Solutions
---

## Check yourself

::: answer chk:bap-normed
1. $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = \sqrt{2/3} \approx 0.816$ and $\lVert x \rVert_\infty = 1$. The chain reads $1 \le \sqrt{2} \cdot 0.816 \approx 1.155 \le 2$.
2. The proof needs the closed and bounded set $\{ w \in W : \lVert w \rVert \le 2 \lVert f \rVert \}$ to be compact. In infinite dimension a closed bounded set need not be compact, and a minimizing sequence can fail to have a convergent subsequence.
3. The best constant in the 2-norm is the mean value $\frac{1}{2} \int_{-1}^{1} x^2 \, dx = \frac{1}{3}$.
:::

::: answer chk:bap-least-squares
1. The equations are $c_0 + \frac{1}{2} c_1 = \frac{1}{3}$ and $\frac{1}{2} c_0 + \frac{1}{3} c_1 = \frac{1}{4}$. Their solution is $c_1 = 1$, $c_0 = -\frac{1}{6}$, so the line is $x - \frac{1}{6}$.
2. $p_0 = 1$, $p_1 = x - \frac{1}{2}$ and $p_2 = x^2 - x + \frac{1}{6}$.
3. $\int_{-1}^{1} \frac{1}{2}(3x^2 - 1) \, dx = \frac{1}{2}(2 - 2) = 0$.
:::

::: answer chk:bap-chebyshev
1. $T_5 = 16 x^5 - 20 x^3 + 5x$, and $T_5(\cos \frac{\pi}{5}) = \cos \pi = -1$.
2. Put $x = 1 + t$. A monic cubic in $x$ is a monic cubic in $t \in [-1, 1]$, so the least norm is $2^{-2} \lVert T_3 \rVert_\infty = \frac{1}{4}$, reached by $\frac{1}{4} T_3(x - 1)$.
3. With $n = 5$ and $\lVert \sin^{(6)} \rVert_\infty \le 1$ the bound is $1/(2^5 \cdot 6!) = 1/23040 \approx 4.3 \cdot 10^{-5}$.
:::

::: answer chk:bap-minimax
1. The error $f - c$ takes all values between $\min f - c$ and $\max f - c$, so its max norm is least when these have the same size and opposite signs. Then the error reaches $\pm (\max f - \min f)/2$ with opposite signs at two points, which is $n + 2$ for $n = 0$.
2. The signs alternate at $n + 2 = 3$ points, so @prop:bap-de-la-vallee-poussin gives $0.09 \le E_1(f)$, and the max norm of this error, at least $0.12$, is an upper bound.
3. The unknowns are the $n + 1$ coefficients of $p$ and the level $E$, so the linear system needs $n + 2$ equations. Also, @thm:bap-equioscillation asks for alternation at $n + 2$ points.
:::

::: answer chk:bap-series
1. $x^3 = \frac{3}{4} T_1 + \frac{1}{4} T_3$, so $a_1 = \frac{3}{4}$, $a_3 = \frac{1}{4}$ and the other coefficients are $0$.
2. The pole is at $2 = \frac{1}{2}(\rho + \rho^{-1})$, so $\rho = 2 + \sqrt{3} \approx 3.73$. Each degree gives $\log_{10} \rho \approx 0.57$ digits.
3. $\operatorname{sign} x$ has one jump of size $2$, so $V = 2$ and $\lvert a_k \rvert \le 4/(\pi k)$. The true odd coefficients are $\frac{4}{\pi} (-1)^{(k - 1)/2}/k$, so the bound is sharp. Those of $\lvert x \rvert$, its integral, fall one power of $k$ faster.
:::

::: answer chk:bap-near-best
1. $b_3 = b_4 = 0$, $b_2 = 3$, $b_1 = 2 + 2 \cdot \frac{1}{2} \cdot 3 = 5$, so $p(\frac{1}{2}) = 1 + \frac{1}{2} \cdot 5 - 3 = \frac{1}{2}$. Directly, $1 + 2 \cdot \frac{1}{2} + 3 (2 \cdot \frac{1}{4} - 1) = \frac{1}{2}$.
2. By @eq:bap-degree, $n \approx 12 \log 10/\log 2 \approx 40$.
3. The formula gives $2/(1 - 4) = -\frac{2}{3}$, and $\int_{-1}^{1} (2x^2 - 1) \, dx = \frac{4}{3} - 2 = -\frac{2}{3}$.
:::

## Exercises

::: hint exr:bap-t4-t5
Use $T_{n + 1} = 2x T_n - T_{n - 1}$ twice, starting from $T_2 = 2x^2 - 1$ and $T_3 = 4x^3 - 3x$.
:::

::: solution exr:bap-t4-t5
1. $T_4 = 2x(4x^3 - 3x) - (2x^2 - 1) = 8x^4 - 8x^2 + 1$ and $T_5 = 2x T_4 - T_3 = 16 x^5 - 20 x^3 + 5x$.
2. $T_4(\frac{1}{2}) = \frac{1}{2} - 2 + 1 = -\frac{1}{2}$, and $\cos \frac{4\pi}{3} = -\frac{1}{2}$.
3. From $T_4 = 8x^4 - 8x^2 + 1$ and $x^2 = \frac{1}{2}(T_0 + T_2)$ we get $x^4 = \frac{1}{8}(3 T_0 + 4 T_2 + T_4)$.
:::

::: hint exr:bap-zeros-t3
The zeros are $\cos \frac{(2j - 1)\pi}{6}$ and the extreme points are $\cos \frac{j \pi}{3}$.
:::

::: solution exr:bap-zeros-t3
1. The zeros are $\frac{\sqrt{3}}{2}$, $0$ and $-\frac{\sqrt{3}}{2}$. The extreme points are $1, \frac{1}{2}, -\frac{1}{2}, -1$, where $T_3 = 1, -1, 1, -1$.
2. $\frac{1}{4} T_3 = x^3 - \frac{3}{4} x$ is monic, and its max norm is $\frac{1}{4} \lVert T_3 \rVert_\infty = \frac{1}{4}$.
3. $x(x^2 - 1)$ has its extreme values at $\pm 1/\sqrt{3}$, of size $2/(3\sqrt{3}) \approx 0.385$. That is about $1.54$ times larger.
:::

::: hint exr:bap-ls-line
The Gram matrix is $H_2$, and the right side is $(\int_0^1 e^{x} \, dx, \int_0^1 x e^{x} \, dx) = (e - 1, 1)$. For part 3, the error of the minimax line has a double extreme point where its derivative vanishes.
:::

::: solution exr:bap-ls-line
1. $c_1 = 12 \bigl( 1 - \frac{1}{2}(e - 1) \bigr) = 1.6903$ and $c_0 = e - 1 - \frac{1}{2} c_1 = 0.8731$.
2. The error is largest at $x = 1$, where it is $e - 0.8731 - 1.6903 = 0.1548$.
3. The error $e^{x} - c - (e - 1)x$ equals $1 - c$ at both ends, and it is least at $x^* = \log(e - 1) = 0.5413$. Equal sizes with alternating signs give $c = 0.8941$ and $E_1 = 0.1059$. The least squares line has a max error $1.46$ times larger.
:::

::: hint exr:bap-check-alternation
Find the extreme values of each error and count the points where they alternate. For a line you need 3 points, for degree 2 you need 4.
:::

::: solution exr:bap-check-alternation
1. True. The error $x^2 - \frac{1}{2}$ equals $\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}$ at $-1, 0, 1$, three points.
2. True. The error $x^3 - \frac{3}{4} x = \frac{1}{4} T_3$ alternates at the four extreme points of $T_3$.
3. False. The error $x^2 - x$ reaches its extreme value $-\frac{1}{4}$ only at $\frac{1}{2}$. The best line is $x - \frac{1}{8}$, as in @sec:bap-minimax.
:::

::: hint exr:bap-strict-convex
Suppose that $p \ne q$ are both best, at the distance $d > 0$, and apply the definition to $(f - p)/d$ and $(f - q)/d$.
:::

::: solution exr:bap-strict-convex
1. If $d = 0$ then $f \in W$ and $f$ is its own unique best approximation. Otherwise $u = (f - p)/d$ and $v = (f - q)/d$ have norm $1$ and $u \ne v$. Then $\lVert f - \frac{1}{2}(p + q) \rVert = d \lVert \frac{1}{2}(u + v) \rVert < d$, and $\frac{1}{2}(p + q) \in W$ is closer than the best approximation, which is impossible.
2. By the parallelogram law, $\lVert \frac{1}{2}(u + v) \rVert_2^2 = 1 - \lVert \frac{1}{2}(u - v) \rVert_2^2 < 1$ for $u \ne v$ of norm $1$.
3. $\lVert 1 \rVert_\infty = \lVert x \rVert_\infty = 1$, and $\frac{1}{2}(1 + x)$ also reaches $1$ at $x = 1$.
:::

::: hint exr:bap-nonhaar
Look at the error at $x = 0$ and at $x = \pm 1$.
:::

::: solution exr:bap-nonhaar
1. The error $1 - \lvert x \rvert - cx$ is $1$ at $x = 0$, $-c$ at $x = 1$ and $c$ at $x = -1$. It is linear on $[-1, 0]$ and on $[0, 1]$, so its max norm is $\max(1, \lvert c \rvert)$.
2. Every $cx$ with $\lvert c \rvert \le 1$ has the error $1$, and no element of $W$ does better because every element is $0$ at $0$.
3. The uniqueness proof takes the difference $q$ of two best approximations and shows that it has too many zeros. For $\mathcal{P}_n$, a nonzero $q$ has at most $n$ zeros. In $W$ the nonzero element $x$ vanishes at $0$, which is the only extreme point of the error, so no contradiction follows. Haar's condition [@haar1918] forbids this.
:::

::: hint exr:bap-legendre-rec
$\alpha_k = \langle x p_k, p_k \rangle / \langle p_k, p_k \rangle$ and $\beta_k = \langle p_k, p_k \rangle / \langle p_{k - 1}, p_{k - 1} \rangle$.
:::

::: solution exr:bap-legendre-rec
1. By induction $p_k$ is even or odd, like $x^{k}$, so $x p_k^2$ is odd and its integral over $[-1, 1]$ is $0$.
2. $\langle 1, 1 \rangle = 2$ and $\langle x, x \rangle = \frac{2}{3}$, so $\beta_1 = \frac{1}{3}$ and $p_2 = x^2 - \frac{1}{3}$. Then $\langle p_2, p_2 \rangle = \frac{2}{5} - \frac{4}{9} + \frac{2}{9} = \frac{8}{45}$, so $\beta_2 = \frac{4}{15}$ and $p_3 = x p_2 - \frac{4}{15} x = x^3 - \frac{3}{5} x$.
3. $P_2 = \frac{1}{2}(3x^2 - 1) = \frac{3}{2} p_2$ and $P_3 = \frac{1}{2}(5x^3 - 3x) = \frac{5}{2} p_3$.
:::

::: hint exr:bap-best-constant
In the 1-norm, consider how $\int \lvert f - c \rvert$ changes when $c$ moves by a small amount.
:::

::: solution exr:bap-best-constant
1. In the max norm the best constant is $\frac{1}{2}(e + e^{-1}) = \cosh 1 \approx 1.543$, as in @sec:bap-minimax. In the 2-norm it is the mean $\frac{1}{2}(e - e^{-1}) = \sinh 1 \approx 1.175$. In the 1-norm it is $1 = e^{0}$, by part 2.
2. The derivative of $\int_{-1}^{1} \lvert f - c \rvert \, dx$ with respect to $c$ is the length of $\{ f < c \}$ minus the length of $\{ f > c \}$. It vanishes when the two lengths are equal, and $e^{x} > 1$ exactly for $x > 0$.
3. $1 < 1.175 < 1.543$. The function is convex and rises fast near $x = 1$; the max norm reacts most to the large values there, the 1-norm least.
:::

::: hint exr:bap-sqrt-line
The error is concave, so its alternation points are $0$, an interior point and $1$.
:::

::: solution exr:bap-sqrt-line
1. Let the error be $\sqrt{x} - a - bx$. Equal values at $0$ and $1$ give $b = 1$; the interior extreme is where $1/(2\sqrt{x}) = 1$, at $x = \frac{1}{4}$. Then $-a = -E$ and $\frac{1}{4} - a = E$ give $a = E = \frac{1}{8}$.
2. The normal equations $c_0 + \frac{1}{2} c_1 = \frac{2}{3}$, $\frac{1}{2} c_0 + \frac{1}{3} c_1 = \frac{2}{5}$ give $\frac{4}{15} + \frac{4}{5} x$. Its largest error is $\frac{4}{15}$, at $x = 0$, more than twice $\frac{1}{8}$.
3. For $x = t^2$ the error is $t - \frac{1}{8} - t^2$, with the values $-\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}$ at $t = 0, \frac{1}{2}, 1$. The space $\operatorname{span}\{1, t^2\}$ satisfies Haar's condition on $[0, 1]$, so three alternation points again prove that the answer is best.
:::

::: hint exr:bap-abs-coeffs
By symmetry the odd coefficients vanish. For $k = 2m$ use $2 \cos \theta \cos 2m\theta = \cos(2m + 1)\theta + \cos(2m - 1)\theta$ on $[0, \frac{\pi}{2}]$.
:::

::: solution exr:bap-abs-coeffs
1. $a_{2m} = \frac{2}{\pi} \int_0^{\pi/2} \bigl( \cos(2m + 1)\theta + \cos(2m - 1)\theta \bigr) d\theta = \frac{2}{\pi} \Bigl( \frac{(-1)^{m}}{2m + 1} + \frac{(-1)^{m + 1}}{2m - 1} \Bigr) = \frac{4}{\pi} \cdot \frac{(-1)^{m + 1}}{4m^2 - 1}$, and $a_0 = \frac{1}{2} \cdot \frac{4}{\pi}$.
2. Since $\lvert T_k \rvert \le 1$, the error is at most $\frac{4}{\pi} \sum_{m > M} \frac{1}{4m^2 - 1} = \frac{2}{\pi} \sum_{m > M} \Bigl( \frac{1}{2m - 1} - \frac{1}{2m + 1} \Bigr) = \frac{2}{\pi (2M + 1)}$ for $n = 2M$ or $2M + 1$. At $x = 0$ all omitted terms have the same sign, so the bound is reached.
3. The truncation error is about $2/(\pi n) \approx 0.64/n$, and $E_n(\lvert x \rvert) \approx 0.28/n$, so the truncation loses a factor of about $2.3$.
:::

::: hint exr:bap-remez-exp
The error $e^{x} - f_n$ is close to $a_{n + 1} T_{n + 1}$, and $I_k(1) \approx 2^{-k}/k!$ for large $k$.
:::

::: solution exr:bap-remez-exp
1. The program prints $E_n \cdot 2^{n} (n + 1)!$ falling from about $1.12$ at $n = 1$ to $1.0496$ at $n = 4$ and $1.0278$ at $n = 8$.
2. The truncation error $e^{x} - f_n$ is $a_{n + 1} T_{n + 1}$ plus much smaller terms, so it nearly equioscillates at the $n + 2$ extreme points of $T_{n + 1}$ with the size $a_{n + 1}$. By @prop:bap-de-la-vallee-poussin, $E_n$ is close to $a_{n + 1} = 2 I_{n + 1}(1) \approx 2^{-n}/(n + 1)!$, and the ratio tends to $1$.
3. The ratio of the interpolation error to $E_n$ tends to $2$, as the output in @sec:bap-near-best shows.
:::

::: hint exr:bap-weak-alternation
For part 1, the sum is the divided difference $q[x_0, \dots, x_n]$. For part 3, apply the result to $2^{1 - n} T_n - p$ at the $n + 1$ extreme points of $T_n$.
:::

::: solution exr:bap-weak-alternation
1. The Lagrange form gives $q[x_0, \dots, x_n] = \sum_j q(x_j)/\ell'(x_j)$, the leading coefficient of the interpolant of degree $n$. That interpolant is $q$ itself, of degree less than $n$, so the sum is $0$.
2. $\ell'(x_j) = \prod_{i \ne j} (x_j - x_i)$ has $n - j$ negative factors, so its sign is $(-1)^{n - j}$. Then every term $q(x_j)/\ell'(x_j)$ has the sign of $(-1)^{n}$ or is $0$. The sum is $0$, so every term is $0$, and $q$ has $n + 1$ zeros. Hence $q = 0$.
3. Let $p$ be monic of degree $n$ with $\lVert p \rVert_\infty \le 2^{1 - n}$, and $q = 2^{1 - n} T_n - p \in \mathcal{P}_{n - 1}$. At the extreme points $\cos(j\pi/n)$, in increasing order, $T_n$ takes the values $\pm 1$ with alternating signs, so $\pm (-1)^{j} q(x_j) = 2^{1 - n} \mp (-1)^{j} p(x_j) \ge 0$ with one fixed sign. Part 2 gives $q = 0$.
4. Let $p^*$ and $p$ be best approximations, and let $f - p^*$ equal $\sigma (-1)^{j} E_n(f)$ at $x_0 < \dots < x_{n + 1}$. Then $q = p - p^* \in \mathcal{P}_n$ satisfies $\sigma (-1)^{j} q(x_j) = E_n(f) - \sigma (-1)^{j} (f - p)(x_j) \ge 0$. Part 2 with $n + 1$ in place of $n$ gives $q = 0$.
:::

::: hint exr:bap-gauss-nodes
For part 1, take $w_j = \int_a^b \ell_j \, w \, dx$ with the Lagrange basis on the zeros. For part 2, write $q = s p_n + r$ with $s, r \in \mathcal{P}_{n - 1}$.
:::

::: solution exr:bap-gauss-nodes
1. Every $q \in \mathcal{P}_{n - 1}$ equals its interpolant $\sum_j q(x_j) \ell_j$, so $\int q w = \sum_j q(x_j) \int \ell_j w$.
2. With $q = s p_n + r$, the integral $\int s p_n w$ is $0$ because $p_n$ is orthogonal to $\mathcal{P}_{n - 1}$. Also $q(x_j) = r(x_j)$, since $p_n(x_j) = 0$. So $\int q w = \int r w = \sum_j w_j r(x_j) = \sum_j w_j q(x_j)$.
3. $\ell_j^2 \in \mathcal{P}_{2n - 2}$ and $\ell_j(x_i) = 0$ for $i \ne j$, so $w_j = \sum_i w_i \ell_j(x_i)^2 = \int \ell_j^2 w \, dx > 0$.
:::

::: hint exr:bap-hilbert-cond
For part 2, put $x = \frac{1}{2}(1 + t)$ and use @thm:bap-chebyshev-minimal on $[-1, 1]$.
:::

::: solution exr:bap-hilbert-cond
1. $\lambda_{\max} \ge e_0^{\mathsf T} H_n e_0 = 1$, and the Rayleigh quotient of any $c$ lies between $\lambda_{\min}$ and $\lambda_{\max}$.
2. A monic polynomial of degree $m$ in $x$ is $2^{-m}$ times a monic polynomial in $t$, so the least norm is $2^{-m} \cdot 2^{1 - m} = 2 \cdot 4^{-m}$. With $m = n - 1$ this is $2 \cdot 4^{1 - n}$.
3. For these coefficients $c^{\mathsf T} H_n c = \int_0^1 p^2 \, dx \le 4 \cdot 16^{1 - n}$, and $c^{\mathsf T} c \ge 1$ because the leading coefficient is $1$. So $\lambda_{\min} \le 64/16^{n}$ and $\kappa_2(H_n) \ge 16^{n}/64$. For $n = 10$ this gives $1.7 \cdot 10^{10}$, against the true $1.6 \cdot 10^{13}$; the true growth per row is near $33$ at $n = 10$, not $16$.
:::

::: hint exr:bap-bv-one
Integrate $f' = \sum b_k T_k$ term by term with the identity, or integrate @eq:bap-cheb-coeff by parts in $\theta$.
:::

::: solution exr:bap-bv-one
1. Integration by parts in @eq:bap-cheb-coeff gives $a_k = \frac{2}{\pi k} \int_0^{\pi} f'(\cos \theta) \sin \theta \sin k\theta \, d\theta$, since the boundary terms vanish. With $2 \sin \theta \sin k\theta = \cos(k - 1)\theta - \cos(k + 1)\theta$ this is $(b_{k - 1} - b_{k + 1})/(2k)$ for $k \ge 2$.
2. The case $\nu = 0$ gives $\lvert b_j \rvert \le 2V/(\pi j)$, so $\lvert a_k \rvert \le \frac{V}{\pi k} \Bigl( \frac{1}{k - 1} + \frac{1}{k + 1} \Bigr) = \frac{2V}{\pi (k^2 - 1)}$.
3. For $\lvert x \rvert$, $f' = \operatorname{sign} x$ and $V = 2$, so the bound is $4/(\pi (k^2 - 1))$. By @exr:bap-abs-coeffs this is exactly $\lvert a_k \rvert$ for even $k$.
:::
