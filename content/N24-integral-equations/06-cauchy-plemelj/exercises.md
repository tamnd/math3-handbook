---
title: Exercises
---

::: exercise exr:plem-square {level=1}
Let $\Gamma$ be the unit circle.

1. Find $\Phi$, $\Phi^+$, $\Phi^-$ and $S\varphi$ for $\varphi(\tau) = \tau^2$.
2. Do the same for $\varphi(\tau) = (\operatorname{Re} \tau)^2$.
:::

::: exercise exr:plem-inverse {level=1}
Let $\Gamma$ be a closed curve of class $C^2$ with 0 in its inside $D$, and $\varphi(\tau) = \frac1\tau$.

1. Compute $S\varphi$ from @eq:plem-subtracted.
2. What is $S\varphi$ if 0 is in the outside of $\Gamma$?
:::

::: exercise exr:plem-segment-value {level=1}
Let $-1 < x < 1$.

1. Compute $\int_{-1}^1 \frac{t - x}{(t - x)^2 + \varepsilon^2} \, dt$ and let $\varepsilon \to 0$. Compare with $\operatorname{PV} \int_{-1}^1 \frac{dt}{t - x}$ in @eq:plem-log-principal.
2. Compute $\operatorname{PV} \int_{-1}^1 \frac{t}{t - x} \, dt$.
3. What happens in $\int \frac{dt}{t - x}$ if we leave out the interval from $x - \varepsilon$ to $x + \varepsilon^2$?
:::

::: exercise exr:plem-ray {level=1}
1. Let $\log z$ be the branch off the ray $[0, \infty)$ with the imaginary part between 0 and $2\pi$. The ray runs from 0 to $\infty$. Compute the jump of $\log z$, that is, the limit from the left minus the limit from the right.
2. Compute the jump of the principal logarithm on the ray from $-\infty$ to 0.
3. Use part 1 to explain the factor $-\frac{1}{2\pi i}$ in the first term of @eq:plem-end-log.
:::

::: exercise exr:plem-small-circle {level=2}
In this exercise you prove $S1 = 1$ in another way. Let $t = \gamma(s)$ be a point of the closed curve $\Gamma$ of class $C^2$, and let $\varepsilon$ be small. Let $\Gamma_\varepsilon$ be the part of $\Gamma$ with $|\tau - t| > \varepsilon$, and let $c_\varepsilon$ be an arc of the circle $|\tau - t| = \varepsilon$. It leads from the end of $\Gamma_\varepsilon$ to its beginning and runs on the right side of $\Gamma$.

1. Show that the closed curve that consists of $\Gamma_\varepsilon$ and $c_\varepsilon$ has the index 1 about $t$. *Hint: Compare it with the index of $\Gamma$ about a point $z_\rho(s)$ with a small $\rho > 0$.*
2. Compute the limit of $\int_{c_\varepsilon} \frac{d\tau}{\tau - t}$ for $\varepsilon \to 0$, and conclude that $S1 = 1$.
3. Let $\Gamma$ be the boundary of a square. Which value does $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t}$ have if $t$ is a corner?
:::

::: exercise exr:plem-unequal {level=2}
Let $\Gamma$ be the unit circle, $\varphi(\tau) = \operatorname{Re} \tau$ and $t = e^{is}$. We leave out a part of $\Gamma$ and look at the limit of $\int \frac{\varphi(\tau)}{\tau - t} \, d\tau$ for $\varepsilon \to 0$.

1. Leave out the angles between $s - \varepsilon$ and $s + 3\varepsilon$. Find the limit.
2. Leave out the angles between $s - \varepsilon$ and $s + \varepsilon^2$. For which $s$ does the limit exist?
3. Now let $\Gamma$ be any closed curve of class $C^2$ and $\varphi \in C^\alpha(\Gamma)$. Show that we get the principal value if we leave out two arcs of equal length on both sides of $t$.
:::

::: exercise exr:plem-from-jump {level=2}
Let $\Gamma$ be the unit circle and $\varphi(t) = \frac{1}{(2t - 1)(t - 2)}$.

1. Find a function $\Phi$ that is holomorphic off $\Gamma$, has continuous extensions to $\Gamma$ from both sides with $\Phi^+ - \Phi^- = \varphi$, and tends to 0 at $\infty$. Compute no integral. Why is there only one?
2. Find all functions with the same jump for which $|\Phi(z)| \le B \, (1 + |z|)$ holds off $\Gamma$ with some number $B$.
3. Is there a function as in part 1 that also has $\Phi(0) = 0$?
:::

::: exercise exr:plem-double-pole {level=2}
Let $\psi$ be a function on $\mathbb{R}$ with two continuous derivatives and compact support.

1. Show that $\displaystyle \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{\psi(x)}{(x - i\varepsilon)^2} \, dx = \operatorname{PV} \int_{-\infty}^\infty \frac{\psi'(x)}{x} \, dx + \pi i \, \psi'(0)$.
2. Show that the principal value in part 1 is the limit of $\int_{|x| > \varepsilon} \frac{\psi(x)}{x^2} \, dx - \frac{2\psi(0)}{\varepsilon}$.
3. Compute the limit in part 1 for $\psi(x) = e^{-x^2}$. How can it be negative?
:::

::: exercise exr:plem-transpose {level=2}
Let $\varphi, \psi \in C^\alpha(\Gamma)$ with $0 < \alpha \le 1$.

1. Prove @eq:plem-pairing without the jump formulas. *Hint: Use Fubini's theorem on the set of all $(t, \tau)$ with $|\tau - t| > \varepsilon$, and part 4 of @prop:plem-principal-value for the limit.*
2. Show that $\int_\Gamma S\varphi \, dt = -\int_\Gamma \varphi \, dt$ and $\int_\Gamma \varphi \, S\varphi \, dt = 0$.
:::

::: exercise exr:plem-conjugate {level=2}
Let $\Gamma$ be the unit circle, and let $\varphi \in C^\alpha(\Gamma)$ have real values, $0 < \alpha < 1$. Let $m = \frac{1}{2\pi} \int_{-\pi}^\pi \varphi(e^{i\sigma}) \, d\sigma$.

1. Show that $S\varphi = m + i\tilde\varphi$ with the real function
$$ \tilde\varphi(e^{is}) = \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i(s - u)}) \cot \frac u2 \, du . $$ {#eq:plem-conjugate-kernel}
2. Show that $F = 2C\varphi - m$ is holomorphic in the unit disc with the boundary values $\varphi + i\tilde\varphi$, and that $F(0)$ is real. So $\tilde\varphi$ is the boundary value of the harmonic function that is conjugate to the one with the boundary values $\varphi$.
3. Compute $\tilde\varphi$ for $\varphi(e^{is}) = \cos ns$ with $n \ge 1$, and for $\varphi(e^{is}) = \frac{1}{2 - \cos s}$. *Hint: For the second function look at $\frac{1 + rz}{1 - rz}$ with $r = 2 - \sqrt3$.*
:::

::: exercise exr:plem-lorentz {level=2}
Let $\varphi(x) = \frac{1}{1 + x^2}$ on the line.

1. Write $\varphi$ as $\Phi^+ - \Phi^-$ and show that $H\varphi(x) = \frac{x}{1 + x^2}$.
2. Check that $\lVert H\varphi \rVert_2 = \lVert \varphi \rVert_2$ by computing both integrals, and find $H$ of $\frac{x}{1 + x^2}$.
3. The function $\varphi$ is integrable. Is $H\varphi$ integrable?
:::

::: exercise exr:plem-residue-line {level=2}
Let $F$ be holomorphic on an open set that contains the closed upper half-plane, and suppose that $|F(z)| \le \frac{B}{1 + |z|}$ for $\operatorname{Im} z \ge 0$. In this exercise you prove @cor:plem-half-plane for $F$ by residues, without @lem:plem-glue.

1. Integrate $\frac{F(\tau)}{\tau - z}$ along the boundary of a large half-disc. Show that $\frac{1}{2\pi i} \int_{-\infty}^\infty \frac{F(\tau)}{\tau - z} \, d\tau$ is $F(z)$ for $\operatorname{Im} z > 0$ and 0 for $\operatorname{Im} z < 0$.
2. Let $u$ and $v$ be the real and the imaginary part of $F$ on the line. Show that $Hu = v$ and $Hv = -u$.
3. Use $F(z) = \frac{1}{(z + i)^2}$ to compute $H$ of $\frac{x^2 - 1}{(1 + x^2)^2}$ and of $\frac{2x}{(1 + x^2)^2}$.
:::

::: exercise exr:plem-not-continuous {level=3}
Let $\Gamma$ be the unit circle, and for $|z| < 1$ let $f(z) = \log \log \frac{4}{1 - z}$ with principal logarithms.

1. Show that $f$ is holomorphic in the disc. Show that $v = \operatorname{Im} f$ has a continuous extension to the closed disc, and that $u = \operatorname{Re} f$ is not bounded near $z = 1$.
2. Show that $f$ has boundary values in $L^2(\Gamma)$, and that their Fourier coefficients are 0 for $n < 0$.
3. Show that $Sv = \frac1i (u - f(0))$. So $S$ does not map $C(\Gamma)$ to $C(\Gamma)$, not even to bounded functions.
4. Show that the Cauchy integral of the continuous density $v$ has no limit at 1 from the inside.
:::

::: exercise exr:plem-not-lipschitz {level=3}
Let $\Gamma$ be the unit circle, and let $f(z) = (1 - z) \log(1 - z)$ with the principal logarithm and $f(1) = 0$.

1. Let $z = e^{is}$ with $0 < s < 2\pi$ and $r = 2 \sin \frac s2$. Show that $1 - z = r e^{i(s - \pi)/2}$, and compute $u = \operatorname{Re} f$ and $v = \operatorname{Im} f$ in terms of $s$ and $r$.
2. Show that $u$ is Lipschitz continuous on $\Gamma$ and that $v$ is not.
3. Show that $Su = iv$. So $S$ does not map $C^1(\Gamma)$ to $C^1(\Gamma)$.
4. Let $\varphi \in C^1(\Gamma)$ on any closed curve of class $C^2$. What does the proof of @thm:plem-privalov give for $|S\varphi(t) - S\varphi(t')|$?
:::

::: exercise exr:plem-bertrand-product {level=3}
Let $\varphi, \psi \in C^\alpha(\Gamma)$ with $0 < \alpha < 1$.

1. Write both sides of @eq:plem-poincare-bertrand for the density $\varphi(\tau) \psi(\tau_1)$ with the operator $S$. Show that for such densities the formula is the same as
$$ S(\varphi \, S\psi + \psi \, S\varphi) = \varphi\psi + S\varphi \, S\psi . $$ {#eq:plem-tricomi}
2. Prove @eq:plem-tricomi with the boundary values of $C\varphi$ and $C\psi$.
3. Which equation for the Hilbert transform on the line corresponds to @eq:plem-tricomi? Check it for $\varphi = \psi = \frac{1}{1 + x^2}$ with @exr:plem-lorentz and @exr:plem-residue-line.
:::

::: exercise exr:plem-double-layer {level=3}
Let $\varphi \in C^\alpha(\Gamma)$ have real values, $0 < \alpha \le 1$. Let $\nu(y)$ be the unit normal vector at $y \in \Gamma$ that points to the outside, and $ds$ the length on $\Gamma$. We take points of the plane also as vectors in $\mathbb{R}^2$. The *double layer potential* of $\varphi$ is
$$ W(x) = \int_\Gamma \frac{(x - y) \cdot \nu(y)}{2\pi \, |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \notin \Gamma . $$ {#eq:plem-double-layer}
In @eq:layr-double this function is called $D\varphi$, and the normal is called $n$. We write $W$ and $\nu$, because $D$ is the inside here.

1. Show that $W = -\operatorname{Re} C\varphi$.
2. For $x \in \Gamma$ let $K\varphi(x)$ be the integral in @eq:plem-double-layer. Show that its kernel is bounded, and that $K\varphi = -\frac12 \operatorname{Re} S\varphi$.
3. Find the limits of $W$ on $\Gamma$ from both sides. What are they for $\varphi = 1$?
4. Compute $K\varphi$ on the ellipse $\gamma(s) = 2 \cos s + i \sin s$ for $\varphi(\tau) = \operatorname{Re} \tau$.
:::

::: exercise exr:plem-self-adjoint {level=4}
Let $\Gamma$ be a closed curve of class $C^2$, and let $S^*$ be the adjoint of $S$ for the scalar product $\int_\Gamma \varphi \bar\psi \, ds$ of $L^2(\Gamma)$. Let $T(t)$ be the unit tangent vector of $\Gamma$ at $t$ as a complex number, so $d\tau = T(\tau) \, ds$. Suppose that $S^* = S$. Show that $\Gamma$ is a circle. You can take these steps.

1. Show that $(S^* \psi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\overline{T(t)}}{\bar\tau - \bar t} \, \psi(\tau) \, ds(\tau)$ for $\psi \in C^\alpha(\Gamma)$.
2. Show that $T(\tau) \, T(t) = \frac{\tau - t}{\bar\tau - \bar t}$ for all $t \ne \tau$ on $\Gamma$.
3. Let $t = 0$ and $T(0) = 1$. Write $\tau = re^{i\beta}$ as a function of the length on $\Gamma$, and show that $\frac{\sin \beta}{r}$ is constant.
4. Finish the proof. Show also that $S^* = S$ holds for each circle.
:::

::: exercise exr:plem-compute-near {level=2 compute=true}
Let $\Gamma$ be the ellipse $\gamma(s) = 2 \cos s + i \sin s$ and $\varphi(\tau) = \frac{1}{\tau (\tau - 3)}$. Let $t = \gamma(1)$, and let $z$ be the point inside at the distance $d$ from $t$ on the normal.

1. Find $C\varphi$ inside $\Gamma$ in closed form.
2. Compute $C\varphi(z)$ for $d = 0.1$, $0.01$, $0.001$ by the trapezoid rule with $n = 64$, $256$, $1024$ nodes, without the subtraction of $\varphi(t)$ and with it. Give the errors.
3. Subtract also the linear term: write $\varphi(\tau) = \varphi(t) + \varphi'(t)(\tau - t) + \varphi_2(\tau)$, where $\varphi'$ is the derivative of the rational function. What is the Cauchy integral of the first two terms? How large are the errors now, and why?
:::

::: exercise exr:plem-lean {level=2 lean=true}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be even. Prove in Lean that $\int_{|x| > \varepsilon} \frac{f(x)}{x} \, dx = 0$ for each $\varepsilon$, so that the principal value of $\frac1x$ against $f$ is 0.
:::

## Talk about it

1. A friend says: "The principal value is a trick to give a value to an integral that does not exist." What would you answer? Use the jump formulas.
2. We proved $S^2 = I$ with holomorphic functions, although the statement contains only a singular integral. Could you find a proof without them on the circle? And on another curve?
3. A real function on a closed curve is given by measured values with errors. You want to know if it can be the real part of a function that is holomorphic inside. Is this a good question? What if the measured function has complex values?
