---
title: Sources
---

## The retarded potential

A loudspeaker acts on the air for some time. This is a source $f(x, t)$ on the right side of the equation. By Duhamel's principle (@def:pht-duhamel) the solution is a sum of waves without a source, one for each time $s$. For an equation with $u_{tt}$ a push of the strength $f(\cdot, s)$ during a short time $ds$ changes the speed by $f(\cdot, s) \, ds$. So the wave that starts at the time $s$ has the initial value $0$ and the initial speed $f(\cdot, s)$. In $\mathbb{R}^3$ it is $(t - s) M_{f(\cdot, s)}(x, t - s)$ by Kirchhoff's formula.

::: theorem thm:pwv-retarded (Waves with a source) {lean="none: Mathlib has no Duhamel principle for the wave equation and no retarded potentials"}
Let $f$ be of class $C^2$ on $\mathbb{R}^3 \times [0, \infty)$. For $x \in \mathbb{R}^3$ and $t \ge 0$ put
$$ u(x, t) = \int_0^t (t - s) \, M_{f(\cdot, s)}(x, t - s) \, ds . $$ {#eq:pwv-duhamel}

1. The function $u$ is of class $C^2$ on $\mathbb{R}^3 \times [0, \infty)$. It solves $u_{tt} - \Delta u = f$ with $u(x, 0) = 0$ and $u_t(x, 0) = 0$.
2. For $T > 0$ there is no other solution of class $C^2$ on $\mathbb{R}^3 \times [0, T]$.
3. We have
$$ u(x, t) = \frac{1}{4\pi} \int_{B(x, t)} \frac{f\big( y, \, t - |y - x| \big)}{|y - x|} \, dy . $$ {#eq:pwv-retarded}
:::

The integral @eq:pwv-retarded is the **retarded potential** of $f$. It has the form of the potential of a charge with the density $f$. But a point $y$ acts on $x$ with the value of $f$ at the earlier time $t - |y - x|$, when the signal left $y$.

::: proof
*Step 1: the integrand.* Let
$$ N(x, t, s) = t \, M_{f(\cdot, s)}(x, t) = \frac{t}{4\pi} \int_{S^2} f(x + tz, s) \, d\sigma(z) \qquad (x \in \mathbb{R}^3, \ t \in \mathbb{R}, \ s \ge 0) . $$
The derivatives of $f(x + tz, s)$ up to the order $2$ are continuous in $(x, t, s, z)$, and $z$ runs through a compact set. As in the proof of @prop:pwv-epd, $N$ is of class $C^2$. For each fixed $s$, Step 1 of the proof of @thm:pwv-kirchhoff gives
$$ N_{tt} = \Delta N , \qquad N(x, 0, s) = 0 , \qquad N_t(x, 0, s) = f(x, s) . $$ {#eq:pwv-duhamel-start}

*Step 2: the derivatives of $u$.* We have $u(x, t) = \int_0^t N(x, t - s, s) \, ds$. For a function $P(x, t, s)$ of class $C^1$,
$$ \frac{\partial}{\partial t} \int_0^t P(x, t - s, s) \, ds = P(x, 0, t) + \int_0^t P_t(x, t - s, s) \, ds , $$
by the fundamental theorem and the derivative under the integral. With $P = N$ and then $P = N_t$, @eq:pwv-duhamel-start gives
$$ u_t = \int_0^t N_t(x, t - s, s) \, ds , \qquad u_{tt} = f(x, t) + \int_0^t N_{tt}(x, t - s, s) \, ds . $$
The derivatives in $x$ go under the integral, and $\Delta u = \int_0^t \Delta N(x, t - s, s) \, ds$. So $u_{tt} - \Delta u = f$.

*Step 3: class $C^2$ up to $t = 0$.* With $s = t\varsigma$ each of these integrals is $t \int_0^1 Q(x, t - t\varsigma, t\varsigma) \, d\varsigma$ with a continuous function $Q$. So it is continuous in $(x, t)$ for $t \ge 0$. The same holds for $u_{x_i x_j}$ and $u_{t x_i}$. At $t = 0$ the integrals for $u$ and $u_t$ are $0$.

*Step 4: uniqueness.* The difference of two solutions solves the equation without a source and has the data $0$. By @thm:pwv-kirchhoff it is $0$.

*Step 5: the other form.* Put $\rho = t - s$ and use polar coordinates around $x$ (@thm:cvar-polar):
$$ u(x, t) = \int_0^t \frac{\rho}{4\pi\rho^2} \int_{\partial B(x, \rho)} f(y, t - \rho) \, dS(y) \, d\rho = \frac{1}{4\pi} \int_{B(x, t)} \frac{f(y, t - |y - x|)}{|y - x|} \, dy . $$
The integrand is integrable, since $\frac{1}{|y - x|}$ is integrable near $x$ in $\mathbb{R}^3$.
:::

With initial data $g$ and $h$ as in @thm:pwv-kirchhoff, add the solution of that theorem. For the speed $c$ the same scaling as in @eq:pwv-scale turns $f$ into $\frac{1}{c^2} f$, and
$$ u(x, t) = \frac{1}{4\pi c^2} \int_{B(x, ct)} \frac{f\big( y, \, t - |y - x|/c \big)}{|y - x|} \, dy . $$ {#eq:pwv-retarded-speed}

::: example ex:pwv-switch (A source that is switched on)
Let $f(y, t) = \varphi(y)$ with $\varphi \in C^2(\mathbb{R}^3)$ and $\varphi = 0$ outside $B(0, a)$. The source starts at $t = 0$ and then stays constant. For $t \ge |x| + a$ the ball $B(x, t)$ contains $B(0, a)$, and
$$ u(x, t) = \int_{\mathbb{R}^3} \frac{\varphi(y)}{4\pi |y - x|} \, dy . $$
From this time on, $u(x, t)$ is exactly the steady solution of $-\Delta u = \varphi$, the Newtonian potential of Chapter 4. For $t \le |x| - a$ the value is $0$. So the steady field builds up behind a front that moves with the speed $1$. In $\mathbb{R}^2$ there is no steady field: for $\varphi \ge 0$, not $0$ everywhere, the tail @eq:pwv-tail lets $u(x, t)$ grow at least like a multiple of $\ln t$.
:::

::: example ex:pwv-source-line (A source on a line)
In one dimension the wave that starts at the time $s$ is $\frac{1}{2c} \int_{x - c(t - s)}^{x + c(t - s)} f(y, s) \, dy$. So for $f$ of class $C^1$ on $\mathbb{R} \times [0, \infty)$ the solution with zero data is
$$ u(x, t) = \frac{1}{2c} \int_0^t \int_{x - c(t - s)}^{x + c(t - s)} f(y, s) \, dy \, ds . $$ {#eq:pwv-source-line}
This is $\frac{1}{2c}$ times the integral of $f$ over the triangle with the corner $(x, t)$ and the domain of dependence as its base. For a string under its weight, $f = -b$ with the acceleration $b$ of gravity. The triangle has the area $ct^2$, and $u = -\frac12 bt^2$. An infinite string that is let go falls freely.
:::

::: check chk:pwv-sources
1. Find the solution in $\mathbb{R}^3$ for $f = 1$ and zero data, from @eq:pwv-duhamel and from @eq:pwv-retarded.
2. The light of the Sun needs about $500$ seconds to the Earth. Which value of $f$ at a point of the Sun does @eq:pwv-retarded-speed use for $u$ at the Earth at the time $t$?
3. In Step 2, where does the term $f(x, t)$ in $u_{tt}$ come from? Why is there no such term in $u_t$?
:::
