---
title: Points
---

## A point as a map

In G7 a point is where a function gets a value in $k$. In a scheme the value $f(x)$ lies in the residue field $\kappa(x)$, which depends on $x$. We turn this into a morphism from the one-point scheme $\operatorname{Spec}\kappa(x)$. The local ring $\mathcal{O}_{X,x}$ gives a second, larger test scheme.

::: proposition prop:schm-points (The two canonical maps of a point) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme and $x \in X$. Let $U = \operatorname{Spec} A$ be an affine open set that contains $x$, and let $\mathfrak{p} \subseteq A$ be the prime ideal of $x$.

1. The homomorphism $A \to A_{\mathfrak{p}} = \mathcal{O}_{X,x}$ gives a morphism $j_x : \operatorname{Spec}\mathcal{O}_{X,x} \to X$. It does not depend on $U$. It is a homeomorphism onto the set of the points $y \in X$ with $x \in \overline{\{y\}}$, with the topology of a subset, and it is an isomorphism on stalks.
2. The composite of $j_x$ with $\operatorname{Spec}\kappa(x) \to \operatorname{Spec}\mathcal{O}_{X,x}$ is a morphism $i_x : \operatorname{Spec}\kappa(x) \to X$ with the image $x$. The pullback of a function $f$ along $i_x$ is its value $f(x)$.
3. Let $K$ be a field. The morphisms $\operatorname{Spec} K \to X$ are the pairs $(x, \sigma)$ of a point $x \in X$ and a homomorphism of fields $\sigma : \kappa(x) \to K$. The morphism of $(x, \sigma)$ is the composite of $\operatorname{Spec} K \to \operatorname{Spec}\kappa(x)$ with $i_x$.
:::

::: proof
1. *Independence.* Let $V$ be a second affine open set that contains $x$. By @prop:schm-basis there is a basic open set $W = U_f = V_g$ with $x \in W$. The homomorphisms from $\mathcal{O}_X(U)$ and from $\mathcal{O}_X(V)$ to the stalk factor through $\mathcal{O}_X(W)$. So both morphisms to $X$ are equal to the morphism that $W$ gives.

   *The image.* The primes of $A_{\mathfrak{p}}$ are the primes $\mathfrak{q} \subseteq \mathfrak{p}$ of $A$ (@thm:lclz-prime-correspondence), and these are the points $y \in U$ with $x \in \overline{\{y\}}$. A point $y \in X$ with $x \in \overline{\{y\}}$ lies in each open set that contains $x$, so it lies in $U$. For $a \in A$ and $s \notin \mathfrak{p}$ the set $D(a/s)$ is the preimage of $D(a)$. So $\operatorname{Spec} A_{\mathfrak{p}}$ has the topology of a subset of $U$. On the stalks at $\mathfrak{q}$ the homomorphism is $A_{\mathfrak{q}} \to (A_{\mathfrak{p}})_{\mathfrak{q}A_{\mathfrak{p}}}$. Both rings are the fractions of $A$ with denominators outside $\mathfrak{q}$, so it is an isomorphism.
2. The kernel of $A \to \kappa(x)$ is $\mathfrak{p}$, so the image is the point $x$. The rest is the definition of the value.
3. Let $h : \operatorname{Spec} K \to X$ be a morphism, let $x$ be its image, and take $U = \operatorname{Spec} A$ as above. Then $h$ is a morphism to $U$, so it is given by a homomorphism $A \to K$. Its kernel is $\mathfrak{p}$. It extends to the fractions with denominators outside $\mathfrak{p}$, and it factors in one way through $A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}} = \kappa(x)$. Conversely, each $\sigma$ gives such a homomorphism.
:::

A point $y$ with $x \in \overline{\{y\}}$ is called a *generization* of $x$, and $x$ is a *specialization* of $y$. For a closed point of an irreducible curve, $\operatorname{Spec}\mathcal{O}_{X,x}$ has two points: $x$ and the generic point of the curve. If this local ring is a discrete valuation ring, then its spectrum is called a *trait*. It is the smallest piece of a curve on which a point can move (@fig:schm-point-maps).

::: figure fig:schm-point-maps {fig=g13-schm-point-maps width=0.95}
Three test schemes with maps to a surface $X$. The point $\operatorname{Spec}\kappa(x)$ goes to $x$. The local scheme $\operatorname{Spec}\mathcal{O}_{X,x}$ covers $x$ and the generic points of all curves through $x$, and the generic point of $X$. A trait $\operatorname{Spec} R$ has one closed point $s$ and one generic point $\eta$.
:::

## Maps from a local scheme

Let $R$ be a local ring, $s \in \operatorname{Spec} R$ its closed point, and $h : \operatorname{Spec} R \to X$ a morphism. The only open set of $\operatorname{Spec} R$ that contains $s$ is the whole space, because every nonempty closed set contains $s$. So if $U \subseteq X$ is an open set with $h(s) \in U$, then $h^{-1}(U)$ is everything, and
$$ h(\operatorname{Spec} R) \subseteq U . $$ {#eq:schm-local-in-affine}
So a map from a local scheme lands in one affine piece, and it is described by one ring homomorphism. In @exr:schm-local-maps you find all such maps: they are the pairs of a point $x$ and a local homomorphism $\mathcal{O}_{X,x} \to R$.

## Generic points

::: proposition prop:schm-generic (Every irreducible closed set has one generic point)
Let $X$ be a scheme and $Z \subseteq X$ an irreducible closed subset. There is exactly one point $\eta \in Z$ with $\overline{\{\eta\}} = Z$. If $U$ is an affine open set that meets $Z$, then $\eta \in U$, and $\eta$ is the generic point of $Z \cap U$.
:::

::: proof
Let $U$ be an affine open set that meets $Z$. The set $Z \cap U$ is a nonempty open subset of $Z$, so it is dense in $Z$, and it is irreducible. By @thm:prsp-irreducible it has exactly one generic point $\eta$ in $U$. The closure of $\{\eta\}$ in $X$ contains $Z \cap U$, so it is $Z$. Now let $\eta'$ be any point with $\overline{\{\eta'\}} = Z$. If $\eta' \notin U$, then $\{\eta'\}$ lies in the closed set $Z \setminus U$, which is smaller than $Z$. This is impossible. So $\eta' \in U$, it is a generic point of $Z \cap U$, and $\eta' = \eta$.
:::

::: lean prop:schm-generic
:::

So $x \mapsto \overline{\{x\}}$ is a bijection from the points of a scheme to its irreducible closed subsets. In particular, two different points have different closures. On the surface $\operatorname{Spec}\mathbb{Z}[t]$ the irreducible closed subsets are the whole surface, the irreducible curves and the closed points.

## Points with values in a ring

An equation such as $x^2 + y^2 = 1$ has solutions in every ring. The next definition collects them.

::: definition def:schm-valued-point (Points with values in a ring)
Let $X$ be a scheme and $A$ a ring. An **A-valued point** of $X$ is a morphism $\operatorname{Spec} A \to X$. We write $X(A)$ for the set of all of them. More generally, $X(T)$ is the set of the morphisms $T \to X$ for a scheme $T$.
:::

::: lean def:schm-valued-point
:::

Let $k$ be a field. A *$k$-scheme* is a scheme $Y$ with a morphism $Y \to \operatorname{Spec} k$, and a *$k$-morphism* is a morphism that respects these morphisms to $\operatorname{Spec} k$. For a $k$-scheme $Y$ we write $Y(k)$ for the $k$-morphisms $\operatorname{Spec} k \to Y$ only.

A homomorphism $A \to B$ gives a map $X(A) \to X(B)$ by composition with $\operatorname{Spec} B \to \operatorname{Spec} A$. A morphism $X \to Y$ gives a map $X(A) \to Y(A)$.

::: example ex:schm-solutions (Solutions of equations)
1. Let $X = \operatorname{Spec}\mathbb{Z}[x_1, \dots, x_n]/(F_1, \dots, F_m)$. A homomorphism from this ring to $A$ is given by the images $a_i$ of the $x_i$, so
$$ X(A) = \{ a \in A^n : F_1(a) = \dots = F_m(a) = 0 \} . $$
In particular the *affine space* $\mathbb{A}^n_{\mathbb{Z}} = \operatorname{Spec}\mathbb{Z}[x_1, \dots, x_n]$ has $\mathbb{A}^n_{\mathbb{Z}}(A) = A^n$. For any ring $B$ we write $\mathbb{A}^n_B = \operatorname{Spec} B[x_1, \dots, x_n]$.
2. The affine line $\mathbb{A}^1_{\mathbb{Z}}$ has the $\mathbb{C}$-valued points $c \in \mathbb{C}$. By @prop:schm-points each $c$ is a point $x$ with a homomorphism $\kappa(x) \to \mathbb{C}$. The numbers $\sqrt{2}$ and $-\sqrt{2}$ give the same point $(t^2 - 2)$ with two homomorphisms. Every transcendental number gives the generic point $(0)$ with the residue field $\mathbb{Q}(t)$.
3. The equation $x^2 + y^2 = -1$ has no solution in $\mathbb{R}$, and its scheme over $\mathbb{R}$ still has infinitely many points. In a scheme, the points and the solutions in one ring are different things.
:::

::: check chk:schm-points
1. Find the residue field and the closure of the point $(3)$ of $\mathbb{A}^1_{\mathbb{Z}}$. Which points $y$ have $(3, t) \in \overline{\{y\}}$?
2. How many $\mathbb{F}_4$-valued points has $\operatorname{Spec}\mathbb{F}_2[t]/(t^2 + t + 1)$, and how many points?
3. Let $R$ be a discrete valuation ring. Describe the image of a morphism $\operatorname{Spec} R \to X$ by two points of $X$.
4. Why is a scheme with at least two points not a space with the coarsest topology, in which only $\varnothing$ and the whole space are open?
:::
