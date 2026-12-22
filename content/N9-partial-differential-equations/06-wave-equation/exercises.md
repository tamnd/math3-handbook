---
title: Exercises
---

::: exercise exr:pwv-sine {level=1}
Solve $u_{tt} = c^2 u_{xx}$ on $\mathbb{R}$ with $u(x, 0) = \sin x$ and $u_t(x, 0) = 0$. Write the result as a product. Which points never move?
:::

::: exercise exr:pwv-cosine {level=1}
Solve $u_{tt} = c^2 u_{xx}$ on $\mathbb{R}$ with $u(x, 0) = 0$ and $u_t(x, 0) = \cos x$.
:::

::: exercise exr:pwv-domain {level=1}
Let $c = 1$ on the line. Find the domain of dependence of $(3, 2)$. Data on which interval determine $u$ in the triangle with the corners $(0, 0)$, $(6, 0)$ and $(3, 3)$? At which times can data on $[0, 1]$ change $u(4, t)$?
:::

::: exercise exr:pwv-spherical-waves {level=1}
Let $F \in C^2(\mathbb{R})$ and $r = |x|$ for $x \in \mathbb{R}^3$.

1. Show that $u = \frac{F(r - t)}{r}$ solves $u_{tt} = \Delta u$ for $x \ne 0$.
2. For which $F$ is $u$ bounded near $x = 0$ for each $t \in \mathbb{R}$?
3. Is $\frac{F(r - t)}{r}$ a solution for $x \ne 0$ in $\mathbb{R}^2$, for all $F$?
:::

::: exercise exr:pwv-parallelogram {level=2}
Prove @prop:pwv-parallelogram. Use the variables $\xi = x + ct$ and $\eta = x - ct$, and integrate over a rectangle.
:::

::: exercise exr:pwv-free-end {level=2}
A string on $[0, \infty)$ starts from rest with the shape $g \in C^2([0, \infty))$, and its end is free: $u_x(0, t) = 0$ for $t \ge 0$.

1. Which condition on $g$ is necessary for a solution of class $C^2$? Show that it is sufficient, and find the solution for $x \ge ct$ and for $x \le ct$. Is it unique?
2. A pulse of height $1$ runs to the free end. How high does the end rise?
:::

::: exercise exr:pwv-right-wave {level=2}
Let $g \in C^2(\mathbb{R})$ and $h \in C^1(\mathbb{R})$. For which data does the solution on $\mathbb{R}$ have the form $u(x, t) = G(x - ct)$, a wave to the right without a wave to the left?
:::

::: exercise exr:pwv-period {level=2}
Let $u$ be of class $C^2$ on $[0, \pi] \times [0, \infty)$ with $u_{tt} = u_{xx}$ and $u(0, t) = u(\pi, t) = 0$. Show that $u(x, t + \pi) = -u(\pi - x, t)$, and that $u$ has the period $2\pi$ in $t$. Give a solution with the smaller period $\pi$.
:::

::: exercise exr:pwv-duration {level=2}
In $\mathbb{R}^3$ with the speed $c$ let $g$ and $h$ be $0$ outside a ball of radius $a$. A listener stands at the distance $d > a$ from its center.

1. Between which times can the listener hear something, and for how long? How does this time depend on $d$?
2. The speed of sound is $340 \, \mathrm{m/s}$. Find the times for $a = 1 \, \mathrm{m}$ and $d = 100 \, \mathrm{m}$.
:::

::: exercise exr:pwv-epd {level=3}
1. Close the book and prove @eq:pwv-darboux for $w \in C^2(\mathbb{R}^n)$ and $r > 0$, with the divergence theorem in the unit ball. Then prove @eq:pwv-epd.
2. Prove the converse. Let $u$ be of class $C^2$ on $\mathbb{R}^n \times (0, T)$, and for each $x$ let $M_u(x, r, t)$ satisfy the first equation of @eq:pwv-epd for $r > 0$. Then $u_{tt} = \Delta u$.
:::

::: exercise exr:pwv-decay {level=3}
Prove @prop:pwv-decay.

1. Let $S$ be the part of $\partial B(x, t)$ in $B(0, a)$. Show that its area is at most $4\pi a^2$. Treat $S$ as a cap with the angle $\theta_0$ at $x$, and the cases $\theta_0 \le \frac\pi2$ and $\theta_0 > \frac\pi2$ apart.
2. Deduce the bound for $t \ge a$ and for $t < a$.
3. Prove the last claim with @eq:pwv-radial.
:::

::: exercise exr:pwv-telegraph {level=3}
The voltage $u$ in a long cable obeys the telegraph equation $u_{tt} + 2u_t + u = u_{xx}$, when time and length are measured in suitable units and the cable is balanced.

1. Show that $v = e^t u$ solves the wave equation, and find $u$ for $u(x, 0) = g(x) \in C^2(\mathbb{R})$ and $u_t(x, 0) = h(x) \in C^1(\mathbb{R})$.
2. Let $g$ and $h$ be $0$ outside a bounded interval. For which $h$ is $e^t u$ a sum of two pulses that run apart, each $0$ outside a bounded interval? For which $h$ is each of them $\frac12 g$ at $t = 0$? What does the damping do to a message?
:::

::: exercise exr:pwv-five {level=3}
Let $u$ be a solution of $u_{tt} = \Delta u$ in $\mathbb{R}^5$, of class $C^3$ on $\mathbb{R}^5 \times [0, \infty)$, with the data $g$ and $h$.

1. Let $M = M_u(x, r, t)$ and $v = 3rM + r^2 M_r$. Show that $v = \frac1r \partial_r (r^3 M)$ and $v_{tt} = v_{rr}$.
2. Deduce that for $t > 0$
$$ u(x, t) = \frac13 \, \partial_t \Big( \frac1t \, \partial_t \big( t^3 M_g(x, t) \big) \Big) + \frac13 \cdot \frac1t \, \partial_t \big( t^3 M_h(x, t) \big) . $$ {#eq:pwv-five}
3. Which derivatives of $g$ and $h$ occur? Does Huygens' principle hold? Test the formula with $g = 0$, $h(x) = |x|^2$.
:::

::: exercise exr:pwv-wall {level=3}
The air fills the half-space $x_3 > 0$ of $\mathbb{R}^3$, with $c = 1$. Let $g \in C^3(\mathbb{R}^3)$ and $h \in C^2(\mathbb{R}^3)$ be $0$ outside the ball $B(p, a)$ with $p = (0, 0, b)$ and $b > a$.

1. Find the solution for $x_3 \ge 0$ with these data and $u = 0$ on the wall $x_3 = 0$. Show that it is the only one of class $C^2$ up to the wall.
2. Do the same for $\partial u / \partial x_3 = 0$ on the wall. Uniqueness is not asked.
3. A listener stands at $x$. When does the echo begin? For which $x$ is there silence between the sound and the echo?
:::

::: exercise exr:pwv-functions {level=4 source=dalembert1747}
D'Alembert found the two waves in 1747. He asked that $F$ and $G$ be given by one formula. Euler wanted to allow each curve that a hand can draw, such as a plucked string.

1. Let $u$ be continuous on $\mathbb{R}^2$ and satisfy the parallelogram rule @eq:pwv-parallelogram. Prove that $u(x, t) = F(x + ct) + G(x - ct)$ with continuous $F$ and $G$.
2. Show that such a function is a uniform limit, on each bounded set, of solutions of class $C^2$.
3. Prove the converse: if solutions of class $C^2$ on $\mathbb{R}^2$ tend to $u$ uniformly on bounded sets, then $u$ is continuous and satisfies the rule.
4. Who was right about the plucked string?
:::

::: exercise exr:pwv-light-rays {level=4 source=kirchhoff1883}
In his paper on light rays Kirchhoff finds the light at a point from the light on a closed surface around it. Let $U \subseteq \mathbb{R}^3$ be bounded and open with a smooth boundary, $x \in U$, and let $u$ be a solution of $u_{tt} = \Delta u$ of class $C^2$ on $\mathbb{R}^3 \times \mathbb{R}$. Let $\varrho(y) = |y - x|$, and for a function $\varphi(y, t)$ let $[\varphi](y) = \varphi(y, t - \varrho(y))$. Prove
$$ u(x, t) = \frac{1}{4\pi} \int_{\partial U} \Big( \frac{[\partial_\nu u]}{\varrho} - [u] \, \partial_\nu \frac1\varrho + \frac{[u_t]}{\varrho} \, \partial_\nu \varrho \Big) dS . $$ {#eq:pwv-light-rays}

1. Show that the field $\frac1\varrho [\nabla u] - [u] \nabla \frac1\varrho + \frac1\varrho [u_t] \nabla\varrho$ has the divergence $0$ for $y \ne x$.
2. Remove a small ball around $x$, and finish the proof.
3. Which formula of this chapter is the case $U = B(x, t)$?
:::

::: exercise exr:pwv-order {level=2 compute=true}
Use @alg:pwv-leapfrog with $c = 1$.

1. The function $u = \sin \pi x \cos \pi t + \frac12 \sin 3\pi x \cos 3\pi t$ solves the equation on $[0, 1]$ with fixed ends. Take $\delta = \frac1N$ with $N = 20, 40, 80, 160$, and compute up to $t = \frac34$. Find the largest error at this time for $\lambda = \frac12$ and for $\lambda = 1$, and the order.
2. For $\lambda = 1.05$ start with $U_j^0 = U_j^1 = 1$ at the middle of a row with $N = 400$ and $0$ elsewhere. Compute $\lVert U^{k+1} \rVert / \lVert U^k \rVert$ for $k = 50$, $100$ and $150$, and compare with $q$.
:::

::: exercise exr:pwv-lean {level=2 lean=true}
In Lean with Mathlib, let $F, G \colon \mathbb{R} \to \mathbb{R}$ be twice differentiable. Prove that $u(x, t) = F(x - t) + G(x + t)$ satisfies $u_{tt} = u_{xx}$ at each point. Use `deriv_comp_const_sub` or `HasDerivAt`.
:::

## Talk about it

- Why does a room with bare walls make speech hard to understand, although a sound in $\mathbb{R}^3$ has a sharp end?
- The heat equation smooths its data and the wave equation does not. Which property of the solution formulas shows this?
- Two people tell you that a whip cracks because of a focus, or because of a thin end. Which facts of this chapter would help to decide?
- Project: record a clap in a large hall or in front of a wall. Find the time between the clap and the first echo in the recording, and compute the distance of the wall. Then model the hall as a box and find the mirror images of the source up to three reflections. Compare the times with the recording.
