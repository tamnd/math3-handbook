---
title: The Riemann mapping theorem
---

Riemann stated the theorem in his dissertation of 1851 and proved it with an argument that was later found to have a gap. This section states it, proves the uniqueness part and draws the consequences. The existence proof takes the next section.

## The statement

::: theorem thm:rmt-riemann-mapping (Riemann mapping theorem) {lean="none: rests on prop:rmt-extremal and prop:rmt-onto"}
Let $U \ne \mathbb{C}$ be a simply connected region and let $a \in U$. Then there is a unique conformal map $f$ of $U$ onto $\mathbb{D}$ with $f(a) = 0$ and $f'(a) > 0$.
:::

We call @thm:rmt-riemann-mapping the **Riemann mapping theorem**, and $f$ the *Riemann map* of $U$ with base point $a$. The conditions $f(a) = 0$ and $f'(a) > 0$ normalize the map. Without them there are more maps: if $f$ is one, then so is $T \circ f$ for each automorphism $T$ of the disc. The number $f'(a)$ measures how large $U$ is seen from $a$. Its inverse $1/f'(a)$ is the *conformal radius* of $U$ at $a$: for the disc $D(a, R)$ the map is $(z - a)/R$, and the conformal radius is $R$.

The hypothesis $U \ne \mathbb{C}$ is needed. A conformal map $f \colon \mathbb{C} \to \mathbb{D}$ would be a bounded entire function, so a constant by Liouville's theorem (@thm:cif-liouville), and a constant is not injective.

## Uniqueness

::: theorem thm:rmt-uniqueness (Uniqueness of the normalized map)
Let $f_1$ and $f_2$ be conformal maps of a region $U$ onto $\mathbb{D}$ with $f_1(a) = f_2(a) = 0$ and $f_1'(a) > 0$, $f_2'(a) > 0$. Then $f_1 = f_2$.
:::

::: proof
The map $T = f_2 \circ f_1^{-1}$ is a conformal map of $\mathbb{D}$ onto $\mathbb{D}$ with $T(0) = 0$. By @thm:conf-disc-automorphisms it is a turn, $T(w) = e^{i\theta} w$. By the chain rule and @prop:conf-inverse,
$$ e^{i\theta} = T'(0) = \frac{f_2'(a)}{f_1'(a)} > 0 , $$
so $e^{i\theta} = 1$ and $f_2 = T \circ f_1 = f_1$.
:::

::: lean thm:rmt-uniqueness
:::

## Consequences

The theorem sorts the simply connected regions. Conformal equivalence is an equivalence relation (@def:conf-equivalent, @prop:conf-inverse), and the theorem puts every simply connected region other than $\mathbb{C}$ into the class of $\mathbb{D}$.

::: corollary cor:rmt-two-classes (Two classes) {lean="none: rests on thm:rmt-riemann-mapping"}
Any two simply connected regions other than $\mathbb{C}$ are conformally equivalent. Up to conformal equivalence there are exactly two simply connected regions, $\mathbb{C}$ and $\mathbb{D}$.
:::

::: proof
If $U$ and $V$ are simply connected and not $\mathbb{C}$, let $f$ and $g$ be conformal maps of them onto $\mathbb{D}$. Then $g^{-1} \circ f$ is a conformal map of $U$ onto $V$. The region $\mathbb{C}$ is not equivalent to $\mathbb{D}$ by Liouville's theorem, as above.
:::

Topology does not see the difference between the two classes: the map $z \mapsto \frac{z}{1 + |z|}$ is a homeomorphism of $\mathbb{C}$ onto $\mathbb{D}$. The difference is analytic. The automorphisms of a simply connected region $U \ne \mathbb{C}$ are the maps $f^{-1} \circ T \circ f$ with $T$ an automorphism of the disc, so they form a group of the same shape for all such regions (@exr:rmt-automorphisms).

For many regions the map can be written down. Chapter 9 has the Cayley transform for the upper half plane, the exponential for strips and powers for sectors. These combine with the maps $\varphi_a(z) = \frac{z - a}{1 - \bar a z}$ (@prop:conf-phi) to give normalized maps.

::: example ex:rmt-slit-disc (The slit disc)
Let $U = \mathbb{D} \setminus (-1, 0]$, as in @fig:rmt-opening. The principal square root maps $U$ onto the right half disc, and $u = i \sqrt z$ turns it into the upper half disc $\{ |u| < 1 , \ \operatorname{Im} u > 0 \}$. The Möbius map $u \mapsto \frac{1 + u}{1 - u}$ sends the segment $(-1, 1)$ to the positive axis and the upper half circle to the positive imaginary axis, so it maps the upper half disc onto the first quadrant. Squaring maps the quadrant onto the upper half plane $\mathbb{H}$, and the Cayley transform maps $\mathbb{H}$ onto $\mathbb{D}$. The composite
$$ g(z) = \frac{v - i}{v + i} , \qquad v = \Big( \frac{1 + i\sqrt z}{1 - i\sqrt z} \Big)^2 , $$ {#eq:rmt-slit-disc}
is a conformal map of $U$ onto $\mathbb{D}$. To normalize at $a = 1/2$, put $f = e^{i\theta} \varphi_{g(a)} \circ g$, with $\theta$ chosen to make $f'(a) > 0$.
:::

The theorem covers regions for which no formula is known, for example the inside of a polygon with many sides or of a curve with corners at a dense set of points. For those the map must be computed, and @sec:rmt-computing shows one way.

::: check chk:rmt-theorem
Find the Riemann map of the upper half plane $\mathbb{H}$ with base point $i$, and its conformal radius at $i$.
:::

