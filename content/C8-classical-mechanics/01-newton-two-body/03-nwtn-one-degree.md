---
title: One degree of freedom
---

A point on a line with a force that depends only on its place is the simplest conservative system. N4, Chapter 11, drew its phase portrait. Here we add the mass and compute the period of the pendulum [@arnold1989, §4]. A central field reduces to this problem in @sec:nwtn-central.

## The period

Let $U$ be of class $C^2$ on an open interval, and let a point of mass $m > 0$ move by
$$ m x'' = -U'(x) . $$ {#eq:nwtn-one-degree}
This is the [[conservative-system|conservative system]] of @def:phpl-conservative with the potential $V = U/m$. So the energy $E = \frac12 m x'^2 + U(x)$ is constant, and the motion stays where $U(x) \le E$.

::: proposition prop:nwtn-period (The period of a closed orbit)
Let $a < b$ with $U(a) = U(b) = E$, $U(x) < E$ for $a < x < b$ and $U'(a) < 0 < U'(b)$. Then the motion of @eq:nwtn-one-degree with the energy $E$ between $a$ and $b$ is periodic, with the period
$$ T = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$ {#eq:nwtn-period}
:::

::: proof
With $V = U/m$ and $e = E/m$ the hypotheses of @prop:phpl-period hold. So the motion is periodic with the period
$$ T = 2 \int_a^b \frac{dx}{\sqrt{2(e - V(x))}} = 2 \int_a^b \frac{\sqrt{m} \, dx}{\sqrt{2(E - U(x))}} = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$
:::

::: lean prop:nwtn-period
:::

## The pendulum

A pendulum of length $\ell$ in the gravity $g$ has the angle $q$ from the lowest position and $q'' = -(g/\ell) \sin q$. A change of the unit of time makes $g/\ell = 1$:
$$ q'' = -\sin q , \qquad H(q, p) = \frac12 p^2 - \cos q , \qquad p = q' . $$ {#eq:nwtn-pendulum}
@fig:nwtn-pendulum-phase shows the level curves of $H$. The level $H = -\cos A$ with $0 < A < \pi$ is the swing with the amplitude $A$. The level $H = 1$ is the separatrix through the upright positions $\pm\pi$. Above it the pendulum turns over and over.

::: figure fig:nwtn-pendulum-phase {fig=c8-nwtn-pendulum-phase width=1.0}
The phase portrait of the pendulum. The swings with the amplitudes $0.8$, $1.6$ and $2.4$ circle the origin. The separatrix $H = 1$ (accent) joins the saddles at $\pm\pi$, and the rotations with $H = 1.5$ and $2.4$ run above and below it. Along a Runge-Kutta run of each orbit, $H$ stays constant to $10^{-8}$.
:::

The linear equation $q'' = -q$ has the period $2\pi = 6.283185$ for every amplitude. The pendulum is slower. Let
$$ K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad 0 \le k < 1 , $$ {#eq:nwtn-k}
the complete elliptic integral of the first kind.

::: proposition prop:nwtn-pendulum-period (The period of the pendulum)
The swing of @eq:nwtn-pendulum with the amplitude $0 < A < \pi$ has the period $T(A) = 4 K(\sin(A/2))$. In particular $T(0.1) = 6.287115$, $T(1) = 6.699976$ and $T(\pi/2) = 7.416299$.
:::

::: proof
The swing has $E = -\cos A$, turns at $\pm A$, and $U'(\pm A) = \pm\sin A \ne 0$. By @prop:nwtn-period with $m = 1$ and the symmetry of $U$,
$$ T(A) = 2\sqrt{2} \int_0^A \frac{dq}{\sqrt{\cos q - \cos A}} . $$
Let $k = \sin(A/2)$. Then $\cos q - \cos A = 2(k^2 - \sin^2(q/2))$. Substitute $\sin(q/2) = k \sin\varphi$ with $0 \le \varphi \le \pi/2$. Then $\cos q - \cos A = 2k^2 \cos^2\varphi$ and $\frac12 \cos(q/2) \, dq = k \cos\varphi \, d\varphi$, with $\cos(q/2) = \sqrt{1 - k^2 \sin^2 \varphi}$. So the integrand becomes $\sqrt2 \, d\varphi / \sqrt{1 - k^2\sin^2\varphi}$, and $T(A) = 4K(k)$. The numbers come from the next paragraph.
:::

::: lean prop:nwtn-pendulum-period
:::

This is @eq:phpl-pendulum-period of N4. The numbers come from the trapezoid rule for @eq:nwtn-k with $400$ equal steps, and $200$ steps give the same printed digits. A faster method uses the arithmetic-geometric mean $M$: $K(\sin(A/2)) = \pi / (2 M(1, \cos(A/2)))$. This is a theorem of Gauss, and a test of the Go package compares both methods. For each amplitude up to $3$, five steps of the means give full double precision. The Go function `PendulumPeriod` computes $T$ in this way.

::: example ex:nwtn-pendulum-periods (Three amplitudes)
For $A = 0.1$, $K = 1.571779$ and $T = 6.287115$, only $0.06$ percent above $2\pi$. For $A = 1$, $K = 1.674994$ and $T = 6.699976$, $6.6$ percent above. For $A = \pi/2$, $k = 1/\sqrt2$, $K = 1.854075$ and $T = 7.416299$, $18$ percent above. @fig:nwtn-period shows $T(A)$. At $A = 3$ it is $16.155539$, and $T \to \infty$ as $A \to \pi$.
:::

::: figure fig:nwtn-period {fig=c8-nwtn-period width=0.85}
The period $T(A) = 4K(\sin(A/2))$ of the pendulum against the amplitude. It starts at $2\pi$ (dashed) and grows without bound as $A \to \pi$. The dots mark $A = 0.1$, $1$ and $\pi/2$. The program checks $T$ by a quadrature and by the Runge-Kutta method.
:::

::: pitfall pit:nwtn-small-angle (The small-angle law has limits)
The law $T = 2\pi$ belongs to $q'' = -q$, not to the pendulum. For small $A$, $T(A) \approx 2\pi(1 + A^2/16)$, which gives $6.287112$ at $A = 0.1$. A clock whose amplitude grows from $0.1$ to $0.2$ loses about $0.19$ percent, or $2.7$ minutes a day.
:::

::: check chk:nwtn-one-degree
1. A point of mass 2 moves in $U(x) = x^2$. Compute its period by @eq:nwtn-period.
2. A unit mass moves in $U(x) = x^4/4$ with $E = 1/4$. Where does it turn back? Write its period as an integral over $[0, 1]$.
3. What happens to $K(k)$ as $k \to 1$? What does this say about the motion on the separatrix?
:::
