---
title: Flat base change
---

## The base change map

Let $X$ be defined by equations over a ring $A$, and let $A \to B$ be a ring homomorphism. The same equations over $B$ define $X_B = X \times_{\operatorname{Spec} A} \operatorname{Spec} B$. Is the cohomology of $X_B$ the cohomology of $X$, tensored with $B$? For the line it is: the monomials of @ex:cech-line are a basis over every ring.

We first need the pullback of classes. Let $h : X' \to X$ be a morphism of schemes and $\mathcal{F}$ an $\mathcal{O}_X$-module. A10 gives a map $H^i(X, \mathcal{F}) \to H^i(X', h^{-1}\mathcal{F})$ (@prop:drvf-pullback). With $h^{-1}\mathcal{F} \to h^\ast\mathcal{F}$ we get
$$ h^\ast : H^i(X, \mathcal{F}) \to H^i(X', h^\ast\mathcal{F}) . $$ {#eq:cech-pullback}
On the Godement resolution it sends a family of germs $(s_x)_{x \in X}$ to the family $(h^\ast s_{h(x')})_{x' \in X'}$. By the uniqueness in @prop:drvf-pullback this describes the same map. The description shows that $h^\ast$ commutes with restrictions to open sets, with the Mayer-Vietoris sequence, and with the comparison map $\kappa$ for a cover $\mathfrak{U}$ of $X$ and the cover $h^{-1}(\mathfrak{U})$ of $X'$.

Now consider the square of @fig:cech-base-change with $X' = X \times_Y Y'$ and $\mathcal{F}' = g'^\ast\mathcal{F}$. For open sets $V \subseteq Y$ and $V' \subseteq g^{-1}(V)$ we pull a class on $f^{-1}(V)$ back and restrict it:
$$ H^i(f^{-1}(V), \mathcal{F}) \to H^i(g'^{-1}(f^{-1}(V)), \mathcal{F}') \to H^i(f'^{-1}(V'), \mathcal{F}') . $$ {#eq:cech-base-change-local}
These maps are linear over $\mathcal{O}_Y(V)$. They give a morphism $R^if_\ast\mathcal{F} \to g_\ast R^if'_\ast\mathcal{F}'$ and so, since $g^\ast$ is left adjoint to $g_\ast$, the *base change map*
$$ g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}' . $$ {#eq:cech-base-change}

::: figure fig:cech-base-change {fig=g14-cech-base-change width=0.95}
The square of a base change. The base change map compares two ways from $X$ to $Y'$: take cohomology along $f$ and pull back by $g$, or pull back by $g'$ and take cohomology along $f'$.
:::

## The theorem

::: theorem thm:cech-flat-base-change (Flat base change) {lean="none: the statement uses higher direct images of quasi-coherent sheaves, which this library has not stated yet"}
Let $f : X \to Y$ be a quasi-compact and quasi-separated morphism, $g : Y' \to Y$ a flat morphism and $\mathcal{F}$ a quasi-coherent sheaf on $X$. Then the base change map @eq:cech-base-change is an isomorphism for all $i \geq 0$. In particular, for $Y = \operatorname{Spec} A$ and $Y' = \operatorname{Spec} B$ with $B$ flat over $A$,
$$ B \otimes_A H^i(X, \mathcal{F}) \to H^i(X_B, \mathcal{F}_B) $$ {#eq:cech-flat-affine}
is an isomorphism, where $\mathcal{F}_B$ is the pullback of $\mathcal{F}$ to $X_B$.
:::

The theorem has the name **flat base change**. The idea of the proof is that the Čech complex over $B$ is the Čech complex over $A$, tensored with $B$, and that a flat tensor product keeps the cohomology of a complex.

::: proof
*The affine case.* Let $Y = \operatorname{Spec} A$ and $Y' = \operatorname{Spec} B$. For $U \subseteq X$ open and quasi-compact let $U_B$ be its inverse image in $X_B$, and let $P(U)$ be the statement that $B \otimes_A H^i(U, \mathcal{F}) \to H^i(U_B, \mathcal{F}_B)$ is an isomorphism for all $i \geq 0$. Let $U = \operatorname{Spec} C$ be affine and $\mathcal{F}|_U = \widetilde{M}$. Then $U_B = \operatorname{Spec}(B \otimes_A C)$, and $\mathcal{F}_B|_{U_B}$ belongs to the module $(B \otimes_A C) \otimes_C M = B \otimes_A M$ (@prop:qcoh-tilde-rules). So $P(U)$ holds for $i = 0$, and for $i > 0$ both sides are $0$ by @thm:cech-affine.

Now assume $P(U)$, $P(V)$ and $P(U \cap V)$. The Mayer-Vietoris sequence of $U$ and $V$ stays exact after the tensor product with the flat $A$-module $B$. It maps to the sequence of $U_B$ and $V_B$, since $U_B \cap V_B = (U \cap V)_B$. By the five lemma (@thm:chcx-five) $P(U \cup V)$ holds. So $P(X)$ follows from @lem:cech-induction.

*The general case.* The claim is local on $Y'$. Let $V' = \operatorname{Spec} B$ be an affine open set of $Y'$ with $g(V') \subseteq V$ for an affine open set $V = \operatorname{Spec} A$ of $Y$. Then $B$ is flat over $A$ (@prop:flm-affine). The morphism $f'$ is quasi-compact and quasi-separated too (@prop:mph-permanence). By @thm:cech-direct-image both sides of @eq:cech-base-change are quasi-coherent on $V'$, and they belong to the $B$-modules $B \otimes_A H^i(f^{-1}(V), \mathcal{F})$ and $H^i(f'^{-1}(V'), \mathcal{F}')$. The map between them is the one of the affine case.
:::

The localization $A \to A_a$ is flat, and this case is @prop:cech-localize for a function from the base. The other case of daily use is a field extension $k \subseteq K$. Then $H^i(X_K, \mathcal{F}_K) = K \otimes_k H^i(X, \mathcal{F})$, so the dimensions $h^i$ do not change.

::: example ex:cech-conic (A conic without real points)
Let $C \subseteq \mathbb{P}^2_{\mathbb{R}}$ be given by $x^2 + y^2 + z^2 = 0$, and let $\mathcal{O}_C(n)$ be the restriction of $\mathcal{O}(n)$. It has no point with real coordinates, so it is not isomorphic to $\mathbb{P}^1_{\mathbb{R}}$. Over $\mathbb{C}$ the equation is $(x + iy)(x - iy) = (iz)^2$. So $C_{\mathbb{C}} \cong \mathbb{P}^1_{\mathbb{C}}$ by $x + iy = u^2$, $x - iy = v^2$, $iz = uv$, and $\mathcal{O}_C(n)$ becomes $\mathcal{O}(2n)$. By flat base change
$$ h^0(C, \mathcal{O}_C(n)) = 2n + 1 \ \text{ for } n \geq 0 , \qquad h^1(C, \mathcal{O}_C(n)) = -2n - 1 \ \text{ for } n \leq -1 . $$ {#eq:cech-conic}
For $n = 0$ this gives $h^1(C, \mathcal{O}_C) = 0$, as in @ex:cech-plane-curve with $d = 2$. All line bundles $\mathcal{O}_C(n)$ get even degrees over $\mathbb{C}$. So we do not get $\mathcal{O}(1)$ on $\mathbb{P}^1_{\mathbb{C}}$ in this way.
:::

## Descent of affineness

A ring homomorphism $A \to B$ is faithfully flat if $B$ is flat and $N \otimes_A B \neq 0$ for each $A$-module $N \neq 0$ (@def:flt-faithfully-flat). Each extension of fields is an example.

::: corollary cor:cech-descent-affine (Affineness after a faithfully flat extension) {lean="none: the proof uses the cohomological criterion for affine schemes, which Mathlib does not have"}
Let $A \to B$ be a faithfully flat ring homomorphism and $X$ a scheme over $A$. If $X_B$ is affine, then $X$ is affine. In particular a scheme $X$ over a field $k$ is affine if $X_K$ is affine for one extension field $K$ of $k$.
:::

::: proof
The morphism $h : X_B \to X$ is surjective. In fact let $x \in X$ be over $\mathfrak{p} \in \operatorname{Spec} A$. The ring $\kappa(\mathfrak{p}) \otimes_A B$ is not $0$, so $\kappa(x) \otimes_{\kappa(\mathfrak{p})} (\kappa(\mathfrak{p}) \otimes_A B)$ is not $0$, and its spectrum is the fibre of $h$ over $x$. So $X = h(X_B)$ is quasi-compact. Let $U$ and $V$ be affine open sets of $X$. Then $U_B$ and $V_B$ are affine open sets of the affine scheme $X_B$, and $U_B \cap V_B$ is affine. Its image under $h$ is $U \cap V$, so $U \cap V$ is quasi-compact. Hence $X$ is quasi-separated (@lem:schm-qs-test).

Now let $\mathcal{I}$ be a quasi-coherent sheaf of ideals on $X$. By @thm:cech-flat-base-change $B \otimes_A H^1(X, \mathcal{I}) \cong H^1(X_B, \mathcal{I}_B)$, and this is $0$ since $X_B$ is affine. Since $B$ is faithfully flat, $H^1(X, \mathcal{I}) = 0$. So $X$ is affine by @thm:cech-serre-criterion.
:::

## A base change that is not flat

::: example ex:cech-not-flat (The fibre of the punctured plane)
Let $X = \mathbb{A}^2_k \setminus \{0\}$ with the coordinates $x, y$, let $A = k[x]$, and let $B = k = k[x]/(x)$, which is not flat over $A$. The fibre is $X_0 = \{x = 0\} = \operatorname{Spec} k[y, y^{-1}]$. In degree $0$ the map @eq:cech-flat-affine is
$$ k \otimes_{k[x]} k[x, y] = k[y] \to k[y, y^{-1}] , $$ {#eq:cech-not-flat}
which is not onto. Multiplication by $x$ gives the exact sequence $0 \to \mathcal{O}_X \to \mathcal{O}_X \to \mathcal{O}_{X_0} \to 0$. Its long exact sequence shows where the missing functions go:
$$ 0 \to H^0(X, \mathcal{O}_X)/x \to H^0(X_0, \mathcal{O}_{X_0}) \xrightarrow{\ \delta\ } \{\alpha \in H^1(X, \mathcal{O}_X) : x\alpha = 0\} \to 0 . $$ {#eq:cech-not-flat-delta}
The function $y^{-b}$ on the fibre goes to the class of $x^{-1}y^{-b}$, up to sign. It is not the restriction of a function on $X$.
:::

So a base change to a fibre can produce new sections, and the classes that are killed by a function of the base measure them. Later in this volume we study the case of projective morphisms.

::: check chk:cech-flat-base-change

1. Let $X$ be a quasi-compact and quasi-separated scheme over $\mathbb{Z}$ and $\mathcal{F}$ quasi-coherent. Express $H^i(X_{\mathbb{Q}}, \mathcal{F}_{\mathbb{Q}})$ with $H^i(X, \mathcal{F})$. What happens to a class $\alpha$ with $6\alpha = 0$?
2. Is $\mathbb{Z} \to \mathbb{Q}$ faithfully flat? Is $\mathbb{Z} \to \mathbb{Z}[\frac{1}{2}] \times \mathbb{Z}[\frac{1}{3}]$?
3. In @ex:cech-not-flat compute both sides of @eq:cech-flat-affine for $i = 1$.
:::
