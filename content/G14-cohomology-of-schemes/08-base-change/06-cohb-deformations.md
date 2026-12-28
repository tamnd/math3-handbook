---
title: First-order deformations
---

## Families over a point with a tangent vector

Let $k$ be a field and $k[\varepsilon] = k[t]/(t^2)$. The scheme $\operatorname{Spec} k[\varepsilon]$ is one point with one tangent direction. A family over it is the first step away from the fibre. We ask how many such steps there are for a line bundle, for a scheme and for a closed subscheme. In each case the answer is a cohomology group.

For a scheme $X$ over $k$ let $X[\varepsilon] = X \times_k \operatorname{Spec} k[\varepsilon]$. It has the same points as $X$, and $\mathcal{O}_{X[\varepsilon]} = \mathcal{O}_X \oplus \varepsilon\mathcal{O}_X$. It contains $X$ as the closed subscheme $\varepsilon = 0$, and there is the projection $q : X[\varepsilon] \to X$. We begin with line bundles.

::: theorem thm:cohb-deformations (Line bundles over the dual numbers) {lean="none: the statement uses the cohomology of the structure sheaf of a scheme and its Picard group, which this library has not stated yet"}
Let $X$ be a scheme over a field $k$. The restriction $\operatorname{Pic} X[\varepsilon] \to \operatorname{Pic} X$ is onto, and its kernel is isomorphic to $H^1(X, \mathcal{O}_X)$. So for each invertible sheaf $\mathcal{L}_0$ on $X$ the classes $[\mathcal{L}] \in \operatorname{Pic} X[\varepsilon]$ with $\mathcal{L}|_X \cong \mathcal{L}_0$ are in bijection with $H^1(X, \mathcal{O}_X)$, such that $q^\ast\mathcal{L}_0$ belongs to $0$.
:::

::: proof
For a function $a$ on an open set the element $1 + \varepsilon a$ is a unit, with the inverse $1 - \varepsilon a$. We have $(1 + \varepsilon a)(1 + \varepsilon b) = 1 + \varepsilon(a + b)$. So there is an exact sequence of sheaves of abelian groups
$$ 0 \to \mathcal{O}_X \xrightarrow{\ a \mapsto 1 + \varepsilon a\ } \mathcal{O}_{X[\varepsilon]}^\times \to \mathcal{O}_X^\times \to 1 , $$ {#eq:cohb-unit-sequence}
and it splits, since $\mathcal{O}_X^\times \subset \mathcal{O}_{X[\varepsilon]}^\times$. Hence $H^1(X, \mathcal{O}_{X[\varepsilon]}^\times) = H^1(X, \mathcal{O}_X) \oplus H^1(X, \mathcal{O}_X^\times)$. By @cor:shfc-picard this is the first claim. The sheaves $\mathcal{L}$ with $\mathcal{L}|_X \cong \mathcal{L}_0$ are the sheaves $q^\ast\mathcal{L}_0 \otimes \mathcal{L}'$ with $\mathcal{L}'|_X$ trivial.
:::

For the cubic $E$ of Section 8.1 the group $H^1(E, \mathcal{O}_E)$ has dimension $1$. This is the direction in which the point $P$ of $\mathcal{O}_E(P - O)$ can move. For $\mathbb{P}^n$ the group is $0$, and a line bundle on it is rigid.

## Deformations of a scheme

Now the scheme itself varies. Let $R_m = k[t]/(t^{m+1})$ for $m \geq 0$, so $R_0 = k$ and $R_1 = k[\varepsilon]$. A *deformation* of $X$ over $R_m$ is a flat scheme $\mathcal{X}$ over $R_m$ with an isomorphism $X \cong \mathcal{X} \times_{R_m} k$. An *isomorphism* of deformations is an isomorphism over $R_m$ that is the identity on $X$. For $m = 1$ we speak of *first-order deformations*. The product $X \times_k \operatorname{Spec} R_m$ is the *trivial* one. Since $t$ is nilpotent, $\mathcal{X}$ has the same topological space as $X$.

Let $X$ be smooth over $k$. The *tangent sheaf* $\mathcal{T}_X = \mathcal{H}om(\Omega_{X/k}, \mathcal{O}_X)$ is locally free (@prop:smo-locally-free). Its sections over an affine open set $\operatorname{Spec} B$ are the $k$-derivations $B \to B$. The next lemma says that smooth affine schemes do not deform, and that derivations control their automorphisms.

::: lemma lem:cohb-affine-deformation (Smooth affine schemes are rigid) {lean="none: the statement uses flat deformations of smooth algebras, which this library has not stated yet"}
Let $B$ be a smooth $k$-algebra, $U = \operatorname{Spec} B$ and $m \geq 0$.

1. Each deformation of $U$ over $R_m$ is isomorphic to the trivial one.
2. Each automorphism of the trivial deformation of $U$ over $R_m$ lifts to an automorphism over $R_{m+1}$. Let $\varphi$ be one lift, as a map of rings. Then all lifts are the maps $(1 + t^{m+1}D)\varphi$ with $D \in \Gamma(U, \mathcal{T}_U)$, and $(1 + t^{m+1}D)\varphi = \varphi(1 + t^{m+1}D)$.
:::

::: proof
*Lifting maps.* Let $R' \to R'/I$ be a surjection of $k$-algebras with $I^2 = 0$, and let $u : B \to R'/I$ be a homomorphism. We claim that $u$ lifts to $B \to R'$. By @thm:smo-lifting this holds locally on $\operatorname{Spec} R'$. By @lem:smo-lifts two local lifts differ by a section of the quasi-coherent sheaf on $\operatorname{Spec} R'/I$ of the module $\operatorname{Hom}_B(\Omega_{B/k}, I)$. So the differences of the local lifts on the overlaps are a Čech cocycle with values in this sheaf. By @thm:cech-affine it is a coboundary, for a finite cover by principal open sets. After a correction the local lifts agree and glue.

*Part 1.* Let $\mathcal{U}$ be a deformation. It is affine by @cor:cech-reduced, say $\mathcal{U} = \operatorname{Spec} B'$, where $B'$ is flat over $R_m$ and $B'/tB' = B$. By the first step, applied to $B'/t^{j+1}B' \to B'/t^jB'$ for $j = 1, \dots, m$, the identity of $B$ lifts to a homomorphism $B \to B'$ of $k$-algebras. It gives $\psi : B \otimes_k R_m \to B'$, and $\psi$ is the identity modulo $t$. Its cokernel $Q$ satisfies $Q = tQ$, so $Q = t^{m+1}Q = 0$. Let $N$ be the kernel. Since $B'$ is flat, $N/tN$ is the kernel of $\psi$ modulo $t$, and this is $0$. So $N = 0$ as before.

*Part 2.* An automorphism over $R_m$ is determined by a homomorphism $B \to B \otimes_k R_m$ that lifts the identity of $B$. By the first step it lifts to $B \to B \otimes_k R_{m+1}$, because $(t^{m+1})$ has square $0$ in $R_{m+1}$. The extension $\varphi : B \otimes_k R_{m+1} \to B \otimes_k R_{m+1}$ is the identity modulo $t$. So it is bijective, as in Part 1. By @lem:smo-lifts the other lifts are $b \mapsto \varphi(b) + t^{m+1}D(b)$ with a derivation $D : B \to B$. Since $\varphi(b) \equiv b$ modulo $t$, this is $(1 + t^{m+1}D)\varphi$ and also $\varphi(1 + t^{m+1}D)$.
:::

A deformation of $X$ is therefore glued from trivial pieces. The gluing data are vector fields on the overlaps (@fig:cohb-first-order), and they form a Čech cocycle.

::: figure fig:cohb-first-order {fig=g14-cohb-first-order width=0.75}
Three affine open sets of $X$. On each of them the deformation is a product. On the overlaps two products are compared by the vector fields $D_{12}$, $D_{23}$ and $D_{13}$, and $D_{12} + D_{23} = D_{13}$ holds where all three sets meet.
:::

::: theorem thm:cohb-kodaira-spencer (Deformations and the tangent sheaf) {lean="none: the statement uses deformations of smooth schemes and the cohomology of the tangent sheaf, which this library has not stated yet"}
Let $X$ be a smooth separated scheme over a field $k$.

1. The isomorphism classes of first-order deformations of $X$ are in bijection with $H^1(X, \mathcal{T}_X)$. The trivial deformation belongs to $0$.
2. The group of automorphisms of each first-order deformation is isomorphic to $H^0(X, \mathcal{T}_X)$.
3. Let $m \geq 0$, and let $\mathcal{X}$ be a deformation of $X$ over $R_m$. It has an *obstruction* $\operatorname{ob}(\mathcal{X}) \in H^2(X, \mathcal{T}_X)$, which is $0$ if and only if there is a deformation over $R_{m+1}$ that restricts to $\mathcal{X}$ over $R_m$.
:::

The class in $H^1(X, \mathcal{T}_X)$ of a first-order deformation is its **Kodaira-Spencer class**. For $m = 1$ part 3 is about the step from $k[t]/(t^2)$ to $k[t]/(t^3)$.

::: proof
Let $\mathfrak{U} = (U_i)$ be a cover of $X$ by affine open sets, with a totally ordered index set. All intersections are affine. So $H^p(X, \mathcal{T}_X) = \check{H}^p(\mathfrak{U}, \mathcal{T}_X)$ by @thm:cech-compare. Maps between schemes on the same space are written as maps of functions.

*Part 1.* Let $\mathcal{X}$ be a first-order deformation. By the lemma there are isomorphisms $\theta_i : \mathcal{O}_{U_i}[\varepsilon] \to \mathcal{O}_\mathcal{X}|_{U_i}$ of deformations. On $U_{ij}$ the automorphism $\theta_i^{-1}\theta_j$ is the identity modulo $\varepsilon$. By part 2 of the lemma, with $m = 0$, it is $1 + \varepsilon D_{ij}$ with a derivation $D_{ij} \in \Gamma(U_{ij}, \mathcal{T}_X)$. From $(\theta_i^{-1}\theta_j)(\theta_j^{-1}\theta_l) = \theta_i^{-1}\theta_l$ we get
$$ D_{ij} + D_{jl} = D_{il} \quad\text{on } U_{ijl} . $$ {#eq:cohb-ks-cocycle}
Another choice of the $\theta_i$ is $\theta_i(1 + \varepsilon E_i)$ with $E_i \in \Gamma(U_i, \mathcal{T}_X)$. It changes $D_{ij}$ to $D_{ij} + E_j - E_i$. So the class of $(D_{ij})$ in $\check{H}^1(\mathfrak{U}, \mathcal{T}_X)$ is well defined, and it depends only on the isomorphism class of $\mathcal{X}$. If two deformations have the same class, then we can choose the $\theta_i$ so that the $D_{ij}$ are equal, and the local isomorphisms glue. Conversely, each cocycle $(D_{ij})$ glues the schemes $U_i[\varepsilon]$ to a deformation, by @eq:cohb-ks-cocycle. A second affine cover gives the same class in $H^1(X, \mathcal{T}_X)$, because the union of both covers is an affine cover too, and we can restrict cocycles from it.

*Part 2.* An automorphism is $1 + \varepsilon E_i$ on $U_i$, with respect to $\theta_i$. On $U_{ij}$ the change from $\theta_i$ to $\theta_j$ conjugates it with $1 + \varepsilon D_{ij}$. These maps commute, so $E_i = E_j$ on $U_{ij}$. Hence the $E_i$ glue to a global section of $\mathcal{T}_X$.

*Part 3.* Choose isomorphisms $\theta_i$ of the trivial deformations of $U_i$ over $R_m$ with $\mathcal{X}|_{U_i}$, and let $\varphi_{ij} = \theta_i^{-1}\theta_j$. For $i < j$ let $\tilde\varphi_{ij}$ be a lift of $\varphi_{ij}$ to $R_{m+1}$. For $i < j < l$ the maps $\tilde\varphi_{ij}\tilde\varphi_{jl}$ and $\tilde\varphi_{il}$ both lift $\varphi_{il}$. So
$$ \tilde\varphi_{ij}\tilde\varphi_{jl} = (1 + t^{m+1}c_{ijl})\,\tilde\varphi_{il} , \qquad c_{ijl} \in \Gamma(U_{ijl}, \mathcal{T}_X) . $$ {#eq:cohb-obstruction}
The factors $1 + t^{m+1}c$ commute with all $\tilde\varphi_{ij}$. On $U_{ijlq}$ we compute $\tilde\varphi_{ij}\tilde\varphi_{jl}\tilde\varphi_{lq}$ in two ways and get $c_{ijl} + c_{ilq} = c_{jlq} + c_{ijq}$. This says that $c$ is a Čech cocycle. Another lift is $(1 + t^{m+1}e_{ij})\tilde\varphi_{ij}$, and it changes $c_{ijl}$ by $e_{ij} + e_{jl} - e_{il}$, a coboundary. Another choice $\theta_i\psi_i$ of the isomorphisms, with lifts $\tilde\psi_i$, allows the lifts $\tilde\psi_i^{-1}\tilde\varphi_{ij}\tilde\psi_j$, and these have the same $c$. So the class $\operatorname{ob}(\mathcal{X})$ of $c$ in $H^2(X, \mathcal{T}_X)$ depends only on $\mathcal{X}$. As in Part 1, it does not depend on the cover.

If the class is $0$, then we can choose the lifts with $c = 0$. They glue the trivial deformations of the $U_i$ over $R_{m+1}$ to a deformation that restricts to $\mathcal{X}$. Conversely, let $\mathcal{X}'$ be such a deformation. By the lemma there are isomorphisms $\theta'_i$ of the trivial deformations with $\mathcal{X}'|_{U_i}$. By part 2 of the lemma we can correct them so that they lift the $\theta_i$. The lifts $\theta_i'^{-1}\theta'_j$ of $\varphi_{ij}$ have $c = 0$.
:::

On a smooth curve $H^2(X, \mathcal{T}_X) = 0$ by @thm:shfc-vanishing. So each first-order deformation of a curve extends to all $R_m$.

::: example ex:cohb-curves-tangent (Curves of genus zero, one and more)
Let $X$ be a smooth curve. Then $\mathcal{T}_X$ is the dual of the line bundle $\omega_X$.

| curve | $\mathcal{T}_X$ | $h^0(\mathcal{T}_X)$ | $h^1(\mathcal{T}_X)$ |
| --- | --- | --- | --- |
| $\mathbb{P}^1_k$ | $\mathcal{O}(2)$ | $3$ | $0$ |
| smooth plane cubic | $\mathcal{O}_X$ | $1$ | $1$ |
| smooth plane quartic | $\mathcal{O}_X(-1)$ | $0$ | $6$ |

The sheaves come from @cor:smo-hypersurface, and the numbers from @thm:cpsp-cohomology and @prop:cpsp-hypersurface. For the quartic $\chi(\mathcal{O}_X(-1)) = \binom{1}{2} - \binom{-3}{2} = -6$ by @thm:cpsp-intersection. So $\mathbb{P}^1$ is rigid, and a cubic varies in one direction. The quartic has genus $3$, and $6 = 3 \cdot 3 - 3$. In fact each smooth, proper and geometrically connected curve of genus $g \geq 2$ has $h^0(\mathcal{T}_X) = 0$ and $h^1(\mathcal{T}_X) = 3g - 3$. This follows from the theorem of Riemann and Roch (@thm:rrcv-riemann-roch): the degree of $\mathcal{T}_X$ is $2 - 2g < 0$, and $\chi(\mathcal{T}_X) = 2 - 2g + 1 - g$.
:::

## Deformations of a closed subscheme

Finally let $X$ be fixed, and let a closed subscheme $Z \subseteq X$ vary in it.

::: definition def:cohb-normal (Normal sheaf) {lean="none: the definition uses the conormal sheaf of a closed subscheme, which this library has not stated yet"}
Let $Z$ be a closed subscheme of a scheme $X$ with the ideal sheaf $\mathcal{I}$. The **normal sheaf** of $Z$ in $X$ is the sheaf $\mathcal{N}_{Z/X} = \mathcal{H}om_{\mathcal{O}_Z}(\mathcal{I}/\mathcal{I}^2, \mathcal{O}_Z)$ on $Z$.
:::

The conormal sheaf $\mathcal{I}/\mathcal{I}^2$ need not be locally free, and then the normal sheaf can be strange. If $Z$ is locally defined by a regular sequence of length $r$, then both are locally free of rank $r$ (@lem:sdua-conormal).

::: proposition prop:cohb-hilbert-tangent (Tangent space of the Hilbert functor) {lean="none: the statement uses flat families of closed subschemes, which this library has not stated yet"}
Let $X$ be a scheme over a field $k$ and $Z \subseteq X$ a closed subscheme with the ideal sheaf $\mathcal{I}$. The closed subschemes $\mathcal{Z} \subseteq X[\varepsilon]$ that are flat over $k[\varepsilon]$ and have $\mathcal{Z} \cap X = Z$ are in bijection with $H^0(Z, \mathcal{N}_{Z/X})$. In particular, if $X$ is proper over $k$, then $H^0(Z, \mathcal{N}_{Z/X})$ is the tangent space at $Z$ of the Hilbert functor of $X$ over $k$.
:::

::: proof
*Affine case.* Let $X = \operatorname{Spec} B$ and let $Z$ have the ideal $I$. We look for ideals $I' \subseteq B[\varepsilon] = B \oplus \varepsilon B$ with image $I$ in $B$ such that $B[\varepsilon]/I'$ is flat over $k[\varepsilon]$. The only ideal of $k[\varepsilon]$ except $0$ and the whole ring is $(\varepsilon) \cong k$. So by @thm:exto-flat flatness means that $B/I = (B[\varepsilon]/I') \otimes k \to B[\varepsilon]/I'$, $b \mapsto \varepsilon b$, is injective. In other words, $\varepsilon b \in I'$ implies $b \in I$. The converse holds always: if $b \in I$, then some $b + \varepsilon c$ is in $I'$, and so is $\varepsilon b$.

Let $I'$ be such an ideal. For $a \in I$ there is a $b \in B$ with $a + \varepsilon b \in I'$, and $b$ is unique modulo $I$. We put $u(a) = b + I$. This is a $B$-linear map $I \to B/I$. It vanishes on $I^2$, because $u(aa') = au(a') = 0$. So $u \in \operatorname{Hom}(I/I^2, B/I)$. Conversely each such $u$ gives
$$ I' = \{ a + \varepsilon b : a \in I , \ b + I = u(a) \} . $$ {#eq:cohb-graph-ideal}
This is an ideal, since $(c + \varepsilon d)(a + \varepsilon b) = ca + \varepsilon(cb + da)$ with $da \in I$. It has the two properties, and both constructions are inverse to each other.

*General case.* The constructions commute with the restriction to smaller affine open sets. So they glue, and global families correspond to global sections of $\mathcal{N}_{Z/X}$.

If $X$ is proper over $k$, then each such $\mathcal{Z}$ is proper and of finite presentation over $k[\varepsilon]$. So we have described the elements of @def:fop-tangent for the functor in @def:fop-hilbert.
:::

::: example ex:cohb-twisted-cubic (The twisted cubic)
Let $C \subset \mathbb{P}^3_k$ be the image of $(s : t) \mapsto (s^3 : s^2t : st^2 : t^3)$. Its ideal sheaf is generated by three quadrics, the minors $q_0, q_1, q_2$ of size $2$ with signs of the matrix
$$ \begin{pmatrix} x_0 & x_1 & x_2 \\ x_1 & x_2 & x_3 \end{pmatrix} . $$ {#eq:cohb-cubic-matrix}
On $C \cong \mathbb{P}^1$ we have $\mathcal{O}_C(1) = \mathcal{O}(3)$. So the $q_i$ give a map $\mathcal{O}(-6)^3 \to \mathcal{I}/\mathcal{I}^2$ onto. The rows of the matrix are relations between the $q_i$. On $C$ they are $s$ and $t$ times the vector $(s^2, st, t^2)$. Hence the map kills this vector, and it factors through
$$ \mathcal{O}(-6)^3 \to \mathcal{O}(-5)^2 , \qquad (a, b, c) \mapsto (ta - sb,\ tb - sc) . $$ {#eq:cohb-conormal-cubic}
This map is onto with the kernel $\mathcal{O}(-8) \cdot (s^2, st, t^2)$. We get $\mathcal{O}(-5)^2 \to \mathcal{I}/\mathcal{I}^2$ onto. In the chart $x_0 = 1$ the curve is $x_2 = x_1^2$, $x_3 = x_1^3$, so $\mathcal{I}/\mathcal{I}^2$ is free of rank $2$ there, and also for $x_3 = 1$. A map of a bundle of rank $2$ onto another one is an isomorphism. So
$$ \mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}(5) \oplus \mathcal{O}(5) , \qquad h^0(\mathcal{N}_{C/\mathbb{P}^3}) = 12 , \qquad h^1(\mathcal{N}_{C/\mathbb{P}^3}) = 0 , $$ {#eq:cohb-normal-cubic}
over every field. This agrees with a count. All twisted cubics are images of one by linear maps. The group of these maps has $15$ parameters, and $3$ of them move $C$ only in itself.
:::

::: example ex:cohb-line-on-cubic (A line on a cubic surface)
Let $X \subset \mathbb{P}^3_k$ be a smooth cubic surface that contains a line $L$. Then $\omega_X = \mathcal{O}_X(-1)$ by @cor:smo-hypersurface.

The line is defined locally by one equation in $X$. To see this let $l_1 = l_2 = 0$ be the equations of $L$ and $F = l_1g_1 + l_2g_2$ that of $X$. We use the same letters for the local equations near a closed point $x \in L$. Let $\mathfrak{m}$ be the maximal ideal of $\mathcal{O}_{\mathbb{P}^3,x}$. The ring $\mathcal{O}_{X,x}$ is regular of dimension $2$ (@thm:smo-regular), so $F \notin \mathfrak{m}^2$. Since $l_1, l_2 \in \mathfrak{m}$, one $g_i$ is a unit at $x$, say $g_1$. Then $l_1 = -g_1^{-1}g_2l_2$ on $X$ near $x$, and $l_2$ generates the ideal of $L$. It is not $0$ in $\mathcal{O}_{X,x}$, because $\dim L < \dim X$. So it is not a zero divisor (@thm:rlr-domain).

Hence $\mathcal{N}_{L/X}$ is a line bundle. By @thm:smo-adjunction $\mathcal{O}_L(-2) = \omega_L \cong \mathcal{O}_L(-1) \otimes \mathcal{N}_{L/X}$. So $\mathcal{N}_{L/X} \cong \mathcal{O}_L(-1)$, and $h^0(\mathcal{N}_{L/X}) = 0$. The line does not move, not even to first order.
:::

::: check chk:cohb-deformations

1. Find $h^1(X, \mathcal{O}_X)$ for a smooth plane quartic, and say what the number means.
2. Let $Z$ be $n$ different $k$-rational points in a smooth surface $X$. What is $h^0(\mathcal{N}_{Z/X})$?
3. Let $X$ be smooth and affine. What are $H^1(X, \mathcal{T}_X)$ and $H^2(X, \mathcal{T}_X)$?
:::
