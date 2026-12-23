---
title: Primitives
---

On an interval, every continuous function has an [[antiderivative]], and its integral is the difference of two values of the antiderivative. In the plane, a continuous complex function need not have an antiderivative. This section shows that one exists exactly when the integrals along closed curves vanish.

## Integrals of derivatives

::: definition def:cint-primitive (Primitive)
Let $U \subseteq \mathbb{C}$ be open, and let $f \colon U \to \mathbb{C}$ be continuous. A **primitive** of $f$ on $U$ is a holomorphic function $F \colon U \to \mathbb{C}$ with $F' = f$ on $U$.
:::

::: lean def:cint-primitive
:::

On a region, two primitives of $f$ differ by a constant, since their difference has the derivative $0$ (@thm:hol-zero-derivative). Each polynomial has a primitive on $\mathbb{C}$, and so does each power series inside its disc of convergence, by termwise integration (@thm:cps-holomorphic). For an integer $n \ne -1$, the function $z^{n+1}/(n+1)$ is a primitive of $z^n$, on $\mathbb{C}$ for $n \ge 0$ and on $\mathbb{C} \setminus \{0\}$ for $n \le -2$. A branch of the logarithm on a region is a primitive of $1/z$ there (@def:cps-branch-log).

::: theorem thm:cint-primitive-integral (Integrals of derivatives)
Let $f$ have a primitive $F$ on an open set $U$, and let $\gamma \colon [a, b] \to U$ be a piecewise smooth curve. Then
$$ \int_\gamma f(z) \, dz = F(\gamma(b)) - F(\gamma(a)) . $$ {#eq:cint-primitive-integral}
In particular $\oint_\gamma f(z) \, dz = 0$ for each closed curve $\gamma$ in $U$.
:::

::: proof
On a piece $[t_{j-1}, t_j]$ where $\gamma$ is of class $C^1$, the chain rule gives $\frac{d}{dt} F(\gamma(t)) = f(\gamma(t)) \gamma'(t)$. The fundamental theorem of calculus, applied to the real and imaginary parts, gives
$$ \int_{t_{j-1}}^{t_j} f(\gamma(t)) \, \gamma'(t) \, dt = F(\gamma(t_j)) - F(\gamma(t_{j-1})) . $$
The sum over $j$ telescopes to $F(\gamma(b)) - F(\gamma(a))$.
:::

::: lean thm:cint-primitive-integral
:::

This is the gradient theorem of N2 (@thm:gradient-theorem) in complex form. With it, the integral of $z^2$ along any curve from $0$ to $1 + i$ is $\frac{(1 + i)^3}{3} = \frac{-2 + 2i}{3}$.

::: example ex:cint-no-log (The function 1/z has no primitive on the punctured plane)
By @prop:cint-circle-powers, $\oint_{C(0,1)} dz/z = 2\pi i \ne 0$. So $1/z$ has no primitive on $\mathbb{C} \setminus \{0\}$, and no branch of the logarithm exists on all of $\mathbb{C} \setminus \{0\}$. This is @prop:cps-no-global-log, now proved with an integral. On the slit plane $\mathbb{C} \setminus (-\infty, 0]$ the principal logarithm is a primitive of $1/z$, and the circle crosses the slit.
:::

## The converse

A continuous function whose integrals along closed curves vanish has a primitive, an integral from a fixed point to $z$. The next lemma computes its derivative.

::: lemma lem:cint-derivative-integral (A difference quotient)
Let $f$ be continuous on an open set $U$, let $z \in U$, and let $D(z, \delta) \subseteq U$. Suppose that $F \colon U \to \mathbb{C}$ satisfies
$$ F(z + h) - F(z) = \int_{[z, z + h]} f(w) \, dw \qquad (|h| < \delta) . $$ {#eq:cint-increment}
Then $F'(z) = f(z)$.
:::

::: proof
Since $\int_{[z, z+h]} dw = h$, we have $f(z) h = \int_{[z, z + h]} f(z) \, dw$. So
$$ \Big| \frac{F(z + h) - F(z)}{h} - f(z) \Big| = \frac{1}{|h|} \Big| \int_{[z, z + h]} \big( f(w) - f(z) \big) \, dw \Big| \le \max_{w \in [z, z + h]} |f(w) - f(z)| , $$
by the length estimate on the segment of length $|h|$. The right side tends to $0$ as $h \to 0$, since $f$ is continuous at $z$.
:::

::: lean lem:cint-derivative-integral
:::

::: theorem thm:cint-primitive-exists (Existence of primitives) {lean="none: needs a primitive defined by integrals along polygons in a region; Mathlib has primitives only on discs"}
Let $U$ be a region, and let $f \colon U \to \mathbb{C}$ be continuous. The following are equivalent.

1. The function $f$ has a primitive on $U$.
2. The integral of $f$ along each closed piecewise smooth curve in $U$ is $0$.
3. The integral of $f$ along each closed polygon in $U$ is $0$.
:::

::: proof
Part 1 implies part 2 by @thm:cint-primitive-integral, and part 3 is a special case of part 2.

Suppose part 3, and fix $z_0 \in U$. Since $U$ is open and connected, for each $z \in U$ there is a polygon $P_z$ in $U$ from $z_0$ to $z$ (@thm:mcon-open-path-connected). Let $F(z) = \int_{P_z} f(w) \, dw$. If $Q$ is another polygon in $U$ from $z_0$ to $z$, then $P_z$ joined with $-Q$ is a closed polygon in $U$. By part 3 its integral is $0$, so $Q$ gives the same value, and $F$ is well defined.

Let $z \in U$ and $D(z, \delta) \subseteq U$. For $|h| < \delta$ the segment $[z, z + h]$ lies in the disc, so $P_z$ joined with $[z, z + h]$ is a polygon from $z_0$ to $z + h$. Hence $F(z + h) = F(z) + \int_{[z, z + h]} f$, and @lem:cint-derivative-integral gives $F'(z) = f(z)$.
:::

The proof gives more. If $U$ is star-shaped about a point $c$ (@def:star-shaped), we may take the segment $[c, z]$ for $P_z$. The proof then needs only the integrals along the boundaries of the triangles with one vertex at $c$. The proof of Cauchy's theorem in @sec:cint-disc uses this form.

::: corollary cor:cint-primitive-star (Primitives on star-shaped sets)
Let $U$ be open and star-shaped about $c$, and let $f$ be continuous on $U$. Suppose that $\oint_{\partial T} f(z) \, dz = 0$ for each triangle $T \subseteq U$ with $c$ as one vertex. Then $F(z) = \int_{[c, z]} f(w) \, dw$ is a primitive of $f$ on $U$.
:::

::: proof
Let $z \in U$ and $D(z, \delta) \subseteq U$, and let $|h| < \delta$. The triangle $T$ with the vertices $c$, $z$ and $z + h$ lies in $U$. Each of its points lies on a segment from $c$ to a point of $[z, z + h]$, and $U$ contains these segments. The boundary $[c, z, z + h, c]$ has the integral $0$, so
$$ F(z + h) = \int_{[c, z + h]} f = \int_{[c, z]} f + \int_{[z, z + h]} f = F(z) + \int_{[z, z + h]} f . $$
By @lem:cint-derivative-integral, $F'(z) = f(z)$.
:::

::: lean cor:cint-primitive-star
:::

::: check chk:cint-primitives
1. Compute $\int_\gamma (3z^2 - 2z) \, dz$ along any curve from $1$ to $2i$.
2. Does $1/z^2$ have a primitive on $\mathbb{C} \setminus \{0\}$? Does $1/z$?
3. In the proof of @thm:cint-primitive-exists, where is it used that $U$ is connected?
:::
