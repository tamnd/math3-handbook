---
title: Varieties are schemes
---

## Schemes over a field

In this section $k$ is an algebraically closed field, as in G7. The structure of a $k$-scheme $Y \to \operatorname{Spec} k$ is the same as a homomorphism $k \to \Gamma(Y, \mathcal{O}_Y)$ (@thm:aff-adjunction). All rings $\mathcal{O}_Y(U)$ are then $k$-algebras. A morphism is a $k$-morphism exactly when the pullback of functions is $k$-linear. We say that $Y$ is *of finite type over* $k$ if it is a finite union of affine open sets whose rings are finitely generated $k$-algebras. Then every affine open set has such a ring, by @lem:schm-communication and part 3 of @lem:schm-examples. Chapter 4 treats bases other than $k$, and Chapter 5 treats finite type in general.

A prevariety of G7 is a space with functions that is a union of finitely many affine open subsets (@def:vspc-prevariety). It may be reducible, and it need not be separated: the line with two origins is one. An affine variety of G7 is its set of points in $k^n$, and it may be reducible too. Its scheme has one point for each irreducible closed subset (@fig:schm-variety).

::: figure fig:schm-variety {fig=g13-schm-variety width=0.95}
The curve $y^2 = x^3 + x^2$ of G7 and its scheme. Left: the points with coordinates in $k$. Right: the scheme has the same points as closed points, and one more point $\eta$, whose closure is the whole curve.
:::

For a $k$-scheme $Y$ let $Y_0 \subseteq Y$ be the set of the closed points, with the topology of a subset. For an open set $U \subseteq Y$ put $U_0 = U \cap Y_0$.

::: lemma lem:schm-closed-points (Closed points) {lean="none: the proof is long and is left to a later pass"}
Let $Y$ be a $k$-scheme of finite type over $k$.

1. For $y \in Y$ and an affine open set $U$ with $y \in U$ the following are equivalent: $y$ is closed in $Y$; $y$ is closed in $U$; the homomorphism $k \to \kappa(y)$ is an isomorphism. So $Y_0$ is the set $Y(k)$ of the $k$-morphisms $\operatorname{Spec} k \to Y$.
2. Every nonempty intersection of an open and a closed subset of $Y$ has a point in $Y_0$. So $U \mapsto U_0$ is a bijection from the open sets of $Y$ to the open sets of $Y_0$. It respects unions, intersections and inclusions.
:::

::: proof
1. If $y$ is closed in $Y$, it is closed in $U$. If $y$ is closed in $U = \operatorname{Spec} A$, then it is a maximal ideal of $A$, and $\kappa(y) = k$ by @prop:nlst-residue-fields. Now let $k \to \kappa(y)$ be an isomorphism, and let $V = \operatorname{Spec} C$ be any affine open set that contains $y$. For the prime $\mathfrak{p}$ of $y$ we have $k \subseteq C/\mathfrak{p} \subseteq \kappa(y) = k$. So $C/\mathfrak{p}$ is a field, and $y$ is closed in $V$. The affine open sets cover $Y$, so $y$ is closed in $Y$. By @prop:schm-points a $k$-morphism $\operatorname{Spec} k \to Y$ is a point $y$ with a $k$-linear homomorphism $\kappa(y) \to k$. Such a homomorphism is bijective, so it is the inverse of $k \to \kappa(y)$.
2. Let $U$ be open and $Z$ closed with $U \cap Z \ne \varnothing$. Choose an affine open set $V \subseteq U$ that meets $Z$. The nonempty closed set $Z \cap V$ of $V$ contains a closed point of $V$, and by part 1 it is closed in $Y$. If $U$ and $U'$ are open and $U \not\subseteq U'$, then $U \cap (Y \setminus U')$ has a point in $Y_0$, so $U_0 \not\subseteq U'_0$. So the map is injective. It is surjective by the definition of the topology of $Y_0$.
:::

## The equivalence

A function $f \in \mathcal{O}_Y(U)$ has a value $f(y) \in \kappa(y) = k$ at each $y \in U_0$. So it gives a function $f_0 : U_0 \to k$. Let $\mathcal{O}_{Y_0}(U_0)$ be the set of all these functions.

::: theorem thm:schm-varieties (Prevarieties are reduced schemes) {lean="none: the statement compares with the prevarieties of G7, a link that is left to a later pass"}
Let $k$ be an algebraically closed field.

1. For every reduced $k$-scheme $Y$ of finite type over $k$, the space $Y_0$ with the functions $f_0$ is a prevariety, and $\mathcal{O}_Y(U) \to \mathcal{O}_{Y_0}(U_0)$ is an isomorphism for each open set $U$. If $Y = \operatorname{Spec} A$, then $Y_0$ is the affine variety with the ring $A$.
2. The functor $Y \mapsto Y_0$ is an [[equivalence-of-categories|equivalence]] from the category of the reduced $k$-schemes of finite type over $k$, with the $k$-morphisms, to the category of the prevarieties over $k$.
3. For $Y$ as in part 1, $Y$ is integral exactly when $Y_0$ is irreducible.
:::

::: proof
*Functions are determined by their values.* Let $f \in \mathcal{O}_Y(U)$ with $f_0 = 0$. The open set $U_f$ has no point in $Y_0$, so it is empty by @lem:schm-closed-points. As in the proof of @prop:schm-integral, $f$ is nilpotent on each affine open set, so $f = 0$, since $Y$ is reduced.

*Part 1.* We check the conditions of @def:vspc-space. Restrictions are clear, and the constants come from $k$. Let $U = \bigcup_i U_i$, and let $h : U_0 \to k$ be a function that is given on $(U_i)_0$ by $f_i \in \mathcal{O}_Y(U_i)$. Then $f_i$ and $f_j$ have the same values on $U_i \cap U_j$, so they are equal there, and they glue to $f \in \mathcal{O}_Y(U)$ with $f_0 = h$. For $f \in \mathcal{O}_Y(U)$ the set where $f_0 \ne 0$ is $(U_f)_0$. It is open, and $1/f \in \mathcal{O}_Y(U_f)$.

Let $U = \operatorname{Spec} A$ be affine and open in $Y$. Then $A$ is a reduced affine algebra. By part 3 of @thm:vspc-affine its affine variety has the maximal ideals of $A$ as points, with the topology of $\operatorname{Spec} A$ and the same values $f(y)$. A function is regular exactly when it is near each point a quotient $a/h$ with $h$ nonzero there, and this holds for the functions $f_0$ (@thm:aff-structure-sheaf). So $U_0$ is this affine variety. Finitely many such sets cover $Y_0$, so it is a prevariety.

*The functor.* Let $g : Y \to Z$ be a $k$-morphism and $y \in Y_0$. The $k$-linear homomorphism $\kappa(g(y)) \to \kappa(y) = k$ is injective, so $\kappa(g(y)) = k$ and $g(y) \in Z_0$. For a function $f$ near $g(y)$ the value of $g^\flat(f)$ at $y$ is $f(g(y))$ (@prop:lrs-vanish). So the restriction $g_0 : Y_0 \to Z_0$ is a morphism of spaces with functions.

*Fully faithful, affine target.* Let $Z = \operatorname{Spec} C$. By @thm:aff-adjunction the $k$-morphisms $Y \to Z$ are the homomorphisms of $k$-algebras $C \to \Gamma(Y, \mathcal{O}_Y)$. By @prop:vspc-to-affine the morphisms $Y_0 \to Z_0$ are the homomorphisms of $k$-algebras $C \to \mathcal{O}_{Y_0}(Y_0)$. The two rings on the right are equal, and both bijections are given by the pullback of functions. So $g \mapsto g_0$ is a bijection.

*Fully faithful, general target.* Let $Z$ be covered by affine open sets $W_j$, and let $\gamma : Y_0 \to Z_0$ be a morphism. Let $V_j \subseteq Y$ be the open set with $(V_j)_0 = \gamma^{-1}((W_j)_0)$. The sets $V_j$ cover $Y$ by @lem:schm-closed-points. The scheme $Y$ is Noetherian, so its open subschemes are reduced and of finite type too. If $g_0 = \gamma$, then $g^{-1}(W_j) = V_j$, since both have the same closed points. By the affine case there is exactly one $k$-morphism $g_j : V_j \to W_j$ with $(g_j)_0 = \gamma$ on $(V_j)_0$. So $g$ is unique, and it exists if the $g_j$ agree on overlaps. Let $W \subseteq W_i \cap W_j$ be affine and open. The preimages of $W$ under $g_i$ and $g_j$ have the same closed points in $V_i \cap V_j$, so they are equal there, and $g_i = g_j$ on them by the affine case. Such sets cover $V_i \cap V_j$. By @prop:lrs-glue-morphisms the $g_j$ glue to $g$ with $g_0 = \gamma$.

*Each prevariety occurs.* Let $P = P_1 \cup \dots \cup P_r$ be a prevariety with affine open sets $P_i$, and let $Y_i = \operatorname{Spec} k[P_i]$. By part 1, $(Y_i)_0 = P_i$. Let $U_{ij} \subseteq Y_i$ be the open set with $(U_{ij})_0 = P_i \cap P_j$. The identity of $P_i \cap P_j$ comes from exactly one isomorphism $\varphi_{ij} : U_{ij} \to U_{ji}$. The cocycle condition holds on the closed points, so it holds by @lem:schm-closed-points and the uniqueness of morphisms. By @thm:schm-glue we get a $k$-scheme $Y$. It is reduced and of finite type. The inclusions $P_i \to P$ glue to an isomorphism $Y_0 \to P$. So the functor is an equivalence by @thm:eqv-criterion.

*Part 3.* A space is irreducible if it is nonempty and two nonempty open subsets always meet. By @lem:schm-closed-points this holds for $Y$ exactly when it holds for $Y_0$. Now use @prop:schm-integral.
:::

So we lose nothing when we replace a prevariety by its scheme. The scheme has room for two things that G7 excludes: nilpotent functions, and fields that are not algebraically closed. Intersections show the first one. In G7 the parabola $y = x^2$ and the line $y = 0$ meet in one point. As schemes they meet in $\operatorname{Spec} k[x]/(x^2)$, which remembers that they are tangent. Chapter 4 constructs such intersections as fibre products.

::: pitfall pit:schm-k-structure (The field must act)
The theorem speaks about $k$-morphisms. Complex conjugation gives an isomorphism of schemes $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{C}$ that is not a $\mathbb{C}$-morphism, and it is no morphism of varieties (@rem:lrs-linear). Two varieties can have isomorphic schemes and still not be isomorphic over $k$; we do not prove this.
:::

::: check chk:schm-varieties
1. Which points of $\operatorname{Spec} k[x, y]$ are missing in $\mathbb{A}^2$?
2. Let $Y$ be the scheme of $\mathbb{P}^1$ over $k$. What are its points?
3. Why do we need that $Y$ is reduced for the injectivity of $\mathcal{O}_Y(U) \to \mathcal{O}_{Y_0}(U_0)$? Give an example.
4. Which prevariety belongs to $\operatorname{Spec} k[x, y]/(xy)$? Is its scheme integral?
:::
