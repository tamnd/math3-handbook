---
title: Arcs and ends
---

The segment of @sec:plem-opening is not closed. In this section $\Gamma$ is an arc: the trace of a function $\gamma \colon [0, \ell] \to \mathbb{C}$ of class $C^2$ that is one to one with $\gamma' \ne 0$. Its ends are $a = \gamma(0)$ and $b = \gamma(\ell)$. As before the left side is the side of $i\gamma'(s)$, $C^\alpha(\Gamma)$ is given by @def:plem-hoelder, and
$$ \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau \quad (t \in \Gamma, \; t \ne a, b) . $$
Now the complement of $\Gamma$ is connected, as we show in the proof below, and $\Phi$ is one holomorphic function there. What happens at a point inside the arc, and what happens at the ends?

::: proposition prop:plem-ends (Cauchy integrals over an arc) {lean="none: new; Mathlib has no boundary values of Cauchy integrals"}
Let $\Gamma$ be an arc of class $C^2$ from $a$ to $b$, and let $0 < \alpha \le 1$.

1. Let $\varphi \in C^\alpha(\Gamma)$. At each point of $\Gamma$ other than $a$ and $b$ the function $\Phi$ has continuous limits from the left and from the right, and $\Phi^\pm = \pm \frac12 \varphi + \frac12 S\varphi$.
2. Let $\varphi \in C^\alpha(\Gamma)$. Near $a$ the function $\Phi(z) + \frac{\varphi(a)}{2\pi i} \log(z - a)$ has a limit as $z \to a$, and near $b$ the function $\Phi(z) - \frac{\varphi(b)}{2\pi i} \log(z - b)$ has a limit as $z \to b$. Here the logarithms are continuous branches off $\Gamma$ in a small disc around $a$ and in a small disc around $b$. Outside its disc we give each logarithm any bounded values. So for all $z$ near $\Gamma$
$$ \Phi(z) = -\frac{\varphi(a)}{2\pi i} \log(z - a) + \frac{\varphi(b)}{2\pi i} \log(z - b) + \text{a bounded function} . $$ {#eq:plem-end-log}
3. Let $\varphi(t) = \psi(t) \, (t - a)^{-\gamma}$ with $\psi \in C^\alpha(\Gamma)$, $\psi(b) = 0$, $0 < \gamma < 1$ and a continuous branch of the power on $\Gamma \setminus \{a\}$. Near $a$ let $(z - a)^{-\gamma}$ be the continuous branch off $\Gamma$ whose limit from the left is $(t - a)^{-\gamma}$. If $\alpha < \gamma$, then near $a$
$$ \Phi(z) = \frac{\psi(a)}{2} \, (1 - i \cot \pi\gamma) \, (z - a)^{-\gamma} + O \big( |z - a|^{\alpha - \gamma} \big) . $$ {#eq:plem-end-power}
:::

The letter $\gamma$ without an argument is the exponent, and $\gamma(s)$ is the curve. The assumption $\alpha < \gamma$ is no loss, because we can make $\alpha$ smaller. The condition $\psi(b) = 0$ only keeps the logarithm at $b$ away. The formula near $a$ does not need it. Note that
$$ \frac12 (1 - i \cot \pi\gamma) = \frac{1}{1 - e^{-2\pi i\gamma}} = \frac{e^{\pi i\gamma}}{2i \sin \pi\gamma} . $$ {#eq:plem-end-factor}

::: proof
The function $\gamma$ has an extension of class $C^2$ to a slightly larger interval. The function $q$ in the proof of @lem:plem-chord-arc is not 0 on a compact set, so also not near it. So $\gamma$ is still one to one with $\gamma' \ne 0$ if the larger interval is small enough. Hence parts 1 and 2 of @lem:plem-chord-arc and @lem:plem-comparison hold for the arc and for the longer arc, with the same proofs.

*The complement of $\Gamma$ is connected.* A point $z$ near $\Gamma$ has a nearest point on the longer arc, and this is not one of the ends of the longer arc. As in part 3 of @lem:plem-chord-arc it follows that $z = z_\rho(s)$ with a small $|\rho|$ and with $s$ inside the larger interval. Let $R$ be the set of all these pairs $(s, \rho)$ with $|\rho| < \rho_0$. It is an open rectangle. By part 2 of @lem:plem-chord-arc $z_\rho(s)$ is on $\Gamma$ only if $\rho = 0$ and $0 \le s \le \ell$. The rectangle $R$ without this segment is connected, so its image $E$ is connected too. $E$ does not meet $\Gamma$, and it contains all points near $\Gamma$ that are not on $\Gamma$. Now let $V$ be a component of the complement of $\Gamma$. It has a boundary point, and this point is on $\Gamma$. So $V$ contains points of $E$, and then all of $E$. This holds for each component, so there is only one.

*Part 1.* A point $z$ near an inner point of $\Gamma$ has an inner point as its nearest point on $\Gamma$, so $z = z_\rho(s)$ with $0 < s < \ell$. Let $s$ be in a compact part of $(0, \ell)$. Let $b_\rho(u)$ be the difference in @eq:plem-comparison for $\sigma = s + u$. Then $|b_\rho| \le M$ by @lem:plem-comparison, and
$$ \frac{1}{2\pi i} \int_\Gamma \frac{d\tau}{\tau - z} = \frac{1}{2\pi i} \int_{-s}^{\ell - s} \frac{du}{u - i\rho} + \frac{1}{2\pi i} \int_{-s}^{\ell - s} b_\rho(u) \, du . $$
The integral $\int_{-s}^{\ell - s} \frac{u + i\rho}{u^2 + \rho^2} \, du$ tends to $\log \frac{\ell - s}{s} \pm \pi i$ for $\rho \to 0\pm$, uniformly for these $s$. The integral of $b_\rho$ tends to the integral of $b_0$, also uniformly: for each $\eta > 0$ we have $b_\rho \to b_0$ uniformly for $|u| \ge \eta$, and the part with $|u| < \eta$ is at most $2 \eta M$. The principal value for $z = t$ gives $\log \frac{\ell - s}{s}$ and the integral of $b_0$, by the argument in part 2 of @prop:plem-principal-value. So the density 1 has the limits $\pm \frac12 + \frac12 S1$. For a general density we take out $\varphi(t)$ as in @eq:plem-nearest. The remaining integral has a density that is 0 at $t$, and @eq:plem-rate-integral holds without a change. The rest of the proof of @thm:plem-sokhotski-plemelj is the same.

*Part 2.* The integral $L(z) = \int_\Gamma \frac{d\tau}{\tau - z}$ has the derivative $\int_\Gamma \frac{d\tau}{(\tau - z)^2} = \frac{1}{z - b} - \frac{1}{z - a}$. Let $\log(z - b)$ be a holomorphic branch in a disc around $a$ that does not contain $b$. In this disc, off $\Gamma$, the function $\log(z - b) - L(z)$ has the derivative $\frac{1}{z - a}$, so it is a branch of $\log(z - a)$ plus a constant. For the density $\varphi(a)$ this gives the claim near $a$.

It remains to look at the density $\varphi_0 = \varphi - \varphi(a)$. We extend the arc a little beyond $a$ and put $\varphi_0 = 0$ on the new piece. Since $\varphi_0(a) = 0$, the new function is in $C^\alpha$ of the longer arc, and its Cauchy integral $\Phi_0$ is the same. But now $a$ is an inner point. By part 1 $\Phi_0$ has limits from both sides at $a$, and they are equal because the jump is $\varphi_0(a) = 0$. So $\Phi_0(z)$ has a limit as $z \to a$.

For $b$ we run through the arc in the other direction. This changes the sign of $\Phi$. Outside the two discs $\Phi$ is bounded near $\Gamma$, because the limits in part 1 are uniform on compact parts of the arc. This gives @eq:plem-end-log.

*Part 3, the pure power.* Let $\eta$ be a function on $\Gamma$ with a continuous derivative in the parameter that is 1 near $a$ and 0 near $b$. First let $\psi = \eta$, and put $\lambda = \frac{1}{1 - e^{-2\pi i\gamma}}$. If we go from the left side of $\Gamma$ around $a$ to the right side, the argument of $z - a$ increases by $2\pi$. So $(z - a)^{-\gamma}$ has the limit $e^{-2\pi i\gamma} (t - a)^{-\gamma}$ from the right. Hence the function $\lambda (z - a)^{-\gamma}$ has the jump $\lambda (1 - e^{-2\pi i\gamma})(t - a)^{-\gamma} = (t - a)^{-\gamma}$. By part 1, used on pieces of $\Gamma$ that do not contain $a$, $\Phi$ has the same jump near $a$. So $G(z) = \Phi(z) - \lambda (z - a)^{-\gamma}$ has a continuous extension to a small disc around $a$ without the point $a$, and by @lem:plem-glue it is holomorphic there. We show that $a$ is a removable singularity. Since $\frac{z - a}{\tau - z} = \frac{\tau - a}{\tau - z} - 1$,
$$ (z - a) \, \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\eta(\tau) (\tau - a)^{1 - \gamma}}{\tau - z} \, d\tau - \frac{1}{2\pi i} \int_\Gamma \eta(\tau) (\tau - a)^{-\gamma} \, d\tau . $$ {#eq:plem-end-multiply}
In the parameter $\tau - a = \gamma(\sigma) - \gamma(0) = \sigma \, q(0, \sigma)$ with $q \ne 0$, so the density $\eta(\tau)(\tau - a)^{1 - \gamma}$ satisfies a Hölder condition with the exponent $1 - \gamma$. It is 0 at $a$. By the proof of part 2 the first integral has a limit as $z \to a$, and this limit is the value of the integral for $z = a$. So $(z - a) \Phi(z) \to 0$, and also $(z - a)^{1 - \gamma} \to 0$. Hence $(z - a) G(z) \to 0$, and by @thm:laur-riemann-removable $G$ is bounded near $a$.

*Part 3, the rest.* In general write $\psi = \psi(a) \eta + \chi$. Then $\chi \in C^\alpha(\Gamma)$ and $\chi(a) = 0$, so $|\chi(\tau)| \le B|\tau - a|^\alpha$, where $B$ may be another number at each place. We show that the integral of $\frac{\omega(\tau)}{\tau - z}$ for the density $\omega(\tau) = \chi(\tau) (\tau - a)^{-\gamma}$ is $O(d^{\alpha - \gamma})$, where $d = |z - a|$ is small. We split $\Gamma$ in three zones.

- For $|\tau - a| < \frac d2$ we have $|\tau - z| \ge \frac d2$. The integral is at most $\frac Bd \int_{|\tau - a| < d/2} |\tau - a|^{\alpha - \gamma} \, |d\tau| \le B d^{\alpha - \gamma}$.
- For $|\tau - a| > 2d$ we have $|\tau - z| \ge \frac12 |\tau - a|$. The integral is at most $B \int_{|\tau - a| > 2d} |\tau - a|^{\alpha - \gamma - 1} \, |d\tau| \le B d^{\alpha - \gamma}$, since $\alpha < \gamma$.
- Let $\Gamma_d$ be the zone $\frac d2 \le |\tau - a| \le 2d$. There $|\omega| \le B d^{\alpha - \gamma}$, and $|\omega(\tau) - \omega(\tau')| \le B d^{-\gamma} |\tau - \tau'|^\alpha$ by the product rule for differences. Let $t$ be a point of $\Gamma$ nearest to $z$. Then $|t - a| \le 2d$. If $|t - a| < \frac d2$, then $|\tau - z| \ge |t - z| \ge \frac d2$ for all $\tau \in \Gamma$, and the integral is at most $B d^{\alpha - \gamma}$. Otherwise $t \in \Gamma_d$, and
$$ \int_{\Gamma_d} \frac{\omega(\tau)}{\tau - z} \, d\tau = \omega(t) \int_{\Gamma_d} \frac{d\tau}{\tau - z} + \int_{\Gamma_d} \frac{\omega(\tau) - \omega(t)}{\tau - z} \, d\tau . $$
Here $|\tau - t| \le |\tau - z| + |z - t| \le 2|\tau - z|$. So the last integral is at most $B d^{-\gamma} \int_{\Gamma_d} |\tau - t|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - \gamma}$. The integral of $\frac{d\tau}{\tau - z}$ over $\Gamma_d$ is bounded. Its real part is the logarithm of a quotient of two distances from $z$, which lie between $\frac d2$ and $3d$. Its imaginary part differs by a bounded number from the one of $\int \frac{du}{u - i\rho}$ over an interval, by @lem:plem-comparison, and this one is at most $\pi$.

Altogether $\Phi(z) = \psi(a) \lambda (z - a)^{-\gamma} + O(1) + O(d^{\alpha - \gamma})$, and $O(1)$ is contained in the last term.
:::

So at an end where the density is not 0, $\Phi$ is not bounded. @fig:plem-ends shows the two kinds of growth.

::: figure fig:plem-ends {fig=n24-plem-ends width=0.72}
The modulus of $\Phi(1 + iy)$ near the end 1 of the segment $[-1, 1]$, over the distance $y$ from the end, for the densities 1 and $\frac{1}{\sqrt{1 - t^2}}$. Both scales are logarithmic. The first one grows like a logarithm and the second one like $y^{-1/2}$.
:::

## The factors at an end

From @eq:plem-end-power we can read the limits on both sides of the arc near $a$. On the left the factor of $\psi(a) \, (t - a)^{-\gamma}$ is @eq:plem-end-factor. On the right we multiply it by $e^{-2\pi i\gamma}$ and get $\lambda - 1$. The sum of both is the factor for $S\varphi$. At the end $b$ let $\varphi(t) = \psi(t) \, (t - b)^{-\gamma}$. If we run through the arc in the other direction, then $\Phi$ and $S\varphi$ change their signs, and left and right change their places.

| density near the end | $\Phi^+$ (left) | $\Phi^-$ (right) | $S\varphi$ on the arc |
| --- | --- | --- | --- |
| $(t - a)^{-\gamma}$ at the first end $a$ | $\frac12 (1 - i \cot \pi\gamma)$ | $\frac12 (-1 - i \cot \pi\gamma)$ | $-i \cot \pi\gamma$ |
| $(t - b)^{-\gamma}$ at the last end $b$ | $\frac12 (1 + i \cot \pi\gamma)$ | $\frac12 (-1 + i \cot \pi\gamma)$ | $i \cot \pi\gamma$ |

For $\gamma = \frac14$ the three factors at $a$ are $\frac12 - \frac i2$, $-\frac12 - \frac i2$ and $-i$. For $\gamma = \frac12$ they are $\frac12$, $-\frac12$ and 0. So for $\gamma = \frac12$ the function $S\varphi$ is less singular at the end than $\varphi$. This case is the most important one for Chapters 7 and 8.

::: example ex:plem-root (The density with a root)
Let $\Gamma = [-1, 1]$ and $\varphi(t) = \sqrt{1 - t^2}$. Let $\sqrt{z^2 - 1}$ be the branch off $[-1, 1]$ that is like $z$ at infinity. Then
$$ \Phi(z) = \frac i2 \big( z - \sqrt{z^2 - 1} \big) , \qquad (S\varphi)(x) = ix . $$ {#eq:plem-root}
To prove this, call the right side $F(z)$. From the left, that is, from above, the root has the limit $i\sqrt{1 - x^2}$ at $x \in (-1, 1)$, and from below $-i\sqrt{1 - x^2}$. So $F^+ - F^- = \frac i2 \cdot (-2i) \sqrt{1 - x^2} = \varphi(x)$. By part 1 of @prop:plem-ends $F - \Phi$ has a continuous extension to the plane without $\pm 1$, and by @lem:plem-glue it is holomorphic there. It is bounded near $\pm 1$, because $F$ is bounded there and $\varphi(\pm 1) = 0$ in part 2. So the singularities are removable. At infinity $F(z) = \frac i2 \cdot \frac{1}{z + \sqrt{z^2 - 1}} \to 0$. By @thm:cif-liouville $F - \Phi = 0$. The sum $F^+ + F^-$ is $ix$.

The formula for $S\varphi$ says $\operatorname{PV} \int_{-1}^1 \frac{\sqrt{1 - t^2}}{t - x} \, dt = -\pi x$. A program that computes the integral gives $\Phi(0.5 \pm 0.1i) = \pm 0.38683 + 0.22138 i$, $\Phi(2) = 0.13397 i$ and $\Phi(-2) = -0.13397 i$, as @eq:plem-root does.
:::

::: example ex:plem-inverse-root (The density with an inverse root)
Let $\varphi(t) = \frac{1}{\sqrt{1 - t^2}}$ on $(-1, 1)$. With the same root
$$ \Phi(z) = \frac{i}{2 \sqrt{z^2 - 1}} , \qquad S\varphi = 0 . $$ {#eq:plem-inverse-root}
The proof is the same: the jump of the right side is $\frac i2 \cdot \frac{2}{i \sqrt{1 - x^2}} = \varphi(x)$. Near each end the difference of both sides grows at most like $|z \mp 1|^{-1/2}$ by part 3 of @prop:plem-ends, used for $\varphi\eta$ with a function $\eta$ as in its proof. So the singularities are removable. On a closed curve $S\varphi = 0$ gives $\varphi = S^2 \varphi = 0$. On an arc the equation $S\varphi = 0$ has the solution $\varphi$, if we allow it to be unbounded at the ends.
:::

::: check chk:plem-arcs
1. Let $\Gamma = [0, 1]$ and $\varphi(t) = t$. How does $\Phi$ behave near 0 and near 1?
2. For which $\gamma \in (0, 1)$ do $\Phi^+$ and $\Phi^-$ have the same modulus near the end $a$, if we take only the leading term?
3. Let $\varphi \in C^\alpha(\Gamma)$ satisfy $S\varphi = \varphi$ at all inner points of the arc. Show that $\varphi = 0$.
:::
