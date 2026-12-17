---
title: Homeomorphisms of the circle
---

Chapter 1 showed that a map of the circle has a lift to the line and an integer degree. This section studies the homeomorphisms of degree $1$. Their lifts are the increasing maps of the line that commute with the translation by $1$. We meet the Arnold family, the model of a kicked oscillator, and the Prüfer angle of N4 as a circle map.

## Lifts of degree one

We keep the notation of @sec:orb-circle. The circle is $\mathbb{S} = \mathbb{R}/\mathbb{Z}$, with the projection $\pi \colon \mathbb{R} \to \mathbb{S}$. A continuous map $f$ of the circle has a lift $F$ with $\pi \circ F = f \circ \pi$ (@prop:orb-lift-exists), and $F(x + 1) = F(x) + \deg f$ (@def:orb-degree). A homeomorphism has the degree $1$ or $-1$, and the reflection $x \mapsto -x$ has the degree $-1$.

::: definition def:rotn-circle-homeomorphism (Circle homeomorphism)
A **circle homeomorphism** is a homeomorphism $f \colon \mathbb{S} \to \mathbb{S}$ of degree $1$.
:::

The degree $1$ says that $f$ keeps the orientation: as $x$ goes once around the circle in the positive sense, so does $f(x)$. Every homeomorphism of degree $-1$ is a circle homeomorphism followed by the reflection, so we lose little by this choice. In this chapter the words "circle homeomorphism" always include the degree $1$. The next lemma describes the lifts.

::: lemma lem:rotn-lift (Lifts of circle homeomorphisms)
1. Let $F$ be a lift of a circle homeomorphism $f$. Then $F$ is an increasing homeomorphism of $\mathbb{R}$ with $F(x + 1) = F(x) + 1$. For all integers $n$ and $m$, the map $F^n$ is a lift of $f^n$ and $F^n(x + m) = F^n(x) + m$.
2. Conversely, let $F \colon \mathbb{R} \to \mathbb{R}$ be continuous and increasing, with $F(x + 1) = F(x) + 1$. Then $F$ is the lift of a circle homeomorphism.
:::

::: proof
1. The equation $F(x + 1) = F(x) + 1$ is @eq:orb-degree with $d = 1$. Let $F(x) = F(y)$. Then $f(\pi(x)) = f(\pi(y))$, so $\pi(x) = \pi(y)$, and $y = x + k$ for an integer $k$. Then $F(y) = F(x) + k$, so $k = 0$. A continuous map of $\mathbb{R}$ that is one to one is strictly monotone, by the intermediate value theorem (@thm:intermediate-value). Since $F(x + 1) > F(x)$, the map $F$ increases. It tends to $\pm\infty$ at $\pm\infty$, so it is onto, and its inverse is continuous because it is monotone and onto. From $f \circ \pi \circ F^{-1} = \pi \circ F \circ F^{-1} = \pi$ we get $\pi \circ F^{-1} = f^{-1} \circ \pi$, so $F^{-1}$ is a lift of $f^{-1}$. A composition of lifts is a lift of the composition, which gives the claims about $F^n$ by induction.
2. Set $f(\pi(x)) = \pi(F(x))$. This is well defined, since $F(x + k) = F(x) + k$ for every integer $k$. It is continuous, because $\pi$ is continuous and open. The map $F^{-1}$ has the same properties as $F$ and defines the inverse of $f$ in the same way. So $f$ is a homeomorphism with the lift $F$, and its degree is $1$.
:::

The lifts of $f$ are $F + k$ with $k \in \mathbb{Z}$. For a lift $F$ and any $n \ge 1$, the function $F^n(x) - x$ has the period $1$, since $F^n(x + 1) - (x + 1) = F^n(x) - x$. It measures how far the point $x$ is carried in $n$ steps, counted on the line, so we call it the *displacement* of $F^n$.

@fig:rotn-lift shows the lift $F(x) = x + 0.2 + 0.1 \sin 2\pi x$. Its graph is the graph of $x + 0.2$ with a periodic ripple. The displacement $F(x) - x$ takes its values in $[0.1, 0.3]$, so the map moves every point forward, by at least $0.1$ and at most $0.3$ of a turn.

::: figure fig:rotn-lift {fig=n10-rotn-lift panels=2 width=1.0}
A circle homeomorphism and its lift. (a) The lift $F(x) = x + 0.2 + 0.1 \sin 2\pi x$ on $[0, 2]$ with the dashed line $y = x$. It is increasing, since $F'(x) \ge 1 - 0.2\pi = 0.37$, and $F(x + 1) = F(x) + 1$. (b) The map $f$ on the circle, drawn as $F(x) \bmod 1$ on $[0, 1)$, with one jump where $F$ crosses $1$, at $x = 0.8720$.
:::

Every rotation $R_\alpha$, with the lift $x + \alpha$, is a circle homeomorphism. So is the map with the lift $x + a + b \sin 2\pi x$ when $2\pi |b| \le 1$. Its derivative $1 + 2\pi b \cos 2\pi x$ is $\ge 0$ and vanishes at most at one point in each interval of length $1$, so the lift increases. A circle homeomorphism that is differentiable, with a differentiable inverse, is a *circle diffeomorphism*. Its lift has $F' > 0$ everywhere.

## The Arnold family

An oscillator, such as a heart cell, a pendulum clock or a firefly, runs through its cycle at its own pace. Let $x \in \mathbb{S}$ be its phase, the fraction of the cycle it has completed. Kick the oscillator at regular times. Between two kicks the phase advances by a fixed amount $\omega$, and each kick moves the phase by an amount that depends on the phase at which the kick arrives. The phase at the kicks then follows a circle map. The simplest choice of the shift is a multiple of $\sin 2\pi x$.

::: definition def:rotn-arnold-family (Arnold family)
For $\omega \in \mathbb{R}$ and $0 \le K \le 1$, let
$$ F_{\omega, K}(x) = x + \omega + \frac{K}{2\pi} \sin 2\pi x . $$ {#eq:rotn-arnold}
The circle maps $f_{\omega, K}$ with these lifts form the **Arnold family**.
:::

The derivative $F_{\omega, K}'(x) = 1 + K \cos 2\pi x$ is at least $1 - K \ge 0$. It vanishes only at the points $x \equiv \frac12$, and only when $K = 1$. So $F_{\omega, K}$ is increasing, and by @lem:rotn-lift every $f_{\omega, K}$ is a circle homeomorphism. For $K < 1$ the derivative is positive and $f_{\omega, K}$ is a diffeomorphism. For $K = 1$ the inverse is not differentiable at the image of $\frac12$, where it has an infinite slope, and $f_{\omega, 1}$ is a homeomorphism, not a diffeomorphism. For $K > 1$ the lift decreases near $\frac12$, and the map is no longer one to one. The number $\omega$ enters only modulo $1$: $f_{\omega + 1, K} = f_{\omega, K}$, while the lift grows by $1$. For $K = 0$ the family is the family of rotations.

How many cycles does the oscillator complete per kick, on average? With no kicks the answer is $\omega$. With kicks it is the rotation number of @sec:rotn-rotation-number. @sec:rotn-staircase shows that it is a rational number on whole intervals of $\omega$: the oscillator locks onto the rhythm of the kicks.

## The Prüfer angle as a circle map

Circle homeomorphisms also come from differential equations. Let $p > 0$ and $Q$ be continuous functions with the period $T > 0$, and take the Prüfer angle of a solution of $(p y')' + Q y = 0$, as in @def:strm-pruefer of N4. It solves the equation
$$ \theta' = \frac{\cos^2 \theta}{p(t)} + Q(t) \sin^2 \theta $$
of @eq:strm-pruefer, whose right side has the period $\pi$ in $\theta$ and the period $T$ in $t$. Let $\Theta(s)$ be the value at $t = T$ of the solution with $\theta(0) = s$, and set $F(x) = \Theta(\pi x)/\pi$.

The map $F$ is continuous, since solutions depend continuously on their initial values. It is increasing: two solutions cannot meet, by uniqueness, so they keep their order, as in @lem:strm-angle-comparison. The function $\theta + \pi$ solves the equation whenever $\theta$ does, so $\Theta(s + \pi) = \Theta(s) + \pi$, and $F(x + 1) = F(x) + 1$. By @lem:rotn-lift, $F$ is the lift of a circle homeomorphism, the *Prüfer map* of the equation. Since the coefficients have the period $T$, the iterate $F^n$ sends $\theta(0)/\pi$ to $\theta(nT)/\pi$. By N4, the solution $y$ vanishes exactly when $\theta$ crosses a multiple of $\pi$, and the angle crosses each such level upward and once. So the number of zeros of $y$ in $(0, nT]$ differs from $(\theta(nT) - \theta(0))/\pi = F^n(x) - x$ by at most $1$. The Prüfer map counts the oscillations of the solutions, and @exr:rotn-pruefer-zeros turns this into the mean number of zeros per period.

::: check chk:rotn-homeomorphisms
1. Which of the lifts $x + \frac12 \sin 2\pi x$, $x + \frac{1}{2\pi} \cos 2\pi x$ and $2x$ belong to circle homeomorphisms?
2. Let $F$ be a lift of a circle homeomorphism with $F(0) = 0.3$. What are $F(2)$ and $F^{-1}(1.3)$?
3. For which $\omega$ does the map $f_{\omega, 1}$ of the Arnold family send $0$ to $0$?
:::
