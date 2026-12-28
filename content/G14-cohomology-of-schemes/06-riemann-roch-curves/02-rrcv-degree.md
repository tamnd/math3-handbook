---
title: The degree
---

## Curves and degrees

In this chapter a *curve* over a field $k$ is a nonempty projective scheme over $k$ whose irreducible components all have dimension $1$. It may be reducible, singular or not reduced, and it may have embedded points. Each statement says which further properties it needs. A *point* $P$ of a curve is a closed point if we say nothing else, and $\deg P = [\kappa(P) : k]$ is its degree. This number is finite (@prop:mph-closed-points).

In Section 6.1 the number $n$ was the order of the pole that we allowed. By @eq:rrcv-opening-euler it is also $\chi(\mathcal{O}_C(nP)) - \chi(\mathcal{O}_C)$. This difference makes sense for every line bundle on every curve.

::: definition def:rrcv-degree (Degree) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $C$ be a curve over a field $k$.

1. The **degree of an invertible sheaf on a curve** is the integer $\deg\mathcal{L} = \chi(\mathcal{L}) - \chi(\mathcal{O}_C)$, for an invertible sheaf $\mathcal{L}$ on $C$.
2. The **degree of a vector bundle** $\mathcal{E}$ on $C$, a locally free sheaf of rank $r$, is $\deg\mathcal{E} = \chi(\mathcal{E}) - r\chi(\mathcal{O}_C)$.
:::

On $\mathbb{P}^1_k$ we get $\deg\mathcal{O}(m) = (m + 1) - 1 = m$ (@cor:cpsp-numbers). So the definition agrees with the one for $\mathbb{P}^1$ in @def:cpsp-splitting-type. For a plane curve $X$ of degree $d$ we have $\chi(\mathcal{O}_X(m)) = \binom{m+2}{2} - \binom{m+2-d}{2}$ as polynomials in $m$, by the sequence of its equation. So
$$ \deg\mathcal{O}_X(1) = 2 - (2 - d) = d . $$ {#eq:rrcv-plane-degree} A field extension $K/k$ does not change the degree, because it does not change $\chi$ (@prop:sfin-euler). By definition
$$ \chi(\mathcal{E}) = \deg\mathcal{E} + r\chi(\mathcal{O}_C) . $$ {#eq:rrcv-euler}
This is one half of the theorem of Riemann and Roch, and so far it has no content. The content lies in rules that compute the degree without cohomology.

::: figure fig:rrcv-degree {fig=g14-rrcv-degree width=0.9}
A curve with two components that meet in two points. A line bundle on it has a degree on each component, and its degree is the sum. The dots are the zeros of a section, with their multiplicities.
:::

For the first rule let $C_1, \dots, C_s$ be the irreducible components of $C$ with their reduced structures, as in @fig:rrcv-degree, and let $\eta_j$ be the generic point of $C_j$. The local ring $\mathcal{O}_{C, \eta_j}$ has dimension $0$, so all its finitely generated modules have finite length.

::: theorem thm:rrcv-degree (Rules for the degree) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $C$ be a curve over a field $k$, and let $\mathcal{E}$ and $\mathcal{E}'$ be locally free sheaves of the ranks $r$ and $r'$ on $C$.

1. For each coherent sheaf $\mathcal{G}$ on $C$
$$ \chi(\mathcal{G} \otimes \mathcal{E}) = r\chi(\mathcal{G}) + \sum_{j=1}^s \ell(\mathcal{G}_{\eta_j})\deg(\mathcal{E}|_{C_j}) . $$ {#eq:rrcv-twist}
2. We have $\deg\mathcal{E} = \sum_{j=1}^s m_j\deg(\mathcal{E}|_{C_j})$ with the multiplicities $m_j = \ell(\mathcal{O}_{C, \eta_j})$.
3. We have $\deg(\mathcal{E}' \otimes \mathcal{E}) = r\deg\mathcal{E}' + r'\deg\mathcal{E}$. In particular $\deg : \operatorname{Pic} C \to \mathbb{Z}$ is a homomorphism of groups.
4. The degree is additive: an exact sequence $0 \to \mathcal{E}_1 \to \mathcal{E}_2 \to \mathcal{E}_3 \to 0$ of locally free sheaves gives $\deg\mathcal{E}_2 = \deg\mathcal{E}_1 + \deg\mathcal{E}_3$.
5. The support of an effective Cartier divisor $D$ on $C$ is a finite set of closed points, and
$$ \deg\mathcal{O}_C(D) = \dim_k\Gamma(D, \mathcal{O}_D) = \sum_{P \in D} \ell(\mathcal{O}_{D, P})\deg P . $$ {#eq:rrcv-degree-divisor}
:::

::: proof

1. We use dévissage. Let $\mathcal{C}$ be the class of the coherent sheaves $\mathcal{G}$ for which @eq:rrcv-twist holds. Tensoring with $\mathcal{E}$ is exact, and $\chi$ and the length are additive (@prop:sfin-euler, @thm:flen-length-additive). So both sides are additive in short exact sequences, and $\mathcal{C}$ satisfies condition (a) of @lem:sfin-devissage. For condition (b) let $Z$ be an integral closed subscheme of $C$. Either it is a closed point $P$ or it is one of the $C_j$.

   For $Z = P$ take the skyscraper $\kappa(P)$. We have $\kappa(P) \otimes \mathcal{E} \cong \kappa(P)^r$, and all stalks at the $\eta_j$ are $0$. So both sides are $r\deg P$.

   For $Z = C_j$ take $\mathcal{G} = \mathcal{O}_{C_j}$. Its stalk at $\eta_j$ has length $1$, and its stalks at the other generic points are $0$. The left side is $\chi(C_j, \mathcal{E}|_{C_j})$ by part 4 of @prop:sfin-euler. This is the right side by the definition of the degree on $C_j$.

   So $\mathcal{C}$ contains all coherent sheaves.
2. This is part 1 for $\mathcal{G} = \mathcal{O}_C$.
3. In part 1 let $\mathcal{G} = \mathcal{E}'$. The stalk $\mathcal{E}'_{\eta_j}$ has the length $r'm_j$. With part 2 we get $\chi(\mathcal{E}' \otimes \mathcal{E}) = r\chi(\mathcal{E}') + r'\deg\mathcal{E}$. Subtract $rr'\chi(\mathcal{O}_C)$.
4. Both $\chi$ and the rank are additive.
5. Near a point of $D$ let $f = 0$ be the equation of $D$. The minimal primes of a Noetherian ring are associated primes, so $f$ lies in none of them (@thm:pdec-zero-divisors). Hence $D$ contains no $\eta_j$, and it is a finite set of closed points. An invertible sheaf on the finite scheme $D$ is trivial. So the exact sequence of $D$, twisted by $\mathcal{O}_C(D)$, is
$$ 0 \to \mathcal{O}_C \to \mathcal{O}_C(D) \to \mathcal{O}_D \to 0 , $$ {#eq:rrcv-divisor-sequence}
   and it gives $\deg\mathcal{O}_C(D) = \chi(\mathcal{O}_D) = \dim_k\Gamma(D, \mathcal{O}_D)$. A module of length $m$ over $\mathcal{O}_{D, P}$ has the dimension $m\deg P$ over $k$.
:::

Let $C$ be integral and regular. Then the local rings at closed points are discrete valuation rings, a divisor is a finite sum $D = \sum_P n_PP$, and every line bundle is some $\mathcal{O}_C(D)$ (@thm:lbd-factorial, @thm:lbd-cartier-pic). Parts 3 and 5 give $\deg\mathcal{O}_C(D) = \sum_P n_P\deg P$. For $k$ algebraically closed this is the degree of G7. A nonzero rational function $f$ gives $\mathcal{O}_C(\operatorname{div} f) \cong \mathcal{O}_C$, so $\operatorname{div} f$ has degree $0$.

::: corollary cor:rrcv-sections (Sections need degree) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $C$ be an integral curve over a field $k$ and $\mathcal{L}$ an invertible sheaf on $C$ with $H^0(C, \mathcal{L}) \neq 0$. Then $\deg\mathcal{L} \geq 0$. If $\deg\mathcal{L} = 0$, then $\mathcal{L} \cong \mathcal{O}_C$.
:::

::: proof
Let $s \neq 0$ be a section. On an integral scheme it is regular, so $\mathcal{L} \cong \mathcal{O}_C(Z(s))$ by @prop:lbd-zeros. The degree is $\dim_k\Gamma(Z(s), \mathcal{O}_{Z(s)}) \geq 0$. If it is $0$, then $Z(s)$ is empty, and $s$ is a basis of $\mathcal{L}$.
:::

On a reducible curve this is false. Let $C$ consist of two lines in the plane, and let $\mathcal{L}$ have the degrees $1$ and $-5$ on them. A section on the first line that vanishes at the common point extends by $0$. So $\mathcal{L}$ has a nonzero section, and its degree is $-4$.

## Pullback

Let $f : C \to D$ be a finite morphism of curves over $k$ where $D$ is integral, with the generic point $\eta$. The *degree* $\deg f$ of $f$ is the dimension of $(f_\ast\mathcal{O}_C)_\eta$ over the function field $K(D)$. If $C$ is integral, it is the degree $[K(C) : K(D)]$ of the field extension.

::: proposition prop:rrcv-pullback (Degree of a pullback) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $f : C \to D$ be a finite morphism of curves over a field $k$, and let $D$ be integral. For each locally free sheaf $\mathcal{E}$ on $D$ we have $\deg f^\ast\mathcal{E} = \deg f \cdot \deg\mathcal{E}$.
:::

::: proof
Let $\mathcal{G} = f_\ast\mathcal{O}_C$ and let $r$ be the rank of $\mathcal{E}$. The projection formula (@prop:cech-projection) gives $f_\ast f^\ast\mathcal{E} \cong \mathcal{G} \otimes \mathcal{E}$. A finite morphism keeps the Euler characteristic. So @eq:rrcv-twist on $D$ gives
$$ \chi(C, f^\ast\mathcal{E}) = \chi(D, \mathcal{G} \otimes \mathcal{E}) = r\chi(D, \mathcal{G}) + \ell(\mathcal{G}_\eta)\deg\mathcal{E} = r\chi(C, \mathcal{O}_C) + \deg f \cdot \deg\mathcal{E} . $$
:::

Let $C$ and $D$ be integral and regular, let $Q \in D$ and let $t$ generate the maximal ideal of $\mathcal{O}_{D, Q}$. The *ramification index* $e_P$ of $f$ at a point $P$ over $Q$ is the order of $t$ in $\mathcal{O}_{C, P}$. The pullback of the divisor $Q$ is $\sum_{f(P) = Q} e_PP$. So the proposition for $\mathcal{O}_D(Q)$ says
$$ \sum_{f(P) = Q} e_P\,[\kappa(P) : \kappa(Q)] = \deg f . $$ {#eq:rrcv-fibre}
This extends @thm:cdiv-degree to all fields.

## Ample means positive

::: proposition prop:rrcv-ample (Ample line bundles on a curve) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $C$ be a curve over a field $k$ with the irreducible components $C_1, \dots, C_s$, with their reduced structures. An invertible sheaf $\mathcal{L}$ on $C$ is ample if and only if $\deg(\mathcal{L}|_{C_j}) > 0$ for all $j$.
:::

::: proof
By @cor:sfin-ample-reduced $\mathcal{L}$ is ample if and only if all $\mathcal{L}|_{C_j}$ are. So we may assume that $C$ is integral.

Let $\deg\mathcal{L} > 0$, and let $\mathcal{H}$ be an ample invertible sheaf on $C$. By @thm:rrcv-degree the number $\chi(\mathcal{L}^m \otimes \mathcal{H}^{-1}) = m\deg\mathcal{L} - \deg\mathcal{H} + \chi(\mathcal{O}_C)$ is positive for some $m \geq 1$. So this sheaf has a nonzero section. Let $D$ be its divisor of zeros. Then $\mathcal{L}^m \cong \mathcal{H}(D)$, and we show with @thm:sfin-ample that $\mathcal{H}(D)$ is ample. Let $\mathcal{F}$ be a coherent sheaf on $C$ and $n \geq 0$. The map $\mathcal{F} \otimes \mathcal{H}^n \to \mathcal{F} \otimes \mathcal{H}^n(nD)$ is an isomorphism outside of $D$. So its kernel and its cokernel have finite support, and since $H^2 = 0$ on a curve, the map
$$ H^1(C, \mathcal{F} \otimes \mathcal{H}^n) \to H^1(C, \mathcal{F} \otimes \mathcal{H}(D)^n) $$ {#eq:rrcv-ample-onto}
is onto. For all large $n$ the left group is $0$, and then the right group is $0$. So $\mathcal{L}^m$ is ample, and $\mathcal{L}$ is ample (@lem:lbd-ample-rules).

Conversely let $\mathcal{L}$ be ample. Some power $\mathcal{L}^m$ with $m \geq 1$ is globally generated. By @cor:rrcv-sections its degree is at least $0$, and if it is $0$, then $\mathcal{L}^m \cong \mathcal{O}_C$. In this case $\mathcal{O}_C$ is ample, so the ideal sheaf $\mathcal{I}_P$ of a point $P$ is globally generated. But $H^0(C, \mathcal{O}_C)$ is a field by @cor:sfin-functions. An element that vanishes at $P$ is $0$, so $H^0(C, \mathcal{I}_P) = 0$ and $\mathcal{I}_P = 0$. This is false. So $\deg\mathcal{L} > 0$.
:::

The criterion uses the reduced structure on the components. Another structure gives the same answer. For if $C'$ is a closed subscheme of $C$ with the space $C_j$ and with no other component, then $\deg(\mathcal{L}|_{C'}) = \ell(\mathcal{O}_{C', \eta_j})\deg(\mathcal{L}|_{C_j})$ by part 2 of @thm:rrcv-degree, and the two degrees have the same sign.

::: check chk:rrcv-degree

1. Let $X$ be the double line $x_0^2 = 0$ in $\mathbb{P}^2_k$ and $L$ the line $x_0 = 0$. Find $\deg\mathcal{O}_X(1)$ and $\deg\mathcal{O}_L(1)$, and check part 2 of the theorem.
2. Let $C$ be integral with $H^0(C, \mathcal{O}_C) = k$, and let $\mathcal{L}$ have degree $0$ and $\mathcal{L} \not\cong \mathcal{O}_C$. Find $h^0(\mathcal{L})$ and $h^1(\mathcal{L})$.
3. Which degrees do the line bundles on the conic $x^2 + y^2 + z^2 = 0$ over $\mathbb{R}$ have? Use that $\chi(\mathcal{O}) = 1$ and that the conic has no real point.
:::
