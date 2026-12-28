---
title: Connected fibres
---

## Two skew lines that meet

Let $k$ be a field and $\mathbb{A}^1_k = \operatorname{Spec} k[t]$. In $\mathbb{P}^3$ with the coordinates $w, x, y, z$ let $L$ be the line $x = z = 0$, and let $L_t$ be the line $y = z - tw = 0$. For $t \neq 0$ they are skew, and for $t = 0$ they meet. @ex:flm-lines gives the flat family $X \subset \mathbb{P}^3_{k[t]}$ of these pairs and its fibre $X_0$ over $t = 0$, with the ideal $(xy, xz, yz, z^2)$. This fibre consists of two crossing lines and an embedded point where they meet (@fig:cohb-skew). Every fibre has $\chi = 2$. The fibre $X_0$ is connected, all others are not. Where did the second component go?

::: figure fig:cohb-skew {fig=g14-cohb-skew width=0.95}
Two skew lines come together. At $t = 0$ they cross, and the limit has an embedded point with a tangent vector out of the plane. The scheme below consists of two lines over the $t$-axis, which cross over $t = 0$. It has one point for each connected component of a fibre.
:::

::: example ex:cohb-skew (Functions on a pair of lines)
The function $s = z/w$ is $0$ on $L$ and $t$ on $L_t$. It is regular on the whole of $X$: at a point with $w = 0$ either $x$ or $y$ is a unit. The equations $x(z - tw) = 0$ and $yz = 0$ show that $z = tw$ or $z = 0$ near this point, so $s = t$ or $s = 0$ there. On $X$ we have $s^2 = ts$.

For $c \neq 0$ the fibre has $h^0(c) = 2$ with the basis $1, s$. On $X_0$ the multiples of $s$ form the functions at the embedded point. They are the kernel of $\mathcal{O}_{X_0} \to \mathcal{O}_{L \cup L_0}$, a space of dimension $1$, and $L \cup L_0$ is a plane conic with $h^0 = 1$ (@prop:cpsp-hypersurface). So $h^0(0) = 2$ with the basis $1, s$ again. By @thm:cohb-grauert $f_\ast\mathcal{O}_X$ is locally free of rank $2$ and commutes with the passage to fibres. So
$$ H^0(X, \mathcal{O}_X) = k[t] \oplus k[t]s = k[t, s]/(s(s - t)) . $$ {#eq:cohb-skew}
Its spectrum is the union of the two lines $s = 0$ and $s = t$, which cross at the origin. Over $c \neq 0$ it has two points, and over $0$ one point. These are the connected components of the fibres.
:::

This is the general pattern. The finite algebra $f_\ast\mathcal{O}_X$ knows the connected components of all fibres.

## The connectedness theorem

::: theorem thm:cohb-connected (Zariski's connectedness theorem) {lean="none: the statement uses the direct image of the structure sheaf under a proper morphism, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme and $f : X \to Y$ a proper morphism such that $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ is an isomorphism. Then each fibre $X_y$ is nonempty and geometrically connected over $\kappa(y)$.
:::

This is **Zariski's connectedness theorem**. *Geometrically connected* means that $(X_y)_K$ is connected for each extension field $K$ of $\kappa(y)$ (@def:fpr-geometrically).

::: proof
By @thm:cech-flat-base-change we may replace $Y$ by $\operatorname{Spec} \mathcal{O}$ with the Noetherian local ring $\mathcal{O} = \mathcal{O}_{Y,y}$. Then $H^0(X, \mathcal{O}_X) = \mathcal{O}$. Let $\kappa = \kappa(y)$.

*Nonempty and connected.* By @cor:cohb-formal-local $\varprojlim H^0(X_m, \mathcal{O}_{X_m}) = \hat{\mathcal{O}}$. This ring is local (@prop:acmp-local), so it is not $0$, and its only idempotents are $0$ and $1$. If $X_y = X_1$ were empty, then all $X_m$ would be empty, and the limit would be $0$. Suppose that $X_y$ is the disjoint union of two nonempty open sets. All $X_m$ have the same space. The functions $e_m$ on $X_m$ that are $1$ on the first set and $0$ on the second one are idempotents and restrict to each other. They give an idempotent of $\hat{\mathcal{O}}$ that is neither $0$ nor $1$. This is a contradiction.

*After a finite extension.* Let $\kappa' = \kappa[u]/(p)$ with an irreducible monic polynomial $p$, and let $P \in \mathcal{O}[u]$ be a monic polynomial that lifts $p$. The ring $\mathcal{O}' = \mathcal{O}[u]/(P)$ is a free $\mathcal{O}$-module of finite rank. All its maximal ideals lie over the maximal ideal $\mathfrak{m}$ of $\mathcal{O}$, and $\mathcal{O}'/\mathfrak{m}\mathcal{O}' = \kappa'$. So $\mathcal{O}'$ is a Noetherian local ring with the residue field $\kappa'$. Let $X' = X \times_Y \operatorname{Spec} \mathcal{O}'$. By flat base change $H^0(X', \mathcal{O}_{X'}) = \mathcal{O}'$. The first part of the proof applies to $X' \to \operatorname{Spec} \mathcal{O}'$, so $X_y \times_\kappa \kappa'$ is connected. Each finite extension of $\kappa$ is a tower of such simple extensions. So $X_y \times_\kappa \kappa'$ is connected for each finite extension $\kappa'$ of $\kappa$.

*All extensions.* Let $\overline\kappa$ be an algebraic closure and $R = H^0(X_y, \mathcal{O})$, a $\kappa$-algebra of finite dimension (@cor:sfin-functions). For each extension field $K$ the ring of functions on $(X_y)_K$ is $R \otimes_\kappa K$. An idempotent of $R \otimes_\kappa \overline\kappa$ lies in $R \otimes_\kappa \kappa'$ for a finite extension $\kappa'$, so it is $0$ or $1$. Hence $R \otimes_\kappa \overline\kappa$ is a local ring with a nilpotent maximal ideal and the residue field $\overline\kappa$. Let $K$ be any extension field of $\kappa$, and let $\Omega$ be a field that contains $\overline\kappa$ and $K$. Then $R \otimes_\kappa \Omega$ is local too, with the residue field $\Omega$. So this ring and its subring $R \otimes_\kappa K$ have only the idempotents $0$ and $1$, and $(X_y)_K$ is connected.
:::

::: example ex:cohb-normal-target (Birational morphisms to a normal scheme)
Let $Y$ be a normal integral Noetherian scheme, $X$ an integral scheme and $f : X \to Y$ a proper morphism that is an isomorphism over a nonempty open set. Then $f_\ast\mathcal{O}_X = \mathcal{O}_Y$. To see this let $V = \operatorname{Spec} A$ be an affine open set of $Y$. The ring $H^0(f^{-1}(V), \mathcal{O}_X)$ lies between $A$ and the fraction field of $A$, and it is a finite $A$-module (@thm:sfin-proper). So its elements are integral over $A$, and it is $A$. Hence all fibres of $f$ are geometrically connected. For the blow-up of a point in the plane the fibre is $\mathbb{P}^1$. A normal target is necessary. The normalization of a curve with a node has two points over the node (@exr:cohb-node).
:::

## Dimension of the fibres

The same principle bounds the degrees in which direct images live.

::: corollary cor:cohb-fibre-dimension (Fibre dimension bounds the direct images) {lean="none: the statement uses higher direct images under proper morphisms, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, $f : X \to Y$ a proper morphism and $y \in Y$ a point whose fibre $X_y$ has dimension $n$, with $n = -\infty$ if $X_y$ is empty. Then for each coherent sheaf $\mathcal{F}$ on $X$ and each $i \geq 0$ with $i > n$ the sheaf $R^if_\ast\mathcal{F}$ is $0$ in a neighbourhood of $y$.
:::

::: proof
All $X_m$ in @cor:cohb-formal-local have the space of $X_y$, a Noetherian space of dimension $n$. So $H^i(X_m, \mathcal{F}_m) = 0$ for $i > n$ by @thm:shfc-vanishing. Hence the completion of the stalk $(R^if_\ast\mathcal{F})_y$ is $0$. The stalk is finitely generated, so it is $0$ by @cor:acmp-embeds. A coherent sheaf with the stalk $0$ at $y$ is $0$ near $y$.
:::

## Stein factorization

::: theorem thm:cohb-stein (Stein factorization) {lean="none: the statement uses the direct image of the structure sheaf under a proper morphism, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme and $f : X \to Y$ a proper morphism. Let $Y' = \operatorname{Spec}_Y f_\ast\mathcal{O}_X$ with its affine morphism $g : Y' \to Y$. Then $f$ factors as
$$ X \xrightarrow{\ f'\ } Y' \xrightarrow{\ g\ } Y , $$ {#eq:cohb-stein}
where $g$ is finite, $f'$ is proper and $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_X$ is an isomorphism. All fibres of $f'$ are nonempty and geometrically connected. For each $y \in Y$ the points of $Y'$ over $y$ correspond to the connected components of $X_y$.
:::

This is the **Stein factorization** of $f$ (@fig:cohb-stein).

::: figure fig:cohb-stein {fig=g14-cohb-stein width=0.9}
The Stein factorization. The morphism $f'$ contracts each connected component of a fibre to one point. The finite morphism $g$ sends these points to $Y$.
:::

::: proof
The sheaf $f_\ast\mathcal{O}_X$ is coherent by @thm:sfin-proper, so $g$ is finite. By @thm:qcoh-relative-spec the identity of $f_\ast\mathcal{O}_X$ gives the morphism $f'$ over $Y$. Over an affine open set $V$ of $Y$ both $Y'$ and $X$ have the functions $H^0(f^{-1}(V), \mathcal{O}_X)$, and $f'$ is the identity on them. This gives $g_\ast\mathcal{O}_{Y'} = g_\ast(f'_\ast\mathcal{O}_X)$. A quasi-coherent sheaf on $Y'$ is determined by its direct image under the affine morphism $g$. So $\mathcal{O}_{Y'} = f'_\ast\mathcal{O}_X$. Since $X$ is proper over $Y$ and $Y'$ is separated over $Y$, the morphism $f'$ is proper (@prop:vlc-proper-rules). By @thm:cohb-connected its fibres are nonempty and geometrically connected.

Let $y \in Y$. The set $g^{-1}(y)$ is finite and discrete (@prop:mph-finite-closed). So $X_y$ is the disjoint union of the finitely many closed sets $f'^{-1}(y')$ with $y' \in g^{-1}(y)$. Each of them is connected and nonempty. So they are the connected components of $X_y$.
:::

::: example ex:cohb-stein-square (A square root of the base)
Let $k$ be a field of characteristic $\neq 2$, and let $q : \mathbb{P}^1_k \to \mathbb{P}^1_k$ be the morphism $w \mapsto w^2 = t$. Let $f : \mathbb{P}^1_k \times \mathbb{P}^1_k \to \mathbb{P}^1_k$ be the first projection $p$ followed by $q$. Since $p_\ast\mathcal{O} = \mathcal{O}$ (@thm:cpsp-projective-bundle), we get $f_\ast\mathcal{O} = q_\ast\mathcal{O} = \mathcal{O} \oplus \mathcal{O}(-1)$ by @ex:cech-double-cover with $g = 0$. So the Stein factorization is $f = q \circ p$. For a square $c \neq 0$ the fibre $f^{-1}(c)$ consists of two lines $\mathbb{P}^1_k$. If $c \in k$ is not a square, then the fibre is $\mathbb{P}^1$ over the field $k(\sqrt{c})$. It is connected, but not geometrically connected over $k$. Over $0$ the fibre is connected and not reduced.
:::

## Finite fibres

The last consequence is about morphisms with finite fibres.

::: corollary cor:cohb-finite (Proper and quasi-finite means finite) {lean="none: Mathlib has it as AlgebraicGeometry.IsFinite.of_isProper_of_locallyQuasiFinite, and this library has not stated it yet"}
Let $Y$ be a locally Noetherian scheme and $f : X \to Y$ a proper morphism with finite fibres. Then $f$ is finite.
:::

::: proof
Let $f = g \circ f'$ be the Stein factorization. We show that $f'$ is an isomorphism. A fibre $X_y$ is of finite type over a field and has finitely many points. Its closed points lie dense in each of its closed subsets (@prop:mph-closed-points). So each closed subset consists of closed points, all points of $X_y$ are closed, and $X_y$ is discrete. A fibre of $f'$ is a connected nonempty subset of such a space. So it is one point, and $f'$ is bijective.

Let $y' \in Y'$, let $x$ be its preimage, let $W$ be an affine open neighbourhood of $y'$ and $U \subseteq f'^{-1}(W)$ an affine open neighbourhood of $x$. The set $f'(X \setminus U)$ is closed, and it does not contain $y'$. So there is a principal open set $V = W_h$ around $y'$ with $f'^{-1}(V) \subseteq U$. Then $f'^{-1}(V) = U_h$ is affine, and its ring is $H^0(V, f'_\ast\mathcal{O}_X) = H^0(V, \mathcal{O}_{Y'})$. So $f'$ is an isomorphism over $V$.
:::

If the fibres are finite but $f$ is not proper, then points are missing. Zariski's main theorem says that this is the only problem.

::: theorem thm:cohb-zariski (Zariski's main theorem) {lean="none: Mathlib has a form with the relative normalization in AlgebraicGeometry.ZariskisMainTheorem, and this library has not stated the form with a finite scheme yet"}
Let $Y$ be a Noetherian scheme and $f : X \to Y$ a quasi-projective morphism with finite fibres. Then there are an open immersion $j : X \to Y'$ and a finite morphism $g : Y' \to Y$ with $f = g \circ j$.
:::

::: proof
*A compactification.* By definition $f$ is a quasi-compact immersion $X \to \mathbb{P}^n_Y$ followed by the projection. Let $\overline{X}$ be its scheme-theoretic image (@prop:fpr-image). The immersion is closed in an open set $W$ of $\mathbb{P}^n_Y$. The ideal of $\overline{X}$ is formed on affine open sets, so $\overline{X} \cap W = X$. Hence $X$ is an open subscheme of the scheme $\overline{X}$, which is projective over $Y$. Let $\overline{X} \xrightarrow{h} Y' \xrightarrow{g} Y$ be the Stein factorization.

*One point in the fibre.* Let $x \in X$, let $y = f(x)$ and $y' = h(x)$. As in the last proof $X_y$ is discrete, and it is open in $\overline{X}_y$. So $\{x\}$ is open in $\overline{X}_y$. Since $x$ is closed in $X_y$, it is also closed in $\overline{X}_y$ (@prop:mph-closed-points). The set $h^{-1}(y') \subseteq \overline{X}_y$ is connected and contains $x$. So $h^{-1}(y') = \{x\}$.

*The open immersion.* The set $V' = Y' \setminus h(\overline{X} \setminus X)$ is open, because $h$ is closed. The last step shows that $h(x) \in V'$ for each $x \in X$. So $h^{-1}(V') = X$. The morphism $h : X \to V'$ is proper, its fibres are single points, and $\mathcal{O}_{V'} = h_\ast\mathcal{O}_X$. By the second part of the last proof it is an isomorphism. So $X \cong V'$ is open in $Y'$.
:::

The theorem holds for all separated morphisms of finite type with finite fibres (@thm:mph-zariski). The proof is the same if we take $\overline{X}$ from Nagata's theorem (@thm:vlc-nagata), which G13 states without proof. That is why we assume that $f$ is quasi-projective.

::: check chk:cohb-connectedness

1. Which of the fibres in @ex:cohb-skew satisfy the conclusion of @thm:cohb-connected, and why is this no contradiction?
2. What is the Stein factorization of a finite morphism?
3. Find $j$ and $g$ in @thm:cohb-zariski for the inclusion of $\mathbb{A}^1_k \setminus \{0\}$ in $\mathbb{A}^1_k$. Is $Y'$ unique?
:::
