---
title: Solutions
---

## Check yourself

::: answer chk:abeq-opening
1. A free fall from the height 1 takes $\sqrt{2/g} = 0.4515$ seconds. This is the entry of the line for $h = 0.5$. There $S' = \sqrt2$ makes the time larger by the factor $\sqrt2$, and half of the height makes it smaller by the same factor.
2. No wire is faster than the free fall, which needs $\sqrt{2h/g} = 0.4515 \sqrt h$. This is more than $0.4 \sqrt h$.
3. No. The length $S(y)$ is the same for each $y$, and @eq:abeq-descent contains only $S'$.
:::

::: answer chk:abeq-inversion
1. Here $\alpha = \frac13$ and $\sin \frac\pi3 = \frac{\sqrt3}{2}$. By @eq:abeq-smooth-data $u(t) = \frac{\sqrt3}{2\pi} \int_0^t (t - s)^{-2/3} \, ds = \frac{3\sqrt3}{2\pi} \, t^{1/3}$.
2. Yes. $g(x) = 0$ for $x < \frac12$, and $g(x) = \frac1\alpha (x - \frac12)^\alpha$ for $x \ge \frac12$. This is the integral of an integrable function, so it is absolutely continuous. The solution is $u(x) = \frac{\sin \pi\alpha}{\pi} (x - \frac12)^{\alpha - 1}$ for $x > \frac12$ and $u(x) = 0$ for $x < \frac12$.
3. Let $J^\beta w = 0$, and take an integer $n > \beta$. Apply $J^{n - \beta}$ to get $J^n w = 0$. This is an integral of order 1, taken $n$ times. Differentiate $n$ times: first $J^{n-1} w = 0$, and at the end $w = 0$ almost everywhere.
:::

::: answer chk:abeq-loss
1. $(\pi n)^{-1/2} \ge 0.01$ holds for $n \le \frac{10^4}{\pi}$, so for about 3183 numbers. For $V$ the condition is $(n - \frac12) \pi \le 100$, and this holds for $n \le 32$.
2. By @thm:abeq-singular-values $\sum_n s_n^2$ converges exactly when $2\beta > 1$. The kernel gives the same: $\frac{1}{\Gamma(\beta)^2} \int_0^1 \int_0^t (t - s)^{2\beta - 2} \, ds \, dt$ is finite exactly when $2\beta - 2 > -1$ (@thm:cst-hilbert-schmidt-kernel).
3. For $\beta = 1$ the function $k$ is 1 for $x > 0$ and 0 for $x \le 0$. So $d = 1$ on $(-h, 0]$ and 0 elsewhere, and $\lVert d \rVert_1 = h$. The second integral is 0, so there is no factor 2.
:::

::: answer chk:abeq-general
1. By @eq:abeq-second-derivative $\partial_1 L(s, s) = c \int_0^1 (1 - \tau)^{\alpha - 1} \tau^{1 - \alpha} \, d\tau = c \, B(2 - \alpha, \alpha)$. This is $c \, \Gamma(2 - \alpha) \Gamma(\alpha) = c \, (1 - \alpha) \frac{\pi}{\sin \pi\alpha}$.
2. $\int_0^t \frac{t - cs}{\sqrt{t - s}} \, ds = 2t^{3/2} - \frac{4c}{3} t^{3/2}$, so $c = \frac32$. Here $k(t, t) = -\frac t2$ is 0 at $t = 0$, and @def:abeq-general does not allow this.
3. Multiply the equation by $e^{-\lambda t}$. It becomes Abel's equation for the function $e^{-\lambda t} u(t)$ with the right side $f_1(t) = e^{-\lambda t} f(t)$. So $u(t) = e^{\lambda t} v(t)$, where $v$ is the solution @eq:abeq-inversion for $f_1$.
:::

::: answer chk:abeq-tautochrone
1. $R = \frac{g T_0^2}{\pi^2}$, so $R$ must be four times as large.
2. No. By @eq:abeq-smooth-data $S'(y) = \frac{c \sqrt{2g}}{\pi} \int_0^y \frac{ds}{\sqrt{y - s}} = \frac{2c \sqrt{2g}}{\pi} \sqrt y$. This is less than 1 for small $y$, but a slide has $S' \ge 1$.
3. $\cos \frac{\pi t}{2T_0} = \frac12$ gives $t = \frac23 T_0$.
:::

::: answer chk:abeq-radial
1. On the disc $r^2 = 1 - (1 - r^2)$, and the transform is linear. So $F(p) = 2\sqrt{1 - p^2} - \frac43 (1 - p^2)^{3/2}$ for $p \le 1$.
2. Put $t = a\tau$ in @eq:abeq-radial-transform: $2 \int_0^\infty f \big( \frac1a \sqrt{p^2 + t^2} \big) \, dt = a \, F(\frac pa)$.
3. For $p \ge \frac12$. In @eq:abeq-radial-inversion only the distances $p \ge r$ appear.
:::

::: answer chk:abeq-radon
1. The line transform is $e^{-\pi p^2}$, so $\frac{F'(p)}{p} = -2\pi e^{-\pi p^2}$. The formula gives $2 \int_0^\infty e^{-\pi p^2} \, dp = 1 = f(0)$.
2. For $q \ge b + |x|$. A line at such a distance from $x$ has a distance of at least $b$ from 0.
3. No. The mean $M(r)$ of $f$ over the circles around $x$ is 0 for small $r$. For $q < |x| - 1$ we have $F_x(q) = 2 \int M(r) \frac{r \, dr}{\sqrt{r^2 - q^2}}$ over a fixed set of $r > q$, and this increases with $q$. For large $q$ the function $F_x$ is 0, so it must decrease again. The positive and the negative values of $\frac{F_x'(q)}{q}$ cancel in the integral.
:::

::: answer chk:abeq-support
1. $g_1(p) = \frac p2 e^{-\pi p^2}$ and $g_1'(p) = \frac12 (1 - 2\pi p^2) e^{-\pi p^2}$. With $p^2 = r^2 + q^2$ we have $\frac{p \, dp}{\sqrt{p^2 - r^2}} = dq$. So the right side is
$$ - \frac{1}{2\pi r} \int_0^\infty (1 - 2\pi r^2 - 2\pi q^2) \, e^{-\pi (r^2 + q^2)} \, dq = - \frac{e^{-\pi r^2}}{2\pi r} \Big( \frac12 - \pi r^2 - \frac12 \Big) = \frac r2 e^{-\pi r^2} . $$
Here $\int_0^\infty e^{-\pi q^2} \, dq = \frac12$ and $\int_0^\infty q^2 e^{-\pi q^2} \, dq = \frac{1}{4\pi}$.
2. No. By @eq:abeq-even we would need $-p = Rf(\varphi + \pi, -p) = Rf(\varphi, p) = p$.
3. With $r = \frac{p}{\cos \psi}$ we have $\sqrt{r^2 - p^2} = p \tan \psi$ and $dr = \frac{p \sin \psi}{\cos^2 \psi} \, d\psi$. So $f_{-2}(r) \frac{r \, dr}{\sqrt{r^2 - p^2}} = \frac{d\psi}{p}$, and $T_2(\cos \psi) = \cos 2\psi$. The integral is $\frac2p \int_0^{\pi/2} \cos 2\psi \, d\psi = 0$.
:::

::: answer chk:abeq-stability
1. The factor $e^{-2\pi i \sigma \, a \cdot \theta}$. Its absolute value is 1, so @eq:abeq-stability does not change.
2. No. The integral over $p$ is $1 + \cos 2\varphi$. For $m = 0$ it would have to be constant.
3. For these $\varphi$ we have $\sin^2 \varphi \ge \sin^2 5^\circ$. By @eq:abeq-wave the integrals have a size of at most $e^{-256 \pi \sin^2 5^\circ} = 0.0022$.
:::

## Exercises

::: solution exr:abeq-constant
By @eq:abeq-smooth-data $f = 1$ gives $u(t) = \frac{\sin \pi\alpha}{\pi} \, t^{\alpha - 1}$, and $f = t$ gives $u(t) = \frac{\sin \pi\alpha}{\pi} \int_0^t (t - s)^{\alpha - 1} \, ds = \frac{\sin \pi\alpha}{\pi\alpha} \, t^\alpha$.

Check of the first one: by @eq:abeq-reflection with 0 and $t$ in the places of $s$ and $x$ (and the exponents exchanged), $\frac{\sin \pi\alpha}{\pi} \int_0^t s^{\alpha - 1} (t - s)^{-\alpha} \, ds = 1$.
:::

::: solution exr:abeq-half-twice
$\Gamma(\frac12) = \sqrt\pi$. So $(J^{1/2} 1)(t) = \frac{1}{\sqrt\pi} \int_0^t \frac{ds}{\sqrt{t - s}} = 2 \sqrt{\frac t\pi}$. Then
$$ (J^{1/2} J^{1/2} 1)(t) = \frac2\pi \int_0^t \frac{\sqrt s}{\sqrt{t - s}} \, ds = \frac{2t}{\pi} \int_0^1 \frac{\sqrt\tau}{\sqrt{1 - \tau}} \, d\tau = \frac{2t}{\pi} \cdot \frac\pi2 = t . $$
The last integral is $\int_0^{\pi/2} 2 \sin^2 \psi \, d\psi$ with $\tau = \sin^2 \psi$.
:::

::: solution exr:abeq-ring
The ring is the disc with the radius 2 without the disc with the radius 1. So $F(p)$ is the difference of two chords:
$$ F(p) = 2\sqrt{4 - p^2} - 2\sqrt{1 - p^2} \quad (0 \le p \le 1) , \qquad F(p) = 2\sqrt{4 - p^2} \quad (1 \le p \le 2) , $$
and $F(p) = 0$ for $p \ge 2$. For $0 < p < 1$ the derivative is $2p \big( \frac{1}{\sqrt{1 - p^2}} - \frac{1}{\sqrt{4 - p^2}} \big) > 0$, and for $p > 1$ the function decreases. The largest value is $F(1) = 2\sqrt3 \approx 3.464$, on the lines that touch the hole. At the center $F(0) = 2$.
:::

::: solution exr:abeq-line-time
A piece of the line with the height $dy$ has the length $\frac{dy}{\sin \vartheta}$. So $S' = \frac{1}{\sin \vartheta}$, and @eq:abeq-descent gives $T(h) = \frac{1}{\sin \vartheta} \int_0^h \frac{dy}{\sqrt{2g(h - y)}} = \frac{1}{\sin \vartheta} \sqrt{\frac{2h}{g}}$. A free fall takes $\sqrt{2h/g}$. The bead needs twice as long for $\sin \vartheta = \frac12$, that is, $\vartheta = 30^\circ$.
:::

::: solution exr:abeq-beta-integral
1. Put $\tau = \frac{1}{1 + w}$. Then $1 - \tau = \frac{w}{1 + w}$ and $|d\tau| = \frac{dw}{(1 + w)^2}$, and $w$ runs through $(0, \infty)$. The integrand becomes $(1 + w)^\alpha \, w^{\alpha - 1} (1 + w)^{1 - \alpha} (1 + w)^{-2} = \frac{w^{\alpha - 1}}{1 + w}$.
2. Let $z^{\alpha - 1} = |z|^{\alpha - 1} e^{i(\alpha - 1) \arg z}$ with $0 < \arg z < 2\pi$. The contour goes along the upper side of the positive axis from $\varepsilon$ to $A$, around the circle $|z| = A$, back along the lower side, and around the circle $|z| = \varepsilon$. On the lower side the function has the additional factor $e^{2\pi i(\alpha - 1)} = e^{2\pi i\alpha}$. The integral over the large circle has a size of at most $2\pi A \cdot \frac{A^{\alpha - 1}}{A - 1}$, which tends to 0 as $A \to \infty$, since $\alpha < 1$. The integral over the small circle has a size of at most $2\pi\varepsilon \cdot \frac{\varepsilon^{\alpha - 1}}{1 - \varepsilon}$, which tends to 0, since $\alpha > 0$. The residue at $-1 = e^{i\pi}$ is $e^{i\pi(\alpha - 1)} = -e^{i\pi\alpha}$. So $(1 - e^{2\pi i\alpha}) \, I = -2\pi i \, e^{i\pi\alpha}$. Divide by $-e^{i\pi\alpha}$:
$$ I = \frac{2\pi i}{e^{i\pi\alpha} - e^{-i\pi\alpha}} = \frac{\pi}{\sin \pi\alpha} . $$
To be exact, one takes the two straight parts on rays with the angles $\pm\delta$ and lets $\delta \to 0$. This is allowed, since the function is continuous up to each side of the axis.
:::

::: solution exr:abeq-unbounded
1. If $|u| \le M$, then $|f(t)| \le M \int_0^t (t - s)^{-\alpha} \, ds = \frac{M}{1 - \alpha} \, t^{1 - \alpha}$ for almost every $t$, and for every $t > 0$ by continuity. This tends to 0 as $t \to 0$, so $f(0) = 0$.
2. Take $f(t) = t^\gamma$ with $0 < \gamma < 1 - \alpha$, for example $\gamma = \frac{1 - \alpha}{2}$. By @eq:abeq-power-solution $u(t)$ is a positive multiple of $t^{\gamma + \alpha - 1}$, and the exponent is negative.
:::

::: solution exr:abeq-other-side
Let $v(s) = u(1 - s)$ and $f_1(t) = f(1 - t)$. The substitution $s \to 1 - s$ turns the equation into $\int_0^t \frac{v(s)}{(t - s)^\alpha} \, ds = f_1(t)$. By @eq:abeq-smooth-data there is exactly one solution. We have $f_1(0) = f(1)$ and $f_1'(s) = -f'(1 - s)$. Going back, we get
$$ u(t) = \frac{\sin \pi\alpha}{\pi} \bigg( \frac{f(1)}{(1 - t)^{1 - \alpha}} - \int_t^1 \frac{f'(s)}{(s - t)^{1 - \alpha}} \, ds \bigg) . $$
For $f(t) = 1 - t$ this is $u(t) = \frac{\sin \pi\alpha}{\pi\alpha} (1 - t)^\alpha$.
:::

::: solution exr:abeq-disc-center
1. All lines at the distance $q$ from the center have the integral $F_0(q) = 2c\sqrt{b^2 - q^2}$ for $q \le b$ and 0 for $q \ge b$. So
$$ - \frac1\pi \int_0^b \frac{F_0'(q)}{q} \, dq = \frac{2c}{\pi} \int_0^b \frac{dq}{\sqrt{b^2 - q^2}} = \frac{2c}{\pi} \cdot \frac\pi2 = c . $$
The formula gives $f(0) = c$. The proof of @thm:abeq-radon needs only the mean $M$ around the point, and for the center $M$ is $f$ itself as a function of $r$. For almost every $r > 0$ the remark after @pit:abeq-far-lines gives the inversion formula for it. For the point 0 the computation above shows it.
2. $\frac{2c}{\pi} \arcsin \frac12 = \frac c3$, one third of the value.
3. The function is the difference of two functions as in 1, with the radii $b$ and $\varepsilon$. So $F_0(q) = 2c\sqrt{b^2 - q^2} - 2c\sqrt{\varepsilon^2 - q^2}$ for $q \le \varepsilon$, and only the first term is there for $\varepsilon \le q \le b$. The formula gives $c - c = 0 = f(0)$.
:::

::: solution exr:abeq-moment-test
1. The center has the distance $|p - a \cdot \theta|$ from the line, so $Rf(\varphi, p) = 2\sqrt{\rho^2 - (p - a \cdot \theta)^2}$ if $|p - a \cdot \theta| \le \rho$. With $p = a \cdot \theta + w$ we get
$$ \int Rf(\varphi, p) \, dp = 2 \int_{-\rho}^\rho \sqrt{\rho^2 - w^2} \, dw = \pi\rho^2 , \qquad \int p \, Rf(\varphi, p) \, dp = \pi\rho^2 \, a \cdot \theta , $$
since the term with $w$ is odd. On the other side $\int f = \pi\rho^2$ and $\int x_j f \, dx = \pi\rho^2 a_j$, and $a \cdot \theta = a_1 \cos \varphi + a_2 \sin \varphi$.
2. The mass is $m = \int Rf(0, p) \, dp$, and the other angle must give the same number. By @eq:abeq-moments the center of mass is $\frac1m \big( \int p \, Rf(0, p) \, dp, \int p \, Rf(\frac\pi2, p) \, dp \big)$.
3. We have $\int p^2 e^{-\pi p^2} \, dp = \frac{1}{2\pi}$. So the integrals for $m = 1$ are $\frac{\cos \varphi}{2\pi}$ and $\frac{\cos 3\varphi}{2\pi}$. The second one is not of the form $a_1 \cos \varphi + a_2 \sin \varphi$, because $1$, $\cos \varphi$, $\sin \varphi$ and $\cos 3\varphi$ are linearly independent. So the second function is not a transform. The first one is: it belongs to $(1 + x_1) e^{-\pi |x|^2}$. On the line $x_1 = p \cos \varphi - t \sin \varphi$, and the term with $t$ is odd.
:::

::: solution exr:abeq-parabola
1. On one half of the parabola $x = 2\sqrt{ay}$ and $x'(y) = \sqrt{\frac ay}$, so $S'(y) = \sqrt{1 + \frac ay}$. Put $y = h \sin^2 \psi$ in @eq:abeq-descent-sine:
$$ T(h) = \sqrt{\frac{2h}{g}} \int_0^{\pi/2} \sqrt{1 + \frac{a}{h \sin^2 \psi}} \, \sin \psi \, d\psi = \sqrt{\frac2g} \int_0^{\pi/2} \sqrt{h \sin^2 \psi + a} \, d\psi . $$
2. The integrand increases with $h$. For $h \to 0$ it tends to $\sqrt a$ uniformly, so $T(h) \to \sqrt{\frac2g} \cdot \frac\pi2 \sqrt a = \pi \sqrt{\frac{a}{2g}}$. The cycloid with $R = \frac a2$ has this time. For small $y$ it is close to the parabola: by @eq:abeq-tautochrone-length its length satisfies $S^2 = 8Ry = 4ay$, and the parabola has $x^2 = 4ay$.
3. $\sqrt{a + h \sin^2 \psi} \approx \sqrt a \, (1 + \frac{h}{2a} \sin^2 \psi)$, and the mean of $\sin^2 \psi$ is $\frac12$. So $T(h) \approx \pi \sqrt{\frac{a}{2g}} \, (1 + \frac{h}{4a})$. In the table $a = 2$, and for $h = 0.25$ this gives $1.0030 \cdot 1.03125 = 1.0344$. The table has $1.0337$.
:::

::: solution exr:abeq-cauchy-function
1. $F(p) = 2 \int_0^\infty \frac{dt}{1 + p^2 + t^2} = \frac{\pi}{\sqrt{1 + p^2}}$.
2. $F'(p) = -\frac{\pi p}{(1 + p^2)^{3/2}}$. With $p^2 = r^2 + q^2$ we have $\frac{p \, dp}{\sqrt{p^2 - r^2}} = dq$. Put $c^2 = 1 + r^2$. The right side of @eq:abeq-radial-inversion is
$$ \int_0^\infty \frac{dq}{(c^2 + q^2)^{3/2}} = \bigg[ \frac{q}{c^2 \sqrt{c^2 + q^2}} \bigg]_0^\infty = \frac{1}{c^2} = \frac{1}{1 + r^2} . $$
:::

::: solution exr:abeq-residues
1. The only pole of $(p + it)^{-k}$ is at $t = ip$. Close the path with a half circle of the radius $A$ in the half-plane without the pole: the lower one for $p > 0$, the upper one for $p < 0$. The integral over the closed path is 0. On the half circle the function has a size of at most $(A - |p|)^{-k}$, and the length is $\pi A$. So this part tends to 0 for $k \ge 2$, and the integral is 0.
2. $\frac{1}{p + it} = \frac{p - it}{p^2 + t^2}$, and the odd part gives 0. So the integral is $\int_{-L}^L \frac{p \, dt}{p^2 + t^2} = 2 \arctan \frac Lp$, and the limit is $\pi$ for $p > 0$ and $-\pi$ for $p < 0$. The half circle now contributes, since $(A - |p|)^{-1} \pi A$ does not tend to 0.
3. The function $(z - c)^{-k}$ is $z^{-k}$, moved by $c$. So its integral is 0 over each line that misses $c$. The function $\frac{1}{z^2} + \frac{1}{(z - 1)^2}$ has the integral 0 over each line that misses 0 and 1.
:::

::: solution exr:abeq-decay
1. For large $r$ the integrand in @eq:abeq-radial-transform has a size of at most a multiple of $r^{-1 - \varepsilon}$, and near $r = p$ it has only the singularity $(r - p)^{-1/2}$. For $p = 0$ it is $f(r)$. So the integral converges absolutely. For the function $H$ exchange the integrals. For $r > p_1$ let $m = \min(r, p_2)$. Then
$$ \int_{p_1}^{p_2} |H(p)| \, dp \le \int_{p_1}^\infty |f'(r)| \int_{p_1}^m \frac{2p \, dp}{\sqrt{r^2 - p^2}} \, dr = \int_{p_1}^\infty |f'(r)| \, w(r) \, dr , $$
with $w(r) = 2\sqrt{r^2 - p_1^2} - 2\sqrt{r^2 - m^2}$. If $r \le p_2$, then $w(r) = 2\sqrt{r^2 - p_1^2} \le 2\sqrt{p_2^2 - p_1^2}$. If $r > p_2$, then $w$ decreases in $r$, so it has the same bound. Since $f'$ is integrable, the integral is finite. This also shows that $H(p)$ exists for almost every $p$. By Fubini's theorem $\int_{p_1}^{p_2} H(p) \, dp = \int_{p_1}^\infty f'(r) \, w(r) \, dr$. This is the limit for $A \to \infty$ of
$$ \int_{p_1}^A f'(r) \cdot 2\sqrt{r^2 - p_1^2} \, dr - \int_{p_2}^A f'(r) \cdot 2\sqrt{r^2 - p_2^2} \, dr . $$
Integrate by parts. The first integral is $2 f(A) \sqrt{A^2 - p_1^2} - \int_{p_1}^A f(r) \frac{2r}{\sqrt{r^2 - p_1^2}} \, dr$, and it tends to $-F(p_1)$, because $A f(A) \to 0$. In the same way the second one tends to $-F(p_2)$. The difference is $F(p_2) - F(p_1)$.
2. Put $w = p^2$. For $r > 0$ the integral is $\frac12 \int_{r^2}^{\rho^2} \frac{dw}{\sqrt{(w - r^2)(\rho^2 - w)}} = \frac12 B(\frac12, \frac12) = \frac\pi2$. For $r = 0$ it is $\int_0^\rho \frac{dp}{\sqrt{\rho^2 - p^2}} = \frac\pi2$.
3. By part 1 the right side of @eq:abeq-radial-inversion is
$$ - \frac2\pi \int_r^\infty \frac{p}{\sqrt{p^2 - r^2}} \int_p^\infty \frac{f'(\rho)}{\sqrt{\rho^2 - p^2}} \, d\rho \, dp = - \frac2\pi \int_r^\infty f'(\rho) \int_r^\rho \frac{p \, dp}{\sqrt{(p^2 - r^2)(\rho^2 - p^2)}} \, d\rho . $$
With $|f'|$ in the place of $f'$ the last double integral is $\int_r^\infty |f'(\rho)| \, d\rho$, up to the sign, and this is finite. So the exchange is allowed. By part 2 the result is $-\int_r^\infty f'(\rho) \, d\rho = f(r)$, because $f(\rho) \to 0$.
4. The Gaussian function, the function $\frac{1}{1 + r^2}$ with $\varepsilon = 1$, and the column of gas. The derivative of the last one is 0 at $r = 1$, so it is in $C^1$. For the same reason the functions $(1 - r^2)^m$ with $m \ge 2$ are in $C^1$ too. The function $1 - r^2$ on the disc has a corner at $r = 1$, and the disc has a jump there. They are not in $C^1$.
:::

::: solution exr:abeq-cosine-kernel
1. Put $X = t^2$, $Y = s^2$ and $w(Y) = \frac{u(\sqrt Y)}{2\sqrt Y}$. Then $w \in L^1(0, T^2)$, since $\int |w| \, dY = \int |u| \, ds$. The equation becomes
$$ \int_0^X \frac{k(X, Y)}{\sqrt{X - Y}} \, w(Y) \, dY = f(\sqrt X) , \qquad k(X, Y) = \cos \big( c \sqrt{X - Y} \big) . $$
The series $\cos(c\sqrt z) = \sum_n \frac{(-1)^n c^{2n} z^n}{(2n)!}$ is an entire function of $z$. So $k$ and $\partial_1 k$ are continuous, and $k(X, X) = 1$. By part 2 of @thm:abeq-general there is at most one solution, and it exists if $f(\sqrt X)$ is absolutely continuous.
2. Let $a = c \sqrt{x^2 - s^2}$. With $t^2 = s^2 + (x^2 - s^2) \sin^2 \psi$ we get $\sqrt{x^2 - t^2} = \sqrt{x^2 - s^2} \cos \psi$, $\sqrt{t^2 - s^2} = \sqrt{x^2 - s^2} \sin \psi$ and $t \, dt = (x^2 - s^2) \sin \psi \cos \psi \, d\psi$. So the integral is
$$ \int_0^{\pi/2} \cosh(a \cos \psi) \cos(a \sin \psi) \, d\psi = \int_0^{\pi/2} \operatorname{Re} \cosh \big( a e^{i\psi} \big) \, d\psi . $$
The integrand does not change if we replace $\psi$ by $-\psi$ or by $\pi - \psi$. So the integral is a quarter of the integral over the full circle. By the mean value property of holomorphic functions this is $\frac14 \cdot 2\pi \cosh 0 = \frac\pi2$.
3. Multiply @eq:abeq-cosine-kernel by $\frac{t \cosh(c\sqrt{x^2 - t^2})}{\sqrt{x^2 - t^2}}$ and integrate over $t$ from 0 to $x$. The factors with $\cos$ and $\cosh$ are bounded, and by the case $c = 0$ of @eq:abeq-cosine-identity the rest has a finite integral with $|u|$. So we may exchange the integrals and get
$$ \int_0^x u(s) \, ds = \frac2\pi \int_0^x \frac{t \, \cosh \big( c \sqrt{x^2 - t^2} \big)}{\sqrt{x^2 - t^2}} \, f(t) \, dt . $$
4. For $f = 1$ put $v = \sqrt{x^2 - t^2}$. The right side is $\frac2\pi \int_0^x \cosh(cv) \, dv = \frac{2 \sinh cx}{\pi c}$. So $u(x) = \frac2\pi \cosh cx$. By part 1 a solution exists, so this is the solution.
:::

::: solution exr:abeq-three-space
1. The points of the plane are $p\omega + y$ with $y \perp \omega$, and their distance from 0 is $r = \sqrt{p^2 + |y|^2}$. In polar coordinates in the plane, $P(\omega, p) = 2\pi \int_0^\infty h(\sqrt{p^2 + \rho^2}) \, \rho \, d\rho = 2\pi \int_{|p|}^\infty h(r) \, r \, dr$. For $p > 0$ this gives $\partial_p P = -2\pi p \, h(p)$, so
$$ h(r) = - \frac{\partial_p P(\omega, r)}{2\pi r} \quad (r > 0) , \qquad h(0) = - \frac{1}{2\pi} \, \partial_p^2 P(\omega, 0) . $$
2. We write $\tau$ for the frequency. As in @eq:abeq-slice, Fubini's theorem gives $\int P(\omega, p) \, e^{-2\pi i p \tau} \, dp = \hat f(\tau\omega)$. We first show that $\hat f$ is integrable. The functions $f$ and $\Delta f$ are continuous with compact support, so they are in $L^2$, and $(1 + 4\pi^2 |\xi|^2) \hat f(\xi)$ is the transform of $f - \Delta f$. By the inequality of Cauchy and Schwarz $\int |\hat f| \le \lVert f - \Delta f \rVert_2 \, \big( \int (1 + 4\pi^2 |\xi|^2)^{-2} \, d\xi \big)^{1/2}$. In $\mathbb{R}^3$ the last integral is finite. By the inversion formula (@thm:ftr-inversion) and polar coordinates (@thm:cvar-polar)
$$ f(x) = \int_{S^2} \int_0^\infty \hat f(\tau\omega) \, e^{2\pi i \tau x \cdot \omega} \, \tau^2 \, d\tau \, d\sigma(\omega) = \frac12 \int_{S^2} \int_{-\infty}^\infty \tau^2 \hat f(\tau\omega) \, e^{2\pi i \tau x \cdot \omega} \, d\tau \, d\sigma(\omega) . $$
The second form holds, because $(\tau, \omega)$ and $(-\tau, -\omega)$ give the same point. The function $P(\omega, \cdot)$ is in $C^2$ with compact support, since we may differentiate under the integral. Two integrations by parts show that $\partial_p^2 P$ has the transform $-4\pi^2 \tau^2 \hat f(\tau\omega)$. For almost every $\omega$ this is integrable in $\tau$, and then the inner integral is $-\frac{1}{4\pi^2} \partial_p^2 P(\omega, x \cdot \omega)$ by the inversion formula. This holds at every point, because $\partial_p^2 P$ is continuous in $p$. This gives @eq:abeq-three-space. Check of the constant with $f = e^{-\pi |x|^2}$ and $x = 0$: here $P = e^{-\pi p^2}$, $\partial_p^2 P(\omega, 0) = -2\pi$, and $\frac{1}{8\pi^2} \cdot 4\pi \cdot 2\pi = 1$.
3. Only the planes through $x$ and those near to $x$, because a second derivative needs only values near the place. In the plane, @eq:abeq-radon needs all lines. So the problem in $\mathbb{R}^3$ with planes is simpler than the one in $\mathbb{R}^2$ with lines.
:::

::: solution exr:abeq-step
Let $\beta = 1 - \alpha$ and $v = Au$. For $0 < t < t + h < 1$ the difference $v(t + h) - v(t)$ is the sum of
$$ \begin{aligned} & \int_t^{t + h} \frac{k(t + h, s) \, u(s)}{(t + h - s)^\alpha} \, ds , \qquad \int_0^t \frac{k(t + h, s) - k(t, s)}{(t + h - s)^\alpha} \, u(s) \, ds , \\ & \int_0^t k(t, s) \Big( \frac{1}{(t + h - s)^\alpha} - \frac{1}{(t - s)^\alpha} \Big) u(s) \, ds . \end{aligned} $$
Extend $|u|$ by 0. Then each term has a size of at most a convolution of $|u|$ with a nonnegative function. The integrals of these three functions are at most
$$ \begin{aligned} & M \int_0^h x^{-\alpha} \, dx = \frac{M h^\beta}{\beta} , \qquad M_1 h \int_0^1 x^{-\alpha} \, dx = \frac{M_1 h}{\beta} \le \frac{M_1 h^\beta}{\beta} , \\ & M \int_0^\infty \big( x^{-\alpha} - (x + h)^{-\alpha} \big) \, dx = \frac{M h^\beta}{\beta} . \end{aligned} $$
In the second one $t + h - s < 1$, and the third one is from the proof of @prop:abeq-smoothing. By Young's inequality
$$ \Big( \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \Big)^{1/2} \le C_0 h^\beta \lVert u \rVert_2 , \qquad C_0 = \frac{2M + M_1}{\beta} . $$
This is @eq:abeq-square-modulus with another constant. The proof of the upper bound in @thm:abeq-singular-values used nothing else about $J^\beta$. So $\lVert A - P_N A \rVert \le C_0 N^{-\beta}$. Hence $A$ is a limit of operators of finite rank, and it is compact. For $n \ge 2$ take $N = n - 1 \ge \frac n2$ and get $s_n(A) \le 2^\beta C_0 \, n^{-\beta}$. For $n = 1$ Young's inequality gives $s_1(A) = \lVert A \rVert \le \frac M\beta \le C_0$. So $C = 2^{1 - \alpha} \, \frac{2M + M_1}{1 - \alpha}$ is large enough, and $n^{-\beta} = n^{\alpha - 1}$.
:::

::: solution exr:abeq-convex
1. If $K$ is empty, this is clear. Otherwise let $y$ be the point of $K$ that is nearest to $x$, let $\nu = \frac{x - y}{|x - y|}$ and $e = \frac12 |x - y| > 0$. For $z \in K$ the segment from $y$ to $z$ lies in $K$. No point of it is nearer to $x$ than $y$, so $\nu \cdot (z - y) \le 0$. Let $d$ be the largest value of $|z - y|$ on $K$, let $R > e$, and take the closed disc with the radius $R$ and the center $m = y - (R - e)\nu$. For $z \in K$
$$ |z - m|^2 = |z - y|^2 + 2(R - e) \, \nu \cdot (z - y) + (R - e)^2 \le d^2 + (R - e)^2 , $$
and this is at most $R^2$ if $d^2 + e^2 \le 2Re$. So for large $R$ the disc contains $K$. The point $x = y + 2e\nu$ has the distance $R + e$ from $m$, so it is not in the disc.
2. Let $x \notin K$, and take a disc $D$ from part 1 with the center $m$ and the radius $R$. A line that misses $D$ also misses $K$, so its integral is 0. The function $f(\cdot + m)$ is continuous with compact support, and its integral is 0 over each line that misses the closed disc $|x| \le R$. By @thm:abeq-support it is 0 outside this disc. So $f(x) = 0$.
3. Let $\eta$ be a mollifier on $\mathbb{R}^2$ (@def:lsp-mollifier) and $\eta_\varepsilon(y) = \varepsilon^{-2} \eta(\frac y\varepsilon)$. So $\eta_\varepsilon \ge 0$ is continuous with the integral 1, and $\eta_\varepsilon(y) = 0$ for $|y| > \varepsilon$. Then $f_\varepsilon = f * \eta_\varepsilon$ is continuous with compact support, and by Fubini's theorem
$$ Rf_\varepsilon(\varphi, p) = \int_{\mathbb{R}^2} \eta_\varepsilon(y) \, Rf(\varphi, p - y \cdot \theta) \, dy $$
for each $\varphi$ and almost every $p$. The set $K_\varepsilon$ of the points with a distance of at most $\varepsilon$ from $K$ is convex and compact. If a line misses $K_\varepsilon$, then the parallel lines at a distance of at most $\varepsilon$ from it miss $K$. For almost every $\varphi$ we have $Rf(\varphi, p') = 0$ for almost every $p'$ for which the line misses $K$. For such a $\varphi$ the integral is 0 for almost every $p$ for which the line $(\varphi, p)$ misses $K_\varepsilon$. The lines that miss $K_\varepsilon$ form an open set of pairs $(\varphi, p)$, and $Rf_\varepsilon$ is continuous. So $Rf_\varepsilon = 0$ on all of this set. By part 2 $f_\varepsilon = 0$ outside $K_\varepsilon$. As $\varepsilon \to 0$, $f_\varepsilon \to f$ in $L^1$ (@prop:lsp-mollify), and each point outside $K$ is outside $K_\varepsilon$ for small $\varepsilon$. So $f = 0$ almost everywhere outside $K$.
4. No. Let $K$ be the circle $|x| = 1$, and let $f$ be continuous with $f \ne 0$ only for $|x| < 1$. A line that does not meet $K$ stays outside the disc, so its integral is 0. But $f$ has values other than 0 outside $K$, because the points with $|x| < 1$ are not in $K$.
:::

::: solution exr:abeq-phantom
1. The phantom is a sum of three discs: the radius 1 with the value 1, the radius 0.9 with the value $-0.6$, and the radius 0.35 with the value 0.3. With $\sqrt w = 0$ for $w < 0$
$$ F(p) = 2\sqrt{1 - p^2} - 1.2 \sqrt{0.81 - p^2} + 0.6 \sqrt{0.1225 - p^2} . $$
2. The program gives these numbers. The value at $r = 0.6$ is the one of the ring that contains this radius.

| $n$ | 32 | 64 | 128 |
| --- | --- | --- | --- |
| root of the mean square error | 0.0269 | 0.0297 | 0.0245 |
| largest error | 0.1324 | 0.1888 | 0.2679 |
| middle of the ring with the largest error | 0.3594 | 0.3516 | 0.9023 |
| value at the center (exact 0.7) | 0.6984 | 0.6995 | 0.7000 |
| value at $r = 0.6$ (exact 0.4) | 0.4012 | 0.4007 | 0.4003 |

3. The ring with the largest error contains a jump of $f$, at the radius 0.35 or 0.9. In such a ring $f$ has two values, and the program gives one number between them. At the middle $f$ has one of the two, so an error of the size of a part of the jump remains. How large it is depends on the place of the jump in its ring, and this place changes with $n$. Let the jump of the size $d$ lie at the fraction $x$ of the width of the ring, counted from the inner edge. The line at the inner edge has about the part $\sqrt x$ of its chord in this ring before the jump. So the error at the middle is about $d\sqrt x$ for $x < \frac12$ and $d(1 - \sqrt x)$ for $x > \frac12$. For $n = 32$ and $n = 64$ the largest error is at the radius 0.35, with $d = 0.3$ and $x = 0.2$ and $x = 0.4$. For $n = 128$ it is at 0.9, with $d = 0.6$ and $x = 0.2$. This gives 0.134, 0.190 and 0.268. So a larger $n$ can even give a larger error. If $n$ is a multiple of 20, both jumps lie between two rings, and the program is exact up to rounding. Away from the jumps the values are good. Only a few rings are bad, so the root of the mean square error is much smaller than the largest error.
:::

::: solution exr:abeq-lean
In Mathlib the integral with complex exponents is `Complex.betaIntegral`. `Complex.Gamma_mul_Gamma_eq_betaIntegral` for $1 - \alpha$ and $\alpha$ has the factor $\Gamma(1) = 1$, and `Complex.Gamma_mul_Gamma_one_sub` gives the right side. The rest is the step from complex powers to real powers, which is `Complex.ofReal_cpow` for a base that is not negative.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.Beta

open Real

theorem abel_beta (α : ℝ) (h0 : 0 < α) (h1 : α < 1) :
    ∫ τ in (0 : ℝ)..1, τ ^ (-α) * (1 - τ) ^ (α - 1) = π / sin (π * α) := by
  have hs : 0 < ((1 - α : ℝ) : ℂ).re := by
    rw [Complex.ofReal_re]; linarith
  have ht : 0 < ((α : ℝ) : ℂ).re := by
    rw [Complex.ofReal_re]; exact h0
  have key := Complex.Gamma_mul_Gamma_eq_betaIntegral hs ht
  have h2 : ((1 - α : ℝ) : ℂ) + (α : ℂ) = 1 := by push_cast; ring
  rw [h2, Complex.Gamma_one, one_mul, Complex.ofReal_sub, Complex.ofReal_one,
    mul_comm, Complex.Gamma_mul_Gamma_one_sub] at key
  have h3 : Complex.betaIntegral (1 - (α : ℂ)) α =
      ((∫ τ in (0 : ℝ)..1, τ ^ (-α) * (1 - τ) ^ (α - 1) : ℝ) : ℂ) := by
    rw [Complex.betaIntegral, ← intervalIntegral.integral_ofReal]
    refine intervalIntegral.integral_congr fun τ hτ => ?_
    rw [Set.uIcc_of_le zero_le_one] at hτ
    have h4 : (0 : ℝ) ≤ 1 - τ := by linarith [hτ.2]
    simp only [Complex.ofReal_mul, Complex.ofReal_cpow hτ.1, Complex.ofReal_cpow h4]
    push_cast
    ring_nf
  rw [h3] at key
  exact_mod_cast key.symm
```
:::
