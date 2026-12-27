---
title: Expansions on a disc
---

A string at time 0 can have any shape, and Fourier series write the shape as a sum of sines. A drum can have any shape too. If the shape depends only on the distance $r$ to the center, the candidates are the functions $J_0(j_{0,k} r)$, which are 0 at the rim $r = 1$. Can we write each $f(r)$ as a sum of them? In this section $\nu > -1$ and $j_k = j_{\nu,k}$.

## Orthogonality

We work in the Hilbert space $L^2((0, 1), r \, dr)$ with the inner product $\langle f, g \rangle = \int_0^1 \overline{f(r)} \, g(r) \, r \, dr$. The weight $r$ comes from the area $r \, dr \, d\theta$ of the disc. As in the whole volume the first place is conjugated. In N4 the second place is conjugated (@eq:strm-weighted), but for the real functions $J_\nu(j_k r)$ this makes no difference.

::: proposition prop:bsfn-orthogonality (Orthogonality) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
Let $\nu > -1$. Then
$$ \int_0^1 J_\nu(j_k r) \, J_\nu(j_l r) \, r \, dr = \begin{cases} 0 , & k \ne l , \\ \frac12 J_{\nu+1}(j_k)^2 , & k = l . \end{cases} $$ {#eq:bsfn-orthogonality}
:::

::: proof
We use @eq:bsfn-lommel with $u_a(r) = a^{-\nu} J_\nu(ar)$ for $a > 0$. For $a = j_k$ and $b = j_l$ with $k \ne l$ the right side is 0. For $a = j_k$ and $b \to a$ we divide by $b^2 - a^2$. Here $u_a'(1) = a^{1-\nu} J_\nu'(a)$, and $u_b(1) = b^{-\nu} J_\nu(b)$ has at $b = a$ the value 0 and the derivative $a^{-\nu} J_\nu'(a)$. So
$$ a^{-2\nu} \int_0^1 J_\nu(ar)^2 \, r \, dr = \frac{a^{1-\nu} J_\nu'(a) \; a^{-\nu} J_\nu'(a)}{2a} = \frac{a^{-2\nu}}{2} J_\nu'(a)^2 . $$
At a zero of $J_\nu$, @eq:bsfn-two-derivatives gives $J_\nu'(a) = -J_{\nu+1}(a)$.
:::

So if $f = \sum_k c_k J_\nu(j_k r)$ in the norm of the space, the coefficients must be
$$ c_k = \frac{2}{J_{\nu+1}(j_k)^2} \int_0^1 f(r) \, J_\nu(j_k r) \, r \, dr . $$ {#eq:bsfn-fb-coefficients}
The series with these $c_k$ is the **Fourier-Bessel series** of $f$.

## Completeness

::: theorem thm:bsfn-complete (The functions $J_\nu(j_k r)$ are complete) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
Let $\nu > -1$. If $f \in L^2((0, 1), r \, dr)$ and $\int_0^1 f(r) \, J_\nu(j_k r) \, r \, dr = 0$ for all $k$, then $f = 0$ almost everywhere. So each $f$ in this space is the sum of its Fourier-Bessel series in the norm of the space, and
$$ \int_0^1 |f(r)|^2 \, r \, dr = \frac12 \sum_{k=1}^{\infty} |c_k|^2 \, J_{\nu+1}(j_k)^2 . $$ {#eq:bsfn-parseval}
:::

The plan: we put a complex number $z$ in place of $j_k$. The integral becomes an entire function that is 0 at all zeros of $J_\nu$, so we can divide it by $J_\nu$. The quotient is bounded, hence constant, and the constant is 0. Then all moments of $f$ are 0.

::: proof
*Step 1: an entire quotient.* Let $\lVert f \rVert$ be the norm of $f$, and put
$$ A(z) = \int_0^1 f(r) \Big( \frac r2 \Big)^\nu G_\nu(z^2 r^2) \, r \, dr , \qquad D(z) = 2^{-\nu} G_\nu(z^2) . $$
For $\operatorname{Re} z > 0$ these are $z^{-\nu} \int_0^1 f(r) J_\nu(zr) \, r \, dr$ and $z^{-\nu} J_\nu(z)$. For $|z| \le R$ the integrand is at most $C_R |f(r)| r^{\nu+1}$. This is integrable by the Cauchy-Schwarz inequality, because $\int_0^1 r^{2\nu+1} dr < \infty$. So $A$ is entire (@lem:gmfn-parameter). By @thm:bsfn-zeros the zeros of $D$ are the numbers $\pm j_k$, and they are simple. There $A$ is 0 by assumption. Hence $q = A/D$ is entire (@prop:cif-factor).

*Step 2: an upper bound for $A$.* Let $\operatorname{Re} z \ge 0$, $|z| \ge 1$ and $y = \operatorname{Im} z$. By the series near 0 and by @eq:bsfn-j-expansion with $\ell = 1$ for $|w| \ge 1$,
$$ |J_\nu(w)| \le C |w|^{-1/2} e^{|\operatorname{Im} w|} \quad (|w| \ge 1) , \qquad |J_\nu(w)| \le C |w|^\nu \quad (0 < |w| \le 1) $$
for $\operatorname{Re} w \ge 0$. We square this for $w = zr$ and integrate over $r$:
$$ \int_0^1 |J_\nu(zr)|^2 \, r \, dr \le \frac{C}{|z|} \int_0^1 e^{2|y| r} dr + C \int_0^{1/|z|} (|z| r)^{2\nu} \, r \, dr \le \frac{C' e^{2|y|}}{|z|} \Big( \min \big( 1, \tfrac{1}{|y|} \big) + \frac{1}{|z|} \Big) . $$
With the Cauchy-Schwarz inequality
$$ |A(z)| \le C \, \lVert f \rVert \; |z|^{-\nu-1/2} \, e^{|y|} \Big( \min \big( 1, \tfrac{1}{|y|} \big) + \frac{1}{|z|} \Big)^{1/2} . $$ {#eq:bsfn-a-bound}

*Step 3: a lower bound for $D$.* Let $R_K = \beta_{\nu,K} + \frac\pi2$ with $\beta_{\nu,K}$ from @eq:bsfn-beta-k. We claim that there is $c > 0$ with
$$ |J_\nu(z)| \ge c \, |z|^{-1/2} e^{|y|} \qquad \text{for } |z| = R_K , \; \operatorname{Re} z \ge 0 $$ {#eq:bsfn-lower}
and all large $K$. By @eq:bsfn-j-expansion with $\ell = 1$ it is enough to have $|\cos \omega| \ge c' e^{|y|}$. Here $\operatorname{Im} \omega = y$, and $|\cos \omega|^2 = \cos^2(\operatorname{Re} \omega) + \sinh^2 y$. For $|y| \ge 1$ the second term is enough. For $|y| \le 1$ the point $z$ is close to $R_K$: $\operatorname{Re} z = R_K + O(1/R_K)$. At $z = R_K$ we have $\omega = K\pi$, so $\cos^2 (\operatorname{Re} \omega) \ge \frac14$ for large $K$.

*Step 4: Liouville.* By steps 2 and 3, $|q(z)| \le C$ for $|z| = R_K$ and $\operatorname{Re} z \ge 0$, with $C$ independent of $K$. Since $q$ is a function of $z^2$, this holds on the whole circle. By the maximum principle $|q| \le C$ in the disc, and $K$ is arbitrarily large. So $q$ is constant (@thm:cif-liouville). At $z = i R_K$ we have $|y| = |z|$, and @eq:bsfn-a-bound has the additional factor $(2/R_K)^{1/2}$. So $q(i R_K) \to 0$. Hence $q = 0$ and $A = 0$.

*Step 5: moments.* All derivatives of $A$ at 0 are 0. We may differentiate under the integral (@eq:gmfn-parameter), and all coefficients of $G_\nu$ are different from 0. So $\int_0^1 f(r) \, r^{\nu+1} \, r^{2m} dr = 0$ for all $m \ge 0$. With $s = r^2$ this says
$$ \int_0^1 h(s) \, s^m \, ds = 0 \quad (m \ge 0) , \qquad h(s) = \tfrac12 f(\sqrt s) \, s^{\nu/2} \in L^1(0, 1) . $$
Let $H(s) = \int_0^s h$. This is a continuous function, and $H(1) = 0$ from $m = 0$. By Fubini's theorem $\int_0^1 H(s) \, s^m ds = \int_0^1 h(t) \frac{1 - t^{m+1}}{m + 1} dt = 0$ for all $m \ge 0$. By @prop:sw-moments, for the real and the imaginary part, $H = 0$. So $h = H' = 0$ almost everywhere (@thm:ldiff-ftc), and $f = 0$ almost everywhere.

*Step 6: the series.* By @prop:bsfn-orthogonality the functions $e_k = \frac{\sqrt2}{|J_{\nu+1}(j_k)|} J_\nu(j_k r)$ are orthonormal. We have shown that only 0 is orthogonal to all of them. The rest is @thm:hilb-parseval, with $\langle e_k, f \rangle \, e_k = c_k J_\nu(j_k r)$.
:::

On the unit disc we can combine this with Fourier series in the angle. The functions $J_{|n|}(j_{|n|,k} r) \, e^{in\theta}$ with $n \in \mathbb{Z}$ and $k \ge 1$ are orthogonal in $L^2$ of the disc, and they are complete. For let $f(r, \theta)$ be orthogonal to all of them, and let $f_n(r)$ be the Fourier coefficient number $n$ of $\theta \mapsto f(r, \theta)$. Then $f_n = 0$ almost everywhere for each $n$ by the theorem, so for almost all $r$ all Fourier coefficients are 0, and $f = 0$. Thus the modes of @fig:bsfn-drum, together with the turned modes with $\sin n\theta$, give every motion of the drum.

## An example

::: example ex:bsfn-disc-series (The shape $1 - r^2$)
Let $\nu = 0$ and $f(r) = 1 - r^2$. By @eq:bsfn-two-derivatives we have $(r J_1(jr))' = j r J_0(jr)$ and $(r^2 J_2(jr))' = j r^2 J_1(jr)$. Integration by parts gives for $j = j_{0,k}$
$$ \int_0^1 (1 - r^2) \, J_0(jr) \, r \, dr = \frac2j \int_0^1 r^2 J_1(jr) \, dr = \frac{2 J_2(j)}{j^2} = \frac{4 J_1(j)}{j^3} . $$
The last step is @eq:bsfn-three-term with $J_0(j) = 0$. So $c_k = \frac{8}{j_{0,k}^3 J_1(j_{0,k})}$, and
$$ 1 - r^2 = 1.108022 \, J_0(j_{0,1} r) - 0.139778 \, J_0(j_{0,2} r) + 0.045476 \, J_0(j_{0,3} r) - \cdots . $$
Since $|J_1(j_{0,k})| \ge c \, j_{0,k}^{-1/2}$ by @eq:bsfn-uniform, we have $c_k = O(k^{-5/2})$. So the series converges uniformly, because $|J_0| \le 1$. Its sum is continuous and equal to $1 - r^2$ almost everywhere, hence everywhere. @fig:bsfn-disc shows the first sums. The largest errors of the sums with 1, 2 and 3 terms are $0.108$, $0.032$ and $0.014$, all at $r = 0$.

Parseval's formula @eq:bsfn-parseval says $\frac16 = \frac12 \sum_k \frac{64}{j_{0,k}^6}$. So $\sum_k j_{0,k}^{-6} = \frac{1}{192}$, a further sum of Rayleigh.
:::

::: figure fig:bsfn-disc {fig=n23-bsfn-disc width=0.95}
Left: the function $1 - r^2$ (thick) and the sums of its Fourier-Bessel series with one term (dashed) and with two terms (dotted). Right: the errors, sum minus function, for one, two and three terms.
:::

If the drum is released at rest from this shape, each term oscillates with its own frequency: $u(r, t) = \sum_k c_k J_0(j_{0,k} r) \cos(j_{0,k} t)$ in units where the speed of the waves is 1. The first term has $99.3$ percent of $\int_0^1 |f|^2 r \, dr$.

::: check chk:bsfn-fourier-bessel
1. What does @eq:bsfn-orthogonality say for $\nu = \frac12$, and which known series is the Fourier-Bessel series then?
2. Where does the proof of @thm:bsfn-complete use that $J_\nu$ has no other zeros than $\pm j_{\nu,k}$?
3. Every partial sum of a Fourier-Bessel series with $\nu = 0$ is 0 at $r = 1$. Does this contradict the theorem for $f = 1$?
:::
