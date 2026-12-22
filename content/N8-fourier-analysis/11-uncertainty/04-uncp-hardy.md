---
title: Hardy's uncertainty principle
---

A Gaussian $e^{-\pi a x^2}$ has a transform with the decay $e^{-\pi \xi^2 / a}$. A function and its transform cannot both decay faster than this pair, and only the Gaussians are at the limit.

::: theorem thm:uncp-hardy (Hardy's theorem) {lean="none: Mathlib has no Hardy uncertainty theorem"}
Let $a, b, K > 0$, and let $f : \mathbb{R} \to \mathbb{C}$ be a measurable function with
$$ |f(x)| \le K e^{-\pi a x^2} \ \text{ for almost every } x , \qquad |\hat f(\xi)| \le K e^{-\pi b \xi^2} \ \text{ for every } \xi . $$ {#eq:uncp-hardy-bounds}

1. If $ab = 1$, then $f(x) = c \, e^{-\pi a x^2}$ almost everywhere, for a constant $c$.
2. If $ab > 1$, then $f = 0$ almost everywhere.
3. If $ab < 1$, then the functions with @eq:uncp-hardy-bounds for some $K$ form a vector space of infinite dimension.
:::

This is **Hardy's uncertainty principle**. The first bound makes $f$ integrable, so $\hat f$ is defined at every point. @fig:uncp-hardy shows the three cases for $a = 1$.

::: figure fig:uncp-hardy {fig=n8-uncp-hardy width=1.0}
The bound $e^{-\pi x^2}$ for $f$ (solid) and the Gaussian $e^{-\pi x^2 / b}$, whose transform is $\sqrt b \, e^{-\pi b \xi^2}$ (dashed), for $b = \frac12, 1, 2$. A Gaussian $e^{-\pi a' x^2}$ satisfies both bounds exactly when $1 \le a' \le \frac1b$. For $b = \frac12$ these are the Gaussians between the two curves, for $b = 1$ there is one, and for $b = 2$ there is none.
:::

## A maximum principle for sectors

The proof extends $\hat f$ to the complex plane and uses bounds on the axes. The maximum modulus principle needs a bounded region. On an unbounded sector it can fail: $e^{-iz^2}$ has modulus $1$ on both sides of the first quadrant, and modulus $e^{r^2}$ at $z = r e^{i\pi/4}$. The next result says that it holds for functions of slower growth.

::: proposition prop:uncp-phragmen-lindelof (Phragmén-Lindelöf principle for a sector) {lean="none: Mathlib has the Phragmén-Lindelöf principle for strips and quadrants but not for a sector of any angle"}
Let $0 < \theta \le \pi$ and $S = \{ r e^{i\varphi} : r > 0, \ 0 < \varphi < \theta \}$. Let $G$ be continuous on $\overline S$ and holomorphic on $S$, with $|G| \le M$ on the two boundary rays. Suppose that
$$ |G(z)| \le K e^{B |z|^\rho} \qquad (z \in S) $$ {#eq:uncp-sector-growth}
with constants $K, B \ge 0$ and $0 \le \rho < \frac{\pi}{\theta}$. Then $|G| \le M$ on $\overline S$.
:::

::: proof
We multiply $G$ by a function that decays in the sector and is close to $1$. Take $\sigma$ with $\rho < \sigma < \frac\pi\theta$, and for $\varepsilon > 0$ let
$$ G_\varepsilon(z) = G(z) \exp\!\big( {-\varepsilon} \, (e^{-i\theta/2} z)^\sigma \big) , \qquad (r e^{i\psi})^\sigma = r^\sigma e^{i\sigma\psi} \ \text{ for } |\psi| \le \tfrac\theta2 . $$
The factor has the modulus $\exp(-\varepsilon r^\sigma \cos \sigma\psi)$, and $\cos \sigma\psi \ge \cos \frac{\sigma\theta}{2} > 0$. So $|G_\varepsilon| \le M$ on the rays. On the arc $|z| = R$,
$$ |G_\varepsilon(z)| \le K \exp\!\big( B R^\rho - \varepsilon R^\sigma \cos \tfrac{\sigma\theta}{2} \big) \to 0 \qquad (R \to \infty) . $$
For large $R$ this is at most $M$ (if $M = 0$, replace $M$ by any positive number). By @cor:cif-maximum-boundary, $|G_\varepsilon| \le M$ on the part of $\overline S$ with $|z| \le R$. So $|G_\varepsilon| \le M$ on $\overline S$, and $\varepsilon \to 0$ gives $|G| \le M$.
:::

For the quadrant, $\theta = \frac\pi2$ and the bound on $\rho$ is $2$. The example $e^{-iz^2}$ has $\rho = 2$, so the condition is sharp.

## The proof of Hardy's theorem

::: proof
We extend $\hat f$ to an entire function $F$ and show that $e^{\pi z^2} F(z)$ is bounded.

Part 1. Replace $f(x)$ by $f(x / \sqrt a)$, whose transform is $\sqrt a \hat f(\sqrt a \xi)$. This reduces the claim to $a = b = 1$, with a new constant $K$. Since $e^{c|x|} f$ is integrable for every $c$, $F(z) = \int f(x) e^{-2\pi i x z} \, dx$ is entire (Section 11.1), and
$$ |F(\xi + i\eta)| \le K \int_{\mathbb{R}} e^{-\pi x^2 + 2\pi x \eta} \, dx = K e^{\pi \eta^2} . $$ {#eq:uncp-hardy-entire}
Let $G(z) = e^{\pi z^2} F(z)$. Since $|e^{\pi z^2}| = e^{\pi(\xi^2 - \eta^2)}$,
$$ |G(\xi + i\eta)| \le K e^{\pi \xi^2} , \qquad |G(\xi)| \le K \quad (\xi, \eta \in \mathbb{R}) . $$ {#eq:uncp-hardy-quotient}
So $|G| \le K$ on both axes. In a quadrant $G$ may grow like $e^{\pi |z|^2}$, and this is the exponent $\rho = 2$ that @prop:uncp-phragmen-lindelof excludes. We need one more step.

Let $\delta > 0$ and $G_\delta(z) = e^{i \delta z^2} G(z)$ in the first quadrant. At $z = r e^{i\varphi}$ the new factor has the modulus $e^{-\delta r^2 \sin 2\varphi} \le 1$, so
$$ |G_\delta(r e^{i\varphi})| \le K \exp\!\big( r^2 \cos\varphi \, ( \pi \cos\varphi - 2\delta \sin\varphi ) \big) . $$
Choose $\theta \in (0, \frac\pi2)$ with $\tan \theta \ge \frac{\pi}{2\delta}$. For $\theta \le \varphi \le \frac\pi2$ the exponent is at most $0$, so $|G_\delta| \le K$ there. In the sector $0 < \varphi < \theta$ we have $|G_\delta| \le K$ on both rays, and $|G_\delta(z)| \le K e^{\pi |z|^2}$. Now $2 < \frac\pi\theta$, so @prop:uncp-phragmen-lindelof applies and gives $|G_\delta| \le K$. So $|G_\delta| \le K$ on the whole quadrant, and $\delta \to 0$ gives $|G| \le K$.

The functions $G(-z)$, $\overline{G(\bar z)}$ and $\overline{G(-\bar z)}$ are entire and satisfy @eq:uncp-hardy-quotient as well. So $|G| \le K$ in all four quadrants. By Liouville's theorem (@thm:cif-liouville) $G$ is a constant $c$, and $\hat f(\xi) = c \, e^{-\pi \xi^2}$. This is the transform of $c \, e^{-\pi x^2}$, so $f(x) = c \, e^{-\pi x^2}$ almost everywhere (@cor:ftr-injective). Undoing the scaling gives $c \, e^{-\pi a x^2}$ for the original function.

Part 2. Let $a' = \frac1b < a$. Then $|f(x)| \le K e^{-\pi a' x^2}$ and $a' b = 1$, so part 1 gives $f(x) = c \, e^{-\pi a' x^2}$ almost everywhere. By the bound with $a$, $|c| \le K e^{-\pi (a - a') x^2}$ for almost every $x$, so $c = 0$.

Part 3. Take $a'$ with $a < a' < \frac1b$. For each $n$ the transform of $x^n e^{-\pi a' x^2}$ is a polynomial times $e^{-\pi \xi^2 / a'}$ (@prop:ftr-derivative). So the function and its transform satisfy @eq:uncp-hardy-bounds for some $K$.
:::

By @eq:uncp-hardy-entire, $F$ has at most order $2$ (@def:ent-order), the order of $e^{-\pi z^2}$ (@prop:ent-order-examples). So this growth does not decide the case $ab = 1$. The bounds on both axes do.

::: check chk:uncp-hardy
1. Is there an $f \ne 0$ with $|f(x)| \le e^{-4x^2}$ and $|\hat f(\xi)| \le e^{-4\xi^2}$?
2. For which $\rho$ does @prop:uncp-phragmen-lindelof apply in the upper half plane?
3. Which step of the proof of part 1 fails if we know the bound for $\hat f$ only for $\xi \ge 0$?
:::
