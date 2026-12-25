---
title: A catalogue of maps
---

Möbius maps take discs and half planes to discs and half planes. For other regions we need other functions: powers open and close angles, the exponential turns strips into angles, and Joukowski's map opens a slit. Compositions of these maps reach many regions with simple boundaries.

## Powers and sectors

Let $0 < \theta \le 2\pi$, and let $\Sigma_\theta = \{ z \ne 0 : 0 < \arg z < \theta \}$ be the open sector of angle $\theta$, with $\arg z$ taken in $(0, 2\pi)$. For $\alpha > 0$ with $\alpha \theta \le 2\pi$, the power $z^\alpha = |z|^\alpha e^{i \alpha \arg z}$, a branch of the [[complex-power]] (@def:cps-power), maps $\Sigma_\theta$ onto $\Sigma_{\alpha\theta}$. It is injective there, since the modulus and the argument of $z$ are fixed by those of $z^\alpha$, and its derivative $\alpha z^{\alpha - 1}$ has no zeros. So $z \mapsto z^{\pi/\theta}$ maps $\Sigma_\theta$ conformally onto $\mathbb{H}$. For example $z^2$ maps the first quadrant onto $\mathbb{H}$, and the principal square root maps $\mathbb{C} \setminus (-\infty, 0]$ onto the right half plane.

## The exponential and strips

By @prop:cps-exp-strip the exponential maps the strip $\{ 0 < \operatorname{Im} z < \pi \}$ onto $\mathbb{H}$. The horizontal line $\operatorname{Im} z = t$ goes to the ray $\arg w = t$, and the vertical segment $\operatorname{Re} z = s$ goes to the half circle $|w| = e^s$. The left half strip $\{ \operatorname{Re} z < 0, \ 0 < \operatorname{Im} z < \pi \}$ goes onto the upper half of $\mathbb{D}$. @fig:conf-exp-strip shows both. The inverse maps are branches of the logarithm (@def:cps-branch-log), and $\operatorname{Log}$ maps $\mathbb{H}$ onto the strip.

::: figure fig:conf-exp-strip {fig=n5-conf-exp-strip width=0.66 panels=2}
(a) The strip $0 < \operatorname{Im} z < \pi$ with the lines $\operatorname{Im} z = k\pi/6$ and the segments $\operatorname{Re} z = s$ for $s = -1.5, -1, -0.5, 0, 0.5$. The left half strip is shaded. (b) Their images under $e^z$: rays at the angles $k\pi/6$ and half circles of radius $e^s$, from $0.223$ to $1.649$. The left half strip goes onto the upper half disc (shaded).
:::

## The sine and half strips

The sine maps the half strip $P = \{ -\frac{\pi}{2} < \operatorname{Re} z < \frac{\pi}{2}, \ \operatorname{Im} z > 0 \}$ conformally onto $\mathbb{H}$. To see this, write $\sin z = \frac{1}{2i} (e^{iz} - e^{-iz})$ as a composition. The map $\zeta = e^{iz}$ sends $P$ onto the right half of $\mathbb{D}$, since $|e^{iz}| = e^{-\operatorname{Im} z} < 1$ and $\arg e^{iz} = \operatorname{Re} z$. The turn $\eta = -i\zeta$ sends the right half of $\mathbb{D}$ onto the lower half of $\mathbb{D}$. Then
$$ \sin z = \frac12 \Big( \eta + \frac1\eta \Big) , $$ {#eq:conf-sine-joukowski}
and the next proposition shows that $\eta \mapsto \eta + \frac1\eta$ maps the lower half of $\mathbb{D}$ onto $\mathbb{H}$. The edges of $P$ go to the rays $(-\infty, -1]$ and $[1, \infty)$, and the segment $[-\frac{\pi}{2}, \frac{\pi}{2}]$ goes to $[-1, 1]$.

## Joukowski's map

::: proposition prop:conf-joukowski (Joukowski map) {lean="none: this library has only the condition for two points with the same image, not the images of the regions and circles"}
The **Joukowski map** $J(z) = z + \frac1z$ has the following properties.

1. $J(z) = J(w)$ exactly when $z = w$ or $zw = 1$.
2. $J$ maps $\{ |z| > 1 \}$ conformally onto $\mathbb{C} \setminus [-2, 2]$, and it maps $\mathbb{D} \setminus \{0\}$ conformally onto the same region.
3. For $r > 0$, $r \ne 1$, the circle $|z| = r$ goes onto the ellipse with the semi-axes $r + \frac1r$ and $|r - \frac1r|$ and the foci $\pm 2$. The unit circle goes onto the segment $[-2, 2]$, covered twice.
4. $J$ maps the lower half of $\mathbb{D}$ onto $\mathbb{H}$.
:::

::: proof
1. $J(z) - J(w) = (z - w) \big( 1 - \frac{1}{zw} \big)$.
2. By part 1, $J$ is injective on $|z| > 1$ and on $0 < |z| < 1$, since $zw = 1$ is impossible there for $z \ne w$. Its derivative $1 - \frac{1}{z^2}$ vanishes only at $\pm 1$. Let $w \in \mathbb{C}$. The solutions of $J(z) = w$ are the roots of $z^2 - wz + 1 = 0$, whose product is $1$. If a root $e^{it}$ lies on the unit circle, then $w = 2 \cos t \in [-2, 2]$. So for $w \notin [-2, 2]$ one root lies outside the circle and one inside.
3. For $z = r e^{it}$, $J(z) = (r + \frac1r) \cos t + i (r - \frac1r) \sin t$. An ellipse with these semi-axes has the foci $\pm c$ with $c^2 = (r + \frac1r)^2 - (r - \frac1r)^2 = 4$.
4. For $r < 1$ and $-\pi < t < 0$, both $r - \frac1r$ and $\sin t$ are negative, so $\operatorname{Im} J(z) > 0$. Each point of $\mathbb{H}$ has one preimage in $\mathbb{D}$ by part 2, and it lies in the lower half by this sign rule.
:::

@fig:conf-joukowski shows the circles and the rays. The rays $\arg z = t$ go to the arms of the hyperbolas $\frac{u^2}{4\cos^2 t} - \frac{v^2}{4\sin^2 t} = 1$, with the same foci. A circle through $-1$ that contains $1$ goes to a closed curve with a cusp at $-2$. These are the wing profiles of @fig:conf-opening.

::: figure fig:conf-joukowski {fig=n5-conf-joukowski width=0.66 panels=2}
(a) The circles $|z| = 1.2, 1.5, 2$ and the unit circle, with rays at the angles $k\pi/6$. (b) Their images under $J(z) = z + \frac1z$: ellipses with the semi-axes $2.033$, $2.167$, $2.5$ and $0.367$, $0.833$, $1.5$, all with the foci $\pm 2$, the segment $[-2, 2]$ (thick) and arms of hyperbolas.
:::

## Maps by composition

::: example ex:conf-half-disc (The half disc onto the half plane)
Let $U = \{ |z| < 1, \ \operatorname{Im} z > 0 \}$ be the upper half disc. The Möbius map $\zeta = \frac{1 + z}{1 - z}$ sends $-1, 0, 1$ to $0, 1, \infty$, so it sends the segment $(-1, 1)$ to the positive real axis. It sends the arc to a line through $0$ and $\infty$ that meets the real axis at right angles, and the point $i$ goes to $i$. So $\zeta$ maps $U$ onto the first quadrant, and $w = \zeta^2 = \big( \frac{1 + z}{1 - z} \big)^2$ maps $U$ conformally onto $\mathbb{H}$.
:::

The same steps work in general. A region bounded by two arcs of circles that meet at two points with the angle $\theta$ is a lune. A Möbius map that sends the two corners to $0$ and $\infty$ maps the lune onto a sector of angle $\theta$, and a power maps the sector onto $\mathbb{H}$. A strip goes onto $\mathbb{H}$ by an exponential, and the disc by a Möbius map.

::: check chk:conf-catalogue
1. Find a conformal map of the sector $0 < \arg z < \frac{\pi}{3}$ onto $\mathbb{D}$.
2. Find the image of the strip $0 < \operatorname{Im} z < \frac{\pi}{2}$ under $e^z$.
3. Find the image of the circle $|z| = 3$ under $J$.
:::
