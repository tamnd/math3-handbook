---
title: Homotopy classes
---

Homotopy sorts the maps from $X$ to $Y$ into classes. This section shows that the classes are well defined, that composition respects them, and that a map into a convex set has only one class.

## An equivalence relation

::: theorem thm:htpy-equivalence-relation (Homotopy is an equivalence relation)
Let $X$ and $Y$ be spaces. On the set of maps from $X$ to $Y$, the relation $f \simeq g$ is an equivalence relation.
:::

::: proof
Reflexive: $H(x, t) = f(x)$ is a homotopy from $f$ to $f$. Symmetric: if $H$ is a homotopy from $f$ to $g$, then $\bar{H}(x, t) = H(x, 1 - t)$ is a homotopy from $g$ to $f$. Transitive: let $F$ go from $f$ to $g$ and $G$ from $g$ to $h$. Put
$$ H(x, t) = \begin{cases} F(x, 2t) & 0 \le t \le \tfrac12 , \\ G(x, 2t - 1) & \tfrac12 \le t \le 1 . \end{cases} $$
The sets $X \times [0, \tfrac12]$ and $X \times [\tfrac12, 1]$ are closed and cover $X \times I$, and at $t = \tfrac12$ both formulas give $g(x)$. So $H$ is continuous by the pasting lemma (@thm:tmap-pasting), and it goes from $f$ to $h$.
:::

::: lean thm:htpy-equivalence-relation
:::

The proof plays the film of $F$ at double speed and then the film of $G$. It needs no condition on $X$, unlike the proof by paths in $C(X, Y)$ of G1.

::: proposition prop:htpy-composition (Composition respects homotopy)
Let $f_0 \simeq f_1 \colon X \to Y$ and $g_0 \simeq g_1 \colon Y \to Z$. Then $g_0 f_0 \simeq g_1 f_1$.
:::

::: proof
Let $F$ go from $f_0$ to $f_1$ and $G$ from $g_0$ to $g_1$. Then $K(x, t) = G(F(x, t), t)$ is the composite of the map $(x, t) \mapsto (F(x, t), t)$ from $X \times I$ to $Y \times I$ with $G$, so it is continuous. It goes from $g_0 f_0$ to $g_1 f_1$.
:::

::: lean prop:htpy-composition
:::

Often a homotopy must keep some points fixed, such as the end points of a path in Chapter 2.

::: definition def:htpy-rel (Homotopy relative to a subspace)
Let $A \subseteq X$ and let $f, g \colon X \to Y$ agree on $A$. A **homotopy relative to a subspace** $A$ from $f$ to $g$ is a homotopy $H$ with $H(a, t) = f(a)$ for all $a \in A$ and $t \in I$. We then write $f \simeq g \ \mathrm{rel}\ A$.
:::

::: lean def:htpy-rel
:::

The three homotopies in the proof of @thm:htpy-equivalence-relation keep $A$ fixed if $F$ and $G$ do. So homotopy relative to $A$ is also an equivalence relation.

## The set of classes

The class of $f$ under $\simeq$ is its **homotopy class** $[f]$, and $[X, Y]$ is the set of homotopy classes of maps from $X$ to $Y$. By @prop:htpy-composition the rule $[g] \circ [f] = [g \circ f]$ is well defined, from $[Y, Z] \times [X, Y]$ to $[X, Z]$. Two cases are easy to compute.

- A map from a point $\{ * \}$ to $Y$ is a point of $Y$, and a homotopy between two such maps is a path (@def:mcon-path, @def:tcon-path-connected). So $[\{ * \}, Y]$ is the set of path components of $Y$ (@def:tcon-path-component).
- Any two maps into $\mathbb{R}^n$ are homotopic, by the straight line. So $[X, \mathbb{R}^n]$ has exactly one element.

The second case holds for every convex set, and the homotopy keeps fixed the points where the two maps agree.

::: proposition prop:htpy-convex (Maps into a convex set)
Let $C \subseteq \mathbb{R}^n$ be convex, and let $f, g \colon X \to C$ be maps. Let $A$ be the set of the points $x$ with $f(x) = g(x)$. Then $f \simeq g \ \mathrm{rel}\ A$, by the straight line homotopy
$$ H(x, t) = (1 - t) f(x) + t g(x) . $$
:::

::: proof
$H$ is continuous as a map into $\mathbb{R}^n$, since addition and multiplication by scalars are continuous. For each $x$ and $t$, $H(x, t)$ lies on the segment from $f(x)$ to $g(x)$, which lies in $C$ because $C$ is convex. So $H$ is a map into $C$. We have $H_0 = f$ and $H_1 = g$, and for $x \in A$ we have $H(x, t) = (1 - t) f(x) + t f(x) = f(x)$ for all $t$.
:::

::: lean prop:htpy-convex
:::

For example, the two maps of @exr:fsp-homotopy-plane are homotopic by the straight line. @fig:htpy-straight-line shows two maps of the circle into the disc $D^2$, which is convex, and the straight line homotopy between them.

::: figure fig:htpy-straight-line {fig=g5-htpy-straight-line width=0.8}
Two maps of the circle into the disc $D^2$: $f(s) = (-0.45 + 0.3 \cos s, 0.3 \sin s)$, a small circle, and $g(s) = (0.4 + 0.35 \cos s, 0.35 \sin 2s)$, a curve that crosses itself. The grey segments join $f(s)$ to $g(s)$ for twelve values of $s$, and the dashed curves are $H_{1/3}$ and $H_{2/3}$. Each point $f(s)$ moves along its segment to $g(s)$.
:::

The proof needs less than convexity. A set $C$ is star-shaped about a point $c$ when the segment from $c$ to each point of $C$ lies in $C$. Then each map $f \colon X \to C$ is homotopic to the constant map $c$, by $H(x, t) = (1 - t) f(x) + t c$. The letter X, drawn as two crossed segments, is star-shaped about its centre.

## Nullhomotopic maps

::: definition def:htpy-nullhomotopic (Nullhomotopic map)
A map $f \colon X \to Y$ is a **nullhomotopic map** when it is homotopic to a constant map.
:::

::: lean def:htpy-nullhomotopic
:::

Every map into a convex or star-shaped set is nullhomotopic. Each map $f \colon X \to S^n$ that is not onto is nullhomotopic too. If $f$ misses the point $p$, then $f$ maps into $S^n \setminus \{ p \}$. This set is homeomorphic to $\mathbb{R}^n$ by the stereographic projection in the proof of @prop:tcpt-sphere, after a rotation, and in $\mathbb{R}^n$ the straight line gives the homotopy. For maps from a sphere there is a test by extension.

::: proposition prop:htpy-nullhomotopic-extends (Nullhomotopic maps of spheres) {lean="none: the proof needs the disc as the cone on the sphere, which Mathlib does not have"}
A map $f \colon S^n \to Y$ is nullhomotopic exactly when it extends to a map $F \colon D^{n+1} \to Y$.
:::

::: proof
If $F$ extends $f$, then $H(x, t) = F((1 - t) x)$ is a homotopy from $f$ to the constant map $F(0)$.

Conversely, let $H$ be a homotopy from $f$ to the constant map $y_0$. Let $p \colon S^n \times I \to D^{n+1}$ be $p(x, t) = (1 - t) x$. It is continuous and onto. Its domain is compact and $D^{n+1}$ is Hausdorff, so $p$ is closed (@thm:tcpt-homeomorphism), and so it is a quotient map (@prop:spq-closed-surjection). The sets $p^{-1}(z)$ are single points for $z \neq 0$, and $p^{-1}(0) = S^n \times \{ 1 \}$, on which $H$ takes the value $y_0$. So by @thm:spq-quotient-universal there is a map $F \colon D^{n+1} \to Y$ with $F((1 - t) x) = H(x, t)$. For $t = 0$ this gives $F(x) = f(x)$ on $S^n$.
:::

So the question whether the identity of $S^1$ is nullhomotopic is the question whether there is a retraction of the disc onto its boundary circle, in the sense of @sec:htpy-retraction. Chapter 2 shows that there is none.

::: check chk:htpy-classes
1. Let $f, g \colon S^1 \to S^1$ be $f(z) = z$ and $g(z) = -z$, in complex notation. Why does the straight line homotopy in $\mathbb{R}^2$ not give a homotopy of maps into $S^1$?
2. How many elements does $[\{ * \}, S^0]$ have? And $[\{ * \}, S^1 \vee S^1]$?
3. Which constant map is $F(0)$ in the proof of @prop:htpy-nullhomotopic-extends when $F(x) = |x|^2$ on $D^2$?
:::
