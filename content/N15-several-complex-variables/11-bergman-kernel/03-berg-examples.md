---
title: Kernels in closed form
---

For most domains nobody can write down an orthonormal system. For a Reinhardt domain the monomials are orthogonal, and the kernel is one power series.

::: proposition prop:berg-reinhardt (Monomials on a Reinhardt domain) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be a Reinhardt domain, and let $\Lambda$ be the set of all $\nu \in \mathbb{Z}^n$ such that $z^\nu$ is holomorphic on $\Omega$ and lies in $L^2(\Omega)$. Then the monomials $z^\nu$ with $\nu \in \Lambda$ are orthogonal, and after division by their norms they are a complete orthonormal system of $A^2(\Omega)$. So
$$ K_\Omega(z, w) = \sum_{\nu \in \Lambda} \frac{z^\nu \, \overline{w}^{\, \nu}}{\lVert z^\nu \rVert^2} . $$ {#eq:berg-monomials}
:::

::: proof
Let $f \in A^2(\Omega)$ with the Laurent series $f = \sum_\nu c_\nu z^\nu$ of @thm:hart-laurent. The points with some $z_j = 0$ have measure 0. In polar coordinates $z_j = \rho_j e^{i\theta_j}$ for each variable,
$$ \int_\Omega h \, d\lambda = \int_{\lvert \Omega \rvert^*} \Bigl( \int_{[0, 2\pi]^n} h(\rho_1 e^{i\theta_1}, \ldots, \rho_n e^{i\theta_n}) \, d\theta \Bigr) \rho_1 \cdots \rho_n \, d\rho $$ {#eq:berg-polar}
for $h \ge 0$ and for integrable $h$. For fixed $\rho \in \lvert \Omega \rvert^*$ the Laurent series converges uniformly on the torus $T_\rho$. So we may integrate term by term:
$$ \int \lvert f \rvert^2 \, d\theta = (2\pi)^n \sum_\nu \lvert c_\nu \rvert^2 \rho^{2\nu} , \qquad \int \overline{z^\nu} f \, d\theta = (2\pi)^n c_\nu \, \rho^{2\nu} . $$
With @eq:berg-polar the first formula gives $\lVert f \rVert^2 = \sum_\nu \lvert c_\nu \rvert^2 \lVert z^\nu \rVert^2$. So $c_\nu \ne 0$ only for $\nu \in \Lambda$. If $\Omega$ has a point with $z_j = 0$, no negative $\nu_j$ occurs, by part 2 of @thm:hart-laurent. The second one gives $(z^\nu, f) = c_\nu \lVert z^\nu \rVert^2$ for $\nu \in \Lambda$. For $f = z^\mu$ this is the orthogonality. The two formulas together are part 3 of @thm:hilb-parseval, so the system is complete.
:::

## The ball and the polydisc

::: proposition prop:berg-ball (Ball and polydisc) {lean="none: not in Mathlib"}
Let $n \ge 1$. For $\alpha \in \mathbb{N}_0^n$ we have $\lVert z^\alpha \rVert^2 = \frac{\pi^n \alpha!}{(\lvert \alpha \rvert + n)!}$ on the unit ball $B_n$, and
$$ K_{B_n}(z, w) = \frac{n!}{\pi^n} \, \frac{1}{(1 - \langle z, w \rangle)^{n+1}} , \qquad K_{\Delta^n}(z, w) = \prod_{j=1}^n \frac{1}{\pi (1 - z_j \bar w_j)^2} . $$ {#eq:berg-ball}
:::

::: proof
*The norms on the ball.* For $n = 1$ this is @eq:berg-disc-norm. Let $n \ge 2$, $z = (z', z_n)$ and $\alpha = (\alpha', a)$. For fixed $z_n$ the point $z'$ runs through the ball of radius $\sqrt{1 - \lvert z_n \rvert^2}$ in $\mathbb{C}^{n-1}$. With $b = \lvert \alpha' \rvert + n - 1$, a dilation and induction,
$$ \lVert z^\alpha \rVert^2 = \int_\Delta \lvert z_n \rvert^{2a} (1 - \lvert z_n \rvert^2)^b \, d\lambda \cdot \frac{\pi^{n-1} \alpha'!}{b!} = \pi \int_0^1 x^a (1 - x)^b \, dx \cdot \frac{\pi^{n-1} \alpha'!}{b!} . $$
Integration by parts, $b$ times, gives $\int_0^1 x^a (1-x)^b \, dx = \frac{a! \, b!}{(a + b + 1)!}$. This is the claim, because $a + b + 1 = \lvert \alpha \rvert + n$.

*The sum.* Put $t = \langle z, w \rangle$, so $\lvert t \rvert < 1$. By the multinomial theorem $\sum_{\lvert \alpha \rvert = m} \frac{m!}{\alpha!} z^\alpha \bar w^\alpha = t^m$. So @eq:berg-monomials is
$$ \frac{1}{\pi^n} \sum_{m=0}^\infty \frac{(m + n)!}{m!} \, t^m = \frac{n!}{\pi^n} \sum_{m=0}^\infty \binom{m+n}{n} t^m = \frac{n!}{\pi^n (1 - t)^{n+1}} . $$

*The polydisc.* Here $\lVert z^\alpha \rVert^2 = \prod_j \frac{\pi}{\alpha_j + 1}$, and the series is a product of $n$ series @eq:berg-disc-kernel.
:::

In both cases the kernel at $0$ is one over the volume. At the point $(\frac12, 0)$ of $\mathbb{C}^2$ we get
$$ K_{B_2} = \frac{2}{\pi^2 (3/4)^3} = 0.4803 , \qquad K_{\Delta^2} = \frac{1}{\pi^2 (3/4)^2} = 0.1801 . $$ {#eq:berg-half}
@fig:berg-levels shows the values of $K_\Omega(z, z)$ on the two domains. On the ball a level set is a sphere, and the kernel goes to infinity at the whole boundary. On the bidisc the level sets have the equation $(1 - \lvert z \rvert^2)(1 - \lvert w \rvert^2) = c$, and they come close to the corner.

::: figure fig:berg-levels {fig=n15-berg-levels width=0.95 panels=2}
Level sets of $K_\Omega((z, w), (z, w))$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$, for the values $2^k / \pi^2$ with $k = 2, \ldots, 7$. Left: the ball. Right: the bidisc.
:::

## An ellipsoid

::: example ex:berg-ellipsoid (The kernel of $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$)
Let $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \} \subset \mathbb{C}^2$. First we integrate over $z$ and then put $t = \lvert w \rvert^4$:
$$ \lVert z^a w^b \rVert^2 = \frac{\pi}{a+1} \int_{\Delta} \lvert w \rvert^{2b} (1 - \lvert w \rvert^4)^{a+1} \, d\lambda(w) = \frac{\pi^2}{2(a+1)} \int_0^1 t^{\frac{b-1}{2}} (1 - t)^{a+1} \, dt . $$ {#eq:berg-ellipsoid-norm}
With $c = \frac{b+3}{2}$ and the beta integral (@prop:gz-beta-gamma) this is $\frac{\pi^2 \, a! \, \Gamma(c)}{(b+1) \, \Gamma(a + 1 + c)}$. For $a = b = 0$ it is the volume $\frac23 \pi^2 = 6.580$. We sum @eq:berg-monomials for two points $(z, w)$ and $(z', w')$ with $x = z \overline{z'}$ and $y = w \overline{w'}$, first over $a$. By the binomial series $\sum_a \frac{\Gamma(a + 1 + c)}{a! \, \Gamma(c)} x^a = c \, (1 - x)^{-c-1}$. Put $s = \sqrt{1 - x}$, the root with a positive real part, and $q = y / s$. Then
$$ K_E = \frac{1}{2\pi^2 s^5} \sum_{b=0}^\infty (b+1)(b+3) \, q^b = \frac{1}{2\pi^2 s^5} \cdot \frac{3 - q}{(1 - q)^3} = \frac{3 s - y}{2 \pi^2 s^3 (s - y)^3} . $$ {#eq:berg-ellipsoid}
Here $\lvert q \rvert < 1$, because $\lvert w \rvert^4 \lvert w' \rvert^4 < (1 - \lvert z \rvert^2)(1 - \lvert z' \rvert^2) \le \lvert 1 - x \rvert^2 = \lvert s \rvert^4$.

On the diagonal $K_E$ is $0.1520$ at the center, $0.3120$ for $\lvert z \rvert^2 = \frac14$, $w = 0$, and $0.3302$ for $z = 0$, $\lvert w \rvert^2 = \frac14$.
:::

## Domains with holes

::: example ex:berg-annulus (An annulus)
Let $0 < r < 1$ and $A = \{ r < \lvert z \rvert < 1 \}$. All powers $z^k$ with $k \in \mathbb{Z}$ lie in $A^2(A)$. For $k \ne -1$ we have $\lVert z^k \rVert^2 = \pi \frac{1 - r^{2k+2}}{k+1}$, and the exception is
$$ \lVert z^{-1} \rVert^2 = 2\pi \int_r^1 \frac{d\varrho}{\varrho} = 2\pi \log \frac1r . $$
Put $t = z \bar w$ and collect the powers $k - 1$ and $-k - 1$ for $k \ge 1$. This gives
$$ \pi t \, K_A(z, w) = \frac{1}{2 \log(1/r)} + \sum_{k=1}^\infty \frac{k}{1 - r^{2k}} \Bigl( t^k + \Bigl( \frac{r^2}{t} \Bigr)^{k} \Bigr) . $$ {#eq:berg-annulus}
@fig:berg-annulus shows the diagonal for $r = 0.1$. For $\lvert z \rvert = 0.8$ the values for the annulus and the disc are $2.575$ and $2.456$. Near the hole the kernel of the annulus is much larger: at $\lvert z \rvert = 0.15$ it is $23.8$, and the disc has $0.33$.
:::

::: figure fig:berg-annulus {fig=n15-berg-annulus width=0.75}
The kernel $K(z, z)$ against $\lvert z \rvert$ for the annulus $0.1 < \lvert z \rvert < 1$ (solid) and for the disc (dashed).
:::

If we take out only the center of the disc, the kernel does not change. A holomorphic function $f$ on $\Delta \setminus \{0\}$ with a finite integral of $\lvert f \rvert^2$ has no negative powers in its Laurent series, because $\int \lvert z \rvert^{-2k} \, d\lambda = \infty$ for $k \ge 1$ (@exr:berg-punctured).

::: example ex:berg-triangle (The Hartogs triangle)
Let $T = \{ (z, w) : \lvert z \rvert < \lvert w \rvert < 1 \}$. The map $F(z, w) = (z / w, w)$ is biholomorphic from $T$ onto $\Delta \times (\Delta \setminus \{0\})$, with $\det F' = \frac1w$. By @prop:berg-reinhardt and the last remark, the kernel of the image is that of the bidisc. So @thm:berg-transform gives
$$ K_T\bigl( (z, w), (z', w') \bigr) = \frac{1}{w \overline{w'}} \cdot \frac{1}{\pi^2 \bigl( 1 - \frac{z \overline{z'}}{w \overline{w'}} \bigr)^2 (1 - w \overline{w'})^2} = \frac{w \overline{w'}}{\pi^2 (w \overline{w'} - z \overline{z'})^2 (1 - w \overline{w'})^2} . $$ {#eq:berg-triangle}
On the diagonal with $z = 0$ this is $\frac{1}{\pi^2 \lvert w \rvert^2 (1 - \lvert w \rvert^2)^2}$.
:::

## Zeros

On the ball, the polydisc and the ellipsoid $E$ the kernel has no zeros. By @thm:berg-transform this property does not change under biholomorphic maps. So each simply connected region $D \ne \mathbb{C}$ in the plane has a kernel without zeros, since it is a copy of $\Delta$ (@thm:rmt-riemann-mapping).

The annulus is different. For $r = \frac{1}{10}$ and $w = -z$ the number $t = -\lvert z \rvert^2$ is negative, and the right side of @eq:berg-annulus is real. It is $0.050$ for $\lvert z \rvert^2 = 0.1$, and it tends to $-0.053$ for $\lvert z \rvert \to 1$. So $K_A(z, -z) = 0$ for some $z$, near $\lvert z \rvert = 0.568$. @exr:berg-annulus-zeros proves this for all $r \le \frac1{10}$. A zero of the kernel says that the functions $K_z$ and $K_{-z}$ are orthogonal in $A^2(A)$.

::: check chk:berg-examples
1. Compute $K_{B_2}$ at the pair of points $(\frac12, 0)$ and $(0, \frac12)$, and at the pair $(\frac12, 0)$ and $(\frac i2, 0)$.
2. Why is $z^{-1}$ not in $A^2(\Delta \setminus \{0\})$, although it is in $A^2(T)$ in the form $w^{-1}$ on the Hartogs triangle $T$?
3. On which of the domains $B_2$, $\Delta^2$, $E$, $T$ is $K_\Omega(z, z)$ bounded near some boundary point?
:::
