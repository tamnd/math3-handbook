---
title: Airy functions
---

## Integrals for Ai and Bi

The solutions $\mathrm{Ai}$ and $\mathrm{Bi}$ of [[airy-equation|Airy's equation]] $w'' = xw$ are defined in N4 by their power series (@eq:frob-ai-bi). N4 also states their forms for large $|x|$, and leaves the proof to this volume. We need integrals. The function $e^{t^3/3}$ decays fast in the three sectors where $\operatorname{Re} t^3 < 0$, that is around the directions $e^{\pm i\pi/3}$ and $-1$.

::: proposition prop:sdpt-airy-integral (Integrals for the Airy functions) {lean="none: the Airy functions are not in Mathlib"}
Let $C$ consist of the ray from $\infty e^{-i\pi/3}$ to 0 and the ray from 0 to $\infty e^{i\pi/3}$. Let $D_\pm$ consist of the half-line from $-\infty$ to 0 and the ray from 0 to $\infty e^{\pm i\pi/3}$. Then for all $x \in \mathbb{C}$
$$ \mathrm{Ai}(x) = \frac{1}{2\pi i} \int_C e^{t^3/3 - xt} \, dt , \qquad \mathrm{Bi}(x) = \frac{1}{2\pi} \int_{D_+} e^{t^3/3 - xt} \, dt + \frac{1}{2\pi} \int_{D_-} e^{t^3/3 - xt} \, dt . $$ {#eq:sdpt-airy-integral}
:::

::: proof
*Three rays.* On the rays $t = re^{\pm i\pi/3}$ and $t = -r$ we have $t^3 = -r^3$ and $|e^{t^3/3 - xt}| \le e^{-r^3/3 + |x| r}$. So by @lem:gmfn-parameter the integral over each ray is an entire function of $x$, and we may differentiate under the integral.

*The equation.* Let $w(x) = \int_P e^{t^3/3 - xt} \, dt$, where $P$ is $C$, $D_+$ or $D_-$. Then
$$ w''(x) - xw(x) = \int_P (t^2 - x) \, e^{t^3/3 - xt} \, dt = 0 , $$
since the integrand is the derivative of $e^{t^3/3 - xt}$, which tends to 0 at both ends of $P$. So both right sides in @eq:sdpt-airy-integral are entire solutions of $w'' = xw$. The equation gives all coefficients of the power series of $w$ from $w(0)$ and $w'(0)$. So we have to compare only these two values.

*The values at 0.* For $m = 0, 1$ let
$$ k_m = \int_0^\infty r^m e^{-r^3/3} \, dr = 3^{(m-2)/3} \, \Gamma \Big( \frac{m+1}{3} \Big) , $$
by the substitution $u = \frac{r^3}{3}$. The integral of $t^m e^{t^3/3}$ over the ray from 0 in the direction $e^{\pm i\pi/3}$ is $e^{\pm i(m+1)\pi/3} \, k_m$, and over the half-line from $-\infty$ to 0 it is $(-1)^m k_m$. The first integral of @eq:sdpt-airy-integral and its derivative have at 0 the values
$$ \frac1\pi \sin \frac\pi3 \; k_0 = \frac{\sqrt3}{2\pi} \, 3^{-2/3} \, \Gamma \big( \tfrac13 \big) , \qquad - \frac1\pi \sin \frac{2\pi}3 \; k_1 = - \frac{\sqrt3}{2\pi} \, 3^{-1/3} \, \Gamma \big( \tfrac23 \big) . $$
Since $\Gamma(\frac13) \Gamma(\frac23) = \frac{2\pi}{\sqrt3}$ (@thm:gz-reflection), these are $c_1 = \frac{3^{-2/3}}{\Gamma(2/3)}$ and $-c_2 = - \frac{3^{-1/3}}{\Gamma(1/3)}$, the values $\mathrm{Ai}(0)$ and $\mathrm{Ai}'(0)$ of @eq:frob-ai-bi. For the second formula the values are
$$ \frac{1}{2\pi} \Big( 2k_0 + 2\cos\frac\pi3 \; k_0 \Big) = \frac{3k_0}{2\pi} = \sqrt3 \, c_1 , \qquad - \frac{1}{2\pi} \Big( {-2k_1} + 2\cos\frac{2\pi}3 \; k_1 \Big) = \frac{3k_1}{2\pi} = \sqrt3 \, c_2 , $$
and these are $\mathrm{Bi}(0)$ and $\mathrm{Bi}'(0)$.
:::

We may move the path $C$. For $\delta > 0$ and $|\arg t \mp \frac\pi3| \le \frac\pi6 - \delta$ we have $\operatorname{Re} t^3 \le -|t|^3 \sin 3\delta$. So an arc of the circle $|t| = R$ in such a sector contributes nothing in the limit $R \to \infty$. By Cauchy's theorem $C$ can be replaced by any path that stays in these sectors near its two ends.

## The expansions

For $x > 0$ the exponent $\frac{t^3}3 - xt$ has the saddle points $\pm\sqrt x$. The path $C$ can go through $\sqrt x$, and there the best simple path is the vertical line. For $\mathrm{Ai}(-x)$ the exponent is $\frac{t^3}3 + xt$ with the saddle points $\pm i\sqrt x$, and the path needs both of them. @fig:sdpt-airy-paths shows the two cases.

::: figure fig:sdpt-airy-paths {fig=n23-sdpt-airy-paths width=1}
The paths of steepest descent in the plane of $\frac{t}{\sqrt x}$. Shaded: the sectors where $\operatorname{Re} t^3 < 0$. Left, for $\mathrm{Ai}(x)$: the path is a branch of a hyperbola through the saddle point 1. The other saddle point $-1$ is not on it. Right, for $\mathrm{Ai}(-x)$: the path comes from below through $-i$, goes to the left to $-\infty$, returns, and passes through $i$.
:::

::: theorem thm:sdpt-airy (Airy functions for large arguments) {lean="none: the Airy functions are not in Mathlib"}
Let
$$ u_k = \frac{(2k + 1)(2k + 3) \cdots (6k - 1)}{216^k \, k!} \quad (k \ge 1) , \qquad u_0 = 1 , $$ {#eq:sdpt-uk}
so $u_1 = \frac{5}{72}$ and $u_2 = \frac{385}{10368}$. Let $\zeta = \frac23 x^{3/2}$ and $x \to +\infty$. Then
$$ \mathrm{Ai}(x) \sim \frac{e^{-\zeta}}{2 \sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty (-1)^k \frac{u_k}{\zeta^k} , \qquad \mathrm{Bi}(x) \sim \frac{e^{\zeta}}{\sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty \frac{u_k}{\zeta^k} , $$ {#eq:sdpt-airy-plus}
and
$$ \mathrm{Ai}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( \cos \big( \zeta - \tfrac\pi4 \big) + O \Big( \frac1\zeta \Big) \Big) , \quad \mathrm{Bi}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( {-\sin} \big( \zeta - \tfrac\pi4 \big) + O \Big( \frac1\zeta \Big) \Big) . $$ {#eq:sdpt-airy-minus}
The expansion of $\mathrm{Ai}$ holds for complex $x$ too, uniformly for $|\operatorname{Arg} x| \le \pi - \delta$ with each $\delta > 0$, with the principal powers of $x$.
:::

The proof first moves the path to the vertical line through $\sqrt x$. There Watson's lemma gives all terms. The other three cases follow from $\mathrm{Ai}$ in complex directions.

::: proof
*The vertical line.* Let $x > 0$. We claim that $C$ can be replaced by the line $\operatorname{Re} t = \sqrt x$, from below to above. For a large $R$ consider the arc of $|t| = R$ from the line to the ray in the direction $e^{i\pi/3}$. On it $a = \operatorname{Re} t$ satisfies $\sqrt x \le a \le \frac R2$, and with $(\operatorname{Im} t)^2 = R^2 - a^2$ we get
$$ \operatorname{Re} \Big( \frac{t^3}3 - xt \Big) = a \Big( \frac{4a^2}{3} - R^2 - x \Big) \le - \frac{2a R^2}{3} \le - \frac{2 \sqrt x}{3} \, R^2 . $$
The length of the arc is at most $R$, so its integral tends to 0. The same holds below the real axis. With $t = \sqrt x + is$ the exponent is $\frac{t^3}{3} - xt = -\zeta - \sqrt x \, s^2 - \frac{is^3}3$. So
$$ \mathrm{Ai}(x) = \frac{e^{-\zeta}}{2\pi} \int_{-\infty}^\infty e^{-\sqrt x \, s^2 - is^3/3} \, ds = \frac{e^{-\zeta}}{2\pi} \int_0^\infty e^{-\sqrt x \, u} \, u^{-1/2} \cos \Big( \frac{u^{3/2}}3 \Big) \, du , $$ {#eq:sdpt-airy-watson}
where we took both signs of $s$ together and put $u = s^2$. The last integral converges for $\operatorname{Re} \sqrt x > 0$, and by @lem:gmfn-parameter it is holomorphic there. So by the identity theorem @eq:sdpt-airy-watson holds for all $x$ in the slit plane.

*The terms.* For small $u$ we have $u^{-1/2} \cos \big( \frac13 u^{3/2} \big) = \sum_k \frac{(-1)^k}{9^k (2k)!} \, u^{3k - 1/2}$. Watson's lemma (@thm:asxp-watson) with the variable $z = \sqrt x$ gives
$$ \int_0^\infty e^{-\sqrt x \, u} \, u^{-1/2} \cos \Big( \frac{u^{3/2}}3 \Big) \, du \sim x^{-1/4} \sum_{k=0}^\infty (-1)^k \, \frac{\Gamma(3k + \frac12)}{9^k (2k)!} \, x^{-3k/2} , $$
uniformly for $|\operatorname{Arg} \sqrt x| \le \frac\pi2 - \frac\delta2$. Now $x^{-3/2} = \frac{2}{3\zeta}$. So the term with the number $k$ is $(-1)^k \sqrt\pi \, u_k \, \zeta^{-k}$ with
$$ u_k = \Big( \frac{2}{27} \Big)^k \frac{\Gamma(3k + \frac12)}{\sqrt\pi \, (2k)!} . $$ {#eq:sdpt-uk-gamma}
This is @eq:sdpt-uk: we have $\Gamma(3k + \frac12) = \sqrt\pi \; 2^{-3k} \cdot 1 \cdot 3 \cdots (6k - 1)$ and $(2k)! = 2^k \, k! \cdot 1 \cdot 3 \cdots (2k - 1)$. This proves the expansion of $\mathrm{Ai}$.

*Three directions.* Let $\omega = e^{2\pi i/3}$, and for $x \in \mathbb{C}$ let $L_+$, $L_-$ and $L_0$ be the integrals of $e^{t^3/3 - xt}$ over the rays from 0 in the directions $e^{i\pi/3}$, $e^{-i\pi/3}$ and $-1$. Then $\mathrm{Ai}(x) = \frac{1}{2\pi i} (L_+ - L_-)$ and $\mathrm{Bi}(x) = \frac{1}{2\pi} (L_+ + L_- - 2L_0)$. In the integral for $\mathrm{Ai}(\omega x)$ we put $s = \omega t$. Then $s^3 = t^3$, and the rays turn by $\frac{2\pi}3$:
$$ \omega \, \mathrm{Ai}(\omega x) = \frac{1}{2\pi i} (L_0 - L_+) , \qquad \bar\omega \, \mathrm{Ai}(\bar\omega x) = \frac{1}{2\pi i} (L_- - L_0) . $$
We take the sum and the difference:
$$ \mathrm{Ai}(x) = -\omega \, \mathrm{Ai}(\omega x) - \bar\omega \, \mathrm{Ai}(\bar\omega x) , \qquad \mathrm{Bi}(x) = e^{i\pi/6} \, \mathrm{Ai}(\omega x) + e^{-i\pi/6} \, \mathrm{Ai}(\bar\omega x) . $$ {#eq:sdpt-airy-connection}

*The function* $\mathrm{Bi}$. Let $x > 0$. The numbers $\omega x$ and $\bar\omega x$ have the arguments $\pm\frac{2\pi}3$, where the expansion of $\mathrm{Ai}$ holds. There $\frac23 (\omega x)^{3/2} = \zeta e^{i\pi} = -\zeta$ and $(\omega x)^{1/4} = x^{1/4} e^{i\pi/6}$. So $e^{i\pi/6} \, \mathrm{Ai}(\omega x) \sim \frac{e^\zeta}{2\sqrt\pi \, x^{1/4}} \sum \frac{u_k}{\zeta^k}$. The other term of $\mathrm{Bi}(x)$ is its conjugate and has the same expansion.

*Negative arguments.* We put $-x$ into @eq:sdpt-airy-connection. Since $\bar\omega \cdot (-x) = x e^{i\pi/3}$ and $\omega \cdot (-x) = xe^{-i\pi/3}$, and since $\mathrm{Ai}(\bar z) = \overline{\mathrm{Ai}(z)}$,
$$ \mathrm{Ai}(-x) = 2\operatorname{Re} \big( e^{i\pi/3} \, \mathrm{Ai}(x e^{i\pi/3}) \big) , \qquad \mathrm{Bi}(-x) = 2 \operatorname{Re} \big( e^{-i\pi/6} \, \mathrm{Ai}(x e^{i\pi/3}) \big) . $$ {#eq:sdpt-airy-negative}
At $xe^{i\pi/3}$ the number $\zeta$ becomes $i\zeta$, and $x^{-1/4}$ becomes $x^{-1/4} e^{-i\pi/12}$. So
$$ 2 e^{i\pi/3} \, \mathrm{Ai}(xe^{i\pi/3}) \sim \frac{e^{-i(\zeta - \pi/4)}}{\sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty i^k \, \frac{u_k}{\zeta^k} . $$ {#eq:sdpt-airy-phase}
The real part of the first term gives $\mathrm{Ai}(-x)$ in @eq:sdpt-airy-minus. For $\mathrm{Bi}(-x)$ there is the additional factor $e^{-i\pi/2} = -i$, and $\operatorname{Re} (-i e^{-i\eta}) = -\sin\eta$.
:::

Near a zero of the cosine the quotient of $\mathrm{Ai}(-x)$ and its form does not tend to 1. For this reason N4 writes @eq:sdpt-airy-minus with $\sim$ in a wider meaning: the difference is small compared with $x^{-1/4}$. Both volumes say the same. @eq:sdpt-airy-phase also has the next terms. For instance
$$ \mathrm{Ai}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( \cos\eta + \frac{5}{72\zeta} \sin\eta + O \Big( \frac{1}{\zeta^2} \Big) \Big) , \qquad \eta = \zeta - \frac\pi4 . $$ {#eq:sdpt-airy-next}

The error in @eq:sdpt-airy-minus has an explicit bound. For real $v$ we have $|\cos v - 1| \le \frac{v^2}2$. We use this in @eq:sdpt-airy-watson at $x e^{i\pi/3}$, where $\operatorname{Re} \sqrt{x e^{i\pi/3}} = \frac{\sqrt3}{2} \sqrt x$. With @eq:sdpt-airy-negative we get for all $x > 0$
$$ \big| \sqrt\pi \, x^{1/4} \, \mathrm{Ai}(-x) - \cos\eta \big| \le \frac{x^{1/4}}{\sqrt\pi} \int_0^\infty e^{-\frac{\sqrt3}2 \sqrt x \, u} \, \frac{u^{5/2}}{18} \, du = \frac{5}{72 \zeta} \Big( \frac{2}{\sqrt3} \Big)^{7/2} < \frac{0.115}{\zeta} . $$ {#eq:sdpt-airy-bound}
The same bound holds for $\mathrm{Bi}(-x)$ and $-\sin\eta$. @fig:sdpt-airy compares the functions and their leading terms.

::: figure fig:sdpt-airy {fig=n23-sdpt-airy width=0.95}
$\mathrm{Ai}$ and $\mathrm{Bi}$ on $[-8, 3]$ (solid), and the leading terms of @thm:sdpt-airy (dashed). The dashed curves leave the solid ones only near 0, where $x^{-1/4}$ is infinite.
:::

::: example ex:sdpt-airy-numbers (The forms at 5 and -5)
For $x = 5$ we have $\zeta = 7.453560$.

| Function | Value | Leading term | With the term $u_1$ |
| --- | --- | --- | --- |
| $\mathrm{Ai}(5)$ | $1.083444 \cdot 10^{-4}$ | $1.092981 \cdot 10^{-4}$ | $1.082798 \cdot 10^{-4}$ |
| $\mathrm{Bi}(5)$ | $657.7920$ | $651.2122$ | $657.2795$ |
| $\mathrm{Ai}(-5)$ | $0.350761$ | $0.349681$ | $0.351001$ |
| $\mathrm{Bi}(-5)$ | $-0.138369$ | $-0.141689$ | $-0.138431$ |

The relative error of the leading term is about $\frac{u_1}{\zeta} = 0.0093$ in the first two rows. In the last two rows compare the errors with the amplitude $\frac{1}{\sqrt\pi \, 5^{1/4}} = 0.377$.
:::

The zeros of $\mathrm{Ai}$ are near the zeros of $\cos\eta$. The first zero is $-2.338107$. The form has its first zero where $\zeta = \frac{3\pi}4$, that is at $- \big( \frac{9\pi}8 \big)^{2/3} = -2.320251$. @exr:sdpt-airy-zeros proves that all zeros are found in this way.

::: check chk:sdpt-airy
1. Check the Wronskian $\mathrm{Ai} \, \mathrm{Bi}' - \mathrm{Ai}' \, \mathrm{Bi} = \frac1\pi$ with the leading terms for $x \to +\infty$. (The expansions may be differentiated here.)
2. Compute $u_2$ from @eq:sdpt-uk and from @eq:sdpt-uk-gamma.
3. The expansion of $\mathrm{Ai}(x)$ holds in directions close to the negative axis. Why does it not hold on the negative axis?
:::
