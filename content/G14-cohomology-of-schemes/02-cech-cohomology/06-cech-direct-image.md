---
title: Direct images and affine morphisms
---

## Families of cohomology modules

Let $f : X \to Y$ be a morphism of schemes. For $V \subseteq Y$ open, the groups $H^i(f^{-1}(V), \mathcal{F})$ are the cohomology of the part of $X$ over $V$. Chapter 1 collected them in the sheaf $R^if_\ast\mathcal{F}$ (@def:shfc-direct-image). It is the sheaf associated with $V \mapsto H^i(f^{-1}(V), \mathcal{F})$ (@prop:shfc-direct-image). For quasi-coherent sheaves we do not need the last step over affine sets $V$.

::: theorem thm:cech-direct-image (Higher direct images are quasi-coherent) {lean="none: the statement uses higher direct images of quasi-coherent sheaves, which this library has not stated yet"}
Let $f : X \to Y$ be a quasi-compact and quasi-separated morphism of schemes and $\mathcal{F}$ a quasi-coherent sheaf on $X$. Then $R^if_\ast\mathcal{F}$ is quasi-coherent for all $i \geq 0$. For every affine open set $V \subseteq Y$ the canonical map
$$ H^i(f^{-1}(V), \mathcal{F}) \to \Gamma(V, R^if_\ast\mathcal{F}) $$ {#eq:cech-direct-image}
is an isomorphism.
:::

::: proof
Let $V = \operatorname{Spec} B$ and $N = H^i(f^{-1}(V), \mathcal{F})$, a $B$-module. The scheme $f^{-1}(V)$ is quasi-compact and quasi-separated. For $b \in B$ the inverse image of $D(b)$ is the subset of $f^{-1}(V)$ where the function $b$ is invertible. So by @prop:cech-localize $H^i(f^{-1}(D(b)), \mathcal{F}) = N_b$, and the restriction from $D(b)$ to $D(bb')$ is the localization $N_b \to N_{bb'}$. Hence the presheaf $V' \mapsto H^i(f^{-1}(V'), \mathcal{F})$ on $V$ agrees with the sheaf $\widetilde{N}$ on all sets $D(b)$. These sets are a basis, so the associated sheaves are equal, $R^if_\ast\mathcal{F}|_V = \widetilde{N}$. Its sections over $V$ are $N$.
:::

::: example ex:cech-direct-image (A line over a base, and a point removed)
1. Let $p : \mathbb{P}^1_Y \to Y$ be the projection. Over each affine open set $V = \operatorname{Spec} B$ the module $H^1(p^{-1}(V), \mathcal{O}(m))$ is free over $B$, with the monomials of @ex:cech-line as basis. So $R^1p_\ast\mathcal{O}(m) \cong \mathcal{O}_Y^{-m-1}$ for $m \leq -2$, and $p_\ast\mathcal{O}(m) \cong \mathcal{O}_Y^{m+1}$ for $m \geq 0$.
2. Let $j : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{A}^2_k$ be the inclusion. Then $j_\ast\mathcal{O} = \mathcal{O}$, and $R^1j_\ast\mathcal{O}$ is the sheaf of the $k[x, y]$-module with the basis $x^{-a}y^{-b}$, $a, b \geq 1$. All its stalks outside the origin are $0$. It is quasi-coherent, and it is not coherent, since the module is not finitely generated: multiplication by $x$ and $y$ does not lead to larger exponents $a$ and $b$.
:::

## Affine morphisms

::: corollary cor:cech-affine-morphism (Affine morphisms keep cohomology) {lean="none: the statement uses higher direct images of quasi-coherent sheaves, which this library has not stated yet"}
Let $f : X \to Y$ be an affine morphism of schemes and $\mathcal{F}$ a quasi-coherent sheaf on $X$. Then $R^if_\ast\mathcal{F} = 0$ for $i > 0$, and the canonical map
$$ H^i(Y, f_\ast\mathcal{F}) \to H^i(X, \mathcal{F}) $$ {#eq:cech-affine-morphism}
is an isomorphism for all $i \geq 0$.
:::

::: proof
For $V \subseteq Y$ affine the scheme $f^{-1}(V)$ is affine. So $H^i(f^{-1}(V), \mathcal{F}) = 0$ for $i > 0$ by @thm:cech-affine. The affine sets are a basis of $Y$, so the associated sheaf is $0$. The second claim is @cor:shfc-leray.
:::

For a closed immersion this is @eq:shfc-closed. The next example has two sheets.

::: example ex:cech-double-cover (Double covers of the line)
Let $k$ be a field, $g \geq 0$ and $q(t) \in k[t]$ a nonzero polynomial of degree at most $2g + 2$. Let $C$ be the curve that is glued from the two affine curves
$$ w^2 = q(t) \quad \text{and} \quad v^2 = u^{2g+2}q(1/u) , \qquad u = t^{-1}, \quad v = t^{-g-1}w . $$ {#eq:cech-double-cover}
The morphism $f : C \to \mathbb{P}^1_k$ that forgets $w$ is affine. The functions over the set with the coordinate $t$ have the basis $1, w$ over $k[t]$. Over the other set they have the basis $1, v$ over $k[t^{-1}]$. The multiples of $w$ over both sets are $w\,k[t]$ and $w\,t^{-g-1}k[t^{-1}]$. This is the gluing of the line bundle $\mathcal{O}(-g-1)$ in @sec:cech-opening. So
$$ f_\ast\mathcal{O}_C \cong \mathcal{O} \oplus \mathcal{O}(-g-1) , \qquad H^1(C, \mathcal{O}_C) \cong H^1(\mathbb{P}^1_k, \mathcal{O}(-g-1)) , $$ {#eq:cech-double-genus}
and the last space has dimension $g$. We can also count on $C$ itself. The missing monomials are $w\,t^m$ with $-g - 1 < m < 0$, and there are $g$ of them. For $g = 1$ and $q = t^3 + t$ this is $w/t$, the function $y/x$ of @eq:cech-cubic.
:::

## The projection formula

Let $f : X \to Y$ be a morphism of ringed spaces, $\mathcal{F}$ an $\mathcal{O}_X$-module and $\mathcal{E}$ an $\mathcal{O}_Y$-module. A section $e \in \mathcal{E}(V)$ has a pullback $f^\ast e$, a section of $f^\ast\mathcal{E}$ over $f^{-1}(V)$. The map $s \mapsto s \otimes f^\ast e$ is a morphism $\mathcal{F} \to \mathcal{F} \otimes f^\ast\mathcal{E}$ over $f^{-1}(V)$, and it induces a map of the groups $H^i(f^{-1}(V), \cdot)$. The result is bilinear over $\mathcal{O}_Y(V)$ in the class and in $e$, and it commutes with restrictions. So we get a morphism of the associated sheaves
$$ \pi^i : R^if_\ast\mathcal{F} \otimes_{\mathcal{O}_Y} \mathcal{E} \to R^if_\ast(\mathcal{F} \otimes_{\mathcal{O}_X} f^\ast\mathcal{E}) . $$ {#eq:cech-projection}

::: proposition prop:cech-projection (Projection formula) {lean="none: the statement uses higher direct images of modules on ringed spaces, which this library has not stated yet"}
The morphism $\pi^i$ is natural in $\mathcal{F}$ and $\mathcal{E}$. If $\mathcal{E}$ is locally free of finite rank, then $\pi^i$ is an isomorphism for all $i \geq 0$.
:::

::: proof
The construction is natural. Whether $\pi^i$ is an isomorphism is a local question on $Y$, so we may assume $\mathcal{E} = \mathcal{O}_Y^r$. Both sides are additive in $\mathcal{E}$, and for $\mathcal{E} = \mathcal{O}_Y$ the morphism is the identity of $R^if_\ast\mathcal{F}$.
:::

For $\mathcal{F} = \mathcal{O}_C$ and $\mathcal{E} = \mathcal{O}(m)$ in @ex:cech-double-cover we get $f_\ast(f^\ast\mathcal{O}(m)) \cong \mathcal{O}(m) \oplus \mathcal{O}(m - g - 1)$. So all numbers $h^i(C, f^\ast\mathcal{O}(m))$ follow from the table for $\mathbb{P}^1_k$. For $g = 1$ and $m = 2$ we have $f_\ast(f^\ast\mathcal{O}(2)) \cong \mathcal{O}(2) \oplus \mathcal{O}$, so $h^0 = 3 + 1 = 4$ and $h^1 = 0$.

The hypothesis on $\mathcal{E}$ cannot be dropped. Exercise @exr:cech-projection-fails shows this for an open immersion.

::: check chk:cech-direct-image

1. Let $f : \mathbb{A}^1_k \setminus \{0\} \to \mathbb{A}^1_k$ be the inclusion. What are $f_\ast\mathcal{O}$ and $R^1f_\ast\mathcal{O}$? Is $f_\ast\mathcal{O}$ coherent?
2. In @ex:cech-double-cover let $q$ have degree $5$. Which $g$ may we take, and what is $h^1(C, \mathcal{O}_C)$ for the smallest one?
3. Compute $h^0$ and $h^1$ of $f^\ast\mathcal{O}(1)$ for $g = 1$ and for $g = 2$.
:::
