---
title: Dimension
---

## The count at a point

The blow-up of the plane has one fibre that is too large. The theorem of this section turns "too large" into a number.

::: theorem thm:flm-dimension (Dimensions in a flat family) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to S$ be a flat morphism of locally Noetherian schemes, $x \in X$ and $s = f(x)$. Then
$$ \dim\mathcal{O}_{X,x} = \dim\mathcal{O}_{S,s} + \dim\mathcal{O}_{X_s,x} . $$ {#eq:flm-dimension}
:::

::: proof
The local ring of the fibre $X_s$ at $x$ is $\mathcal{O}_{X,x} \otimes_{\mathcal{O}_{S,s}} \kappa(s) = \mathcal{O}_{X,x}/\mathfrak{m}_s\mathcal{O}_{X,x}$ (@eq:fpr-fibre and a localization). The homomorphism $\mathcal{O}_{S,s} \to \mathcal{O}_{X,x}$ is a flat local homomorphism of Noetherian local rings. So the claim is @eq:flt-dimension.
:::

The three numbers are dimensions of local rings at $x$ and $s$, and not global dimensions. For $xy = t$ and the closed point $x = (0, 0)$ they are $2 = 1 + 1$. At the generic point of the line $y = 0$ they are $1 = 1 + 0$, because this point is the generic point of a component of the fibre over $t = 0$.

::: example ex:flm-blow-up (The blow-up of the plane is not flat)
Let $\beta : X \to \mathbb{A}^2_k$ be the blow-up at the origin $o$, with the two charts of @ex:mph-blow-up, and let $E = \beta^{-1}(o) \cong \mathbb{P}^1_k$. We compute both sides of @eq:flm-dimension at the points $x \in E$ (@fig:flm-dimension).

The base point is always $o$, and $\dim\mathcal{O}_{\mathbb{A}^2,o} = 2$. Let $x$ be a closed point of $E$. Then $x$ is a closed point of a chart $\mathbb{A}^2_k$, so $\dim\mathcal{O}_{X,x} = 2$ (@prop:mph-dimension). The fibre is $E$, and $\dim\mathcal{O}_{E,x} = 1$. But $2 \neq 2 + 1$. Now let $x$ be the generic point of $E$. In a chart $E$ is a line in the plane, so $\dim\mathcal{O}_{X,x} = 1$. The local ring of $E$ is a field, and $1 \neq 2 + 0$. So $\beta$ is flat at no point of $E$. Outside $E$ it is an isomorphism, and it is flat there.
:::

::: figure fig:flm-dimension {fig=g13-flm-dimension width=0.95}
Left: the blow-up over the plane, with the fibre $E$ over the origin. Right: the count at a closed point of $E$. The column for the source has the height $2$. A flat morphism would need the sum $2 + 1$ of the base and the fibre.
:::

For any morphism of locally Noetherian schemes the left side of @eq:flm-dimension is at most the right side (@prop:kpit-fibre-dimension). So a fibre can be too large, but never too small.

## Fibres of the same dimension

For schemes over a field we can remove the local rings from the statement. Recall that $\dim_x X$ is the largest dimension of a component through $x$ (@eq:mph-local-dimension).

::: corollary cor:flm-equal-dimension (All fibres have the same dimension) {lean="none: the proof is long and is left to a later pass"}
Let $X$ and $S$ be irreducible schemes of finite type over a field $k$, and let $f : X \to S$ be a flat $k$-morphism. Then
$$ \dim_x X_{f(x)} = \dim X - \dim S \quad\text{for all } x \in X . $$ {#eq:flm-equal-dimension}
So each component of each nonempty fibre has the dimension $\dim X - \dim S$.
:::

::: proof
Let $s = f(x)$. By @eq:mph-dimension-at-point for $X$ over $k$, for $S$ over $k$ and for $X_s$ over $\kappa(s)$ we have
$$ \begin{aligned} \dim X &= \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x), \\ \dim S &= \dim\mathcal{O}_{S,s} + \operatorname{trdeg}_k\kappa(s), \\ \dim_x X_s &= \dim\mathcal{O}_{X_s,x} + \operatorname{trdeg}_{\kappa(s)}\kappa(x) . \end{aligned} $$
Subtract the second line from the first one. By @thm:flm-dimension the difference of the local dimensions is $\dim\mathcal{O}_{X_s,x}$. The difference of the transcendence degrees is $\operatorname{trdeg}_{\kappa(s)}\kappa(x)$, since they add up in towers. So the result is the third line. For the last claim take for $x$ the generic point of a component of the fibre.
:::

Compare this with @thm:mph-fibre-dimension. There $f$ is any morphism with a dense image, and the dimension $\dim X - \dim S$ is only a lower bound, with equality over an open set. Flatness gives equality everywhere.

The converse is false. The normalization of the node has fibres of dimension $0 = 1 - 1$, but it is not flat (@exr:flm-node). If the base is regular and the source is not too bad, then the converse is true. This is @exr:flm-miracle, and it covers all morphisms between smooth varieties.

::: check chk:flm-dimension
1. Compute the three numbers of @eq:flm-dimension for $\mathbb{A}^1_{\mathbb{Z}} \to \operatorname{Spec}\mathbb{Z}$ at the point $(5, x^2 + 2)$ and at the point $(x)$.
2. Let $S$ be the plane and $i : \operatorname{Spec} k \to S$ the closed immersion of the origin. Which numbers violate the theorem?
3. Which fibre of $\mathbb{A}^3_k \to \mathbb{A}^2_k$, $(x, y, z) \mapsto (1 + xy, x + z + xyz)$, is empty? What are the dimensions of the others over closed points with coordinates in $k$? Can a flat morphism $\mathbb{A}^3_k \to \mathbb{A}^2_k$ over $k$ have a fibre of dimension $2$?
4. Where does the proof of @cor:flm-equal-dimension use that $X$ is irreducible? Give a flat family over a line with fibres that have components of different dimensions.
:::
