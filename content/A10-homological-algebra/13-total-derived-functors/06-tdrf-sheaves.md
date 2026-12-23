---
title: Sections and direct images
---

## Leray as one isomorphism

All sheaves here are sheaves of abelian groups. Let $f\colon X \to Y$ be a continuous map. The functors $\Gamma(X, -)$ and $f_\ast$ are left exact, and the sheaves on $X$ have enough injectives (@thm:resl-sheaves). So there are the derived functors
$$ \mathbf{R}\Gamma(X, -)\colon \mathsf{D}^+(\mathsf{Sh}(X)) \to \mathsf{D}^+(\mathsf{Ab}), \qquad \mathbf{R}f_\ast\colon \mathsf{D}^+(\mathsf{Sh}(X)) \to \mathsf{D}^+(\mathsf{Sh}(Y)) , $$ {#eq:tdrf-sheaf-functors}
with the cohomology $H^i(X, \mathcal{F})$ and $R^if_\ast\mathcal{F}$ at a sheaf $\mathcal{F}$. If $Y$ is a point, they are the same functor.

::: corollary cor:tdrf-leray (Direct images of a composite) {lean="none: the statement uses the derived direct image of sheaves, which Mathlib does not have"}
For continuous maps $f\colon X \to Y$ and $g\colon Y \to Z$ there is a natural isomorphism $\mathbf{R}(gf)_\ast \cong \mathbf{R}g_\ast \circ \mathbf{R}f_\ast$. In particular
$$ \mathbf{R}\Gamma(Y, \mathbf{R}f_\ast\mathcal{F}) \cong \mathbf{R}\Gamma(X, \mathcal{F}) . $$ {#eq:tdrf-leray}
:::

::: proof
The functor $f_\ast$ has the left adjoint $f^{-1}$ (@thm:shv-image-adjunction). This functor is exact, because its stalks are those of the given sheaf. So $f_\ast$ sends injective sheaves to injective sheaves (@prop:resl-adjoint). Now apply @thm:tdrf-composite to the bounded below complexes of injective sheaves.
:::

With @thm:tdrf-spectral this gives the Leray spectral sequence of @thm:grss-leray again: page $2$ and the limit are the same.

::: proposition prop:tdrf-inverse-image (Inverse image and derived direct image) {lean="none: the statement uses the derived direct image of sheaves, which Mathlib does not have"}
For $\mathcal{G}$ in $\mathsf{D}(\mathsf{Sh}(Y))$ and $\mathcal{F}$ in $\mathsf{D}^+(\mathsf{Sh}(X))$ there is a natural isomorphism
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(X))}(f^{-1}\mathcal{G}, \mathcal{F}) \cong \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(Y))}(\mathcal{G}, \mathbf{R}f_\ast\mathcal{F}) . $$ {#eq:tdrf-inverse-image}
:::

::: proof
Replace $\mathcal{F}$ by a bounded below complex $\mathcal{I}$ of injective sheaves. The adjunction in each degree gives $\operatorname{Hom}_{\mathsf{K}}(f^{-1}\mathcal{G}, \mathcal{I}) \cong \operatorname{Hom}_{\mathsf{K}}(\mathcal{G}, f_\ast\mathcal{I})$. Both $\mathcal{I}$ and $f_\ast\mathcal{I}$ are bounded below complexes of injectives. So by @thm:dcat-injectives these are the groups of morphisms in the derived categories.
:::

Sheaves do not have enough projectives (@prop:resl-no-projectives), so @prop:tdrf-adjoint-pair does not apply here. It is not necessary, since $f^{-1}$ is exact.

## The circle and its double cover

::: example ex:tdrf-circle-point (The circle over a point)
Let $f$ be the map from $S^1$ to a point. The complex $\mathbf{R}f_\ast\mathbb{Z} = \mathbf{R}\Gamma(S^1, \mathbb{Z})$ has the cohomology $\mathbb{Z}$ in the degrees $0$ and $1$ (@prop:drvf-circle). By @thm:dcat-hereditary
$$ \mathbf{R}f_\ast\mathbb{Z} \cong \mathbb{Z} \oplus \mathbb{Z}[-1] . $$
So for this space the complex knows no more than its cohomology groups.
:::

::: example ex:tdrf-double-cover (The double cover)
Let $p\colon S^1 \to S^1$ be $z \mapsto z^2$ on the complex numbers of absolute value $1$. A short arc $V$ has two arcs as its preimage, and each of them is mapped homeomorphically to $V$. So a class in $H^i(p^{-1}(V), \mathcal{F})$ with $i > 0$ becomes $0$ over smaller arcs (@prop:drvf-locally-zero). By @thm:grss-leray $R^ip_\ast\mathcal{F} = 0$ for $i > 0$, and
$$ \mathbf{R}p_\ast\mathcal{F} = p_\ast\mathcal{F}, \qquad H^i(S^1, p_\ast\mathcal{F}) \cong H^i(S^1, \mathcal{F}) . $$ {#eq:tdrf-double-cover}
The sheaf $p_\ast\mathbb{Z}$ is $\mathbb{Z}^2$ over each short arc, and one turn around the circle exchanges the two summands. The constant functions give a subsheaf $\mathbb{Z}$. The quotient $\mathbb{Z}_-$ is $\mathbb{Z}$ over short arcs, by $(a, b) \mapsto a - b$, and one turn changes the sign:
$$ 0 \to \mathbb{Z} \to p_\ast\mathbb{Z} \to \mathbb{Z}_- \to 0 . $$ {#eq:tdrf-cover-sequence}

Cover the circle by two closed arcs that meet in two points. Over the arcs $\mathbb{Z}_-$ is constant and has no higher cohomology. By @prop:drvf-mayer-vietoris-closed its cohomology is that of $\mathbb{Z}^2 \to \mathbb{Z}^2$, $(a, b) \mapsto (a - b, a + b)$, with the determinant $2$. So $H^0(S^1, \mathbb{Z}_-) = 0$ and $H^1(S^1, \mathbb{Z}_-) = \mathbb{Z}/2$. The long exact sequence of @eq:tdrf-cover-sequence ends with
$$ 0 \to H^1(S^1, \mathbb{Z}) \xrightarrow{\ p^\ast\ } H^1(S^1, \mathbb{Z}) \to \mathbb{Z}/2 \to 0 . $$
So $p^\ast$ is multiplication by $2$ or $-2$, as the map winds around the circle twice.
:::

::: check chk:tdrf-sheaves
1. Let $i\colon Z \to X$ be the inclusion of a closed subset. Find $\mathbf{R}i_\ast$, and read @eq:tdrf-leray for it.
2. Does @eq:tdrf-cover-sequence split? Look at $H^0$ and $H^1$.
3. Take $\mathcal{G} = \mathbb{Z}[-n]$ in @eq:tdrf-inverse-image. Which isomorphism do you get?
:::
