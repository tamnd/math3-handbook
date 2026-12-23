---
title: The local picture and the open mapping theorem
---

A nonconstant real function such as $x^2$ can map an open interval onto a half closed one: $(-1, 1)$ goes to $[0, 1)$. A nonconstant holomorphic function on a region cannot do this. Near each point it looks like a power $z \mapsto z^m$ after a change of coordinates, and $z^m$ covers a whole disc about $0$.

## The local form

::: theorem thm:argp-local-form (Local form of a holomorphic function)
Let $f$ be holomorphic near $a$, and let $f - f(a)$ have a zero of order $m \ge 1$ at $a$.

1. There are a disc $D(a, \rho)$ and a holomorphic $\varphi$ on it with $\varphi(a) = 0$, $\varphi'(a) \ne 0$ and $f(z) = f(a) + \varphi(z)^m$.
2. There are $\varepsilon > 0$ and $\delta > 0$ such that each $w$ with $0 < |w - f(a)| < \delta$ has exactly $m$ preimages in $D(a, \varepsilon)$, and $f' \ne 0$ at each of them.
:::

::: proof
Part 1. By @prop:cif-factor, $f(z) - f(a) = (z - a)^m g(z)$ with $g$ holomorphic and $g(a) \ne 0$. Choose $\rho$ such that $g$ has no zero on $D(a, \rho)$ and $D(a, \rho)$ lies in the domain. A disc is simply connected, so by @cor:cint-log-simply-connected there is a holomorphic $h$ on $D(a, \rho)$ with $h^m = g$, and $h(a) \ne 0$. The function $\varphi(z) = (z - a) h(z)$ has $\varphi^m = (z - a)^m g$, $\varphi(a) = 0$ and $\varphi'(a) = h(a) \ne 0$.

Part 2. The zeros of $f - f(a)$ and, for $m \ge 2$, of $f'$ are isolated (@prop:cif-zeros-isolated); for $m = 1$, $f'(a) \ne 0$. So there is $\varepsilon > 0$ such that $\bar D(a, \varepsilon)$ lies in the domain, $f(z) \ne f(a)$ for $0 < |z - a| \le \varepsilon$, and $f'(z) \ne 0$ for $0 < |z - a| \le \varepsilon$. Let $\delta = \min_{|z - a| = \varepsilon} |f(z) - f(a)| > 0$. For $|w - f(a)| < \delta$, compare $F = f - f(a)$ and $G = f - w$ on $C(a, \varepsilon)$: $|F - G| = |w - f(a)| < \delta \le |F|$. By @thm:argp-rouche, $f - w$ has $m$ zeros in $D(a, \varepsilon)$, counted with their orders. For $w \ne f(a)$ none of them is $a$, so $f' \ne 0$ at each, and each is a simple zero. So there are $m$ distinct preimages.
:::

::: lean thm:argp-local-form
:::

So in the coordinate $\zeta = \varphi(z)$ the map is $\zeta \mapsto f(a) + \zeta^m$. @fig:argp-local-form shows $w = z^3$: each of the three sectors of angle $2\pi/3$ at $0$ is mapped onto the disc with a radius removed, and each $w_0 \ne 0$ has one preimage in each sector.

::: figure fig:argp-local-form {fig=n5-argp-local-form width=1}
(a) The unit disc cut into three sectors of angle $2\pi/3$, and the three cube roots $z_1$, $z_2$, $z_3$ of $w_0 = \frac12 e^{0.6 i}$. (b) The disc of $w = z^3$. Each sector is mapped onto the disc minus the dashed radius, so each $w_0 \ne 0$ has three preimages.
:::

## The open mapping theorem

::: theorem thm:argp-open-mapping (Open mapping theorem)
Let $U$ be a region and $f$ holomorphic and not constant on $U$. Then $f(V)$ is open for every open set $V \subseteq U$.
:::

::: proof
Let $a \in V$. If $f - f(a)$ were $0$ on a disc about $a$, then $f$ would be constant on $U$ by @thm:cif-identity. So $f - f(a)$ has a zero of some finite order $m \ge 1$ at $a$. Take $\varepsilon$ and $\delta$ from @thm:argp-local-form, with $\varepsilon$ so small that $D(a, \varepsilon) \subseteq V$. Each $w$ in $D(f(a), \delta)$ has a preimage in $D(a, \varepsilon)$, so $D(f(a), \delta) \subseteq f(V)$.
:::

::: lean thm:argp-open-mapping
:::

We call @thm:argp-open-mapping the **open mapping theorem for holomorphic functions**. @fig:argp-open shows the disc in the image that the proof provides.

::: figure fig:argp-open {fig=n5-argp-open width=1}
(a) The point $a = 0.3 + 0.3i$ and the disc $D(a, 0.25)$ in the unit disc. (b) The image of the unit circle under $f(z) = z^2 + z$, the image of $C(a, 0.25)$, and the disc $D(f(a), \delta)$ with $\delta \approx 0.36$, the distance from $f(a)$ to that image. The image of the small disc contains $D(f(a), \delta)$.
:::

The theorem gives the maximum modulus principle again (@thm:cif-maximum-modulus). If $|f|$ had a maximum at $a \in U$, the open set $f(U)$ would contain a disc about $f(a)$, and that disc contains points of larger modulus. In the same way, $\operatorname{Re} f$ and $\operatorname{Im} f$ have no local maximum and no local minimum on $U$ unless $f$ is constant.

## Univalent functions and their inverses

::: definition def:argp-univalent (Univalent function)
A **univalent function** on an open set $U$ is a holomorphic function $f \colon U \to \mathbb{C}$ that is injective.
:::

::: lean def:argp-univalent
:::

::: proposition prop:argp-univalent-derivative (The derivative of a univalent function) {lean="none: needs the exact number of the preimages near a zero of the derivative; the proof is long"}
If $f$ is univalent on $U$, then $f'(z) \ne 0$ for all $z \in U$.
:::

::: proof
Let $a \in U$. The function $f$ is not constant near $a$, since it is injective. If $f'(a) = 0$, then $f - f(a)$ has a zero of order $m \ge 2$ at $a$, and by @thm:argp-local-form each value near $f(a)$ other than $f(a)$ is taken $m$ times near $a$. That contradicts injectivity.
:::

The real function $x^3$ is injective with $(x^3)' = 0$ at $0$, so the proposition has no real analogue. The converse fails: $(e^z)' \ne 0$, but $e^z$ is univalent only on smaller sets such as the strip $|\operatorname{Im} z| < \pi$.

::: theorem thm:argp-inverse (Inverse of a univalent function) {lean="none: rests on prop:argp-univalent-derivative"}
Let $f$ be univalent on an open set $U$. Then $V = f(U)$ is open, and the inverse $f^{-1} \colon V \to U$ is holomorphic with
$$ (f^{-1})'(w) = \frac{1}{f'(f^{-1}(w))} . $$ {#eq:argp-inverse-derivative}
:::

::: proof
On each component of $U$ the function $f$ is not constant, so the open mapping theorem applies there. So $V$ is open, and $f$ maps each open subset of $U$ onto an open set. This says that $g = f^{-1}$ is continuous. Let $w_0 \in V$ and $z_0 = g(w_0)$. For $w \to w_0$ with $w \ne w_0$, $z = g(w) \to z_0$ with $z \ne z_0$, and
$$ \frac{g(w) - g(w_0)}{w - w_0} = \frac{z - z_0}{f(z) - f(z_0)} \to \frac{1}{f'(z_0)} , $$
since $f'(z_0) \ne 0$ by @prop:argp-univalent-derivative.
:::

The inverse function theorem of N3 (@thm:bder-inverse-function) needs an invertible derivative and gives a local inverse. Here injectivity on $U$ gives an inverse on all of $f(U)$, and the derivative condition comes for free.

::: check chk:argp-open-mapping
1. Show that $f(z) = z^2$ is not univalent on any disc that contains $0$, and that it is univalent on the right half plane.
2. Let $f$ be holomorphic on a region $U$ with $|f|$ constant. Use @thm:argp-open-mapping to show that $f$ is constant.
3. Find the image of the unit disc under $z \mapsto z^2$, and check that it is open.
:::
