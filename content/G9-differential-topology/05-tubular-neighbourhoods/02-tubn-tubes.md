---
title: Tubes
---

In this section $M$ is a manifold without boundary and $S \subseteq M$ is a submanifold without boundary of codimension $k$ that is a closed subset. Neither of them needs to be compact. By @thm:msrd-whitney we take $M$ to be a closed subset of some $\mathbb{R}^K$. Then $\nu_S$ is the normal bundle @eq:trnv-normal, with the length $|v|$ of $\mathbb{R}^K$ on its fibres, and we identify $z \in S$ with $(z, \mathbf{0})$.

A *tube* of $S$ in $M$ is a diffeomorphism $e$ from the whole bundle $\nu_S$ onto an open subset of $M$ with $e(z, \mathbf{0}) = z$ for all $z \in S$. Its image is a [[tubular-neighbourhood|tubular neighbourhood]] of $S$. For $c > 0$ the *closed tube* of radius $c$ is the image of $\overline{D}_c\nu_S = \{ (z, v) \in \nu_S : |v| \leq c \}$. @fig:tubn-tube shows a tube of a curve in a surface.

::: figure fig:tubn-tube {fig=g9-tubn-tube width=0.95}
A tube of a curve in a surface. (a) The bundle $\nu_S$ over a curve $S$, with its fibres. (b) The surface $M$ with the images of the fibres, the normal discs of dimension $1$. They are disjoint, and each of them meets $S$ in one point.
:::

## The theorem

@lem:trnv-compact-tube gives such a neighbourhood for a compact $S$, as the image of the vectors shorter than one constant $c$. The next theorem has no compactness, and it uses the whole bundle. A constant radius is not possible in general: the curve in @fig:trnv-retraction has two parts that come together at infinity.

::: theorem thm:tubn-tubular (Tubular neighbourhoods) {lean="none: Mathlib has no tubular neighbourhoods"}
Let $S$ be a submanifold of $M$ that is a closed subset, both without boundary, and let $W \subseteq M$ be open with $S \subseteq W$. There is a tube $e \colon \nu_S \to M$ of $S$ with $e(\nu_S) \subseteq W$ and these properties.

1. For $(z, v) \in \nu_S$ the derivative of $t \mapsto e(z, tv)$ at $t = 0$ is $v$.
2. The closed tube $e(\overline{D}_c\nu_S)$ is a closed subset of $M$ for each $c > 0$.
:::

::: proof
*Step 1: a map near the zero section.* Let $\rho \colon U \to M$ be the retraction of @lem:trnv-retraction for $M \subseteq \mathbb{R}^K$. The set $P = \{ (z, v) \in \nu_S : z + v \in U \}$ is open and contains the zero section. On $P$ let $E(z, v) = \rho(z + v)$. As in the proof of @lem:trnv-compact-tube, $dE$ at $(z, \mathbf{0})$ is the identity on $T_zS$ and on the normal vectors, so it is an isomorphism.

*Step 2: one radius for each point.* For $z \in S$ and $c > 0$ let $V_c(z)$ be the set of the $(z', v') \in \nu_S$ with $|z' - z| < c$ and $|v'| < c$. For small $c$ this set lies in $P$, and $E$ maps it diffeomorphically onto an open set. Let $R(z)$ be the supremum of all such $c \leq 1$. As in the proof of @lem:trnv-retraction, $E$ is a diffeomorphism on $V_{R(z)}(z)$ too, and $|R(z) - R(z')| \leq |z - z'|$. So $R$ is continuous.

*Step 3: injective near the zero section.* Let $D$ be the set of the $(z, v) \in \nu_S$ with $|v| < R(z)$, with $E(z, v) \in W$ and with $|E(z, v) - z| < R(z)/2$. The set $D$ is open, and it contains the zero section. Let $E(z, v) = E(z', v')$ with both pairs in $D$ and $R(z') \leq R(z)$. Then $|z - z'| \leq |z - E(z, v)| + |E(z', v') - z'| < R(z)$, and $|v'| < R(z') \leq R(z)$. So both pairs lie in $V_{R(z)}(z)$, where $E$ is injective, and they are equal. Hence $E$ maps $D$ diffeomorphically onto an open subset of $W$.

*Step 4: the whole bundle.* Each $z_0 \in S$ has a neighbourhood in $S$ and a number $c > 0$ such that $(z, v) \in D$ for $z$ in this neighbourhood and $|v| \leq c$. So @lem:trnv-small-function gives a smooth $\varepsilon \colon S \to (0, \infty)$ with $(z, v) \in D$ whenever $|v| < \varepsilon(z)$. The map
$$ \lambda(z, v) = \Bigl( z, \ \frac{v}{\sqrt{1 + |v|^2 / \varepsilon(z)^2}} \Bigr) $$ {#eq:tubn-shrink}
sends $\nu_S$ diffeomorphically onto the set of the vectors with $|v| < \varepsilon(z)$. Its inverse is $(z, w) \mapsto (z, w / \sqrt{1 - |w|^2/\varepsilon(z)^2})$. The derivative of $t \mapsto \lambda(z, tv)$ at $0$ is $v$. So $e = E \circ \lambda$ is a tube with property 1, since $dE$ is the identity on the normal vectors at $(z, \mathbf{0})$.

*Property 2.* Let $e(z_j, v_j) \to p \in M$ with $|v_j| \leq c$. By the definition of $D$ we have $|e(z_j, v_j) - z_j| < 1$, so the points $z_j$ stay in a bounded part of $S$. Since $S$ is closed in $\mathbb{R}^K$, a subsequence of $(z_j, v_j)$ converges to some $(z, v) \in \overline{D}_c\nu_S$, and $p = e(z, v)$.
:::

Steps 1 to 4 do not use that $S$ is closed. So each embedded submanifold has a tube. Property 2 needs the hypothesis.

If $k = 0$, then $S$ is a union of components of $M$ and $\nu_S = S$. If $\dim S = 0$, then $S$ is a closed set of isolated points, and the tube consists of disjoint copies of $\mathbb{R}^n$ around them.

## Level sets

When is $S$ a level set? The normal bundle decides this.

::: proposition prop:tubn-framed (Level sets have a trivial normal bundle) {lean="none: Mathlib has no normal bundle of a submanifold"}
Let $M$ be a manifold without boundary, and let $S \subseteq M$ be a compact submanifold without boundary of codimension $k \geq 1$. The following statements are equivalent.

1. The normal bundle $\nu_S$ is trivial.
2. There are an open set $W \supseteq S$ and $k$ smooth functions $g_1, \dots, g_k$ on $W$ whose common zeros are the points of $S$, and their differentials are linearly independent at each point of $S$.
3. There is a smooth map $f \colon M \to S^k$ with a regular value $c$ such that $S = f^{-1}(c)$.
:::

::: proof
*3 gives 2.* Take a chart of $S^k$ around $c$ that sends $c$ to $\mathbf{0}$, and compose it with $f$.

*2 gives 1.* Let $g = (g_1, \dots, g_k)$. For $z \in S$ the map $dg_z \colon T_zM \to \mathbb{R}^k$ is onto, and its kernel is $T_zS$ by @thm:sie-regular-level-set. So $dg_z$ maps the normal space isomorphically onto $\mathbb{R}^k$. By @lem:vbd-fibrewise-iso, $(z, v) \mapsto (z, dg_z(v))$ is an isomorphism from $\nu_S$ to $S \times \mathbb{R}^k$.

*1 gives 3.* Let $e$ be a tube of $S$ and let $\tau \colon \nu_S \to S \times \mathbb{R}^k$ be an isomorphism of bundles. Let $W = e(\nu_S)$, and let $g \colon W \to \mathbb{R}^k$ be $e^{-1}$, followed by $\tau$ and by the projection to $\mathbb{R}^k$. This is a submersion with $g^{-1}(\mathbf{0}) = S$. The set $C = \{ p \in W : |g(p)| \leq 1 \}$ is the image of $S \times \{ |\mathbf{x}| \leq 1 \}$ under a continuous map, so it is compact, and it is closed in $M$.

Now we wrap $\mathbb{R}^k$ round the sphere such that all points with $|\mathbf{x}| \geq 1$ go to the north pole $N$. Let $\sigma \colon S^k \setminus \{N\} \to \mathbb{R}^k$ be the stereographic chart, and let $h$ be the step of @lem:pou-step, which is $0$ for $t \leq 0$ and $1$ for $t \geq 1$. Put
$$ q(\mathbf{x}) = \sigma^{-1}\Bigl( \frac{\mathbf{x}}{h(2 - 2|\mathbf{x}|^2)} \Bigr) \text{ for } |\mathbf{x}| < 1 , \qquad q(\mathbf{x}) = N \text{ for } |\mathbf{x}| \geq 1 . $$ {#eq:tubn-collapse}
In the chart $\mathbf{y} \mapsto \mathbf{y}/|\mathbf{y}|^2$ around $N$ this map is $\mathbf{x} \mapsto h(2 - 2|\mathbf{x}|^2) \, \mathbf{x} / |\mathbf{x}|^2$, for all $\mathbf{x} \neq \mathbf{0}$. So $q$ is smooth, also at the points with $|\mathbf{x}| = 1$. For $|\mathbf{x}|^2 \leq \tfrac12$ it is $\sigma^{-1}$, and $\mathbf{0}$ is the only point that goes to $c = \sigma^{-1}(\mathbf{0})$. Let $f = q \circ g$ on $W$ and $f = N$ on $M \setminus C$. Both rules agree on $W \setminus C$, both sets are open, and they cover $M$. So $f$ is smooth. Near $S$ it is the submersion $\sigma^{-1} \circ g$, so $c$ is a regular value and $f^{-1}(c) = S$.
:::

The empty set has all three properties: a constant map $f$ has regular values without preimages.

The functions of statement 2 live near $S$ only, and this is necessary. A point $p \in S^2$ is a level set of the identity $S^2 \to S^2$. It is no regular level set of a smooth map $f \colon S^2 \to \mathbb{R}^2$. The number of the points of $f^{-1}(c)$ modulo $2$ is the same for all regular values $c$ (@thm:pou-mod2-degree). It is $0$ for a value outside of the compact set $f(S^2)$, and it is $1$ for a level set with one point.

::: example ex:tubn-cp2-line (A line in the complex projective plane)
Let $L \cong S^2$ be a complex line in $\mathbb{C}P^2$. By @ex:oint-projective-plane, $L \cdot L = 1$. A small copy of the bundle $\nu_L$ is a neighbourhood of $L$, so the Euler number of $\nu_L$ is $1$ up to a sign that depends on the orientations. A trivial bundle has a section without zeros, and its Euler number is $0$. So $\nu_L$ is not trivial. By @prop:tubn-framed the line is no regular level set of a map $\mathbb{C}P^2 \to S^2$, and no two smooth functions near $L$ with independent derivatives have $L$ as their set of common zeros.

In $S^2 \times S^2$ the sphere $S^2 \times \{b\}$ is the preimage of $b$ under the second projection. So its normal bundle is trivial. The spheres $L$ and $S^2 \times \{b\}$ are diffeomorphic, and their neighbourhoods are not alike: two copies of $L$ that are near $L$ meet, and two copies of $S^2 \times \{b\}$ need not meet.
:::

::: check chk:tubn-tubes
1. Where does the proof of @thm:tubn-tubular use the condition $|E(z, v) - z| < R(z)/2$? Why is a bound for $|v|$ not enough?
2. Let $S = \{ (x, 0) : 0 < x < 1 \} \subset \mathbb{R}^2$. It is not closed. Find a tube of $S$ whose closed tubes are not closed in $\mathbb{R}^2$.
3. Which map $f \colon S^1 \times S^1 \to S^1$ has the circle $S^1 \times \{1\}$ as a regular level set?
4. Is the circle in the middle of a Möbius band the zero set of a smooth function on the band whose derivative is not zero along the circle?
:::
