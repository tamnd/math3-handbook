---
title: Circuits
---

The smoothers of Section 1.1 are programs. A resistor and a capacitor do the same work on a voltage.

## A resistor and a capacitor

A capacitor with the capacitance $C$ and the voltage $v$ holds the charge $Cv$, so the current $Cv'$ flows into it. A resistor $R$ carries the current $(u - v)/R$ when the voltages at its ends are $u$ and $v$. In the circuit of @fig:ltis-rc both currents are the same, so the voltage $v(t)$ on the capacitor satisfies
$$ RC\, v'(t) + v(t) = u(t) . $$ {#eq:ltis-rc}
The product $RC$ is a time.

In continuous time a signal is a function $f(t)$, and the convolution is the integral $\int h(s)\, u(t - s)\, ds$ of @def:fub-convolution, here with $h$ integrable and $u$ bounded.

::: figure fig:ltis-rc {fig=c6-ltis-rc width=1}
(a) The circuit with a resistor and a capacitor. (b) Its answer to a step of the input from $0$ to $1$ at the time $0$, with $RC = 1$ ms, and the values of the recursion @eq:ltis-rc-recursion at $8000$ samples a second. The dots lie on the curve.
:::

::: proposition prop:ltis-rc (The circuit as a filter) {lean="none: Mathlib has no existence and uniqueness of bounded solutions of a linear differential equation with a piecewise continuous input, given by an integral against an exponential kernel"}
Let $u$ be bounded and piecewise continuous on $\mathbb{R}$. Among the bounded continuous functions $v$ there is exactly one that satisfies @eq:ltis-rc at every point where $u$ is continuous, namely
$$ v(t) = \int_0^\infty h(s)\, u(t-s)\, ds, \qquad h(t) = \frac{1}{RC}\, e^{-t/RC} \ \text{ for } t > 0, \quad h(t) = 0 \ \text{ for } t < 0 . $$ {#eq:ltis-rc-response}
The tone $u(t) = e^{2\pi i \xi t}$ gives $v = \hat h(\xi)\, u$ with
$$ \hat h(\xi) = \frac{1}{1 + 2\pi i RC\, \xi} . $$ {#eq:ltis-rc-frequency}
:::

::: proof
Multiply @eq:ltis-rc by $\frac{1}{RC} e^{t/RC}$. The left side becomes the derivative of $e^{t/RC} v(t)$, so for $t_0 < t$
$$ e^{t/RC}\, v(t) - e^{t_0/RC}\, v(t_0) = \frac{1}{RC} \int_{t_0}^t e^{r/RC}\, u(r)\, dr . $$ {#eq:ltis-rc-integrated}
This also holds across the jumps of $u$, since $v$ is continuous. If $v$ is bounded, the second term tends to $0$ as $t_0 \to -\infty$. Divide by $e^{t/RC}$ and put $r = t - s$ to get @eq:ltis-rc-response. Conversely, the $v$ of @eq:ltis-rc-response is bounded by $\sup \lvert u \rvert$, because $h \ge 0$ and $\int h = 1$. It satisfies @eq:ltis-rc-integrated, and differentiation gives @eq:ltis-rc.

For the tone, $v(t) = e^{2\pi i \xi t} \int_0^\infty h(s)\, e^{-2\pi i \xi s}\, ds$, and the integral is $\frac{1}{RC} \cdot \frac{1}{1/RC + 2\pi i \xi}$.
:::

So the frequency response is the Fourier transform of $h$ on the line (@def:ftr-fourier-transform), with $\xi$ in hertz when $t$ is in seconds. The gain is $(1 + (2\pi RC\, \xi)^2)^{-1/2}$. The power falls to one half, or $-3.01$ dB, where $2\pi RC\, \xi = 1$. For $RC = 1$ ms this is at $\xi = \frac{1}{2\pi RC} = 159.155$ hertz.

## The circuit at the sample times

Now let the input be constant between the samples, as a converter from numbers to voltages makes it. We look at the capacitor only at the times $nT$.

::: proposition prop:ltis-rc-sampled (The circuit is a recursive filter) {lean="none: the recursion needs the solution formula of the circuit equation from prop:ltis-rc, which the Lean files do not state"}
Let $T > 0$ and $a = e^{-T/RC}$. Let $v$ be a continuous solution of @eq:ltis-rc for an input with $u(t) = x[n]$ on $[nT, (n+1)T)$. Then for every $n$, exactly,
$$ v((n+1)T) = a\, v(nT) + (1 - a)\, x[n] . $$ {#eq:ltis-rc-recursion}
:::

::: proof
Use @eq:ltis-rc-integrated with $t_0 = nT$ and $t = (n+1)T$. The right side is $x[n]\, (e^{(n+1)T/RC} - e^{nT/RC})$. Divide by $e^{(n+1)T/RC}$.
:::

This is the recursion of Section 1.1 with the factor $a$ in place of $0.9$, except that $x[n]$ acts on the next sample.

::: example ex:ltis-circuit (The circuit and its recursion)
Take $RC = 1$ ms and $8000$ samples a second, so $T = \frac{1}{8000}$ s and $a = e^{-1/8} = 0.8825$. For the step from $0$ to $1$ the recursion gives $1 - a^n$, and the circuit gives $1 - e^{-t/RC}$. These agree at every $t = nT$, as @fig:ltis-rc shows. For a random input with 200 steps the test in `examples/C6/lti/` finds an agreement to $10^{-12}$.
:::

The agreement is exact only for inputs that are constant between samples. A tone is not such an input. The tone with $\xi$ hertz has $\omega = 2\pi \xi T$ radians per sample. At $4000$ hertz, where $\omega = \pi$, the recursion has the gain $-24.09$ dB and the circuit $-28.01$ dB.

::: check chk:ltis-continuous
1. The input of the circuit is $5$ volts for all time. What is the voltage on the capacitor, by @eq:ltis-rc-frequency?
2. A circuit has $R = 1000$ ohms and $C = 10^{-6}$ farads. At which frequency is its power halved?
:::
