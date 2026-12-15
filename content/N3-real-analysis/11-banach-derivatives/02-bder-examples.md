---
title: Derivatives of integrals and of superposition
---

The maps of analysis often take functions to numbers or to functions. In this section we differentiate three such maps on spaces of continuous functions: an integral of a square, the map $f \mapsto g \circ f$, and the energy of a curve. In each case we guess the derivative from a formal expansion, and then we bound the remainder.

## An integral of a square

::: example ex:bder-square-integral (The integral of a square)
Let $F(f) = \int_0^1 f(x)^2 \, dx$ on $C[0, 1]$ with the max norm. Expand the square:
$$ F(f + h) - F(f) = 2 \int_0^1 f h \, dx + \int_0^1 h^2 \, dx . $$
The map $A h = 2 \int_0^1 f h$ is linear, and $|A h| \le 2 \lVert f \rVert_\infty \lVert h \rVert_\infty$. The remainder is $\int_0^1 h^2 \le \lVert h \rVert_\infty^2$, which is $o(\lVert h \rVert_\infty)$. So $DF(f) h = 2 \int_0^1 f h$.
:::

The same computation works with the $L^2$ norm $\lVert h \rVert_2 = (\int_0^1 h^2)^{1/2}$ on $C[0, 1]$. Then $|A h| \le 2 \lVert f \rVert_2 \lVert h \rVert_2$ by the Cauchy-Schwarz inequality, and the remainder is $\lVert h \rVert_2^2$.

## Superposition operators

Let $g \colon \mathbb{R} \to \mathbb{R}$ be a function. The [superposition operator]{.idx} $N$ of $g$ sends a function $f$ to $N(f) = g \circ f$. For $g(t) = t^2$ it is the square $f \mapsto f^2$ of @ex:bder-linear-bilinear, and for $g = \sin$ it is $f \mapsto \sin \circ f$. The formal guess for the derivative is the multiplication by $g' \circ f$.

::: proposition prop:bder-superposition (Superposition on continuous functions)
Let $g \colon \mathbb{R} \to \mathbb{R}$ have a continuous derivative. Then $N(f) = g \circ f$ is differentiable on $C[a, b]$ with the max norm, and
$$ DN(f) h = (g' \circ f) \, h . $$ {#eq:bder-superposition}
:::

::: proof
Fix $f$ and let $R = \lVert f \rVert_\infty + 1$. The function $g'$ is uniformly continuous on $[-R, R]$ by @thm:mcont-heine-cantor. So for $\varepsilon > 0$ there is $\delta \in (0, 1)$ with $|g'(s) - g'(t)| \le \varepsilon$ for $s, t \in [-R, R]$ and $|s - t| \le \delta$. Let $\lVert h \rVert_\infty \le \delta$, and fix $x \in [a, b]$. By @thm:mean-value there is $\xi$ between $f(x)$ and $f(x) + h(x)$ with
$$ g(f(x) + h(x)) - g(f(x)) - g'(f(x)) h(x) = \big( g'(\xi) - g'(f(x)) \big) h(x) . $$
Both $\xi$ and $f(x)$ lie in $[-R, R]$, and $|\xi - f(x)| \le \delta$. So the left side has absolute value at most $\varepsilon \lVert h \rVert_\infty$. This bound holds for all $x$, so the remainder has max norm at most $\varepsilon \lVert h \rVert_\infty$. The map $h \mapsto (g' \circ f) h$ is linear, with norm at most $\lVert g' \circ f \rVert_\infty$.
:::

The proof needs the max norm. It bounds the remainder at each point by $\varepsilon \lvert h(x) \rvert$ only when $\lvert h(x) \rvert \le \delta$ at each point, and a small $L^1$ norm does not give this.

::: pitfall
With the $L^1$ norm $\lVert h \rVert_1 = \int_0^1 |h|$ on $C[0, 1]$, the map $f \mapsto \sin \circ f$ is not differentiable at $f = 0$. A tall narrow tent $h$ of height $\pi$ has a small $L^1$ norm, but $\sin \circ h - h$ is not small compared with $h$. The details are in @exr:bder-superposition-l1. A superposition operator on $L^1$ is differentiable only when $g$ is affine.
:::

## The energy of a curve

Let $C^1([0, 1], \mathbb{R}^n)$ be the space of curves $\gamma$ with a continuous derivative, with the norm $\lVert \gamma \rVert_{C^1} = \lVert \gamma \rVert_\infty + \lVert \gamma' \rVert_\infty$. Here $\lVert \gamma \rVert_\infty = \max_t |\gamma(t)|$ with the Euclidean norm on $\mathbb{R}^n$. The space is complete by @prop:nsp-derivative-limit, applied to each coordinate.

::: example ex:bder-energy (Energy of a curve)
The energy of a curve is $E(\gamma) = \frac12 \int_0^1 |\gamma'(t)|^2 \, dt$. Expand the square:
$$ E(\gamma + h) - E(\gamma) = \int_0^1 \gamma' \cdot h' \, dt + \frac12 \int_0^1 |h'|^2 \, dt . $$
The first term is linear in $h$ and at most $\lVert \gamma' \rVert_\infty \lVert h \rVert_{C^1}$ in absolute value. The second is at most $\frac12 \lVert h \rVert_{C^1}^2$. So $DE(\gamma) h = \int_0^1 \gamma' \cdot h' \, dt$.
:::

The energy is not differentiable on $C([0, 1], \mathbb{R}^n)$ with the max norm, since it is not defined there. The choice of the space is part of the problem. A point where the derivative is zero is a [critical point]{.idx}. For curves with fixed end points, the derivative acts on the directions $h$ with $h(0) = h(1) = 0$, since $\gamma + h$ must have the same ends.

::: proposition prop:bder-energy-critical (Critical curves are segments)
Let $\gamma \in C^1([0, 1], \mathbb{R}^n)$ satisfy $\int_0^1 \gamma' \cdot h' \, dt = 0$ for each $h \in C^1([0, 1], \mathbb{R}^n)$ with $h(0) = h(1) = 0$. Then $\gamma'$ is constant, and $\gamma$ is the segment $\gamma(t) = \gamma(0) + t (\gamma(1) - \gamma(0))$.
:::

::: proof
Let $c = \int_0^1 \gamma' \, dt = \gamma(1) - \gamma(0)$, and let $h(t) = \int_0^t (\gamma'(s) - c) \, ds$. Then $h$ is $C^1$, $h(0) = 0$ and $h(1) = c - c = 0$. By the hypothesis,
$$ 0 = \int_0^1 \gamma' \cdot (\gamma' - c) \, dt = \int_0^1 |\gamma' - c|^2 \, dt + c \cdot \int_0^1 (\gamma' - c) \, dt = \int_0^1 |\gamma' - c|^2 \, dt . $$
The integrand is continuous and not negative, so it is zero, and $\gamma' = c$ on $[0, 1]$.
:::

This is the first example of the calculus of variations. The segment also has the least energy among the curves with the same ends: the Cauchy-Schwarz inequality gives $|\gamma(1) - \gamma(0)|^2 \le \int_0^1 |\gamma'|^2$, with equality for the segment.

::: check chk:bder-examples
1. Find the derivative of $F(f) = \int_0^1 f(x)^3 \, dx$ on $C[0, 1]$.
2. Let $N(f) = e^f$ on $C[0, 1]$. Write $DN(0)$.
3. Show that the energy $E$ is a quadratic map: $E(\gamma) = q(\gamma, \gamma)$ for a bounded bilinear map $q$. Use @eq:bder-bilinear to find $DE$ again.
:::
