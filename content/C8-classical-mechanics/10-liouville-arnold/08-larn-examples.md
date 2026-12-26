---
title: The pendulum, central fields and resonance
---

## The pendulum

Let $H = \frac12p^2 - \cos q$ on the cylinder. We use $\kappa = \sqrt{(1 + E)/2}$, the modulus that Chapter 1 calls $k$, and the integral $K(\kappa) = \int_0^{\pi/2}du/\sqrt{1 - \kappa^2\sin^2u}$ of @eq:nwtn-k.

::: proposition prop:larn-pendulum (Action of the pendulum)
For $-1 < E < 1$ the action of the oscillation is
$$ I(E) = \frac8\pi\int_0^{\pi/2}\frac{\kappa^2\cos^2u}{\sqrt{1 - \kappa^2\sin^2u}}\,du , $$ {#eq:larn-pendulum-action}
and $T(E) = 2\pi\,dI/dE = 4K(\kappa)$. As $E \to 1$, $I(E) \to 8/\pi = 2.546479\ldots$ For $E > 1$ each of the two rotations has the action $\frac1{2\pi}\int_{-\pi}^\pi\sqrt{2(E + \cos q)}\,dq$, up to the sign, and it tends to $4/\pi$ as $E \to 1$.
:::

::: proof
The amplitude $A$ has $E = -\cos A$ and $\kappa = \sin(A/2)$. By symmetry $I = \frac4{2\pi}\int_0^A\sqrt{2(\cos q - \cos A)}\,dq$. Substitute $\sin(q/2) = \kappa\sin u$ as in the proof of @prop:nwtn-pendulum-period. The root becomes $2\kappa\cos u$, and $dq = 2\kappa\cos u\,du/\sqrt{1 - \kappa^2\sin^2u}$. This gives @eq:larn-pendulum-action. The formula for $T$ is @cor:larn-period with @prop:nwtn-pendulum-period.

The integrand is between $0$ and $\cos^2u/\sqrt{1 - \sin^2u} = \cos u$ for $0 \le \kappa \le 1$. So it is continuous in $(\kappa, u)$ on $[0, 1] \times [0, \frac\pi2]$, with the value $0$ for $u = \frac\pi2$. Hence the limit goes under the integral, and it is $\frac8\pi\int_0^{\pi/2}\cos u\,du = \frac8\pi$. In the last formula the integrand converges uniformly to $\sqrt{2(1 + \cos q)} = 2\cos(q/2)$. Its integral over $[-\pi, \pi]$ is $8$.
:::

::: lean prop:larn-pendulum
:::

So the area inside the separatrix is $16$, as in @eq:hmec-sixteen. At the separatrix the action jumps from $8/\pi$ to $4/\pi$, because the curve splits into two curves that enclose half of the area each, down to $p = 0$. There are no action-angle variables on a neighborhood of the separatrix. The period tends to infinity from both sides (@fig:larn-pendulum-action, @fig:larn-period).

::: figure fig:larn-pendulum-action {fig=c8-larn-pendulum-action width=0.85}
The action of the pendulum against the energy. For oscillations it grows from $0$ to $8/\pi = 2.546479$. For one rotation (dashed) it starts at $4/\pi = 1.273240$. The slope is $T/(2\pi)$, and it is infinite at $E = 1$.
:::

The integral $K$ is computed with two means. For $0 < b_0 \le a_0$ let $a_{j + 1} = \frac12(a_j + b_j)$ and $b_{j + 1} = \sqrt{a_jb_j}$. Both sequences converge to the same limit, the arithmetic-geometric mean of $a_0$ and $b_0$. Gauss proved that $K(\kappa) = \pi/(2a)$, where $a$ is this limit for $a_0 = 1$, $b_0 = \sqrt{1 - \kappa^2}$ [@cox1984]. N5 has a proof.

::: algorithm alg:larn-agm (The integral $K$ by two means)
1. input: a modulus $\kappa$ with $0 \le \kappa < 1$
2. put $a = 1$ and $b = \sqrt{(1 - \kappa)(1 + \kappa)}$
3. while $a - b > 10^{-15}a$: replace $(a, b)$ by $\bigl( \frac12(a + b), \sqrt{ab} \bigr)$, with the old values on the right
4. return $\pi/(2a)$
:::

```go file=examples/C8/actionangle/actionangle.go region=agm
a, b := 1.0, math.Sqrt((1-x)*(1+x))
n := 0
for a-b > 1e-15*a && n < 60 {
    a, b = (a+b)/2, math.Sqrt(a*b)
    n++
}
return math.Pi / (2 * a), n
```

The new difference is $\frac12(\sqrt a - \sqrt b)^2 \le (a - b)^2/(8b)$. So the number of correct digits about doubles in each step. For $\kappa = 1$ the start is $b = 0$, and $a$ would go to $0$. The integral diverges there.

::: example ex:larn-pendulum (The pendulum with the amplitude $\pi/2$)
Here $E = 0$ and $\kappa = 1/\sqrt2$. The means are

| Step | $a$ | $b$ | $\pi/(2a)$ |
| --- | --- | --- | --- |
| 0 | 1 | 0.7071067812 | 1.570796 |
| 1 | 0.8535533906 | 0.8408964153 | 1.840302 |
| 2 | 0.8472249029 | 0.8472012667 | 1.854049 |
| 3 | 0.8472130848 | 0.8472130848 | 1.854075 |

So $K = 1.854075$ and $T = 4K = 7.416299$. Now we use areas. @alg:larn-action with $64$ nodes and @alg:larn-frequency with $h = 10^{-4}$ give these values:

| $E$ | $I(E)$ | $4K(\kappa)$ | $2\pi\,dI/dE$ |
| --- | --- | --- | --- |
| $-0.9$ | 0.100637 | 6.364014 | 6.364014 |
| $-0.5$ | 0.517316 | 6.743001 | 6.743001 |
| $0$ | 1.078705 | 7.416299 | 7.416299 |
| $0.5$ | 1.711048 | 8.626063 | 8.626063 |
| $0.9$ | 2.330173 | 11.633349 | 11.633349 |

Even $16$ nodes give the action with an error below $10^{-11}$ for these energies.
:::

::: figure fig:larn-period {fig=c8-larn-period width=0.85}
The period of the pendulum against the energy. The curve is $4K(\kappa)$ for the oscillations and $2\kappa_1K(\kappa_1)$ with $\kappa_1^2 = 2/(1 + E)$ for the rotations. The dots are $2\pi\,dI/dE$ from areas. The program checks that they agree to $10^{-6}$. At $E = 1$ the period is infinite.
:::

## Central fields

::: proposition prop:larn-central-frequencies (Actions and frequencies of a central field) {lean="none: it takes the action-angle variables from the theorem on them, which is not in Lean"}
In the plane, let $M > 0$, and let $r_{\min} < r_{\max}$ be turning points with $U_{\mathrm{eff}} = E$ and $U_{\mathrm{eff}}' \ne 0$ at both, and $U_{\mathrm{eff}} < E$ between them. The states with these $E$, $M$ and $r_{\min} \le r \le r_{\max}$ form an invariant torus. Its actions are
$$ I_\theta = M , \qquad I_r = \frac1\pi\int_{r_{\min}}^{r_{\max}}\sqrt{2m\bigl( E - U_{\mathrm{eff}}(r) \bigr)}\,dr . $$ {#eq:larn-radial-action}
Let $T_r$ be the time from one nearest point to the next, and let $\Delta\theta$ be the growth of $\theta$ in this time. Then the frequencies are
$$ \nu_r = \frac{2\pi}{T_r} , \qquad \nu_\theta = \frac{\Delta\theta}{T_r} . $$ {#eq:larn-central-frequencies}
:::

::: proof
The states form the product of a closed curve in the plane of $(r, p_r)$ and the circle of $\theta$. This product is compact, connected and a component of a level set of $(H, M)$. By @ex:larn-central all its points are regular.

The flow of $M = p_\theta$ adds $s$ to $\theta$. The flow of $H$ for the time $T_r$ brings $(r, p_r)$ back and adds $\Delta\theta$ to $\theta$. So the vectors $v_r = (T_r, -\Delta\theta)$ and $v_\theta = (0, 2\pi)$ are in $\Gamma$, for the integrals $(H, M)$. They are a basis. If $(\tau_1, \tau_2) \in \Gamma$, then $(r, p_r)$ comes back after the time $\tau_1$, so $\tau_1$ is a multiple of $T_r$. After we subtract a multiple of $v_r$ we have $\tau_1 = 0$, and then $\tau_2 \in 2\pi\mathbb{Z}$.

On the curve of $v_\theta$ only $\theta$ moves, once around, and $I_\theta = \frac1{2\pi}\oint M\,d\theta = M$. On the curve of $v_r$ the pair $(r, p_r)$ runs once around its curve, and $\theta$ returns without a turn. So $2\pi I_r = \oint p_r\,dr$, and this is twice the integral of $\sqrt{2m(E - U_{\mathrm{eff}})}$. By @eq:larn-action-derivative,
$$ dI_r = \frac{T_r}{2\pi}\,dE - \frac{\Delta\theta}{2\pi}\,dM , \qquad dI_\theta = dM . $$ {#eq:larn-central-derivatives}
Insert this in $dE = \nu_r\,dI_r + \nu_\theta\,dI_\theta$ and compare the coefficients of $dE$ and $dM$.
:::

::: example ex:larn-rosette (The rosette)
Let $m = 1$, $U = -1/r - 0.05/r^2$, $M = 1.2$ and $E = -0.33$, the orbit of @fig:nwtn-rosette with $r_{\min} = 1$ and $r_{\max} = 67/33$. @alg:larn-action gives $I_r = 0.073331$. The radial period is $T_r = 11.718283$, so $\nu_r = 0.536187$. From @exr:nwtn-rosette, $\Delta\theta = 2\pi\sqrt{72/67}$. So $\nu_\theta/\nu_r = \sqrt{72/67} = 1.036642$ and $\nu_\theta = 0.555834$. The ratio is irrational. So the orbit is dense in its torus, and the curve in the plane is dense in the ring $1 \le r \le 67/33$ (@fig:larn-central).
:::

::: figure fig:larn-central {fig=c8-larn-central width=0.95}
The rosette orbit. (a) In the plane it fills the ring between $r = 1$ and $r = 67/33$. (b) The torus with $\theta$ as the long angle and the curve of $(r, p_r)$ as cross-section, seen from the side, and a part of the orbit on it. The ring is the torus seen from above.
:::

## The Kepler problem

::: proposition prop:larn-kepler-degenerate (The Kepler problem is degenerate)
Let $U = -k/r$ with $k > 0$, in the plane, and let $M > 0$ and $-\frac{mk^2}{2M^2} < E < 0$. Then
$$ I_r + I_\theta = \sqrt{\frac{mk^2}{-2E}} , \qquad E(I_r, I_\theta) = -\frac{mk^2}{2(I_r + I_\theta)^2} , \qquad \nu_r = \nu_\theta = \frac{2\pi}T . $$ {#eq:larn-kepler-energy}
So all motions on these tori are periodic, and $\det(\partial^2E/\partial I_i\,\partial I_j) = 0$.
:::

::: proof
By @thm:nwtn-kepler-orbit the orbit is an ellipse with the center of force in a focus, so $\Delta\theta = 2\pi$ and $T_r = T$. With $a = k/(-2E)$ and @prop:nwtn-third-law, $T/(2\pi) = \sqrt{ma^3/k} = \sqrt m\,k\,(-2E)^{-3/2}$. So @eq:larn-central-derivatives becomes
$$ dI_r = \sqrt m\,k\,(-2E)^{-3/2}\,dE - dM = d\bigl( \sqrt m\,k\,(-2E)^{-1/2} - M \bigr) . $$
The set of the pairs $(E, M)$ is connected, so $I_r = \sqrt m\,k\,(-2E)^{-1/2} - M + c$ with a constant $c$. Fix $M$ and let $E \to -mk^2/(2M^2)$. The orbit tends to a circle. In @eq:larn-radial-action the interval and the integrand tend to $0$, so $I_r \to 0$. The formula tends to $c$. So $c = 0$. The energy depends only on $I_r + I_\theta$. So its two partial derivatives are equal, and all its second derivatives are equal too.
:::

::: lean prop:larn-kepler-degenerate
:::

For the running orbit $m = k = 1$, $E = -0.28$ and $M = 1.2$. So $I_r + I_\theta = 1/\sqrt{0.56} = 1.336306$ and $I_r = 0.136306$. The frequency is $0.56^{3/2} = 0.419066$, which is $2\pi/14.993321$.

In space there is a third action. With spherical coordinates the actions are $I_r$, $I_\vartheta = M - \lvert M_3\rvert$ and $I_\varphi = M_3$, and the energy depends only on $I_r + I_\vartheta + \lvert I_\varphi\rvert$ [@goldsteinpoolesafko2002, Chapter 10]. So for $M_3 > 0$ all three frequencies are equal. In other angles most of them are $0$. The Delaunay variables of @def:hjac-delaunay have the actions $\Lambda = I_r + I_\vartheta + \lvert I_\varphi\rvert$, $M$ and $M_3$. In them the energy is $-mk^2/(2\Lambda^2)$, and the frequency vector is $(2\pi/T, 0, 0)$. Both descriptions are right. They differ by a matrix in $\mathrm{GL}_3(\mathbb{Z})$, as in claim 3 of @thm:larn-liouville-arnold. In the plane the change is $(\varphi_r, \varphi_\theta) \mapsto (\varphi_r, \varphi_\theta - \varphi_r)$, with the actions $(I_r + I_\theta, I_\theta)$.

There is a reason for this degeneracy. The Kepler problem has more integrals than $n$, for example the Runge-Lenz vector (@def:nwtn-runge-lenz), so its orbits lie on sets smaller than the tori.

## Resonance and the frequency map

::: definition def:larn-resonant (Resonant torus) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
An invariant torus is a **resonant torus** if its frequency vector is resonant: $\langle z, \nu\rangle = 0$ for some $z \in \mathbb{Z}^n$, $z \ne 0$.
:::

This does not depend on the choice of the angles, since $\langle z, A\nu\rangle = \langle A^{\mathsf T}z, \nu\rangle$. On a resonant torus no orbit is dense. For $n = 2$ and $\nu \ne 0$ all its orbits are closed.

::: definition def:larn-frequency-map (Frequency map)
In action-angle variables on $W$ the map
$$ \nu \colon D \to \mathbb{R}^n , \qquad \nu(I) = \frac{\partial E}{\partial I}(I) $$ {#eq:larn-frequency-map}
is the **frequency map**. The system is nondegenerate on $D$ if $\det(\partial\nu_i/\partial I_j) = \det(\partial^2E/\partial I_i\,\partial I_j) \ne 0$ at each point of $D$.
:::

::: lean def:larn-frequency-map
:::

::: proposition prop:larn-resonant-dense (Resonant tori in a nondegenerate system)
Let $n \ge 2$, and let the system be nondegenerate on $D$. Then the set of the $I \in D$ with resonant $\nu(I)$ is dense in $D$ and has measure zero.
:::

::: proof
By @thm:inverse-function the map $\nu$ is a local diffeomorphism. So $D$ is a countable union of open balls $D_k$ on which $\nu$ is a diffeomorphism onto an open set. The resonant vectors form the union of the countably many hyperplanes $\langle z, \nu\rangle = 0$. This union has measure zero, and by @prop:pou-measure-zero-invariant its inverse image in $D_k$ has measure zero too. It is dense in $\mathbb{R}^n$, since it contains all vectors with rational entries. So its inverse image is dense.
:::

::: lean prop:larn-resonant-dense
:::

For $n = 1$ the only resonant frequency is $0$, and the density fails.

::: example ex:larn-frequency-maps (Three systems)
Uncoupled oscillators have $E = \sum\nu_jI_j$. The frequency map is constant, and all tori are resonant or none. The planar Kepler problem has only resonant tori. In the field $-k/r + c/r^2$ with $c \ne 0$ the system is nondegenerate, as you find in @exr:larn-central-actions. A small change of the field is enough.
:::

@fig:larn-resonance shows the resonant tori of a nondegenerate system. Every point of the plane of the actions is a torus. The tori with a given resonance $z$ lie on a curve.

::: figure fig:larn-resonance {fig=c8-larn-resonance width=0.95}
Two oscillators whose frequencies depend on the amplitude: $E = I_1 + \frac32I_2 - \frac18(I_1^2 + I_2^2)$. (a) The tori with $\nu_2/\nu_1 = a/b$ for $a, b \le 6$, in the plane of the actions. Thicker lines have a smaller $a + b$. (b) The frequency map carries them to lines through $0$. Four of them are marked with $\nu_2/\nu_1$.
:::

What remains of these tori if the system is disturbed a little? The resonant ones are fragile (@prop:kam-resonance-pendulum), and many of the others survive (@thm:kam-kam). The condition of nondegeneracy is a hypothesis there (@def:kam-nondegenerate).

::: check chk:larn-examples
1. Find $\nu(I)$ for the free particle on $T^2$ with $H = \frac12(p_1^2 + p_2^2)$. Is the system nondegenerate? Which tori are resonant?
2. Why does @prop:larn-central-frequencies exclude circular orbits?
3. The harmonic field $U = \frac12r^2$ in the plane has $m = 1$. What is $\nu_\theta/\nu_r$?
:::
