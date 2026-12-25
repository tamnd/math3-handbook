---
title: Moving sheaves along a map
---

## Direct and inverse images

Let $f : X \to Y$ be continuous. The direct image (@def:shv-images) of a sheaf $\mathcal{F}$ on $X$ is the sheaf $f_\ast \mathcal{F}$ on $Y$ with
$$ (f_\ast \mathcal{F})(V) = \mathcal{F}(f^{-1}(V)) . $$
The inverse image $f^{-1}\mathcal{G}$ of a sheaf $\mathcal{G}$ on $Y$ is the sheafification of the presheaf $U \mapsto \operatorname{colim}_{V \supseteq f(U)} \mathcal{G}(V)$. The direct image keeps the structure of abelian groups or of rings. The inverse image keeps it too, since filtered colimits and sheafification do.

The direct image is easy on sections, and the inverse image is easy on stalks: by @eq:shv-inverse-stalk there is an isomorphism, natural in $\mathcal{G}$,
$$ (f^{-1}\mathcal{G})_x \cong \mathcal{G}_{f(x)} \quad \text{for } x \in X . $$ {#eq:lrs-pullback-stalk}
The inverse image carries a copy of the stalk at the image point (@fig:lrs-stalks).

::: figure fig:lrs-stalks {fig=g13-lrs-stalks width=0.9}
The map $f(x) = x^2$ from the line $X$ to the line $Y$. The stalk of $f^{-1}\mathcal{G}$ at $x$ and at $-x$ is the stalk of $\mathcal{G}$ at $x^2$. In the other direction, a section of $f_\ast\mathcal{F}$ over the interval $V$ is a section of $\mathcal{F}$ over the two intervals of $f^{-1}(V)$.
:::

The two functors are adjoint (@thm:shv-image-adjunction): a morphism $\beta : \mathcal{G} \to f_\ast\mathcal{F}$ on $Y$ is the same as a morphism $f^{-1}\mathcal{G} \to \mathcal{F}$ on $X$. On stalks we get the following map. Let $x \in X$, and let $t \in \mathcal{G}(V)$ with $f(x) \in V$. The section $\beta(t)$ is in $\mathcal{F}(f^{-1}(V))$, and $x \in f^{-1}(V)$. Put
$$ \beta_x : \mathcal{G}_{f(x)} \to \mathcal{F}_x , \qquad \beta_x(t_{f(x)}) = \beta(t)_x . $$ {#eq:lrs-stalk-map}
If two sections agree on an open set $V'$ around $f(x)$, their images agree on $f^{-1}(V')$, so $\beta_x$ is well defined. The maps $\beta_x$ determine all germs of the sections $\beta(t)$, so they determine $\beta$.

## Examples of direct images

::: example ex:lrs-skyscraper (The skyscraper sheaf as a direct image)
Let $i : \{x\} \to X$ be the inclusion of a point. An abelian group $A$ is a sheaf on $\{x\}$, and $(i_\ast A)(U)$ is $A$ if $x \in U$ and $0$ if $x \notin U$. This is the skyscraper sheaf of @def:shv-skyscraper. Its stalk at $y$ is $A$ if each open set around $y$ contains $x$, that is, if $y$ is in the closure of $\{x\}$. Otherwise it is $0$. If $\{x\}$ is closed, then the stalk is $A$ at $x$ and $0$ elsewhere. If $x$ is not closed, the name is misleading: on the space $\{s, \eta\}$ of @ex:lrs-two-point, the skyscraper sheaf at $\eta$ has the stalk $A$ at both points.
:::

::: example ex:lrs-square-map (Two sheets, one sheet, no sheet)
Let $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$. We find the stalks of $f_\ast\underline{\mathbb{Z}}$ at $y$ with small intervals $V$ around $y$.

- For $y > 0$ the preimage of $V$ is two intervals, so the stalk is $\mathbb{Z}^2$.
- For $y = 0$ the preimage of $(-r^2, r^2)$ is the one interval $(-r, r)$, so the stalk is $\mathbb{Z}$.
- For $y < 0$ the preimage is empty, so the stalk is $0$.

The number of copies of $\mathbb{Z}$ jumps at $y = 0$, where two points run together. In @ex:lrs-parabola a ring kept the number $2$ at this place.
:::

## Exactness

::: proposition prop:lrs-exact (Images and exact sequences) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be continuous.

1. The functor $f^{-1}$ is exact on sheaves of abelian groups: it sends an exact sequence of sheaves on $Y$ to an exact sequence on $X$.
2. The functor $f_\ast$ is left exact: if $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}''$ is exact on $X$, then $0 \to f_\ast\mathcal{F}' \to f_\ast\mathcal{F} \to f_\ast\mathcal{F}''$ is exact on $Y$. In particular $\Gamma(X, -)$ is left exact.
3. If $f$ is a homeomorphism from $X$ to a closed subset of $Y$, then $f_\ast$ is exact. The stalk of $f_\ast\mathcal{F}$ is $\mathcal{F}_x$ at $f(x)$, and it is $0$ at the points outside $f(X)$.
:::

::: proof
A sequence of sheaves of abelian groups is exact exactly when it is exact on each stalk (@thm:shv-abelian).

1. By @eq:lrs-pullback-stalk the sequence of the stalks of $f^{-1}\mathcal{G}' \to f^{-1}\mathcal{G} \to f^{-1}\mathcal{G}''$ at $x$ is $\mathcal{G}'_{f(x)} \to \mathcal{G}_{f(x)} \to \mathcal{G}''_{f(x)}$, which is exact.
2. The kernel of a morphism of sheaves has the kernels on each open set as its sections (@thm:shv-abelian). So exactness of $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}''$ says that $0 \to \mathcal{F}'(U) \to \mathcal{F}(U) \to \mathcal{F}''(U)$ is exact for each open $U \subseteq X$. The sets $U = f^{-1}(V)$ give the claim for $f_\ast$. For $\Gamma(X, -)$ let $Y$ be one point.
3. We may assume that $X$ is a closed subset of $Y$. If $y \notin X$, then $V = Y \setminus X$ is an open set around $y$ with $f_\ast\mathcal{F}(V) = \mathcal{F}(\varnothing) = 0$. So the stalk at $y$ is $0$. If $y \in X$, then the open sets around $y$ in $X$ are the sets $V \cap X$ for $V$ open around $y$ in $Y$, and $f_\ast\mathcal{F}(V) = \mathcal{F}(V \cap X)$. So the stalk is $\mathcal{F}_y$. Hence an exact sequence stays exact on each stalk.
:::

::: example ex:lrs-not-exact (A direct image that is not exact)
Let $X = \mathbb{C} \setminus \{0\}$, and let $f$ be the map from $X$ to a point. Then $f_\ast\mathcal{F}$ is the group $\Gamma(X, \mathcal{F})$. By @prop:shv-exponential, the sequence
$$ 0 \to \underline{2 \pi i \mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0 $$
with the map $g \mapsto \exp \circ g$ is exact on $X$. After $f_\ast$ the last map is not onto, since the function $z$ has no continuous logarithm on $X$.
:::

@exr:lrs-flasque gives a condition on $\mathcal{F}'$ under which the last map stays onto.

::: check chk:lrs-images
1. Let $j : U \to X$ be the inclusion of an open set. What are the stalks of $j^{-1}\mathcal{F}$? What is the stalk of $j_\ast\underline{\mathbb{Z}}$ at $0$ for $U = \mathbb{R} \setminus \{0\}$ in $X = \mathbb{R}$?
2. Let $f$ be a constant map to the closed point $y \in Y$. Describe $f_\ast\mathcal{F}$.
3. Why does part 3 of @prop:lrs-exact need a closed subset? Look at the inclusion of $\{\eta\}$ in $\{s, \eta\}$ and the stalk at $s$.
:::
