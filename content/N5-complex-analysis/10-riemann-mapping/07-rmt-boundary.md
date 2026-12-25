---
title: Boundary behaviour and the Koebe function
---

The mapping theorem says nothing about the boundary. This section states what happens at the boundary when the boundary is a curve, and then gives a bound for the size of the image of a univalent map.

## Jordan regions

Let $J$ be a Jordan curve. By the Jordan curve theorem (@thm:jordan-curve) its complement has two components, a bounded inside $U$ and an unbounded outside, and $J$ is the boundary of each. The complement of $U$ is $J$ together with the outside. This set is closed, connected and unbounded, so $U$ is simply connected by @ex:rmt-complement. So the inside of a Jordan curve has a Riemann map.

::: theorem thm:rmt-caratheodory (Carathéodory) {lean="none: the theorem of Caratheodory on the boundary is not in Mathlib; the proof is long"}
Let $U$ be the inside of a Jordan curve $J$, and let $f \colon U \to \mathbb{D}$ be conformal. Then $f$ extends to a homeomorphism of $\bar U = U \cup J$ onto the closed disc $\bar{\mathbb{D}}$.
:::

We do not prove the theorem here. The main step shows that $f^{-1}$ is uniformly continuous on $\mathbb{D}$, with an estimate on the lengths of the images of small circular arcs, and @exr:rmt-caratheodory leads through this step.

The extension maps $J$ onto the unit circle and keeps the order of points along it. So a Riemann map of a Jordan region is fixed by three boundary values. Choose three points of $J$ in positive order and three points of the unit circle in positive order. Then exactly one conformal map of $U$ onto $\mathbb{D}$ sends the first triple to the second, since the automorphisms of the disc act on triples of boundary points like the Möbius maps in @thm:conf-disc-automorphisms.

For a polygon $P$ the theorem gives the hypothesis of the Schwarz-Christoffel formula (@thm:conf-schwarz-christoffel). Compose a Riemann map of $P$ with the Cayley map. The result is a conformal map of the inside of $P$ onto $\mathbb{H}$ that extends to the boundary, and its inverse sends some points $x_1 < \dots < x_n$ of the real line to the corners. So every polygon is the image of $\mathbb{H}$ under a Schwarz-Christoffel integral. The theorem proves that suitable prevertices $x_k$ exist, but it does not compute them.

## The Koebe function

The size of a simply connected region, seen from a point, is measured by the conformal radius. For bounded convex regions this number is close to the distance to the boundary. The next function shows how far the two can differ.

::: definition def:rmt-koebe-function (Koebe function)
The **Koebe function** is
$$ k(z) = \frac{z}{(1 - z)^2} = \sum_{n=1}^{\infty} n z^n, \qquad z \in \mathbb{D}. $$ {#eq:rmt-koebe}
:::

::: lean def:rmt-koebe-function
:::

::: proposition prop:rmt-koebe-image (The image of the Koebe function) {lean="none: this library has only the value and the derivative at 0, not the image of the function"}
The Koebe function is univalent on $\mathbb{D}$, with $k(0) = 0$ and $k'(0) = 1$, and $k(\mathbb{D}) = \mathbb{C} \setminus (-\infty, -\frac14]$.
:::

::: proof
For $z \in \mathbb{D}$ we have
$$ k(z) = \frac14 \left( \left( \frac{1 + z}{1 - z} \right)^2 - 1 \right). $$
The Möbius map $z \mapsto \frac{1 + z}{1 - z}$ sends $\mathbb{D}$ onto the right half plane $\{ \operatorname{Re} w > 0 \}$ bijectively. The map $w \mapsto w^2$ sends the right half plane bijectively onto $\mathbb{C} \setminus (-\infty, 0]$. The last step $v \mapsto \frac14 (v - 1)$ sends $\mathbb{C} \setminus (-\infty, 0]$ onto $\mathbb{C} \setminus (-\infty, -\frac14]$. A composition of injective maps is injective. The power series gives $k(0) = 0$ and $k'(0) = 1$.
:::

@fig:rmt-koebe-function shows the image of circles and radii. The circles near the boundary fold around the slit, and the radius from $0$ to $-1$ ends at the tip $-\frac14$ of the slit.

::: figure fig:rmt-koebe-function {fig=n5-rmt-koebe-function width=1}
The Koebe function maps the circles $|z| = 0.2, 0.4, 0.6, 0.8$ and twelve radii of the unit disc onto the plane minus the ray $(-\infty, -\frac14]$. The dashed circle has radius $\frac14$; the image of the radius from $0$ to $-1$ ends at its point $-\frac14$.
:::

So the Koebe function is a normalized univalent map whose image contains $D(0, \frac14)$ and no larger disc about $0$. The next theorem says that this is the worst case.

::: theorem thm:rmt-koebe-quarter (Koebe quarter theorem) {lean="none: the area theorem and the bound of Bieberbach are not in Mathlib; the proof is long"}
Let $f$ be univalent on $\mathbb{D}$ with $f(0) = 0$ and $f'(0) = 1$. Then $f(\mathbb{D}) \supseteq D(0, \frac14)$. The Koebe function shows that the constant $\frac14$ cannot be made larger.
:::

We call @thm:rmt-koebe-quarter the **Koebe quarter theorem**. Koebe proved that some constant works, and Bieberbach found the value $\frac14$. The proof uses an area estimate for the coefficients of univalent maps, and @exr:rmt-quarter leads through it. We use the theorem only in the next corollary.

::: corollary cor:rmt-conformal-radius (Conformal radius and distance) {lean="none: rests on thm:rmt-koebe-quarter"}
Let $U \ne \mathbb{C}$ be simply connected, $a \in U$, $d$ the distance from $a$ to $\mathbb{C} \setminus U$, and $f$ the Riemann map of $U$ with base point $a$. Then
$$ \frac{1}{4d} \le f'(a) \le \frac{1}{d}. $$ {#eq:rmt-conformal-radius}
So the conformal radius $R = 1/f'(a)$ satisfies $d \le R \le 4d$.
:::

::: proof
The disc $D(a, d)$ lies in $U$. The map $z \mapsto f(a + dz)$ sends $\mathbb{D}$ into $\mathbb{D}$ and $0$ to $0$, so its derivative $d f'(a)$ at $0$ is at most $1$ by the Schwarz lemma (@thm:conf-schwarz-lemma). This gives $f'(a) \le 1/d$.

The inverse $g = f^{-1}$ maps $\mathbb{D}$ onto $U$, with $g(0) = a$ and $g'(0) = R$. The map $(g - a)/R$ is univalent and normalized, so its image contains $D(0, \frac14)$ by @thm:rmt-koebe-quarter. So $U$ contains $D(a, \frac{R}{4})$, and $d \ge \frac{R}{4}$.
:::

Both bounds are attained. For a disc about $a$ we have $R = d$. For the slit plane $\mathbb{C} \setminus (-\infty, 0]$ and $a = 1$ we have $d = 1$, and the Riemann map $\frac{\sqrt{z} - 1}{\sqrt{z} + 1}$ has the derivative $\frac14$ at $1$, so $R = 4 = 4d$.

::: check chk:rmt-boundary
A univalent map $f$ on $\mathbb{D}$ has $f(0) = 0$ and $f'(0) = 2$. Which disc about $0$ must $f(\mathbb{D})$ contain?
:::

