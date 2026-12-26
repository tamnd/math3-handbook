---
title: The disc and the half plane
---

Let $\mathbb{D} = \{ z : |z| < 1 \}$ be the unit disc and $\mathbb{H} = \{ z : \operatorname{Im} z > 0 \}$ the upper half plane. Both are bounded by a circle in $\hat{\mathbb{C}}$, and a Möbius map takes one onto the other. This section describes that map and the automorphisms of both regions.

## The Cayley transform

::: definition def:conf-cayley (Cayley transform)
The **Cayley transform** is the Möbius map
$$ C(z) = \frac{z - i}{z + i} , \qquad C^{-1}(w) = i \, \frac{1 + w}{1 - w} . $$ {#eq:conf-cayley}
:::

::: lean def:conf-cayley
:::

::: proposition prop:conf-cayley (The half plane onto the disc) {lean="none: this library has only that the half plane goes into the disc, not that the map is onto"}
The Cayley transform maps $\mathbb{H}$ onto $\mathbb{D}$ and $\mathbb{R} \cup \{\infty\}$ onto the unit circle, with $C(i) = 0$, $C(0) = -1$, $C(1) = -i$ and $C(\infty) = 1$.
:::

::: proof
The number $|C(z)| = \frac{|z - i|}{|z + i|}$ is less than $1$ exactly when $z$ is closer to $i$ than to $-i$, that is, when $\operatorname{Im} z > 0$. It is $1$ exactly when $z$ is real. Since $C$ is a bijection of $\hat{\mathbb{C}}$, and $C^{-1}$ maps $\mathbb{D}$ into $\mathbb{H}$ by the same computation, $C$ maps $\mathbb{H}$ onto $\mathbb{D}$.
:::

@fig:conf-cayley shows the image of a grid of $\mathbb{H}$. The horizontal lines $\operatorname{Im} z = t$ go to circles in $\mathbb{D}$ that touch the unit circle at $1 = C(\infty)$. The vertical lines go to arcs that meet the unit circle at right angles, since they are parts of lines that meet $\mathbb{R}$ at right angles.

::: figure fig:conf-cayley {fig=n5-conf-cayley width=0.66 panels=2}
(a) The lines $\operatorname{Re} z = k/2$, $-4 \le k \le 4$, and $\operatorname{Im} z = 0.25, 0.5, 1, 2$ in $\mathbb{H}$. (b) Their images under the Cayley transform. The line $\operatorname{Im} z = t$ goes to the circle with centre $\frac{t}{1 + t}$ and radius $\frac{1}{1 + t}$, which touches the unit circle at $1$. The point $i$ goes to $0$.
:::

## Automorphisms of the disc

For $a \in \mathbb{D}$ let
$$ \varphi_a(z) = \frac{z - a}{1 - \bar a z} . $$ {#eq:conf-phi}
Its pole $\frac{1}{\bar a}$ lies outside the closed disc, and $\varphi_a(a) = 0$. A direct computation gives the identity
$$ 1 - |\varphi_a(z)|^2 = \frac{(1 - |a|^2)(1 - |z|^2)}{|1 - \bar a z|^2} , $$ {#eq:conf-phi-identity}
since $|1 - \bar a z|^2 - |z - a|^2 = 1 + |a|^2 |z|^2 - |z|^2 - |a|^2 = (1 - |a|^2)(1 - |z|^2)$.

::: proposition prop:conf-phi (The maps $\varphi_a$) {lean="none: this library has only that the disc goes into itself, not that the map is conformal and onto"}
Let $a \in \mathbb{D}$. The map $\varphi_a$ is a conformal map of $\mathbb{D}$ onto $\mathbb{D}$ with $\varphi_a(a) = 0$, and $\varphi_a^{-1} = \varphi_{-a}$. It maps the unit circle onto itself, and
$$ \varphi_a'(0) = 1 - |a|^2 , \qquad \varphi_a'(a) = \frac{1}{1 - |a|^2} . $$ {#eq:conf-phi-derivative}
:::

::: proof
By @eq:conf-phi-identity, $|\varphi_a(z)| < 1$ when $|z| < 1$ and $|\varphi_a(z)| = 1$ when $|z| = 1$. A computation shows $\varphi_{-a}(\varphi_a(z)) = z$, so $\varphi_{-a}$ is the inverse of $\varphi_a$, and it maps $\mathbb{D}$ into $\mathbb{D}$ for the same reason. So $\varphi_a$ is a bijection of $\mathbb{D}$. By @eq:conf-mobius-derivative, $\varphi_a'(z) = \frac{1 - |a|^2}{(1 - \bar a z)^2}$, which gives @eq:conf-phi-derivative and is never $0$.
:::

::: definition def:conf-disc-automorphism (Automorphisms of the disc)
An **automorphism of the disc** is a conformal map of $\mathbb{D}$ onto $\mathbb{D}$. The turns $z \mapsto e^{i\theta} z$, the maps $\varphi_a$ and their compositions are automorphisms of the disc.
:::

::: lean def:conf-disc-automorphism
:::

The next section proves that every automorphism of the disc is $e^{i\theta} \varphi_a$ for some $\theta$ and $a$ (@thm:conf-disc-automorphisms). So the automorphisms move every point to every other point: $\varphi_{-b} \circ \varphi_a$ sends $a$ to $b$. @fig:conf-disc-automorphism shows how $\varphi_a$ moves the disc. Points near $a$ move to $0$ and spread out, and the points on the other side move close to the circle.

::: figure fig:conf-disc-automorphism {fig=n5-conf-disc-automorphism width=0.66 panels=2}
(a) The circles $|z| = 0.2, 0.4, 0.6, 0.8$ and twelve radii of $\mathbb{D}$. (b) Their images under $\varphi_a$ with $a = 0.5$. The circles go to circles and the radii to arcs of circles through $\varphi_a(0) = -0.5$ and $\varphi_a(\infty) = -\frac{1}{\bar a} = -2$.
:::

## Automorphisms of the half plane

For a Möbius map $T$ with a real matrix, a short computation gives
$$ \operatorname{Im} T(z) = \frac{(ad - bc) \operatorname{Im} z}{|cz + d|^2} . $$ {#eq:conf-im}

::: proposition prop:conf-half-plane-automorphisms (Automorphisms of the half plane) {lean="none: this library has only that these maps are automorphisms, not that there are no others"}
Let $a, b, c, d$ be real with $ad - bc = 1$. Then $T(z) = \frac{az + b}{cz + d}$ is an automorphism of $\mathbb{H}$. Every automorphism of $\mathbb{H}$ has this form, and the matrices $M$ and $-M$ give the same map.
:::

::: proof
By @eq:conf-im, $T$ maps $\mathbb{H}$ into $\mathbb{H}$, and so does its inverse, which has the real matrix $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ of determinant $1$. Conversely, let $F$ be an automorphism of $\mathbb{H}$. Then $C \circ F \circ C^{-1}$ is an automorphism of $\mathbb{D}$, so it is a Möbius map by @thm:conf-disc-automorphisms, and $F$ is a Möbius map. It maps $\mathbb{H}$ onto $\mathbb{H}$, so by continuity it maps the boundary $\mathbb{R} \cup \{\infty\}$ onto itself. Then $F$ sends $0, 1, \infty$ to three points of $\mathbb{R} \cup \{\infty\}$, and the matrix of @alg:conf-three-points is real. By @eq:conf-im its determinant $\delta$ is positive, since $F(i) \in \mathbb{H}$, and the matrix divided by $\sqrt\delta$ has determinant $1$. The last claim is part 3 of @thm:conf-mobius-group.
:::

So the automorphisms of $\mathbb{H}$ correspond to the real $2 \times 2$ matrices of determinant $1$, with $M$ and $-M$ identified. The map $S(z) = -\frac{1}{z}$, with the matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, and the translation $z \mapsto z + 1$ have integer matrices. The maps with integer matrices of determinant $1$ are the modular transformations of number theory.

::: check chk:conf-disc
1. Find an automorphism of $\mathbb{D}$ that sends $\frac12$ to $-\frac{i}{2}$.
2. Find an automorphism of $\mathbb{H}$ that sends $i$ to $2 + 3i$.
3. Show that $z \mapsto \frac{2z + 1}{z + 1}$ maps $\mathbb{H}$ onto $\mathbb{H}$.
:::
