---
title: Exercises
---

::: exercise exr:fpr-quadratic-fibres {level=1}
Find the fibres of $\operatorname{Spec}\mathbb{Z}[x]/(x^2 - 3)$ over $2$, $3$, $5$, $11$ and $13$. Give the points, their residue fields and their multiplicities.
:::

::: exercise exr:fpr-characteristics {level=1}
Show that $\operatorname{Spec}\mathbb{Q} \times_{\mathbb{Z}} \operatorname{Spec}\mathbb{F}_p = \varnothing$, once with the points and once with the rings.
:::

::: exercise exr:fpr-basic-intersection {level=1}
Let $X = \operatorname{Spec} A$ and $f, g \in A$. Find $D(f) \times_X D(g)$ from the tensor product, and compare it with $D(f) \cap D(g)$.
:::

::: exercise exr:fpr-gaussian-field {level=1}
How many points has $\operatorname{Spec}\mathbb{C} \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{Q}(i)$? Find their residue fields.
:::

::: exercise exr:fpr-sum-ideals {level=2}
1. Let $Z = \operatorname{Spec} A/I$ and $Z' = \operatorname{Spec} A/J$ in $X = \operatorname{Spec} A$. Show that $Z \times_X Z' = \operatorname{Spec} A/(I + J)$.
2. The ideal $I \cap J$ defines a closed subscheme, the *union* of $Z$ and $Z'$. Show that it is the scheme-theoretic image of the disjoint union $Z \sqcup Z' \to X$.
3. In $\mathbb{A}^2_k$ let $L_1$, $L_2$ and $D$ be the lines $x = 0$, $y = 0$ and $x = y$. Compare the intersection of $D$ with the union of $L_1$ and $L_2$ to the union of $D \cap L_1$ and $D \cap L_2$.
:::

::: exercise exr:fpr-graph {level=2}
Let $u, v : X \to Y$ be $S$-morphisms.

1. Show that the graph of $u$ is the base change of the diagonal $\Delta_Y : Y \to Y \times_S Y$ along $u \times \mathrm{id}_Y : X \times_S Y \to Y \times_S Y$.
2. Let $E$ be the base change of $\Delta_Y$ along $(u, v) : X \to Y \times_S Y$. Show that a morphism $h : T \to X$ factors through $E$ exactly when $u \circ h = v \circ h$.
3. Let $Y$ and $S$ be affine. Show that $E$ is a closed subscheme of $X$. Give an example with $Y$ the line with two origins for which $E$ is not closed.
:::

::: exercise exr:fpr-pasting {level=2}
Use @prop:lim-pasting.

1. Let $S' \to S$ be a morphism that sends $s'$ to $s$, and let $X$ be an $S$-scheme. Show that $(X_{S'})_{s'} = X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(s')$.
2. Describe the fibre of $X \times_S Y \to Y$ over $y \in Y$.
3. A property of morphisms is kept under base change and under composition. Show that for $S$-morphisms $u : X \to X'$ and $v : Y \to Y'$ with the property, $u \times v$ has it too.
:::

::: exercise exr:fpr-chart-of-blowup {level=2}
Let $k$ be a field and $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$ the morphism $(x, y) \mapsto (x, xy)$. Let $P$ be a point of the target, closed or not, with the coordinates $a, b \in \kappa(P)$. Find the fibre over $P$. What is the image of $f$? Is it open, closed or neither?
:::

::: exercise exr:fpr-surjective {level=2}
1. Show that a base change of a surjective morphism is surjective.
2. Let $S' \to S$ be surjective, and let $X_{S'} \to S'$ be surjective. Show that $X \to S$ is surjective.
3. Find a morphism that is bijective on the points and has a base change to a nonempty scheme with all fibres of two points.
:::

::: exercise exr:fpr-universally-injective {level=3}
A morphism $f : X \to S$ is *universally injective* if each base change of $f$ is injective.

1. Show that $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$ is injective but not universally injective.
2. Show that these conditions are equivalent. (a) $f$ is universally injective. (b) For each field $K$ the map $X(K) \to S(K)$ is injective. (c) $f$ is injective, and for each $x \in X$ and $a \in \kappa(x)$ there is $n \ge 0$ with $a^{q^n} \in \kappa(f(x))$. Here $q$ is the characteristic of $\kappa(x)$ if this is positive, and $q = 1$ otherwise.
:::

::: exercise exr:fpr-dvr-ideal {level=3}
Let $R$ be a discrete valuation ring with the field of fractions $K$. Let $X = \operatorname{Spec} R$, with the generic point $\eta$ and the closed point $x$.

1. Show that $\mathcal{I}(X) = 0$, $\mathcal{I}(\{\eta\}) = K$ and $\mathcal{I}(\varnothing) = 0$ defines a sheaf of ideals in $\mathcal{O}_X$.
2. Find the stalks of $\mathcal{O}_X/\mathcal{I}$ and the set $Z$ of the points where they are not $0$. Show that $Z$ with the restriction of this sheaf is not a scheme.
3. Find all sheaves of ideals on $X$ that are kernels of $\mathcal{O}_X \to i_*\mathcal{O}_Z$ for a closed immersion $i : Z \to X$.
:::

::: exercise exr:fpr-separable {level=3}
Let $K$ be a finite extension field of $k$. Show that $K \otimes_k \overline{k}$ is reduced exactly when $K$ is separable over $k$. Show that the number of points of $\operatorname{Spec}(K \otimes_k \overline{k})$ is the separable degree $[K : k]_s$. What is the ring for $k = \mathbb{F}_p(t)$ and $K = k(t^{1/p})$?
:::

::: exercise exr:fpr-rational-connected {level=3}
Let $X$ be a connected scheme over a field $k$ with a $k$-rational point $x_0$. Show that $X$ is geometrically connected. Show first that $X_K \to X$ is an open map for each extension field $K$ of $k$, and a closed map if $K$ is algebraic over $k$.
:::

::: exercise exr:fpr-circle-line {level=3}
Let $C$ be the circle $x^2 + y^2 = 1$ over $\mathbb{Q}$.

1. Use @eq:fpr-circle-lines to show that $C$ is isomorphic to $\mathbb{P}^1_{\mathbb{Q}}$ without one closed point, whose residue field is $\mathbb{Q}(i)$.
2. Show that $C$ is not isomorphic to an open subscheme of $\mathbb{A}^1_{\mathbb{Q}}$, but that $C_{\mathbb{Q}(i)}$ is isomorphic to an open subscheme of $\mathbb{A}^1_{\mathbb{Q}(i)}$.
:::

::: exercise exr:fpr-thickenings {level=3}
Let $k$ be a field, $T = \bigsqcup_{n \ge 1}\operatorname{Spec} k[x]/(x^n)$, and $g : T \to \mathbb{A}^1_k$ the morphism that is the closed immersion on each piece. Show that $\mathbb{A}^1_k$ is the only closed subscheme of $\mathbb{A}^1_k$ through which $g$ factors. What is the closure of $g(T)$? Where does the proof of @prop:fpr-image fail?
:::

::: exercise exr:fpr-field-dimension {level=4 source=sharp1977}
Let $K$ and $L$ be extension fields of $k$ with the transcendence degrees $m$ and $n$, finite or infinite. Show that $\dim(K \otimes_k L) = \min(m, n)$, where the dimension is $\infty$ if $m$ and $n$ are infinite. Compare with the dimension of $\mathbb{A}^1_k \times_k \mathbb{A}^1_k$ and its points over the pair of generic points.
:::

::: exercise exr:fpr-frequencies {level=2 compute=true}
Use @alg:fpr-fibre for $f = x^3 - x - 1$ and all prime numbers $p < 1000$ other than $23$. How often does each of the three shapes of the fibre appear? Compare the frequencies with the numbers of the three cycle types in the group $S_3$.
:::

::: exercise exr:fpr-lean {level=2 lean=true}
State and prove @lem:fpr-affine in Lean. Mathlib knows that the tensor product is a pushout of commutative rings.
:::

::: lean exr:fpr-lean
:::

## Talk about it

1. Explain to a friend why a product of two lines has points that are not pairs. Use a pair of transcendental numbers.
2. "The number of solutions modulo $4$" and "the fibre over $2$" both come from the circle $C$. What does each of them know that the other does not?
3. Two circles with different centres in the plane over $\mathbb{R}$ can meet in two points, touch or miss each other. How do the intersections as schemes differ, and what do they have in common?

Project: draw the fibres of $\operatorname{Spec}\mathbb{Z}[x]/(f)$ for three polynomials of degree $4$ over the primes below $100$. Find the primes with a fibre that is not reduced, and compare them with the discriminant.
