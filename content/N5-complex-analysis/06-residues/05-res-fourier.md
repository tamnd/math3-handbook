---
title: Fourier integrals
---

Integrals of the form $\int_{-\infty}^{\infty} f(x) e^{iax} \, dx$ with real $a$ are Fourier integrals. Their real and imaginary parts give the integrals with $\cos ax$ and $\sin ax$. For $a > 0$ and $z = x + iy$ in the upper half plane, $|e^{iaz}| = e^{-ay} \le 1$, so the factor helps on the half circle $S_R$. This section shows that a decay of $f$ like $\frac{1}{|z|}$ is then enough.

## Jordan's lemma

The proof rests on the inequality
$$ \sin \theta \ge \frac{2\theta}{\pi} , \qquad 0 \le \theta \le \frac{\pi}{2} . $$ {#eq:res-sine-chord}
The sine is concave on $[0, \frac{\pi}{2}]$, so its graph lies above the chord from $(0, 0)$ to $(\frac{\pi}{2}, 1)$, as @fig:res-jordan shows.

::: figure fig:res-jordan {fig=n5-res-jordan width=0.55}
The graph of $\sin \theta$ on $[0, \pi]$ and the chord $\frac{2\theta}{\pi}$ on $[0, \frac{\pi}{2}]$, with its mirror image on $[\frac{\pi}{2}, \pi]$. The gap is largest at $\theta = \arccos \frac{2}{\pi} \approx 0.881$, where it is about $0.211$.
:::

::: theorem thm:res-jordan-lemma (Jordan's lemma)
Let $a > 0$, and let $f$ be continuous on $S_R$ with $M(R) = \max_{S_R} |f|$. Then
$$ \Big| \int_{S_R} f(z) e^{iaz} \, dz \Big| \le \frac{\pi}{a} M(R) . $$ {#eq:res-jordan}
In particular, if $M(R) \to 0$ as $R \to \infty$, the integral tends to $0$.
:::

::: proof
On $S_R$, $z = R e^{i\theta}$, $|e^{iaz}| = e^{-aR \sin \theta}$ and $|dz| = R \, d\theta$. The integrand is symmetric about $\theta = \frac{\pi}{2}$. By @lem:cint-modulus-integral and @eq:res-sine-chord,
$$ \Big| \int_{S_R} f(z) e^{iaz} \, dz \Big| \le M(R) \, 2 \int_0^{\pi/2} e^{-aR \sin \theta} R \, d\theta \le 2 M(R) \int_0^{\pi/2} e^{-2aR\theta/\pi} R \, d\theta = \frac{\pi}{a} M(R) \big( 1 - e^{-aR} \big) . $$
The last factor is less than $1$.
:::

::: lean thm:res-jordan-lemma
:::

This is **Jordan's lemma**. The length estimate gives the bound $\pi R M(R)$, and Jordan's lemma removes the factor $R$. The reason is that $e^{iaz}$ is small on most of the arc, and close to $1$ in modulus only near its two ends.

::: example ex:res-cauchy-fourier (The integral of $\cos ax/(1 + x^2)$)
Let $a > 0$ and $f(z) = \frac{e^{iaz}}{1 + z^2}$. The only pole in the upper half plane is $i$, with the residue $\frac{e^{-a}}{2i}$. On $S_R$ the factor $\frac{1}{1 + z^2}$ is at most $\frac{1}{R^2 - 1}$, so the arc integral tends to $0$. Hence
$$ \int_{-\infty}^{\infty} \frac{e^{iax}}{1 + x^2} \, dx = 2\pi i \cdot \frac{e^{-a}}{2i} = \pi e^{-a} . $$
The real part gives $\int_{-\infty}^{\infty} \frac{\cos ax}{1 + x^2} \, dx = \pi e^{-a}$. The imaginary part is $0$, because the sine part is odd. The integral is even in $a$, so its value is $\pi e^{-|a|}$ for all real $a$.
:::

We do not integrate $\frac{\cos az}{1 + z^2}$ itself. In the upper half plane $\cos az = \frac12 (e^{iaz} + e^{-iaz})$, and the second term grows like $e^{ay}$. In probability, the result says that the Cauchy density $\frac{1}{\pi(1 + x^2)}$ has the characteristic function $e^{-|a|}$.

## Indented contours

The integrand $\frac{\sin x}{x}$ is continuous on $\mathbb{R}$ if we give it the value $1$ at $0$. The function $\frac{e^{iz}}{z}$, which we need for Jordan's lemma, has a pole at $0$ on the line. We go around the pole on a small half circle. The **indented contour** is the closed curve
$$ [-R, -\varepsilon] + (-T_\varepsilon) + [\varepsilon, R] + S_R , $$
where $T_\varepsilon$ is the upper half of $C(0, \varepsilon)$ from $\varepsilon$ to $-\varepsilon$, so that $-T_\varepsilon$ runs clockwise from $-\varepsilon$ to $\varepsilon$. @fig:res-indented shows it. The pole lies outside the region that the curve bounds.

::: figure fig:res-indented {fig=n5-res-indented width=0.6}
The indented contour for $\frac{e^{iz}}{z}$ with $\varepsilon = 0.3$ and $R = 2$: the segment $[-R, -\varepsilon]$, the small half circle above $0$ run clockwise, the segment $[\varepsilon, R]$ and the large half circle $S_R$. The pole $0$ lies outside the closed curve, which bounds a half annulus.
:::

::: lemma lem:res-small-arc (A half circle around a simple pole)
Let $f$ have a simple pole at $c$ with the residue $b$, and let $T_\varepsilon(t) = c + \varepsilon e^{it}$, $0 \le t \le \pi$. Then $\int_{T_\varepsilon} f(z) \, dz \to \pi i b$ as $\varepsilon \to 0$.
:::

::: proof
Near $c$, $f(z) = \frac{b}{z - c} + g(z)$ with $g$ holomorphic, so $|g| \le K$ on a small disc about $c$. The first term gives $\int_0^\pi \frac{b}{\varepsilon e^{it}} \, i \varepsilon e^{it} \, dt = \pi i b$. The second gives at most $\pi \varepsilon K$, by the length estimate.
:::

::: lean lem:res-small-arc
:::

A half circle collects half of the residue. @exr:res-small-arc treats arcs of other angles.

::: proposition prop:res-dirichlet-integral (The Dirichlet integral) {lean="none: the Dirichlet integral is not in Mathlib; the proof with an indented contour is long"}
$$ \int_0^\infty \frac{\sin x}{x} \, dx = \lim_{R \to \infty} \int_0^R \frac{\sin x}{x} \, dx = \frac{\pi}{2} . $$
:::

::: proof
The function $\frac{e^{iz}}{z}$ is holomorphic on $U = \mathbb{C} \setminus \{0\}$. The indented contour lies in the closed upper half plane and avoids $0$, so the ray from $0$ down the negative imaginary axis does not meet it. Hence $0$ lies in the unbounded component of the complement, and the index about $0$ is $0$ (@thm:cint-index-integer). By @thm:cint-general,
$$ \int_{-R}^{-\varepsilon} \frac{e^{ix}}{x} \, dx - \int_{T_\varepsilon} \frac{e^{iz}}{z} \, dz + \int_\varepsilon^R \frac{e^{ix}}{x} \, dx + \int_{S_R} \frac{e^{iz}}{z} \, dz = 0 . $$
The change $x \mapsto -x$ turns the first integral into $-\int_\varepsilon^R \frac{e^{-ix}}{x} \, dx$. So the first and third integrals together are $\int_\varepsilon^R \frac{e^{ix} - e^{-ix}}{x} \, dx = 2i \int_\varepsilon^R \frac{\sin x}{x} \, dx$. By @lem:res-small-arc the second term tends to $-\pi i$ as $\varepsilon \to 0$. By Jordan's lemma with $M(R) = \frac1R$, the fourth term tends to $0$ as $R \to \infty$. So $2i \int_0^\infty \frac{\sin x}{x} \, dx - \pi i = 0$.
:::

The integral converges, but not absolutely, since $\int_0^\infty \frac{|\sin x|}{x} \, dx$ diverges. Here the residue theorem gives both the convergence and the value.

## A rectangle and the Gaussian

Cauchy's theorem by itself moves a line of integration. The Gaussian $e^{-x^2}$ has the integral $\sqrt\pi$ over $\mathbb{R}$ by N1 (@thm:gaussian-integral), and a rectangle shifts this integral to a parallel line.

::: proposition prop:res-gaussian-fourier (The Fourier transform of the Gaussian)
For each real $\xi$,
$$ \int_{-\infty}^{\infty} e^{-x^2} e^{-i\xi x} \, dx = \sqrt\pi \, e^{-\xi^2/4} . $$ {#eq:res-gaussian-fourier}
:::

::: proof
Let $b = \frac{\xi}{2}$, and integrate the entire function $e^{-z^2}$ around the rectangle with the vertices $-R$, $R$, $R + ib$ and $-R + ib$ of @fig:res-rectangle. By Cauchy's theorem (@thm:cint-cauchy-disc) the integral is $0$. On the side at the height $b$, $z = x + ib$ and
$$ e^{-z^2} = e^{-x^2 + b^2 - 2ibx} = e^{b^2} e^{-x^2} e^{-i\xi x} . $$
On the vertical sides $z = \pm R + it$ with $t$ between $0$ and $b$, and $|e^{-z^2}| = e^{-R^2 + t^2} \le e^{-R^2 + b^2}$. The sides have the length $|b|$, so their integrals tend to $0$. That side runs from right to left, and so
$$ \int_{-R}^{R} e^{-x^2} \, dx - e^{b^2} \int_{-R}^{R} e^{-x^2} e^{-i\xi x} \, dx \to 0 . $$
The first integral tends to $\sqrt\pi$, and $e^{-b^2} = e^{-\xi^2/4}$.
:::

::: lean prop:res-gaussian-fourier
:::

::: figure fig:res-rectangle {fig=n5-res-rectangle width=0.6}
The rectangle with the vertices $\pm R$ and $\pm R + ib$, here with $R = 3$ and $b = 0.8$, run counterclockwise. On the vertical sides $|e^{-z^2}| \le e^{-R^2 + b^2} \approx 2.3 \cdot 10^{-4}$. The integral along the top side is $e^{b^2} \approx 1.896$ times the Fourier integral of the Gaussian at $\xi = 2b = 1.6$.
:::

So the Gaussian is mapped to a Gaussian by the Fourier transform, a fact that N8 uses at its start. The real part of @eq:res-gaussian-fourier is $\int_{-\infty}^{\infty} e^{-x^2} \cos \xi x \, dx = \sqrt\pi \, e^{-\xi^2/4}$.

::: check chk:res-fourier
1. Bound $\big| \int_{S_R} \frac{e^{2iz}}{z + i} \, dz \big|$ for $R > 1$ with Jordan's lemma.
2. Why does the proof of @prop:res-dirichlet-integral use $\frac{e^{iz}}{z}$ and not $\frac{\sin z}{z}$?
3. Compute $\int_{-\infty}^{\infty} e^{-x^2} \cos 2x \, dx$.
:::
