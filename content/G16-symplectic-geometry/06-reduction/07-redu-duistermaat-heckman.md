---
title: The form on nearby reduced spaces
---

The level $c$ of a moment map is a choice. What happens to the reduced space when $c$ moves? For $\mathbb{C}^n$ the answer is @ex:redu-cpn. The manifold stays the same, and its form is multiplied by a factor that is linear in $c$. This section shows that the circle always acts like this.

## A model near one level

Let the circle $S^1 = \mathbb{R}/\mathbb{Z}$ act on $(M, \omega)$ with the moment map $\mu$, and let it act freely on the compact level $Q = \mu^{-1}(c)$. Let $\pi \colon Q \to B = Q/S^1$ be the projection and $\omega_c$ the reduced form. Choose a connection form $\alpha$ on $Q$, so $d\alpha = \pi^*\beta$ as in @eq:redu-curvature. We write $\xi$ for the field of the action.

::: lemma lem:redu-normal-form (The normal form near a free level) {lean="none: Mathlib has no symplectic manifolds and no moment maps"}
Let $Q$ be nonempty. There are an $\varepsilon > 0$ and an equivariant diffeomorphism $\varphi$ from $Q \times (-\varepsilon, \varepsilon)$ to an open neighborhood of $Q$ with $\varphi(x, 0) = x$ and
$$ \mu(\varphi(x, s)) = c + s , \qquad \varphi^*\omega = \pi^*\omega_c - d(s\alpha) . $$ {#eq:redu-normal-form}
Here the circle does not move $s$.
:::

::: proof
Let $\sigma = \pi^*\omega_c - d(s\alpha) = \pi^*\omega_c - ds \wedge \alpha - s\,\pi^*\beta$. For $s = 0$ it is nondegenerate, as $T_xQ$ is the sum of $\ker\alpha$ and the line of $\xi$. So it is symplectic for small $\lvert s\rvert$. Also $\sigma(\xi, \cdot) = ds$.

Choose an invariant metric on $M$. For $x \in Q$ let $Y(x) \in T_xM$ be the vector for which $\omega(Y, \cdot)$ is $-\alpha$ on $T_xQ$ and $0$ on the normal line of $Q$. The field $Y$ is invariant, and $\omega(\xi, Y) = \alpha(\xi) = 1$. Since $\omega(\xi, \cdot) = d\mu$ is $0$ on $T_xQ$, the vector $Y$ is not tangent to $Q$. So $\psi(x, s) = \exp_x(sY(x))$ is a diffeomorphism near $Q \times \{0\}$ (@thm:darb-tubular), and it is equivariant. Its derivative at $(x, 0)$ takes $\partial_s$ to $Y$, so $\psi^*\omega = \sigma$ at the points of $Q \times \{0\}$.

By @cor:darb-equivariant there is an equivariant diffeomorphism $\varphi_0$ near $Q \times \{0\}$ that fixes this set and satisfies $\varphi_0^*\psi^*\omega = \sigma$. Let $\varphi = \psi \circ \varphi_0$. Then $\mu \circ \varphi$ and $c + s$ are both moment maps for $\sigma$, and they agree for $s = 0$. So they are equal.
:::

At the level $c + s$ the reduced form of the model is $\omega_c - s\beta$ on the same manifold $B$. So the reduced forms move along a straight line, and $\beta$ is the direction.

## The theorem of Duistermaat and Heckman

The lemma is about small $s$. The classes of the forms are linear in the level on every interval without a critical value. A map $\mu \colon U \to I$ is *proper* if the preimage of each compact set is compact.

::: theorem thm:redu-duistermaat-heckman (Duistermaat-Heckman) {lean="none: Mathlib has no moment maps and no de Rham cohomology"}
Let $\dim M = 2m + 2$, and let $I$ be an open interval such that $U = \mu^{-1}(I)$ is nonempty, $\mu \colon U \to I$ is proper and the circle acts freely on $U$. Let $c \in I$, and let $M_t = \mu^{-1}(t)/S^1$ with the reduced form $\omega_t$. There are diffeomorphisms $f_t \colon B = M_c \to M_t$ that depend smoothly on $t \in I$, with $f_c = \mathrm{id}$ and
$$ [f_t^*\omega_t] = [\omega_c] - (t - c)[\beta] \quad \text{in } H^2(B) . $$ {#eq:redu-linear-class}
The volume $v(t) = \int_{M_t} \omega_t^m/m!$ is a polynomial in $t$ of degree at most $m$.
:::

::: proof
*The diffeomorphisms.* The circle acts freely, so $d\mu \ne 0$ on $U$. For an invariant metric let $Y = \nabla\mu/\lvert\nabla\mu\rvert^2$. This is an invariant field on $U$ with $d\mu(Y) = 1$. So $\mu$ grows with speed $1$ along its flow. A curve of the flow stays in a compact set $\mu^{-1}([a, b])$ as long as $\mu$ stays in $[a, b] \subset I$. By @prop:vff-escape it exists until $\mu$ reaches the ends of $I$. So the flow gives an equivariant diffeomorphism $F \colon Q \times I \to U$ with $\mu(F(x, t)) = t$ and $F(x, c) = x$. In particular all levels are nonempty. Let $f_t$ be the map of the quotients that $F(\cdot, t)$ induces.

*The classes.* Let $\Omega = F^*\omega$. Then $\Omega(\xi, \cdot) = dt$. The closed form
$$ \Omega + d\bigl( (t - c)\,\alpha \bigr) = \Omega + dt \wedge \alpha + (t - c)\,\pi^*\beta $$ {#eq:redu-corrected-form}
is invariant, and $\xi$ inserted into it gives $dt - dt = 0$. So it is basic, and by @lem:redu-basic-forms it is the pullback of a closed form $\kappa$ on $B \times I$. Let $\kappa_t$ be the restriction of $\kappa$ to $B \times \{t\}$. On $Q \times \{t\}$ the equation says
$$ f_t^*\omega_t = \kappa_t - (t - c)\beta . $$
The inclusions $B \to B \times \{t\} \subset B \times I$ are smoothly homotopic to each other. By @thm:drc-homotopy-invariance the class of $\kappa_t$ does not depend on $t$. For $t = c$ it is $[\omega_c]$.

*The volume.* The forms $f_t^*\omega_t^m$ have no zero and depend continuously on $t$, so they all give the same orientation of $B$. By @prop:stk-exact-zero an integral over $B$ depends only on the classes, so
$$ v(t) = \frac{1}{m!}\int_B \bigl( \omega_c - (t - c)\beta \bigr)^m . $$ {#eq:redu-volume-polynomial}
:::

The function $v$ also gives volumes in $M$. By @eq:redu-corrected-form the form $\Omega^{m+1}/(m+1)!$ is, up to sign, $dt \wedge \alpha \wedge (\kappa - (t-c)\beta)^m/m!$. The integral of $\alpha$ over each orbit is $1$. So
$$ \operatorname{vol}\bigl( \mu^{-1}(J) \bigr) = \int_J v(t)\,dt $$ {#eq:redu-pushforward}
for each interval $J \subset I$. For $m = 0$ the number $v$ is the count of the orbits in a level, and we are back at the theorem of Archimedes @eq:momt-zone. This is the content of the **[[duistermaat-heckman-theorem|Duistermaat-Heckman theorem]]**: the volume that $\mu$ carries to the line has a density which is a polynomial between critical values.

::: example ex:redu-projective-levels (Spheres that grow)
On $\mathbb{C}P^2$ let the circle act by $t \cdot [z_0 : z_1 : z_2] = [z_0 : e^{-2\pi it}z_1 : e^{-2\pi it}z_2]$. For $\lvert z\rvert = 1$ the moment map is $\mu = \pi(\lvert z_1\rvert^2 + \lvert z_2\rvert^2)$, with the image $[0, \pi]$. The value $0$ belongs to the fixed point $[1 : 0 : 0]$ and the value $\pi$ to a fixed line. Between them the action is free, and $M_t$ is $\mathbb{C}P^1$ with the area $t$ (@exr:redu-scaled-fs). The area is linear in $t$, and $\int_0^\pi t\,dt = \frac{\pi^2}{2}$ is the volume of $\mathbb{C}P^2$ (@fig:redu-levels).
:::

::: figure fig:redu-levels {fig=g16-redu-levels width=0.95}
The levels of the circle action on $\mathbb{C}P^2$. (a) The reduced space at the level $t$ is a sphere of area $t$. (b) The density $v(t) = t$. The shaded area is the volume of $\{\mu \le t\}$.
:::

The program tests the density by sampling. If the coordinates of $z \in \mathbb{C}^3$ are independent normal numbers, the squares $\lvert z_j\rvert^2$ are independent and have an exponential distribution. The point $[z]$ is spread evenly over $\mathbb{C}P^2$.

```go file=examples/G16/reduction/reduction.go region=levels
// LevelVolumes cuts the image [0, pi] of mu into k equal parts. It returns
// the volume over each part, divided by its length, from n random points.
func LevelVolumes(rng *rand.Rand, n, k int) []float64 {
    v := make([]float64, k)
    weight := math.Pi * float64(k) / (2 * float64(n))
    for range n {
        a, b, c := rng.ExpFloat64(), rng.ExpFloat64(), rng.ExpFloat64()
        mu := (b + c) / (a + b + c) // the moment map, divided by pi
        v[min(k-1, int(mu*float64(k)))] += weight
    }
    return v
}
```

With $200000$ points and $4$ parts, the four values are within $0.03$ of the values $\frac{\pi}{8}, \frac{3\pi}{8}, \frac{5\pi}{8}, \frac{7\pi}{8}$ in the middle of the parts.

## Integrals that come from fixed points

On the unit sphere $\sigma = d\theta \wedge dh$ in the notation of @ex:momt-sphere. So for $t \ne 0$
$$ \int_{S^2} e^{th}\,\sigma = 2\pi \int_{-1}^1 e^{th}\,dh = \frac{2\pi}{t}\bigl( e^t - e^{-t} \bigr) . $$ {#eq:redu-sphere-integral}
The right side sees only the two poles, that is, the fixed points of the rotation. This is a general fact, which we state without proof. Let the circle act on a closed manifold $M$ of dimension $2n$ with the moment map $H$ and with isolated fixed points $p$. Near $p$ there are Darboux coordinates with $H = H(p) + \pi\sum_j k_j\lvert z_j\rvert^2$ and nonzero integers $k_j = k_j(p)$. Then for $t \ne 0$
$$ \int_M e^{tH}\,\frac{\omega^n}{n!} = \sum_p \frac{e^{tH(p)}}{\prod_j\bigl( -t\,k_j(p) \bigr)} . $$ {#eq:redu-exact-integral}
This is the stated formula of Duistermaat and Heckman [@duistermaatheckman1982]. For $H = 2\pi h$ on the sphere, the integer is $-1$ at the north pole and $1$ at the south pole. The formula gives $(e^{2\pi t} - e^{-2\pi t})/t$, which is @eq:redu-sphere-integral with $2\pi t$ in place of $t$.

::: check chk:redu-duistermaat-heckman
1. For the diagonal circle on $\mathbb{C}^3$, how does the volume of the reduced space depend on the level?
2. Let $M_t$ have dimension $2$, and let its areas at the levels $1$ and $2$ be $5$ and $3$. What is the area at the level $\frac32$ if the circle acts freely between them and $\mu$ is proper there?
3. In @ex:redu-projective-levels, what is $\int_B \beta$?
:::
