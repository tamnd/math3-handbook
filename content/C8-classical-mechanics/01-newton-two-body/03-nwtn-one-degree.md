---
title: One degree of freedom
---

A point on a line with a force that depends only on its place is the simplest conservative system. N4, Chapter 11, drew its phase portrait. Here we add the mass, compute the period of the pendulum, and see that its period grows with the amplitude [@arnold1989, §4]. This one problem returns in each later section, since a central field reduces to it.

## The equation and its portrait

Let $U$ be a function of class $C^2$ on an open interval $I$, and let a point of mass $m > 0$ move on $I$ by Newton's equation
$$ m x'' = -U'(x) . $$ {#eq:nwtn-one-degree}
Divide by $m$. This is the [[conservative-system|conservative system]] of @def:phpl-conservative with the potential $V = U/m$. So everything of N4, Chapter 11, holds. The total energy $E = \frac12 m x'^2 + U(x)$ is constant (@thm:phpl-energy, and @thm:nwtn-energy with $N = 1$). The orbits in the plane of $(x, x')$ are the level curves of $E$. The motion takes place where $U(x) \le E$, and it turns back at the points where $U(x) = E$.

::: proposition prop:nwtn-period (The period of a closed orbit)
Let $a < b$ be points of $I$ with $U(a) = U(b) = E$, $U(x) < E$ for $a < x < b$ and $U'(a) < 0 < U'(b)$. Then the motion of @eq:nwtn-one-degree with the energy $E$ between $a$ and $b$ is periodic, with the period
$$ T = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$ {#eq:nwtn-period}
:::

::: proof
With $V = U/m$ and $e = E/m$ the hypotheses of @prop:phpl-period hold, since $V(a) = V(b) = e$, $V < e$ between them and $V'(a) < 0 < V'(b)$. So the motion is periodic with the period
$$ T = 2 \int_a^b \frac{dx}{\sqrt{2(e - V(x))}} = 2 \int_a^b \frac{\sqrt{m} \, dx}{\sqrt{2(E - U(x))}} = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$
:::

The integral is improper at both ends, and it converges because $U' \ne 0$ there. Where $U'(b) = 0$ the integral diverges: a motion that tends to a maximum of $U$ needs infinite time to get there.

## The pendulum

A pendulum of length $\ell$ in the gravity $g$ has the angle $q$ from the lowest position and the equation $q'' = -(g/\ell) \sin q$. A change of the unit of time makes $g/\ell = 1$, so we study
$$ q'' = -\sin q , \qquad U(q) = -\cos q , \qquad H(q, p) = \frac12 p^2 - \cos q , $$ {#eq:nwtn-pendulum}
with $m = 1$ and $p = q'$. @fig:nwtn-pendulum-phase shows the level curves of $H$. The level $H = -\cos A$ with $0 < A < \pi$ is a closed curve, the swing with the amplitude $A$. The level $H = 1$ passes through the unstable equilibria at $\pm\pi$, the upright pendulum. It is the separatrix. Above it, where $H > 1$, the pendulum turns over and over.

::: figure fig:nwtn-pendulum-phase {fig=c8-nwtn-pendulum-phase width=1.0}
The phase portrait of the pendulum $q'' = -\sin q$ for $-4 \le q \le 4$. The swings with the amplitudes $0.8$, $1.6$ and $2.4$ are closed curves around the origin. The separatrix $H = 1$ (accent) joins the saddles at $\pm\pi$. The rotations with $H = 1.5$ and $H = 2.4$ run above and below it. The program follows each drawn orbit by the Runge-Kutta method for the time 12, and $H$ stays constant to $10^{-8}$.
:::

The linear equation $q'' = -q$ has the period $2\pi = 6.283185$ for every amplitude. The pendulum is slower, and its period has a closed form. Let
$$ K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad 0 \le k < 1 , $$ {#eq:nwtn-k}
be the complete elliptic integral of the first kind.

::: proposition prop:nwtn-pendulum-period (The period of the pendulum)
The swing of @eq:nwtn-pendulum with the amplitude $0 < A < \pi$ has the period
$$ T(A) = 4 K\bigl(\sin(A/2)\bigr) . $$
In particular $T(0.1) = 6.287115$, $T(1) = 6.699976$ and $T(\pi/2) = 7.416299$.
:::

::: proof
The swing has the energy $E = -\cos A$ and turns at $\pm A$. Here $U'(\pm A) = \pm\sin A \ne 0$, so @prop:nwtn-period applies with $m = 1$. Since $U$ is even, the halves of the integral over $[-A, 0]$ and $[0, A]$ agree:
$$ T(A) = 2\sqrt{2} \int_0^A \frac{dq}{\sqrt{\cos q - \cos A}} . $$
Let $k = \sin(A/2)$. The formula $\cos q = 1 - 2\sin^2(q/2)$ gives $\cos q - \cos A = 2(k^2 - \sin^2(q/2))$. Substitute $\sin(q/2) = k \sin\varphi$, with $\varphi$ from $0$ to $\pi/2$ as $q$ goes from $0$ to $A$. Then $\cos q - \cos A = 2k^2 \cos^2\varphi$, and $\frac12 \cos(q/2) \, dq = k \cos\varphi \, d\varphi$, with $\cos(q/2) = \sqrt{1 - k^2 \sin^2 \varphi}$. So
$$ \frac{dq}{\sqrt{\cos q - \cos A}} = \frac{2k\cos\varphi \, d\varphi}{\sqrt{1 - k^2\sin^2\varphi} \ \sqrt{2} \, k\cos\varphi} = \frac{\sqrt{2} \, d\varphi}{\sqrt{1 - k^2\sin^2\varphi}} , $$
and $T(A) = 2\sqrt2 \cdot \sqrt2 \, K(k) = 4K(k)$. The numbers come from the next example.
:::

This is the formula @eq:phpl-pendulum-period of N4. To compute $K$, use the theorem of Gauss, @thm:ell-agm-period, with $a = 1$ and $b = \cos(A/2)$. Then $a^2 \cos^2\varphi + b^2 \sin^2\varphi = 1 - k^2 \sin^2\varphi$, so
$$ K\bigl(\sin(A/2)\bigr) = \frac{\pi}{2 M\bigl(1, \cos(A/2)\bigr)} , $$
where $M$ is the arithmetic-geometric mean. The means converge fast: for each amplitude up to $3$, five steps give the full double precision. The function `PendulumPeriod` of the Go package `kepler` computes $T$ in this way.

::: example ex:nwtn-pendulum-periods (Three amplitudes)
For $A = 0.1$, $k = \sin 0.05 = 0.049979$ and $K = 1.571779$, so $T = 6.287115$. This is only $0.06$ per cent above $2\pi$. For $A = 1$, $K = 1.674994$ and $T = 6.699976$, which is $6.6$ per cent above $2\pi$. For $A = \pi/2$, a swing to the horizontal, $k = \sin(\pi/4) = 1/\sqrt2$, $K = 1.854075$ and $T = 7.416299$. This is $18$ per cent above $2\pi$. @fig:nwtn-period shows $T(A)$ for $0 < A \le 3$. At $A = 3$ the period is $16.155539$, and it tends to infinity as $A \to \pi$.
:::

::: figure fig:nwtn-period {fig=c8-nwtn-period width=0.85}
The period $T(A) = 4K(\sin(A/2))$ of the pendulum against its amplitude $A$. It starts at the period $2\pi$ (dashed) of the linear equation and grows without bound as $A \to \pi$. The dots mark $A = 0.1$, $1$ and $\pi/2$. The program computes $T$ by the arithmetic-geometric mean and checks it by a quadrature and by the Runge-Kutta method.
:::

For small $A$ the integrand of @eq:nwtn-k is close to $1 + \frac12 k^2 \sin^2\varphi$, so $K \approx \frac{\pi}{2}(1 + \frac14 k^2)$ and $T(A) \approx 2\pi(1 + A^2/16)$. At $A = 0.1$ this gives $6.287112$, three units off in the sixth decimal. @exr:nwtn-pendulum-elliptic proves that $T(A) > 2\pi$ for every amplitude.

::: pitfall pit:nwtn-small-angle (The small-angle law has limits)
The law $T = 2\pi$ is the period of $q'' = -q$, not of the pendulum. It is good to $0.1$ per cent only for amplitudes below about $0.126$, where $A^2/16 < 0.001$. A clock maker who lets the amplitude change from $0.1$ to $0.2$ changes the period by $0.19$ per cent, about $2.7$ minutes a day.
:::

::: check chk:nwtn-one-degree
1. A point of mass 2 moves in the potential $U(x) = x^2$. Write @eq:nwtn-period for its period and compute it.
2. A unit mass moves in $U(x) = x^4/4$ with the energy $E = 1/4$. Where does it turn back? Show that its period is $4\sqrt2 \int_0^1 dx/\sqrt{1 - x^4}$.
3. What is the period of the pendulum on the separatrix $H = 1$? What happens to $K(k)$ as $k \to 1$?
:::
