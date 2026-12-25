---
title: Schemes as functors
---

## The functor of a scheme

Fix a base scheme $S$. All schemes in this section are $S$-schemes, and $X(T)$ is the set of the $S$-morphisms $T \to X$. For $S = \operatorname{Spec}\mathbb{Z}$ this is no condition, since every scheme has exactly one morphism to $\operatorname{Spec}\mathbb{Z}$.

::: definition def:fop-points (Functor of points)
The **functor of points** of an $S$-scheme $X$ is the contravariant functor $h_X$ from $S$-schemes to sets with
$$ h_X(T) = X(T) = \operatorname{Hom}_S(T, X) . $$ {#eq:fop-points}
It sends an $S$-morphism $g : T' \to T$ to the map $X(T) \to X(T')$, $s \mapsto s \circ g$.
:::

::: lean def:fop-points
:::

For $S = \operatorname{Spec} k$ with a ring $k$ we also use the values $X(A) = X(\operatorname{Spec} A)$ for $k$-algebras $A$. A homomorphism $A \to B$ gives a morphism $\operatorname{Spec} B \to \operatorname{Spec} A$ and hence a map $X(A) \to X(B)$. So on rings the functor is covariant. One convention holds in the whole chapter: functors on schemes are contravariant, functors on rings are covariant, and for the same $X$ they differ only by $\operatorname{Spec}$.

::: example ex:fop-vectors (Vectors, units and matrices)
1. A morphism from $T$ to $\operatorname{Spec} B$ is a homomorphism $B \to \Gamma(T, \mathcal{O}_T)$ (@thm:aff-adjunction). So $\mathbb{A}^n(T) = \Gamma(T, \mathcal{O}_T)^n$, and $\mathbb{A}^n(A) = A^n$.
2. $\operatorname{Spec}\mathbb{Z}[x, x^{-1}]$ has the $A$-valued points $A^\times$. The ring $\mathbb{Z}[x_{ij}, 1/\det]$ in $n^2$ variables gives a scheme $\operatorname{GL}_n$, and $\operatorname{GL}_n(A)$ is the group of the invertible matrices over $A$.
3. Let $U = \mathbb{A}^n \setminus \{ 0 \}$ be the open subscheme of $\mathbb{A}^n_{\mathbb{Z}}$ that is the union of the sets $D(x_i)$. A vector $a \in A^n$ is a morphism to $\mathbb{A}^n$, and the preimage of $D(x_i)$ is $D(a_i)$. So the morphism lands in $U$ exactly when the sets $D(a_i)$ cover $\operatorname{Spec} A$. Hence $U(A)$ is the set of the unimodular vectors.
4. For a local ring $A$ the set $\mathbb{P}^n(A)$ consists of the unimodular vectors up to units (@thm:schm-local-points). For other rings there can be more points, as @exr:schm-class-group shows.
5. The set $(X \times_S Y)(T)$ is the set of the pairs in $X(T) \times Y(T)$, by @eq:fpr-functor-base.
:::

## Morphisms are natural maps

An $S$-morphism $f : X \to Y$ gives a map $X(T) \to Y(T)$, $s \mapsto f \circ s$, for each $T$. These maps are compatible with all morphisms $T' \to T$. In other words they are a [[natural-transformation|natural transformation]] $h_X \to h_Y$ (@fig:fop-yoneda). The Yoneda lemma (@thm:yon-lemma, @cor:yon-hom) says that there are no others: every natural transformation $\alpha : h_X \to h_Y$ comes from exactly one morphism, the element $\alpha_X(\operatorname{id}_X)$ of $Y(X)$. More generally, for each contravariant functor $F$ from $S$-schemes to sets, the natural transformations $h_X \to F$ are the elements of $F(X)$. The category of schemes is not small, and the lemma does not ask for this.

::: figure fig:fop-yoneda {fig=g13-fop-yoneda width=0.95}
A morphism $f : X \to Y$ and its effect on points. For each test scheme $T$ it is a map of sets $X(T) \to Y(T)$, and the squares with the maps of a morphism $T' \to T$ commute. Here $f$ is $x \mapsto x^2$ on the affine line, $T = \operatorname{Spec}\mathbb{Z}/4$ and $T' = \operatorname{Spec}\mathbb{Z}/2$. The element $3$ goes to $1$ on both ways.
:::

In particular two schemes with isomorphic functors are isomorphic, and the isomorphism of schemes is unique once the isomorphism of functors is given (@cor:yon-iso).

## Rings are enough

To give a morphism we need a map $X(T) \to Y(T)$ for every scheme $T$. Often we can describe $X(A)$ for a ring $A$, and $X(T)$ is less clear. The next theorem says that rings suffice. This is more than the Yoneda lemma, since $X$ need not be the spectrum of a ring. So $\operatorname{id}_X$ is not one of the allowed test points.

::: theorem thm:fop-rings (Points with values in rings determine a morphism) {lean="none: the proof is long and is left to a later pass"}
Let $k$ be a ring, and let $X$ and $Y$ be $k$-schemes. The map that sends $f$ to the family of the maps $X(A) \to Y(A)$, $s \mapsto f \circ s$, is a bijection from the $k$-morphisms $X \to Y$ to the natural transformations between the functors $A \mapsto X(A)$ and $A \mapsto Y(A)$ on $k$-algebras.
:::

::: proof
For an affine open set $U = \operatorname{Spec} B$ of $X$ let $i_U \in X(B)$ be the inclusion $U \to X$.

*Construction of $f$.* Let $\alpha$ be a natural transformation, and put $f_U = \alpha_B(i_U) : U \to Y$. Let $V = \operatorname{Spec} B' \subseteq U$ be a smaller affine open set. The homomorphism $B \to B'$ sends $i_U$ to $i_V$. So $f_V = f_U|_V$, because $\alpha$ is natural. Now let $U$ and $U'$ be any two affine open sets. The affine open sets $V \subseteq U \cap U'$ cover $U \cap U'$ (@prop:schm-basis), and on each of them $f_U$ and $f_{U'}$ are equal to $f_V$. So $f_U = f_{U'}$ on $U \cap U'$. By @prop:lrs-glue-morphisms there is exactly one morphism $f : X \to Y$ with $f|_U = f_U$ for all $U$. It is a $k$-morphism, since the $f_U$ are.

*The morphism $f$ gives back $\alpha$.* Let $s \in X(A)$. The preimages of the affine open sets of $X$ cover $\operatorname{Spec} A$. So there are $a_1, \dots, a_m \in A$ that generate the unit ideal such that $s$ sends $D(a_j)$ into an affine open set $U_j = \operatorname{Spec} B_j$. Let $t_j : D(a_j) \to U_j$ be the restriction, so $s|_{D(a_j)} = i_{U_j} \circ t_j$. We use that $\alpha$ is natural for $A \to A_{a_j}$, and then for the homomorphism $B_j \to A_{a_j}$ of $t_j$:
$$ \alpha(s)|_{D(a_j)} = \alpha(i_{U_j} \circ t_j) = f_{U_j} \circ t_j = (f \circ s)|_{D(a_j)} . $$ {#eq:fop-local-test}
Hence $\alpha(s)$ and $f \circ s$ agree on an open cover of $\operatorname{Spec} A$, and they are equal.

*Uniqueness.* If $f$ and $g$ give the same maps, then $f|_U = f \circ i_U = g \circ i_U = g|_U$ for each affine open set $U$, so $f = g$.
:::

The $k$-algebras form a proper class, but a natural transformation is determined by its values at the elements $i_U$. So these transformations form a set.

::: example ex:fop-formulas (Formulas are morphisms)
1. The rule $(a_0, \dots, a_n) \mapsto [a]$ of @lem:schm-vector-map sends a unimodular vector to a point of $\mathbb{P}^n(A)$, and it is compatible with homomorphisms of rings. So it is a morphism $\mathbb{A}^{n + 1} \setminus \{ 0 \} \to \mathbb{P}^n$. We did not need charts.
2. A rule that gives an element of $A$ for each invertible matrix over $A$, compatible with all homomorphisms $A \to B$, is a morphism $\operatorname{GL}_n \to \mathbb{A}^1$. So it is an element of $\mathbb{Z}[x_{ij}, 1/\det]$: one polynomial in the entries and in $1/\det$, with integer coefficients, that works for all rings.
:::

::: pitfall pit:fop-fields (Fields are not enough)
The schemes $\operatorname{Spec} k$ and $\operatorname{Spec} k[\varepsilon]$ over a field $k$ have the same points in each $k$-algebra $K$ that is a field: one point, since $\varepsilon$ must go to $0$. But the schemes are different. The ring $A = k[\varepsilon]$ sees this. There the second scheme has the points $\varepsilon \mapsto c\varepsilon$ with $c \in k$. Test rings with nilpotent elements are needed.
:::

::: check chk:fop-yoneda
1. Which rules $A \to A$, one for each ring $A$, are compatible with all ring homomorphisms? Give two examples and one rule that is not compatible.
2. How many points with values in $\mathbb{Z}/6$ has the scheme $\mathbb{A}^2 \setminus \{ 0 \}$?
3. Let $X = \operatorname{Spec}\mathbb{Z}[x, y]/(xy)$. Compare $X(\mathbb{Z}/6)$ with the union of the two coordinate axes in $(\mathbb{Z}/6)^2$.
4. In the proof of @thm:fop-rings, where do we use that $Y$ is a scheme or at least a space on which morphisms glue?
:::
