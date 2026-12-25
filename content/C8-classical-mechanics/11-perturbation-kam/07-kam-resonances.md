---
title: Resonances and chaos
---

The KAM theorem speaks about the tori that survive. Here we look at the places where tori break. Near each resonance the system looks like a pendulum, and the pendulum shows how large the damage is.

## The resonance as a pendulum

Let $\langle z, \nu(I_*)\rangle = 0$ for a vector $z \in \mathbb{Z}^n$, $z \ne 0$. Near $I_*$ the angle $\psi = \langle z, \varphi\rangle$ is slow. The other combinations of the angles are fast, and by averaging only the terms of $H_1$ that depend on $\psi$ remain. We keep the largest of them.

::: proposition prop:kam-resonance-pendulum (Near a resonance)
Let $\langle z, \nu(I_*)\rangle = 0$, let $c \ne 0$, and let
$$ \bar H(\varphi, I) = H_0(I) + \varepsilon c\cos\langle z, \varphi\rangle , \qquad a = \Bigl\langle z, \frac{\partial^2H_0}{\partial I^2}(I_*)z\Bigr\rangle \ne 0 . $$ {#eq:kam-resonant}

1. The line $I = I_* + Jz$ is invariant. On it, $\psi = \langle z, \varphi\rangle$ and $J$ satisfy Hamilton's equations with the function
$$ \mathcal{K}(\psi, J) = H_0(I_* + Jz) + \varepsilon c\cos\psi = H_0(I_*) + \tfrac12aJ^2 + \varepsilon c\cos\psi + O(J^3) . $$ {#eq:kam-pendulum}

2. For small $\varepsilon > 0$ the point $J = 0$, $\cos\psi = -\operatorname{sign}(ac)$ is a center. The small oscillations about it have the frequency $\sqrt{\varepsilon\lvert ac\rvert}$.
3. For small $\varepsilon > 0$ the separatrix through the saddle encloses the center, and its greatest width in $J$ is
$$ 4\sqrt{\varepsilon\Bigl\lvert\frac ca\Bigr\rvert} + O(\varepsilon) . $$ {#eq:kam-width}
:::

::: lean prop:kam-resonance-pendulum
:::

You prove this in @exr:kam-resonance-pendulum. The width is of the order $\sqrt\varepsilon$, although the perturbation has the size $\varepsilon$. So a resonance destroys tori in a layer that is much thicker than one expects from @eq:kam-trivial. The motion in the layer is slow: its period is of the order $1/\sqrt\varepsilon$.

For an analytic $H_1$ the coefficients $c = c_z$ decay exponentially with $\lvert z\rvert$. So the layers of high resonances are thin, and their total size is small. This agrees with claim 2 of @thm:kam-kam.

::: example ex:kam-rotor-resonances (The islands of the rotor)
The kicks of @eq:kam-rotor-hamiltonian have the Fourier series $\sum_m\delta(t - m) = 1 + 2\sum_{m \ge 1}\cos 2\pi mt$. So
$$ H = \frac{p^2}2 + K\sum_{m \in \mathbb{Z}}\cos(q - 2\pi mt) . $$ {#eq:kam-rotor-fourier}
Each term is a resonance at $p = 2\pi m$ with $a = 1$ and $\varepsilon c = K$. The proposition predicts a width of $4\sqrt K$. We measure the main island on the line $q = \pi$:

| $K$ | 0.1 | 0.3 | 0.5 | 0.7 |
| --- | --- | --- | --- | --- |
| width from orbits | 1.25 | 2.13 | 2.69 | about 3 |
| $4\sqrt K$ | 1.26 | 2.19 | 2.83 | 3.35 |

The formula is good for small $K$. For larger $K$ a chaotic layer eats the edge of the island.
:::

@fig:kam-islands compares the orbits with the pendulum.

::: figure fig:kam-islands {fig=c8-kam-islands width=0.95}
The main island of the kicked rotor. (a) Orbits for $K = 0.3$ and the separatrices of the pendulum (accent) at $p = 0$ and at $p = 2\pi$. (b) The width on the line $q = \pi$ from orbits (points) and the prediction $4\sqrt K$ (accent). The dashed line marks the distance $2\pi$ of neighboring resonances.
:::

## Overlap

Chirikov asked when the separate pendulums stop being separate [@chirikov1979]. The resonances of the rotor have the distance $2\pi$. Their islands touch, in the pendulum picture, when
$$ 4\sqrt K = 2\pi , \qquad K = \frac{\pi^2}4 \approx 2.47 . $$ {#eq:kam-chirikov}
Beyond this value an orbit can pass from one resonance to the next. This is a rule and not a theorem. The true value is near $0.97$, so the rule is too optimistic about order. It ignores the resonances between the main ones, such as the one at $p = \pi$, and it ignores the chaotic layers at the separatrices. Its strength is that it gives a quick estimate where nothing else does.

## Chaos in a smooth potential

Do real systems behave like the rotor? Hénon and Heiles studied the motion of a star in a galaxy with the model
$$ H = \tfrac12(p_1^2 + p_2^2 + x^2 + y^2) + x^2y - \tfrac13y^3 $$ {#eq:kam-henon-heiles}
and looked for a second integral [@henon1964]. They drew the points where orbits cross the surface $x = 0$. At the energy $1/12$ the points seemed to lie on curves, as if there were a second integral. At the energy $1/8$ there were curves and also a region where the points of one orbit were scattered. At the energy $1/6$, the greatest energy with bounded motion, almost all points were scattered. The energy plays the role of $\varepsilon$, since the cubic terms are small for small $x$ and $y$. By @prop:kam-section-area each picture belongs to a map that preserves area, so the pictures look like those of the rotor. The double pendulum of @fig:lagm-chaos is another example.

## The gaps in higher dimensions

An energy surface has the dimension $2n - 1$, and an invariant torus has the dimension $n$. For $n = 2$ these are $3$ and $2$. So a torus divides the energy surface, and an orbit between two tori can never leave. In this case the KAM theorem gives stability for all initial points, even for those in the gaps, if $H$ satisfies a nondegeneracy condition on each energy surface.

For $n \ge 3$ the dimensions are $5$ and $3$, or worse. A torus of dimension $3$ does not divide a space of dimension $5$, as a curve does not divide $\mathbb{R}^3$. The gaps form a connected network. Arnold gave an example of a system in which an orbit moves through the network, so its action changes by a fixed amount, however small the perturbation is [@arnold1964]. This motion is called Arnold diffusion. Whether it occurs in typical systems is a hard problem.

::: check chk:kam-resonances
1. Find $z$, $a$ and the width of the layer for $H_0 = \frac12(I_1^2 + I_2^2)$ and $\varepsilon H_1 = \varepsilon\cos(\varphi_1 - \varphi_2)$. In which direction do the actions move?
2. Chirikov's rule for $H = \frac12p^2 + \varepsilon\cos q + \varepsilon\cos(q - t)$: at which $\varepsilon$ do the islands touch?
3. Why can $a$ be $0$ although @eq:kam-nondegenerate holds?
:::
