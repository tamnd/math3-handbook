---
title: Rational maps
---

## Maps that are defined almost everywhere

The projection $[x : y : z] \mapsto [x : y]$ is not defined at $[0 : 0 : 1]$, and no other formula helps there. We still want to work with it. On an irreducible variety this causes no harm: two nonempty open sets always meet, and a morphism is determined by its values on a nonempty open set.

::: definition def:mrat-rational-map (Rational map) {lean="none: Mathlib has no rational maps of quasi-projective varieties as classes of morphisms on open sets"}
Let $X$ be an irreducible and $Y$ any quasi-projective variety. Consider pairs $(U, \varphi)$ of a nonempty open set $U \subseteq X$ and a morphism $\varphi : U \to Y$. Two pairs $(U, \varphi)$ and $(V, \psi)$ are equivalent if $\varphi = \psi$ on $U \cap V$. A **rational map** $X \dashrightarrow Y$ is an equivalence class of such pairs. A *rational function* on $X$ is a rational map $X \dashrightarrow \mathbb{A}^1$.
:::

The relation is transitive. If $\varphi = \psi$ on $U \cap V$ and $\psi = \chi$ on $V \cap W$, then $\varphi = \chi$ on $U \cap V \cap W$. This set is dense in $U \cap W$, so $\varphi = \chi$ on $U \cap W$ by @prop:mrat-graph.

::: definition def:mrat-domain (Domain of definition) {lean="none: Mathlib has no rational maps of quasi-projective varieties, so their domains of definition have no statement there"}
The **domain of definition** of a rational map $\varphi : X \dashrightarrow Y$ is the union of the open sets $U$ of *all* pairs $(U, \varphi_U)$ in its class. We write $\operatorname{dom} \varphi$.
:::

The morphisms $\varphi_U$ agree where they overlap, so together they form one morphism $\operatorname{dom} \varphi \to Y$. It is the largest representative. To find the domain, one formula is not enough. All representatives count, as the map of @sec:mrat-opening from the circle to $\mathbb{P}^1$ shows. Its domain is the whole circle.

::: example ex:mrat-domain (The domain of x/y on the cone xw = yz)
Let $X = V(xw - yz) \subseteq \mathbb{A}^4$, which is irreducible: the polynomial $xw - yz$ is linear in $x$ with the coprime coefficients $w$ and $-yz$, so it is irreducible. Let $f$ be the rational function $x/y = z/w$ of @ex:mrat-two-formulas. Its domain contains $U = D(y) \cup D(w)$. It contains no other point. First let $p = (a, 0, b, 0)$ with $a \ne 0$ or $b \ne 0$. The rational function $g = y/x = w/z$ is regular near $p$ with $g(p) = 0$. If $f$ were regular at $p$, then $fg = 1$ near $p$, but $f(p)g(p) = 0$. The points $p$ of this kind have the origin in their closure, and the complement of the domain is closed. So the origin is not in the domain either, and $\operatorname{dom} f = U$.
:::

## The function field

::: definition def:mrat-function-field (Function field) {lean="none: Mathlib has no rational functions on a quasi-projective variety, so the function field as a set of classes of functions is not there"}
Let $X$ be an irreducible quasi-projective variety. The **function field of a variety** $X$ is the set $k(X)$ of the rational functions on $X$, with the sum and the product of functions.
:::

It is a field: if $f \ne 0$, then $1/f$ is regular on the nonempty open set where $f$ is regular and not $0$. By part 3 of the next proposition we can compute $k(X)$ on an affine open set.

::: proposition prop:mrat-function-field (Computing the function field) {lean="none: Mathlib has no function field of a quasi-projective variety, so its identification with the field of fractions of k[X] has no statement there"}
1. If $X$ is affine and irreducible, then $k(X)$ is the field of fractions of $k[X]$.
2. If $X \subseteq \mathbb{P}^n$ is irreducible and projective, then $k(X)$ is the set of the quotients $G/H$ of forms of the same degree with $H \notin I(X)$, where $G/H = G'/H'$ if $GH' - G'H \in I(X)$.
3. If $X$ is irreducible and quasi-projective and $U \subseteq X$ is open and not empty, then $k(U) = k(X)$.
:::

::: proof
1. Since $X$ is irreducible, $k[X]$ is a domain. A fraction $g/h$ with $h \ne 0$ is a regular function on $D(h) \ne \emptyset$. It is $0$ as a rational function only if $g = 0$, by @lem:mrat-continuous. Every rational function is a quotient $g/h$ on some nonempty open set, by @def:mrat-regular.
2. By @def:mrat-regular every rational function is such a quotient on a nonempty open set. Two quotients are equal on a dense set exactly when $GH' - G'H$ vanishes on a dense subset of $X$, and then it vanishes on $X$.
3. By @def:mrat-rational-map a rational function does not change when we restrict it to a smaller nonempty open set. A nonempty open subset of $U$ is one of $X$, so both fields consist of the same classes.
:::

So $k(\mathbb{A}^n) = k(\mathbb{P}^n) = k(x_1, \dots, x_n)$, with $x_i/x_0$ in the place of $x_i$ for $\mathbb{P}^n$. In every case $k(X)$ is a finitely generated extension of $k$. The local rings $\mathcal{O}_{X,p}$ are subrings of $k(X)$: they contain the functions whose domain contains $p$.

## Dominant maps and field extensions

Rational maps cannot always be composed, because the image of the first may lie outside the domain of the second. A map with a dense image has no such problem.

::: definition def:mrat-dominant (Dominant rational map) {lean="none: Mathlib has no rational maps of quasi-projective varieties, so dominant rational maps have no statement there"}
A rational map $\varphi : X \dashrightarrow Y$ is a **dominant rational map** if the image of $\operatorname{dom} \varphi$ is dense in $Y$.
:::

If $X$ is irreducible and $\varphi$ is dominant, then $Y$ is irreducible, as the closure of an irreducible set. For a rational map $\psi : Y \dashrightarrow Z$ the image of $\varphi$ meets $\operatorname{dom} \psi$. So the composition $\psi \circ \varphi$ is defined on a nonempty open subset of $X$. If $\psi$ is dominant too, then so is $\psi \circ \varphi$. The reason is that the image of $\varphi$ meets the open set $\operatorname{dom} \psi$ in a dense subset, and the continuous map $\psi$ carries it to a dense subset of $Z$. In particular a rational function $g$ on $Y$ has a pullback $\varphi^*g = g \circ \varphi$ in $k(X)$. This gives a homomorphism of $k$-algebras $\varphi^* : k(Y) \to k(X)$. It is injective, since $k(Y)$ is a field.

::: theorem thm:mrat-function-fields (Rational maps and function fields) {lean="none: Mathlib has no rational maps and no function fields of quasi-projective varieties, so the bijection with homomorphisms of fields has no statement there"}
Let $X$ and $Y$ be irreducible quasi-projective varieties. The map $\varphi \mapsto \varphi^*$ is a bijection from the dominant rational maps $X \dashrightarrow Y$ to the homomorphisms of $k$-algebras $k(Y) \to k(X)$. It satisfies $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$.
:::

::: proof
The last formula is $h \circ (\psi \circ \varphi) = (h \circ \psi) \circ \varphi$. Neither the function fields nor the dominant rational maps change when we replace $Y$ by a nonempty open subset. So we may assume that $Y$ is a closed subset of some $\mathbb{A}^m$ (@prop:mrat-affine-basis). Let $y_1, \dots, y_m \in k[Y]$ be the coordinates.

*Injective.* The coordinates of $\varphi$ on its domain are the rational functions $\varphi^*y_1, \dots, \varphi^*y_m$. So $\varphi^*$ determines $\varphi$.

*Surjective.* Let $\alpha : k(Y) \to k(X)$ be a homomorphism of $k$-algebras. Each of the finitely many rational functions $\alpha(y_1), \dots, \alpha(y_m)$ is regular on a nonempty open subset of $X$. Let $U$ be the intersection of these sets. It is nonempty, because $X$ is irreducible. The algebra $k[Y]$ is generated by the $y_i$, so $\alpha$ maps it to $\mathcal{O}_X(U)$. By @prop:mrat-to-affine there is a morphism $\varphi : U \to Y$ with $\varphi^*g = \alpha(g)$ for all $g \in k[Y]$.

We show that $\varphi$ is dominant. If a function $g \in k[Y]$ vanishes on $\varphi(U)$, then $\alpha(g) = \varphi^*g = 0$. The homomorphism $\alpha$ is injective, since $k(Y)$ is a field. So $g = 0$. Hence no closed set other than $Y$ contains $\varphi(U)$. Finally $\varphi^*$ and $\alpha$ agree on $k[Y]$, and then also on the fractions.
:::

For example, the map $t \mapsto t^2$ of $\mathbb{A}^1$ to itself is dominant, and its pullback sends $k(t)$ onto $k(t^2)$. This is not all of $k(t)$, so the map has no rational inverse.

The arrows change their direction, as in @thm:avar-pullback (@fig:mrat-triangle). Homomorphisms of rings $k[Y] \to k[X]$ belong to polynomial maps, and homomorphisms of fields $k(Y) \to k(X)$ to dominant rational maps.

::: figure fig:mrat-triangle {fig=g7-mrat-triangle width=0.8}
Dominant rational maps $X \dashrightarrow Y \dashrightarrow Z$ and the homomorphisms of the function fields. The maps are above and their pullbacks below. The long arrows are the compositions.
:::

## Birational varieties

::: definition def:mrat-birational (Birational equivalence) {lean="none: Mathlib has no rational maps of quasi-projective varieties and no composition of them, so birational equivalences have no statement there"}
Let $X$ and $Y$ be irreducible quasi-projective varieties. A **birational equivalence** is a dominant rational map $\varphi : X \dashrightarrow Y$ that has a dominant rational map $\psi : Y \dashrightarrow X$ with $\psi \circ \varphi = \mathrm{id}_X$ and $\varphi \circ \psi = \mathrm{id}_Y$ as rational maps. If there is one, then $X$ and $Y$ are *birational*.
:::

::: corollary cor:mrat-birational (Three ways to be birational) {lean="none: Mathlib has no rational maps and no function fields of quasi-projective varieties, so the three conditions have no statement there"}
For irreducible quasi-projective varieties $X$ and $Y$ the following are equivalent.

1. $X$ and $Y$ are birational.
2. The fields $k(X)$ and $k(Y)$ are isomorphic as $k$-algebras.
3. There are nonempty open sets $U \subseteq X$ and $V \subseteq Y$ that are isomorphic.
:::

::: proof
By @thm:mrat-function-fields, 1 and 2 are equivalent, and 3 implies 2 because $k(U) = k(X)$ and $k(V) = k(Y)$ (@prop:mrat-function-field). Assume 1, and let $\varphi : X_1 \to Y$ and $\psi : Y_1 \to X$ be the maps on their domains. Put
$$ U = \{ p \in X_1 : \varphi(p) \in Y_1 \} , \qquad V = \{ q \in Y_1 : \psi(q) \in X_1 \} . $$
These sets are open and nonempty. On $U$ the morphism $\psi \circ \varphi$ agrees with the identity on a dense set, so $\psi(\varphi(p)) = p$ for all $p \in U$. Then $\psi(\varphi(p)) \in X_1$, so $\varphi(p) \in V$. Hence $\varphi(U) \subseteq V$, and in the same way $\psi(V) \subseteq U$ and $\varphi \circ \psi = \mathrm{id}_V$. So $\varphi : U \to V$ is an isomorphism.
:::

::: pitfall pit:mrat-open-sets (Birational is not isomorphic)
Birational varieties can have different points and different topologies. For example $\mathbb{A}^2$ and $\mathbb{P}^2$ are birational, and so are $\mathbb{A}^1$ and the cuspidal cubic. A birational equivalence can also send a whole curve to one point, as in the next section.
:::

::: check chk:mrat-rational
1. What is the domain of the rational function $x/y$ on $\mathbb{A}^2$? What is the domain of $[x : y] : \mathbb{A}^2 \dashrightarrow \mathbb{P}^1$?
2. Which dominant rational map $\mathbb{A}^1 \dashrightarrow \mathbb{A}^1$ belongs to the homomorphism $k(x) \to k(t)$ with $x \mapsto t + 1/t$?
3. The inclusion $\mathbb{A}^1 \to \mathbb{A}^2$, $t \mapsto (t, 0)$, is a rational map. Why does the function $x/y$ have no pullback under it?
:::
