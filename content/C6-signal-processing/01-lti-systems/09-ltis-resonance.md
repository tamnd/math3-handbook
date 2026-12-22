---
title: Differential equations and resonance
---

No later chapter needs this link to N4, the volume on differential equations.

## Resonance seen as a gain {#sec:ltis-link-n4 link=N4}

N4 solves an equation such as @eq:ltis-rc with the Laplace transform $V(s) = \int_0^\infty v(t)\, e^{-st}\, dt$ (@def:lsys-laplace). The transform turns a derivative into a multiplication, $\mathcal{L}[v'](s) = sV(s) - v(0)$ (@thm:lsys-laplace-derivative). So the equation of the circuit from the time $0$ becomes $V(s) = \frac{U(s) + RC\, v(0)}{1 + RC\, s}$. The factor $H(s) = \frac{1}{1 + RC\, s}$ is the transfer function of @eq:lsys-transfer. On the imaginary axis, at $s = 2\pi i \xi$, it is the frequency response @eq:ltis-rc-frequency.

With a coil in series, the equation gets a second derivative and the form $y'' + c\, y' + \omega_0^2\, y = \omega_0^2\, u$, that of a mass on a spring with friction $c$. For $u = \cos \omega t$ the gain is $\omega_0^2$ times the amplitude in @prop:lsys-resonance. For $\omega_0 = 1$ and $c = 0.25$ it has a peak of $4.03$ near $\omega = \omega_0$: a tone there comes out four times as large as it went in. So the resonance of N4 is a sharp peak of a frequency response.

The circuit with one capacitor has no peak. A recursion with two old outputs can have one, and Chapter 5 places it at a chosen frequency.
