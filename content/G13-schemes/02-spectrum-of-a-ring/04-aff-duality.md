---
title: Rings and affine schemes
---

## A function is a map to the line

In G7 a morphism from a variety $X$ to $\mathbb{A}^n$ is the same as $n$ regular functions on $X$ (@prop:mrat-to-affine). We look for the same statement for affine schemes. A homomorphism $\varphi : A \to B$ gives the continuous map $\mathfrak{q} \mapsto \varphi^{-1}(\mathfrak{q})$ from $\operatorname{Spec} B$ to $\operatorname{Spec} A$ (@prop:prsp-functorial). First we look at two cases.

::: example ex:aff-squaring (The squaring map)
Let $\varphi : \mathbb{C}[t] \to \mathbb{C}[x]$ be the homomorphism of $\mathbb{C}$-algebras with $\varphi(t) = x^2$. A polynomial $g(t)$ goes to $g(x^2)$. The prime $(x - a)$ goes to $\{ g : g(a^2) = 0 \} = (t - a^2)$. So on closed points the map is $a \mapsto a^2$, and a function $g$ is carried back to $g(x^2)$, its composite with the squaring map. The generic point goes to the generic point, since $\varphi$ is injective.

Now replace $\mathbb{C}[t] \to \mathbb{C}[x]$ by $\mathbb{Z} \to \mathbb{Z}[i]$. The prime $(2 + i)$ goes to $(2 + i) \cap \mathbb{Z} = (5)$, because $5 = (2 + i)(2 - i)$ is in it and $1$ is not. The number $n \in \mathbb{Z}$ is carried back to $n \in \mathbb{Z}[i]$. Its value at $(5)$ is in $\mathbb{F}_5$, and its value at $(2 + i)$ is in $\mathbb{Z}[i]/(2 + i) \cong \mathbb{F}_5$.
:::

In the reversed direction every arrow of rings gives an arrow of spaces (@fig:aff-duality). The theorem says that this gives all morphisms, and that the source can be any locally ringed space.

::: figure fig:aff-duality {fig=g13-aff-duality width=0.95}
Left: a square of rings and homomorphisms. Right: the square of their spectra, with all arrows reversed. The class of $i$ in $\mathbb{F}_5 \times \mathbb{F}_5$ is $(2, 3)$. The two points of $\operatorname{Spec}(\mathbb{F}_5 \times \mathbb{F}_5)$ go to the two points of $\operatorname{Spec}\mathbb{Z}[i]$ over $(5)$.
:::

## Maps to an affine scheme

::: theorem thm:aff-adjunction (Maps to an affine scheme)
Let $A$ be a ring and $X$ a locally ringed space. The map
$$ \operatorname{Hom}(X, \operatorname{Spec} A) \to \operatorname{Hom}(A, \Gamma(X, \mathcal{O}_X)) , \qquad f \mapsto f^\flat_{\operatorname{Spec} A} $$ {#eq:aff-adjunction}
from the morphisms of locally ringed spaces to the ring homomorphisms is a bijection. The morphism $f$ that belongs to $\varphi : A \to \Gamma(X, \mathcal{O}_X)$ is given on points by
$$ \mathfrak{p}_{f(x)} = \{ a \in A : \varphi(a)(x) = 0 \} . $$ {#eq:aff-point-map}
:::

::: proof
We write $Y = \operatorname{Spec} A$. We first show that $\varphi$ determines $f$, and then we build $f$.

*Uniqueness.* Let $f : X \to Y$ be a morphism of locally ringed spaces with $f^\flat_Y = \varphi$. Let $x \in X$ and $a \in A$. By @prop:lrs-vanish, $a$ has the value $0$ at $f(x)$ exactly when $\varphi(a) = f^\flat(a)$ has the value $0$ at $x$. This is @eq:aff-point-map, and it determines the point $f(x)$. Here we used that the homomorphisms $\mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$ are local.

The homomorphisms $f^\flat$ on the basic open sets are determined too. The restriction of $\varphi(a)$ to $f^{-1}(D(a))$ is a unit, because $a$ is a unit in $A_a$. The square
$$ \begin{array}{ccc} A & \xrightarrow{\ \varphi\ } & \Gamma(X, \mathcal{O}_X) \\ \downarrow & & \downarrow \\ A_a & \xrightarrow{\ f^\flat\ } & \mathcal{O}_X(f^{-1}(D(a))) \end{array} $$ {#eq:aff-square}
commutes. By the universal property (@thm:lclz-universal) the lower homomorphism is the only one that makes it commute. A morphism of sheaves is determined by its values on a basis, since each section is glued from its restrictions to basic sets. So $\varphi$ determines $f^\flat$.

*The map on points.* Let $\varphi$ be given. For $x \in X$ let $\varphi_x : A \to \mathcal{O}_{X,x}$ be the composite of $\varphi$ with the map to the stalk. The ring $\mathcal{O}_{X,x}$ is local, so it has the prime ideal $\mathfrak{m}_x$, and $\varphi_x^{-1}(\mathfrak{m}_x)$ is a prime ideal of $A$. Let $f(x)$ be this point of $Y$. This is the rule @eq:aff-point-map. For $a \in A$ we have
$$ f^{-1}(D(a)) = \{ x \in X : \varphi(a)(x) \ne 0 \} = X_{\varphi(a)} , $$ {#eq:aff-preimage}
and this set is open by @prop:lrs-invertible. The sets $D(a)$ are a basis, so $f$ is continuous.

*The map of sheaves.* By the same proposition $\varphi(a)$ is a unit on $X_{\varphi(a)}$. So there is exactly one homomorphism
$$ A_a \to \mathcal{O}_X(X_{\varphi(a)}) , \qquad b/a^n \mapsto \varphi(b) \varphi(a)^{-n} , $$ {#eq:aff-sheaf-map}
that makes the square @eq:aff-square commute. Let $D(b) \subseteq D(a)$. Both ways from $A_a$ to $\mathcal{O}_X(X_{\varphi(b)})$, by restriction first or last, are homomorphisms that respect the homomorphisms from $A$. There is only one such homomorphism, so they are equal. The same argument shows that the homomorphism depends only on the set $D(a)$. So the homomorphisms @eq:aff-sheaf-map commute with restrictions. By part 3 of @thm:lrs-basis they extend to exactly one morphism of sheaves of rings $f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X$. For $a = 1$ we get $f^\flat_Y = \varphi$.

*The stalks.* Let $x \in X$ and $\mathfrak{p} = \mathfrak{p}_{f(x)} = \varphi_x^{-1}(\mathfrak{m}_x)$. By @eq:aff-sheaf-map the homomorphism on the stalks is
$$ A_{\mathfrak{p}} \to \mathcal{O}_{X,x} , \qquad b/s \mapsto \varphi_x(b) \varphi_x(s)^{-1} . $$
For $s \notin \mathfrak{p}$ the germ $\varphi_x(s)$ is not in $\mathfrak{m}_x$, so it is a unit. For $b \in \mathfrak{p}$ the germ $\varphi_x(b)$ is in $\mathfrak{m}_x$. So $\mathfrak{p}A_{\mathfrak{p}}$ goes into $\mathfrak{m}_x$, and the homomorphism is local. Hence $f$ is a morphism of locally ringed spaces.
:::

The local rings are used at two places. That $\mathcal{O}_{X,x}$ is a local ring gives us a prime ideal, and so a point $f(x)$. That a morphism is local on stalks forces $f(x)$ to be this point. Without the second condition the theorem is false.

::: pitfall pit:aff-not-local (Morphisms of ringed spaces that no homomorphism gives)
Let $R$ be a discrete valuation ring with field of fractions $K$. The space $\operatorname{Spec} R$ has the closed point $s$ of the maximal ideal and the generic point $\eta$, with the stalks $R$ and $K$. It is the space with two points of @ex:lrs-not-local. There are two morphisms of ringed spaces from $\operatorname{Spec} K$ to $\operatorname{Spec} R$ that give the inclusion $R \to K$ on global functions. One goes to $\eta$ and the other goes to $s$. By @eq:aff-point-map only the first one is a morphism of locally ringed spaces, since the kernel of $R \to K$ is $(0)$. So when you define a map to $\operatorname{Spec} A$ by a map of points and a map of sheaves, check the stalks.
:::

The bijection @eq:aff-adjunction respects composition. For a morphism $h : X' \to X$ we have $(f \circ h)^\flat = h^\flat \circ f^\flat$ on global functions, and for a homomorphism $\psi : A' \to A$ the composite of $X \to \operatorname{Spec} A$ with $\operatorname{Spec} A \to \operatorname{Spec} A'$ belongs to $\varphi \circ \psi$. So $\Gamma$ and $\operatorname{Spec}$ are adjoint functors. In @exr:aff-unit-counit you find the unit and the counit.

## The duality

::: corollary cor:aff-duality (Affine schemes are dual to rings)
1. For rings $A$ and $B$ the morphisms $\operatorname{Spec} B \to \operatorname{Spec} A$ of locally ringed spaces are in bijection with the ring homomorphisms $A \to B$. The morphism of $\varphi$ sends $\mathfrak{q}$ to $\varphi^{-1}(\mathfrak{q})$, on $D(a)$ it carries functions back by $A_a \to B_{\varphi(a)}$, and on the stalks it is $A_{\varphi^{-1}(\mathfrak{q})} \to B_{\mathfrak{q}}$.
2. $\operatorname{Spec}$ is a [[equivalence-of-categories|dual equivalence]] between the category of commutative rings and the category of affine schemes. Its inverse is $X \mapsto \Gamma(X, \mathcal{O}_X)$.
:::

::: proof
1. Take $X = \operatorname{Spec} B$ in @thm:aff-adjunction, with $\Gamma(X, \mathcal{O}_X) = B$. The element $\varphi(a) \in B$ has the value $0$ at $\mathfrak{q}$ exactly when $\varphi(a) \in \mathfrak{q}$. So @eq:aff-point-map says $\mathfrak{p}_{f(\mathfrak{q})} = \varphi^{-1}(\mathfrak{q})$, and the other two claims are @eq:aff-sheaf-map and the formula on the stalks.
2. The functor $\operatorname{Spec}$ sends $\varphi$ to the morphism of part 1, and it reverses the direction. By part 1 it is fully faithful. Each affine scheme is isomorphic to some $\operatorname{Spec} A$ by definition. So it is a dual equivalence by @thm:eqv-criterion (@def:eqv-dual). For an affine scheme $X \cong \operatorname{Spec} A$ the ring $\Gamma(X, \mathcal{O}_X)$ is isomorphic to $A$, and $f \mapsto f^\flat$ is the inverse on morphisms.
:::

In particular, two affine schemes are isomorphic exactly when their rings of global functions are isomorphic. The topological space does not have this property: all fields have the same spectrum as spaces.

::: corollary cor:aff-canonical-map (The canonical map to an affine scheme)
Let $X$ be a locally ringed space and $B = \Gamma(X, \mathcal{O}_X)$. The identity of $B$ gives a morphism $u_X : X \to \operatorname{Spec} B$. The space $X$ is an affine scheme exactly when $u_X$ is an isomorphism. Moreover, $\operatorname{Spec}\mathbb{Z}$ receives exactly one morphism from each locally ringed space, and $\operatorname{Spec} 0 = \varnothing$ has exactly one morphism to each locally ringed space.
:::

::: proof
If $u_X$ is an isomorphism, then $X$ is affine by definition. Conversely, let $g : X \to \operatorname{Spec} A$ be an isomorphism. Then $\varphi = g^\flat : A \to B$ is an isomorphism of rings, and it gives an isomorphism $h : \operatorname{Spec} B \to \operatorname{Spec} A$. The composite $h \circ u_X$ belongs to $\varphi$, as $g$ does. So $h \circ u_X = g$ and $u_X = h^{-1} \circ g$ is an isomorphism.

From $\mathbb{Z}$ there is exactly one homomorphism to each ring, so there is one morphism $X \to \operatorname{Spec}\mathbb{Z}$. The empty space has exactly one continuous map to each space $Y$, and $f^\flat$ has only the zero ring as its target.
:::

So every locally ringed space lies over $\operatorname{Spec}\mathbb{Z}$ in one way. A point $x$ goes to the prime $(p)$ with $p = \operatorname{char}\kappa(x)$, or to $(0)$ if the characteristic is $0$. For $\operatorname{Spec}\mathbb{Z}[x]$ these are the fibres in @fig:aff-zx.

::: example ex:aff-line-maps (Maps to a line and to a curve)
Let $X$ be a locally ringed space.

1. A homomorphism $\mathbb{Z}[t] \to B$ is given by the image of $t$, which can be any element. So the morphisms $X \to \operatorname{Spec}\mathbb{Z}[t]$ are the global functions on $X$. This is the reason why we call $\operatorname{Spec}\mathbb{Z}[t]$ a line.
2. The morphisms from $X$ to $\operatorname{Spec}\mathbb{Z}[x, y]/(x^2 + y^2 - 1)$ are the pairs $(a, b)$ of functions on $X$ with $a^2 + b^2 = 1$. For $X = \operatorname{Spec}\mathbb{F}_5$ there are four such pairs, $(0, \pm 1)$ and $(\pm 1, 0)$. For $X = \operatorname{Spec}\mathbb{Q}$ one of them is $(3/5, 4/5)$.
3. The point $(3/5, 4/5)$ is not a morphism from $\operatorname{Spec}\mathbb{Z}$, but it is one from $D(5) = \operatorname{Spec}\mathbb{Z}[1/5]$. At each prime $p \ne 5$ it has a value, the point $(3/5, 4/5)$ of the circle over $\mathbb{F}_p$. For $p = 7$ we have $1/5 = 3$, so the value is $(2, 5)$, and $4 + 25 = 29 = 1$ in $\mathbb{F}_7$.
:::

::: example ex:aff-field-points (Maps from the spectrum of a field)
Let $K$ be a field. A morphism $\operatorname{Spec} K \to \operatorname{Spec} A$ is a homomorphism $\varphi : A \to K$. Its image is the point $x$ with $\mathfrak{p}_x = \ker\varphi$. Then $\varphi$ is the composite of $A \to \kappa(x)$ and a homomorphism of fields $\kappa(x) \to K$, which is determined by $\varphi$. So the morphisms from $\operatorname{Spec} K$ are the pairs of a point $x$ and an embedding $\kappa(x) \to K$.

For $A = \mathbb{R}[x]$ and $K = \mathbb{C}$, let us count only the homomorphisms that are the inclusion on $\mathbb{R}$. Over a real point $(x - a)$ there is one, and over a point such as $(x^2 + 1)$ there are two, $x \mapsto i$ and $x \mapsto -i$. For $K = \mathbb{R}$ the point $(x^2 + 1)$ has none. So the point is there, but it has no coordinates in $\mathbb{R}$.
:::

::: check chk:aff-duality
1. How many morphisms are there from $\operatorname{Spec}\mathbb{F}_5$ to $\operatorname{Spec}\mathbb{Z}[i]$? How many from $\operatorname{Spec}\mathbb{F}_3$?
2. Describe the morphisms from a locally ringed space $X$ to $\operatorname{Spec}\mathbb{Z}[t, t^{-1}]$ by functions on $X$.
3. The homomorphism $\mathbb{Z} \to \mathbb{Q}$ gives a morphism $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. What is its image? Is the image open or closed?
4. Is there a morphism from $\operatorname{Spec}\mathbb{F}_2$ to $\operatorname{Spec}\mathbb{Q}$? Is there one from $\operatorname{Spec} 0$?
:::
