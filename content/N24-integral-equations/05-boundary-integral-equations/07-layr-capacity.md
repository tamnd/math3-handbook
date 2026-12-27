---
title: The equilibrium density
---

Take a long metal cylinder with the cross-section $\Gamma$, and put a unit charge on each unit of its length. The charges move until no force along the metal acts on them. Then the potential is constant on $\Gamma$, and so it is constant in $\Omega$. The density of this charge is the function $\psi_0$ of @thm:layr-neumann. Two solutions of the equation of the Neumann problem inside differ by a multiple of it, and it gave the value at infinity in the outer Dirichlet problem.

::: theorem thm:layr-equilibrium (The equilibrium density) {lean="none: the library has no layer potentials and no logarithmic capacity"}
1. There is exactly one $\psi_0 \in C(\Gamma)$ with $K'\psi_0 = - \frac12 \psi_0$ and $\int_\Gamma \psi_0 \, ds = 1$.
2. The potential $S_0\psi_0$ has a constant value $V$ on $\Omega \cup \Gamma$. If $\psi \in C(\Gamma)$ has a potential $S_0\psi$ that is constant on $\Gamma$, then $\psi$ is a multiple of $\psi_0$.
3. $\psi_0$ is real, and $\psi_0(y) > 0$ for all $y \in \Gamma$.
4. The equation $S_0\psi = 0$ on $\Gamma$ has only the solution $\psi = 0$ in $C(\Gamma)$ if and only if $V \ne 0$.
:::

::: proof
*Part 1* is in @thm:layr-neumann.

*Part 2.* Let $v = S_0\psi_0$. Then $\partial_n^{\mathrm{in}} v = K'\psi_0 + \frac12 \psi_0 = 0$, so $v$ is constant in $\Omega$ by @lem:layr-parallel, and on $\Gamma$ by continuity. Now let $S_0\psi$ be constant on $\Gamma$. By @cor:harm-uniqueness it is constant in $\Omega$, so $K'\psi + \frac12 \psi = \partial_n^{\mathrm{in}} S_0\psi = 0$. By part 1 of @thm:layr-neumann $\psi$ is a multiple of $\psi_0$.

*Part 3.* The kernel of $K'$ is real, so the complex conjugate of $\psi_0$ has the same two properties as $\psi_0$. Hence $\psi_0$ is real. We compare $v$ with the constant $V$ outside. By @eq:layr-single-infinity $v(x) \to -\infty$ as $|x| \to \infty$, and $v = V$ on $\Gamma$. So $v \le V$ on each large circle, and by @thm:harm-maximum also in the part of $\Omega'$ inside it. Hence $v \le V$ in $\Omega'$. If $v$ had the value $V$ at a point of $\Omega'$, then $v$ would have a maximum there, and it would be constant in the connected set $\Omega'$. So $v < V$ in $\Omega'$.

Let $y \in \Gamma$, let $0 < \varepsilon < \varepsilon_0$, and let $z = y + \varepsilon \, n(y)$. By part 4 of @lem:layr-tube the closed disc of radius $\varepsilon$ around $z$ meets $\Gamma$ only at $y$, and the rest of it is in $\Omega'$. On the circle $|x - z| = \frac\varepsilon2$ the continuous function $V - v$ has a positive minimum $\eta$. The function
$$ h(x) = V - \frac{\eta}{\log 2} \, \log \frac{\varepsilon}{|x - z|} $$
is harmonic for $x \ne z$, with the value $V$ on the circle $|x - z| = \varepsilon$ and $V - \eta$ on the circle $|x - z| = \frac\varepsilon2$. So $v \le h$ on both circles, and by @thm:harm-maximum also between them. For $x = y + s \, n(y)$ with $0 < s < \frac\varepsilon2$ we have $|x - z| = \varepsilon - s$, and
$$ \frac{V - v(x)}{s} \ge \frac{\eta}{s \log 2} \, \log \frac{\varepsilon}{\varepsilon - s} \ge \frac{\eta}{\varepsilon \log 2} . $$
As $s \to 0$, the left side tends to $- \partial_n^{\mathrm{ex}} v(y)$, by the mean value theorem on the normal. And $\partial_n^{\mathrm{ex}} v = K'\psi_0 - \frac12 \psi_0 = - \psi_0$. So $\psi_0(y) \ge \frac{\eta}{\varepsilon \log 2} > 0$.

*Part 4.* If $V = 0$, then $S_0\psi_0 = 0$ on $\Gamma$. If $V \ne 0$ and $S_0\psi = 0$ on $\Gamma$, then $\psi = a \psi_0$ by part 2. So $a V = 0$, and $a = 0$.
:::

The function $\psi_0$ is the **equilibrium density** of $\Gamma$. The number $V$ depends on the unit of length, since $\log$ does. It is common to write it as the potential of a disc: the **logarithmic capacity** of $\Gamma$ is the positive number $c(\Gamma)$ with
$$ V = \frac{1}{2\pi} \log \frac{1}{c(\Gamma)} , \qquad c(\Gamma) = e^{-2\pi V} . $$ {#eq:layr-capacity}

By @eq:layr-single-infinity the potential of $\psi_0$ far away is close to $\frac{1}{2\pi} \log \frac{1}{|x|}$. So $\frac{1}{2\pi} \log \frac{|x|}{c(\Gamma)}$ is, up to a small error, the difference of the potential between $\Gamma$ and a far point $x$. We compute two examples.

::: example ex:layr-capacity-disc (A disc)
On a circle of radius $r$ the kernel of $K$ is constant, so $K' = K$ and $K'1 = -\frac12$. So $\psi_0 = \frac{1}{2\pi r}$, and the value of $S_0\psi_0$ at the center is $V = \frac{1}{2\pi} \log \frac1r$. The capacity of a circle is its radius.
:::

::: example ex:layr-capacity-ellipse (The charge on an ellipse)
Let $\gamma(t) = (a \cos t, b \sin t)$ with $a \ge b > 0$. By @ex:layr-opening the function $k(\gamma(t), \gamma(\tau)) \, |\gamma'(\tau)|$ depends only on $t + \tau$. We call it $p(t + \tau)$. Its integral over a period is $K1 = - \frac12$. Let $\psi(\gamma(t)) = \frac{1}{2\pi |\gamma'(t)|}$, which means $\psi \, ds = \frac{dt}{2\pi}$. Then
$$ (K'\psi)(\gamma(t)) = \int_0^{2\pi} \frac{p(t + \tau)}{|\gamma'(t)|} \, \frac{d\tau}{2\pi} = - \frac12 \cdot \frac{1}{2\pi |\gamma'(t)|} . $$
So $\psi$ is the equilibrium density:
$$ \psi_0(\gamma(t)) = \frac{1}{2\pi \sqrt{a^2 \sin^2 t + b^2 \cos^2 t}} . $$ {#eq:layr-ellipse-equilibrium}
It is largest at the ends of the long axis, where it is $\frac{1}{2\pi b}$, and least at the ends of the short axis, where it is $\frac{1}{2\pi a}$. For $a = 2$ and $b = 1$ these are .1592 and .0796 (@fig:layr-equilibrium).

For the capacity we compute the potential at 0. As a complex number $\gamma(t) = a \cos t + i b \sin t = \frac{a + b}{2} \, e^{it} \, (1 + q e^{-2it})$ with $q = \frac{a - b}{a + b}$. So
$$ V = - \frac{1}{2\pi} \int_0^{2\pi} \log|\gamma(t)| \, \frac{dt}{2\pi} = - \frac{1}{2\pi} \log \frac{a + b}{2} - \frac{1}{2\pi} \int_0^{2\pi} \log|1 + q e^{-2it}| \, \frac{dt}{2\pi} . $$
The function $\log|1 + qz|$ is harmonic for $|z| < \frac1q$. The last integral is its mean over the unit circle, so it is $\log 1 = 0$ by @thm:harm-mean-value. The capacity of the ellipse is
$$ c(\Gamma) = \frac{a + b}{2} . $$ {#eq:layr-ellipse-capacity}
For $b \to 0$ the ellipse becomes a segment of length $2a$, and the capacity tends to $\frac a2$, one quarter of the length.
:::

::: figure fig:layr-equilibrium {fig=n24-layr-equilibrium width=0.98}
The equilibrium density as the width of a band around the curve. Left: the ellipse with the half axes 2 and 1. Right: a square with round corners, $\gamma(t) = e^{it} - \frac19 e^{-3it}$. At the corners the density is .239, and in the middle of the sides it is .119.
:::

The charges repel each other, so they collect where the curve is far from the rest of the charge. On the rounded square $\psi_0$ is twice as large at the corners as in the middle of the sides. @exr:layr-dilation shows how the capacity changes with the scale.

::: pitfall pit:layr-capacity-one (The capacity 1)
One can also solve the Dirichlet problem with a single layer, $S_0\psi = f$ on $\Gamma$. By part 4 of @thm:layr-equilibrium this equation has at most one solution if $c(\Gamma) \ne 1$. If $c(\Gamma) = 1$, then $S_0\psi_0 = 0$ on $\Gamma$, and the equation fails: with $\psi$ also $\psi + a\psi_0$ is a solution, and for $f = 1$ there is none. The unit circle is such a curve, and so are the ellipse with the half axes 1.5 and .5 and the rounded square in @fig:layr-equilibrium. A program that works for a curve in meters can then fail for the same curve in another unit. For $c(\Gamma) \ne 1$ and smooth $f$ a solution exists. This is an equation of the first kind, and its theory is in Section 7.6.
:::

In this box the claim for $f = 1$ and $V = 0$ is short to prove. If $S_0\psi = 1$ on $\Gamma$, then $\psi = a\psi_0$ by part 2 of the theorem, and $S_0\psi = aV = 0$.

::: check chk:layr-capacity
1. A curve has $V = .1$. What is its logarithmic capacity? Is there a density $\psi \ne 0$ with $S_0\psi = 0$ on $\Gamma$?
2. The boundary values $f$ satisfy $1 \le f \le 3$. Which values can the limit at infinity of the bounded solution outside $\Gamma$ have?
3. Show that a density $\psi$ with $S_0\psi = 1$ on $\Gamma$ exists if $c(\Gamma) \ne 1$, and find its total charge.
:::
