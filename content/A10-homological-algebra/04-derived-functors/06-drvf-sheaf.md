---
title: The cohomology of a sheaf
---

## Global sections

Let $X$ be a topological space and $\mathcal{F}$ a sheaf of abelian groups on $X$. We write $\Gamma(X, \mathcal{F}) = \mathcal{F}(X)$ for the group of the global sections. An exact sequence $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$ of sheaves gives an exact sequence
$$ 0 \to \Gamma(X, \mathcal{F}) \to \Gamma(X, \mathcal{G}) \to \Gamma(X, \mathcal{H}) , $$
since the kernel of a morphism of sheaves is taken on sections (@thm:shv-abelian). The last map need not be onto. A section of $\mathcal{H}$ lifts near each point, and the local lifts may not fit together. So $\Gamma(X, -)$ is a left exact functor from $\mathsf{Sh}(X, \mathsf{Ab})$ to abelian groups, and its source has enough injectives (@thm:resl-sheaves).

::: definition def:drvf-sheaf-cohomology (Sheaf cohomology)
The **sheaf cohomology** of a space $X$ with values in a sheaf $\mathcal{F}$ of abelian groups is
$$ H^i(X, \mathcal{F}) = R^i\Gamma(X, -)(\mathcal{F}) . $$
For an abelian group $A$ we write $H^i(X, A)$ for $H^i(X, \underline{A})$, where $\underline{A}$ is the [[constant-sheaf|constant sheaf]].
:::

::: lean def:drvf-sheaf-cohomology
:::

So $H^0(X, \mathcal{F}) = \mathcal{F}(X)$, and by @thm:drvf-long-exact a short exact sequence of sheaves gives the long exact sequence
$$ 0 \to \mathcal{F}(X) \to \mathcal{G}(X) \to \mathcal{H}(X) \xrightarrow{\ \delta\ } H^1(X, \mathcal{F}) \to H^1(X, \mathcal{G}) \to H^1(X, \mathcal{H}) \xrightarrow{\ \delta\ } H^2(X, \mathcal{F}) \to \cdots . $$ {#eq:drvf-sheaf-long}

::: example ex:drvf-one-point (Spaces with nothing to glue)
Suppose that $X$ has a point $x$ whose only open neighborhood is $X$. Then $\mathcal{F}(X) = \mathcal{F}_x$ is a stalk, and this is an exact functor of $\mathcal{F}$. So $H^i(X, \mathcal{F}) = 0$ for all $i > 0$ and all sheaves. The one-point space and the Sierpiński space, with $x = 0$, are of this kind.
:::

## The logarithm

Let $X = \mathbb{C} \setminus \{0\}$. By @prop:shv-exponential the sequence $0 \to \underline{2\pi i\mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0$ with the exponential function is exact on $X$. Let $g\colon X \to \mathbb{C}^\times$ be continuous. By @eq:drvf-sheaf-long
$$ \delta(g) \in H^1(X, 2\pi i\mathbb{Z}) \quad \text{is } 0 \text{ exactly when } g = \exp \circ f \text{ for a continuous } f\colon X \to \mathbb{C} . $$
So $\delta(g)$ is the obstruction to a continuous logarithm of $g$, and it is an element of a group that knows nothing about $g$. For $g = z$ there is no logarithm. If $z^k = \exp(f(z))$ on $X$, then $f(e^{it}) - ikt$ is continuous in $t \in [0, 2\pi]$ with values in $2\pi i\mathbb{Z}$. So it is constant. Its values at $0$ and $2\pi$ are $f(1)$ and $f(1) - 2\pi i k$, so $k = 0$. Now $\delta$ is a homomorphism, and $\delta(z^k) = k\,\delta(z)$. So $\delta(z)$ has infinite order, and $H^1(X, 2\pi i\mathbb{Z})$ contains a copy of $\mathbb{Z}$. @fig:drvf-logarithm shows where the local logarithms fail to fit.

::: figure fig:drvf-logarithm {fig=a10-drvf-logarithm width=0.95}
Left: the unit circle, cut into four arcs. Right: the imaginary part of a logarithm of $z = e^{it}$. We start at $z = 1$ with the value $0$ and follow the circle once. Each arc has a continuous logarithm, but at the end the value is $2\pi$. The jump $2\pi i$ is what the class $\delta(z)$ records.
:::

## Pullback

A continuous map $f\colon Y \to X$ pulls sections back: $s \in \mathcal{F}(X)$ gives the global section of $f^{-1}\mathcal{F}$ (@def:shv-images) with the germ $s_{f(y)}$ at the point $y$, in the notation of @eq:shv-inverse-stalk. Universality carries this to all degrees.

::: proposition prop:drvf-pullback (Pullback of classes) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $f\colon Y \to X$ be continuous. There is exactly one family of homomorphisms $f^\ast\colon H^i(X, \mathcal{F}) \to H^i(Y, f^{-1}\mathcal{F})$ that is natural in $\mathcal{F}$, commutes with $\delta$, and is the pullback of sections for $i = 0$. For $g\colon W \to Y$ we have $(fg)^\ast = g^\ast f^\ast$.
:::

::: proof
By @eq:shv-inverse-stalk the functor $f^{-1}$ keeps the stalks. So it is exact (@thm:shv-abelian), and the functors $\mathcal{F} \mapsto H^i(Y, f^{-1}\mathcal{F})$ form a delta functor. The functors $H^i(X, -)$ form a universal one (@cor:drvf-universal). So the pullback of sections extends in exactly one way. Both $(fg)^\ast$ and $g^\ast f^\ast$ extend the pullback of sections along $fg$, so they are equal.
:::

For the inclusion of a subspace $Y \subseteq X$ we write $\mathcal{F}|_Y$ for $f^{-1}\mathcal{F}$, $\alpha|_Y$ for $f^\ast\alpha$, and $H^i(Y, \mathcal{F})$ for $H^i(Y, \mathcal{F}|_Y)$. For an open set $U$ the sheaf $\mathcal{F}|_U$ is the restriction to the open subsets of $U$. The inverse image of a constant sheaf is constant, so there is also $f^\ast\colon H^i(X, A) \to H^i(Y, A)$.

::: proposition prop:drvf-locally-zero (Classes of positive degree are locally zero) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $i > 0$ and $\alpha \in H^i(X, \mathcal{F})$. Each point of $X$ has an open neighborhood $U$ with $\alpha|_U = 0$.
:::

::: proof
Choose an exact sequence $0 \to \mathcal{F} \to \mathcal{I} \to \mathcal{Q} \to 0$ with $\mathcal{I}$ injective. Since $H^i(X, \mathcal{I}) = 0$, $\alpha = \delta(q)$ for some $q \in H^{i-1}(X, \mathcal{Q})$. Let $x \in X$. If $i = 1$, then $q$ is a section of $\mathcal{Q}$, and $\mathcal{I} \to \mathcal{Q}$ is onto on the stalk at $x$. So on some open neighborhood $U$ of $x$ the section $q|_U$ is the image of a section of $\mathcal{I}$, and $\alpha|_U = \delta(q|_U) = 0$. If $i > 1$, then by induction $q|_U = 0$ for some $U$, and $\alpha|_U = \delta(q|_U) = 0$.
:::

So a cohomology class of positive degree cannot be seen near a point. It says how local solutions fail to form a global one.

::: check chk:drvf-sheaf
1. Let $H^1(X, \mathcal{F}) = 0$. What does this say about the sections of a quotient sheaf $\mathcal{G}/\mathcal{F}$?
2. Let $U \subseteq \mathbb{C} \setminus \{0\}$ be the plane without the ray of the numbers $t \leq 0$. Compute $\delta(z)|_U$.
3. Why does @prop:drvf-locally-zero fail for $i = 0$?
:::
