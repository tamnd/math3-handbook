---
title: A space with a hole in it
---

## Energies that converge

For $u$ of class $C^1$ on $[-1, 1]$ let
$$ \lVert u \rVert_{H^1}^2 = \int_{-1}^1 u^2 \, dx + \int_{-1}^1 u'^2 \, dx . $$ {#eq:esb-first-norm}
The second integral is, up to a factor, the elastic energy of a string with the shape $u$. This is a norm that comes from an inner product. All methods of Hilbert spaces would apply, if the space were complete.

::: example ex:esb-corner (A corner as a limit)
Let $u_k(x) = \sqrt{x^2 + k^{-2}}$ and $\varepsilon = \frac1k$. Then $u_k' = \frac{x}{\sqrt{x^2 + \varepsilon^2}}$ and
$$ \int_{-1}^1 u_k'^2 \, dx = \int_{-1}^1 \Big( 1 - \frac{\varepsilon^2}{x^2 + \varepsilon^2} \Big) dx = 2 - 2\varepsilon \arctan \frac1\varepsilon . $$
The energies tend to $2$. We have $|u_k(x) - |x|| \le \varepsilon$. The derivatives converge to the sign of $x$ in $L^2(-1, 1)$, because the difference tends to $0$ for $x \ne 0$ and is at most $1$. So $(u_k)$ is a Cauchy sequence in the norm @eq:esb-first-norm.

It has no limit in $C^1[-1, 1]$. A limit $w$ would satisfy $\int (u_k - w)^2 \, dx \to 0$, so $w(x) = |x|$ for all $x$, and $|x|$ has no derivative at $0$.
:::

The space $C^1[-1, 1]$ with this norm is like the rational numbers: sequences that should converge do not, because their limits are missing. A larger power on the derivative does not help, and more derivatives in the norm only move the corner to a higher derivative.

## Why the hole matters

Two steps of the theory of N7 and N9 fail in a space that is not complete.

The first is the search for a function with the least energy. A sequence whose energies tend to the infimum is a Cauchy sequence, as in @thm:pne-weak. Without completeness there may be no function at its end. The second is the representation of a bounded functional by an element of the space (@thm:hilb-riesz-frechet). It is false in a space with holes.

Nor can we say that the missing functions do not matter. Let the rod of the introduction have the conductivity $a(x) = 2$ for $x < 0$ and $a(x) = 1$ for $x > 0$, with the temperatures $u(-1) = 0$ and $u(1) = 3$. The energy is $\int_{-1}^1 a \, u'^2 \, dx$. The state of rest is $u = 1 + x$ on the left and $u = 1 + 2x$ on the right, with the energy $2 \cdot 1 + 1 \cdot 4 = 6$. By the Cauchy-Schwarz inequality each $C^1$ function with these end values has
$$ 9 = \Big( \int_{-1}^1 u' \, dx \Big)^2 \le \int_{-1}^1 \frac{dx}{a} \int_{-1}^1 a \, u'^2 \, dx = \frac32 \int_{-1}^1 a \, u'^2 \, dx . $$
So its energy is at least $6$, with equality only if $a u'$ is constant. This is impossible for a continuous $u'$ that is not $0$. The infimum over $C^1$ is $6$, and only the function with the corner attains it.

## What must be added

A completion can be built from Cauchy sequences, but we want its elements to be functions. Let $(u_k)$ be a Cauchy sequence for @eq:esb-first-norm. Since $L^2$ is complete, $u_k \to u$ and $u_k' \to g$ in $L^2(-1, 1)$. So the limit is a pair $(u, g)$, and $g$ should be the derivative of $u$. How are they related, if $u$ is not differentiable? For a test function $\varphi \in C_c^\infty(-1, 1)$ we integrate by parts and pass to the limit:
$$ \int_{-1}^1 u_k \varphi' \, dx = -\int_{-1}^1 u_k' \varphi \, dx \qquad \text{gives} \qquad \int_{-1}^1 u \varphi' \, dx = -\int_{-1}^1 g \varphi \, dx . $$ {#eq:esb-parts-limit}
No derivative of $u$ is left in this line, and it determines $g$. We make it the definition of the derivative.

There are now two candidates for the complete space: all limits of smooth functions, and all pairs $(u, g)$ with @eq:esb-parts-limit. In this chapter we take the second, and we prove that it is the same as the first.

::: pitfall pit:esb-almost (Differentiable almost everywhere is not enough)
The step function that is $0$ for $x < 0$ and $1$ for $x > 0$ has the derivative $0$ at every $x \ne 0$. If we took $0$ for its derivative, it would have no energy. But $\int u \varphi' \, dx = \int_0^1 \varphi' \, dx = -\varphi(0)$, and no function $g$ has $\int g \varphi \, dx = \varphi(0)$ for all $\varphi$. The jump is not lost in @eq:esb-parts-limit.
:::

::: check chk:esb-opening
1. Let $v_k(x) = \frac1k \sin kx$ on $(-1, 1)$. Does $v_k$ converge in the norm @eq:esb-first-norm?
2. The rod has the conductivity $a = 3$ on the left and $a = 1$ on the right, $u(-1) = 0$ and $u(1) = 4$. Find the temperature at the joint.
3. Which function $g$ belongs to $u(x) = \max(x, 0)$ in @eq:esb-parts-limit?
:::
