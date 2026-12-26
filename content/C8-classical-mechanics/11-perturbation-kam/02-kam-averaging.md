---
title: Averaging
---

A slow variable feels a fast oscillation only through its mean. This section makes the sentence precise, gives an error bound, and explains with it why a shaken pendulum can stand on its head.

## The theorem

Consider the equation $x' = \varepsilon f(x, t)$, where $f$ has the period $2\pi$ in $t$. In one period $x$ moves by about $\varepsilon$. So $f$ sees almost the same $x$ during a whole period, and we may expect that only the mean counts:
$$ \bar f(x) = \frac1{2\pi}\int_0^{2\pi}f(x, t)\,dt . $$ {#eq:kam-mean}

::: theorem thm:kam-averaging (Averaging)
Let $D \subseteq \mathbb{R}^m$ be open, and let $f \colon D \times \mathbb{R} \to \mathbb{R}^m$ be of class $C^1$ and of period $2\pi$ in $t$, with $\lvert f\rvert \le B$ and $\lVert\partial f/\partial x\rVert \le L$ for constants $B, L > 0$. Let $Y$ solve $Y' = \bar f(Y)$, $Y(0) = x_0$ on $[0, T]$, and let $D$ contain the closed balls of radius $\rho > 0$ about all points $Y(\tau)$. Put
$$ C = 2\pi B(1 + LT)e^{LT} . $$ {#eq:kam-averaging-constant}
Then for $0 < \varepsilon < \rho/C$ the solution of $x' = \varepsilon f(x, t)$, $x(0) = x_0$ exists on $[0, T/\varepsilon]$, and
$$ \lvert x(t) - Y(\varepsilon t)\rvert \le C\varepsilon \qquad \text{for } 0 \le t \le \frac T\varepsilon . $$ {#eq:kam-averaging-bound}
:::

::: lean thm:kam-averaging
:::

You prove this in @exr:kam-averaging. The main point is short. Let $y(t) = Y(\varepsilon t)$ and $g = f - \bar f$. The integral $G(x, t) = \int_0^tg(x, s)\,ds$ is periodic in $t$, because $g$ has the mean $0$. So it stays bounded, although the time is long. The point $y(s)$ moves with a speed of at most $\varepsilon B$, and this adds a second bounded term. Hence $\varepsilon\int_0^tg(y(s), s)\,ds$ has the size $\varepsilon$, and Gronwall's inequality does the rest. One must also show that $x$ does not leave $D$ before the time $T/\varepsilon$.

The theorem controls times of order $1/\varepsilon$, and no longer times. The constant grows with $T$ like $Te^{LT}$.

::: example ex:kam-averaging (A decay with ripples)
Let $x' = -\varepsilon x(1 + 2\cos t)$ and $x(0) = 1$. The averaged equation is $Y' = -Y$. Both have formulas:
$$ x(t) = e^{-\varepsilon(t + 2\sin t)} , \qquad Y(\varepsilon t) = e^{-\varepsilon t} . $$ {#eq:kam-ripples}
The difference is at most $e^{2\varepsilon} - 1$, and this is less than $3\varepsilon$ for $0 < \varepsilon \le 0.1$. Here the bound holds for all $t \ge 0$, but this is luck: both solutions go to $0$. @fig:kam-averaging shows the two curves and the difference divided by $\varepsilon$.
:::

::: figure fig:kam-averaging {fig=c8-kam-averaging width=0.95}
The equation $x' = -\varepsilon x(1 + 2\cos t)$. (a) The solution (accent) and its average $e^{-\varepsilon t}$ (dashed) for $\varepsilon = 0.1$, up to the time $30$. (b) The difference divided by $\varepsilon$, against $\varepsilon t$, for $\varepsilon = 0.1$ and $\varepsilon = 0.02$ (light). Both curves stay between $-3$ and $3$. The program checks this.
:::

::: example ex:kam-van-der-pol (The limit cycle of van der Pol)
Let $x'' + x = \varepsilon(1 - x^2)x'$. For $\varepsilon = 0$ the solutions are $x = r\cos(t + \theta)$, $x' = -r\sin(t + \theta)$ with constant $r$ and $\theta$. For $\varepsilon > 0$ we use the same formulas with variable $r$ and $\theta$. From $r^2 = x^2 + x'^2$ we get $rr' = \varepsilon(1 - x^2)x'^2$, so with $\beta = t + \theta$
$$ r' = \varepsilon r\sin^2\beta\,(1 - r^2\cos^2\beta) , \qquad \theta' = \varepsilon\sin\beta\cos\beta\,(1 - r^2\cos^2\beta) . $$ {#eq:kam-van-der-pol}
The means over $t$ are $\frac r2\bigl( 1 - \frac{r^2}4 \bigr)$ and $0$. The averaged radius solves $R' = \frac R2\bigl( 1 - \frac{R^2}4 \bigr)$, so
$$ R(\tau)^2 = \frac4{1 + (4/R(0)^2 - 1)e^{-\tau}} . $$ {#eq:kam-van-der-pol-radius}
Each solution with $R(0) > 0$ tends to $R = 2$. So up to the time $T/\varepsilon$ the oscillator stays within $C\varepsilon$ of a motion whose amplitude goes to $2$, whatever the start was. @thm:kam-averaging applies with a region $D$ where $r$ is bounded and bounded away from $0$.
:::

## Several fast angles

In @eq:kam-equations the fast variables are the angles, and there are $n$ of them. One replaces the mean over the time by the mean over the torus.

::: definition def:kam-averaging-principle (Averaging principle)
Consider $\varphi' = \nu(I) + \varepsilon f(\varphi, I)$, $I' = \varepsilon g(\varphi, I)$ on $T^n \times D$. The **averaging principle** is the rule to replace the second equation, up to times of order $1/\varepsilon$, by
$$ J' = \varepsilon\,\bar g(J) , \qquad \bar g(J) = \frac1{(2\pi)^n}\int_{[0, 2\pi]^n}g(\varphi, J)\,d\varphi_1 \cdots d\varphi_n . $$ {#eq:kam-torus-mean}
:::

::: lean def:kam-averaging-principle
:::

This is a principle and not a theorem. For a nonresonant $\nu$, @prop:larn-weyl makes it plausible: time averages are averages over the torus. For $n = 1$ and $\nu(I) \ge \nu_0 > 0$ it is a theorem. One can take the angle as the new time, and then @thm:kam-averaging applies up to terms of the size $\varepsilon^2$ in $dI/d\varphi$. For $n \ge 2$ it can be false.

::: example ex:kam-averaging-fails (A resonance)
Let $n = 2$, $\nu = (1, 1)$, and let $I' = \varepsilon(1 + \cos(\varphi_1 - \varphi_2))$ for one slow variable. The mean over the torus is $1$, so the principle gives $J' = \varepsilon$. But $\varphi_1 - \varphi_2$ is constant. If it is $0$, then $I' = 2\varepsilon$, and if it is $\pi$, then $I' = 0$. At the time $1/\varepsilon$ the error has the size $1$.
:::

For a Hamiltonian system $g = -\partial H_1/\partial\varphi$. Its mean over the torus is $0$, since $H_1$ is periodic in each angle. So the principle says that the actions do not change by a finite amount up to the time $1/\varepsilon$. The bound @eq:kam-trivial is then far too large. The exceptions are the resonances, and we come back to them in @sec:kam-resonances.

## The shaken pendulum

In Chapter 4 we saw that a pendulum can stand upright if its pivot moves up and down fast enough. That proof was for small angles, and it was a computation of a trace. Averaging gives the reason, and it holds for all angles.

Let $\phi$ be the angle from the upright position, and let the pivot have the height $d\cos\Omega t$. By @eq:sosc-pivot
$$ \phi'' = \frac{g - d\,\Omega^2\cos\Omega t}\ell\sin\phi . $$ {#eq:kam-kapitza}
We keep the greatest speed $a = d\,\Omega$ of the pivot fixed and let $\Omega$ grow. Then the amplitude $d = a/\Omega$ is small. The term with $\Omega^2$ is not small, but it is a derivative. So we use
$$ w = \phi' + \frac a\ell\sin\Omega t\sin\phi $$ {#eq:kam-kapitza-w}
in place of $\phi'$. In the time $s = \Omega t$ the large term disappears:
$$ \frac{d\phi}{ds} = \frac1\Omega\Bigl( w - \frac a\ell\sin s\sin\phi \Bigr) , \qquad \frac{dw}{ds} = \frac1\Omega\Bigl( \frac g\ell\sin\phi + \frac a\ell\sin s\cos\phi\,\bigl( w - \frac a\ell\sin s\sin\phi \bigr) \Bigr) . $$ {#eq:kam-kapitza-system}
This has the form of @thm:kam-averaging with $\varepsilon = 1/\Omega$.

::: proposition prop:kam-kapitza (The averaged potential)
Fix $g, \ell, a > 0$, $T > 0$ and the values $\phi(0)$ and $\phi'(0)$. Let $\psi$ solve
$$ \psi'' = -V'(\psi) , \qquad V(\psi) = \frac g\ell\cos\psi + \frac{a^2}{4\ell^2}\sin^2\psi , $$ {#eq:kam-kapitza-potential}
with $\psi(0) = \phi(0)$ and $\psi'(0) = \phi'(0)$.

1. There are $C$ and $\Omega_0$ such that $\lvert\phi(t) - \psi(t)\rvert \le C/\Omega$ for $0 \le t \le T$ and $\Omega \ge \Omega_0$.
2. If $d^2\Omega^2 > 2g\ell$, then $V$ has a strict local minimum at $\psi = 0$, and the nearest maxima are at $\cos\psi = 2g\ell/(d^2\Omega^2)$.
3. If $d^2\Omega^2 \le 2g\ell$, then $V$ has a strict local maximum at $\psi = 0$.
:::

::: lean prop:kam-kapitza
:::

You prove this in @exr:kam-kapitza. The condition is the one of @prop:sosc-kapitza. The new term has a meaning. The fast part of $\phi'$ is $-\frac a\ell\sin\Omega t\sin\phi$, and the mean of half its square is $\frac{a^2}{4\ell^2}\sin^2\phi$. So the averaged potential is the potential energy plus the mean kinetic energy of the fast motion, both divided by $m\ell^2$. This energy is $0$ at $\phi = 0$ and large for a horizontal pendulum. It pushes the pendulum toward the vertical line.

@fig:kam-kapitza shows the potential on both sides of the threshold $a^2 = 2g\ell$.

::: figure fig:kam-kapitza {fig=c8-kam-kapitza width=0.95}
The averaged pendulum for $g/\ell = \ell = 1$. (a) The potential $V$. For $a = 1$ (light) the upright position $\psi = 0$ is a maximum, and for $a = 2$ it is a minimum between maxima at $\pm60^\circ$. (b) The angle $\phi$ for $a = 2$, $\Omega = 20$ and $\phi(0) = 0.5$ (accent), and its average $\psi$ (dashed).
:::

::: example ex:kam-kapitza (A pendulum on its head)
Let $g/\ell = \ell = 1$ and $a = 2$. Then $V = \cos\psi + \sin^2\psi$. The maxima are at $\cos\psi = \frac12$, so at $\pm60^\circ$, with $V = 1.25$ against $V(0) = 1$. Let the pendulum start at rest with $\phi(0) = 0.5$. The largest difference between $\phi$ and $\psi$ for $0 \le t \le 10$ is, by a run with the Runge-Kutta method:

| $\Omega$ | 20 | 40 | 80 | 160 |
| --- | --- | --- | --- | --- |
| $d$ | 0.1 | 0.05 | 0.025 | 0.0125 |
| $\max\lvert\phi - \psi\rvert$ | 0.124 | 0.064 | 0.033 | 0.016 |

It halves when $\Omega$ doubles, as claim 1 says. @fig:kam-kapitza shows the first of these runs.
:::

The proposition is a statement for a fixed time $T$. It does not say that the upright position is stable for all time. A stability proof for all time needs invariant curves, such as those of @thm:kam-twist.

::: check chk:kam-averaging
1. Average $x' = \varepsilon x^2\cos^2t$ and solve the averaged equation for $x(0) = 1$. For which $T$ can you use @thm:kam-averaging?
2. Where does the proof use that $f$ has a period? Consider $x' = \varepsilon f(t)$ with a bounded $f$ that has no mean value.
3. A rod of length $\ell = 0.2$ m has a pivot with $d\,\Omega = 3$ m/s. How far may it lean from the vertical and still feel an averaged force toward it? Take $g = 9.81$ m/s$^2$.
:::
