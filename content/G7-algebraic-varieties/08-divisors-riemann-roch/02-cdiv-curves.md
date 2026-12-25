---
title: Smooth projective curves and their fields
---

## Orders on a smooth curve

::: definition def:cdiv-curve (Smooth projective curve)
A **smooth projective curve** is a [[projective-variety|projective variety]] that is irreducible, smooth, and of dimension $1$.
:::

::: lean def:cdiv-curve
:::

In this chapter the word *curve* and the letter $C$ mean a smooth projective curve, unless we say otherwise. The line $\mathbb{P}^1$ is a curve. By @cor:bzt-smooth-irreducible the zero set $V(F) \subseteq \mathbb{P}^2$ of a smooth form $F$ of degree $d \ge 1$ is a curve, and we call it a *smooth plane curve* of degree $d$. We use two facts again and again. A closed subset of $C$ that is not $C$ is finite, by the definition of the dimension. And two nonempty open subsets of $C$ meet, since $C$ is irreducible.

Let $p \in C$. The local ring $\mathcal{O}_{C,p}$ consists of the functions in $k(C)$ that are regular at $p$. Its field of fractions is $k(C)$, and its Krull dimension is $1$. Since $p$ is a smooth point, $\mathcal{O}_{C,p}$ is a [[regular-local-ring|regular local ring]] (@thm:tspc-cotangent). A regular local ring of dimension $1$ is a [[discrete-valuation-ring|discrete valuation ring]] (A7, @prop:rlr-dimension-one). So there is a function $t \in \mathcal{O}_{C,p}$ that generates the maximal ideal $\mathfrak{m}_p$. Each nonzero $f \in k(C)$ is $f = t^n u$ with exactly one integer $n$ and one unit $u$ of $\mathcal{O}_{C,p}$. For $f \in \mathcal{O}_{C,p}$ this is A7, @lem:dede-powers, and in general $f$ is a quotient of two such functions.

::: definition def:cdiv-order (Order at a point)
The **order at a point** $p \in C$ of a nonzero function $f \in k(C)$ is this number $n$, written $\operatorname{ord}_p f$. We put $\operatorname{ord}_p 0 = \infty$. A function $t$ with $\operatorname{ord}_p t = 1$ is a [[uniformizer|uniformizer]] at $p$. If $n > 0$, then $p$ is a *zero* of $f$ of order $n$. If $n < 0$, then $p$ is a *pole* of $f$ of order $-n$.
:::

::: lean def:cdiv-order
:::

The order is a [[discrete-valuation|discrete valuation]], so
$$ \operatorname{ord}_p(fg) = \operatorname{ord}_p f + \operatorname{ord}_p g , \qquad \operatorname{ord}_p(f + g) \ge \min(\operatorname{ord}_p f, \operatorname{ord}_p g) , $$ {#eq:cdiv-order-rules}
with equality on the right if the two orders are different. The functions of order at least $0$ are those that are regular at $p$, and they have a value $f(p) \in k$. The functions of order at least $1$ are those with $f(p) = 0$.

On the line, $t - a$ is a uniformizer at $a$ and $1/t$ is one at $\infty$, so the orders are those of Section 8.1. At a point $p$ of a smooth plane curve, let $L$ and $M$ be linear forms with $L(p) = 0$ and $M(p) \ne 0$. By @thm:pcrv-dvr the function $L/M$ is a uniformizer at $p$ if $L = 0$ is not the tangent line at $p$.

::: example ex:cdiv-cubic-orders (The cubic again)
Let $\operatorname{char} k \ne 2$ and $C : y^2 = x^3 - x$, with the point $O$ at infinity. The tangent line at $O$ is $z = 0$, so $w = x/y$ is a uniformizer there. By @eq:cdiv-cubic-infinity and @eq:cdiv-cubic-orders, $\operatorname{ord}_O x = -2$ and $\operatorname{ord}_O y = -3$. At the point $(0, 0)$ the tangent line is $x = 0$. So $y$ is a uniformizer, and $x = y^2/(x^2 - 1)$ has order $2$. In the same way $x - 1$ and $x + 1$ have order $2$ at $(1, 0)$ and $(-1, 0)$. At a point $(a, b)$ with $b \ne 0$ the tangent line is not vertical, and $x - a$ is a uniformizer.
:::

::: lemma lem:cdiv-finite (Finitely many zeros and poles) {lean="none: Mathlib has no function field of a smooth projective curve with its orders at points, so the finiteness of zeros and poles has no statement there"}
A nonzero function $f \in k(C)$ has only finitely many zeros and poles.
:::

::: proof
The domain of definition of $f$ is a nonempty open set, so its complement is finite. This complement is the set of the poles. The zeros of $f$ are the poles of $1/f$.
:::

## Rational maps are morphisms

The map $(x, y) \mapsto [x : y]$ of the plane has no value at $(0, 0)$, and no choice of a value there gives a morphism. On a smooth curve this cannot happen (@fig:cdiv-extend). Let $C$ be the cubic above and $p = (0, 0)$. For a point $q \ne p$ of the affine curve take the line through $p$ and $q$. This is the rational map $q \mapsto [x : y]$. Both coordinates vanish at $p$. We divide both by $y$, the function of smaller order. Since $x/y = y/(x^2 - 1)$, the map is $[y/(x^2 - 1) : 1]$ near $p$. At $p$ it has the value $[0 : 1]$, which is the tangent line.

::: figure fig:cdiv-extend {fig=g7-cdiv-extend width=0.72}
The real points of $y^2 = x^3 - x$ and some lines through $p = (0, 0)$ and a second point $q$ of the curve. The rational map that sends $q$ to its line has no value at $p$ at first. As $q$ moves to $p$, the lines turn to the tangent line $x = 0$, and this is the value at $p$.
:::

::: proposition prop:cdiv-extend (Rational maps from a smooth curve) {lean="none: Mathlib has no rational maps from curves to projective varieties, so their extension at smooth points has no statement there"}
Let $U$ be an irreducible quasi-projective variety of dimension $1$ whose points are all smooth, and let $Y$ be a projective variety. Every rational map $\varphi : U \dashrightarrow Y$ is a morphism: its domain of definition is $U$.
:::

::: proof
Let $Y \subseteq \mathbb{P}^n$ and $p \in U$. The map is $q \mapsto [f_0(q) : \dots : f_n(q)]$ on a nonempty open set, with functions $f_i \in k(U)$ that are not all $0$. The orders at $p$ of functions in $k(U)$ are defined as on $C$, since only the local ring at $p$ matters. Let $m$ be the smallest of the numbers $\operatorname{ord}_p f_i$, and let $t$ be a uniformizer at $p$. The functions $g_i = t^{-m}f_i$ are regular at $p$, and one of them, say $g_j$, is not $0$ at $p$. Let $V$ be an open neighbourhood of $p$ in which all $g_i$ are regular and $g_j$ has no zero. Then $\psi : q \mapsto [g_0(q) : \dots : g_n(q)]$ is a morphism $V \to \mathbb{P}^n$, and it agrees with $\varphi$ on a dense open subset of $V$. The set $\psi^{-1}(Y)$ is closed in $V$ and contains this dense set. So $\psi$ maps $V$ to $Y$, and $p$ is in the domain of $\varphi$.
:::

Each hypothesis is needed. The plane has dimension $2$. For $\operatorname{char} k \ne 2$ the node $y^2 = x^2 + x^3$ is not smooth, and the map $[x : y]$ has two limits at its double point. If $Y$ is $\mathbb{A}^1$ and not projective, then $1/t$ has no value at $t = 0$. With $Y = \mathbb{P}^1$ it has the value $\infty$. In this way each nonconstant $f \in k(C)$ is a morphism $f : C \to \mathbb{P}^1$, and its poles are the points over $\infty$.

::: corollary cor:cdiv-fields (Curves and fields) {lean="none: Mathlib has no morphisms of smooth projective curves and no function fields of them, so the equivalence with fields has no statement there"}
Let $C$ and $C'$ be smooth projective curves.

1. A morphism $\varphi : C \to C'$ is constant or surjective.
2. The map $\varphi \mapsto \varphi^*$ is a bijection from the surjective morphisms $C \to C'$ to the homomorphisms of $k$-algebras $k(C') \to k(C)$.
3. If $k(C) \cong k(C')$ as $k$-algebras, then $C \cong C'$.
:::

::: proof
1. The image $\varphi(C)$ is closed (@cor:mrat-image). If it is not $C'$, then it is finite. It is also irreducible, so it is one point.
2. By @thm:mrat-function-fields the homomorphisms belong to the dominant rational maps. By @prop:cdiv-extend these are morphisms, and by part 1 a dominant morphism is surjective.
3. Let $\varphi$ and $\psi$ belong to an isomorphism of the fields and to its inverse. Then $\psi \circ \varphi$ and $\varphi \circ \psi$ belong to the identity maps of the fields. By part 2 they are the identity maps of $C$ and $C'$.
:::

So a birational map of smooth projective curves is an isomorphism. For surfaces this is false, and Chapter 9 is about the difference.

## Points are valuation rings

::: proposition prop:cdiv-points (Points and discrete valuation rings) {lean="none: Mathlib has no local rings of a smooth projective curve at its points, so the bijection with discrete valuation rings of k(C) has no statement there"}
The map $p \mapsto \mathcal{O}_{C,p}$ is a bijection from the points of $C$ to the discrete valuation rings $V$ with $k \subseteq V$ and field of fractions $k(C)$.
:::

::: proof
*Injective.* Let $p \ne q$ be points of $C \subseteq \mathbb{P}^n$. There are linear forms $L$ and $M$ with $L(p) = 0$, $L(q) \ne 0$, and $M$ not $0$ at $p$ and $q$. The function $L/M$ lies in $\mathfrak{m}_p$, and it is a unit of $\mathcal{O}_{C,q}$. So the two rings have different maximal ideals.

*Surjective.* Let $V$ be such a ring with the valuation $v$, and let $x_0, \dots, x_n$ be the coordinates of $\mathbb{P}^n$. We may suppose that $x_0$ does not vanish on all of $C$, and put $f_i = x_i/x_0 \in k(C)$. Choose $j$ with $v(f_j)$ as small as possible. Then $f_j \ne 0$, since $f_0 = 1$, and $f_i/f_j \in V$ for all $i$. These functions generate the coordinate ring $A$ of the affine piece $C \cap \{ x_j \ne 0 \}$, so $A \subseteq V$. Let $\mathfrak{n}$ be the maximal ideal of $V$. The prime ideal $\mathfrak{n} \cap A$ is not $0$. Otherwise all nonzero elements of $A$ would be units of $V$, and $V$ would contain the field of fractions $k(C)$ of $A$. A nonzero prime ideal of $A$ belongs to a proper irreducible closed subset of the affine piece, which is a point $p$. The elements of $A$ outside this ideal are units of $V$, so $\mathcal{O}_{C,p} \subseteq V$.

Suppose that $V$ contains an element $f \notin \mathcal{O}_{C,p}$. Then $f = t^{-n}u$ with a uniformizer $t$ at $p$, a unit $u$ and $n \ge 1$. So $t^{-1} = t^{n - 1}u^{-1}f \in V$, and $V$ contains all $t^{m}u'$ with $m \in \mathbb{Z}$ and units $u'$ of $\mathcal{O}_{C,p}$. Then $V = k(C)$, but a discrete valuation ring is not a field. Hence $V = \mathcal{O}_{C,p}$.
:::

For $k(t)$ this says that its discrete valuation rings over $k$ are the rings of the points $a \in k$, and one more, the ring of $\infty$.

## Every field has a curve

Let $M$ be a finitely generated extension field of $k$ of transcendence degree $1$. We look for a curve with this function field. By @thm:vdim-hypersurface-model there is a plane curve, but it may have singular points. The integral closure removes them.

::: theorem thm:cdiv-model (The smooth projective model) {lean="none: Mathlib has no smooth projective model of a function field of transcendence degree 1, which needs the normalization of curves"}
Let $M$ be a finitely generated extension field of $k$ with $\operatorname{trdeg}_k M = 1$. There is a smooth projective curve $C$ with $k(C) \cong M$ as $k$-algebras, and any two such curves are isomorphic. The points of $C$ correspond to the discrete valuation rings $V$ with $k \subseteq V$ and field of fractions $M$.
:::

::: proof
The uniqueness is part 3 of @cor:cdiv-fields, and the last sentence is @prop:cdiv-points. We construct $C$.

*Step 1. Two rings.* The field $k$ is perfect, since it is algebraically closed. By @lem:vdim-separating there is $x \in M$ such that $M$ is a finite separable extension of $k(x)$, and $x$ is transcendental over $k$. Let $B_1$ and $B_2$ be the [[integral-closure|integral closures]] of $k[x]$ and of $k[1/x]$ in $M$. The rings $k[x]$ and $k[1/x]$ are principal ideal domains. By A7, @prop:dede-closure, $B_1$ and $B_2$ are [[dedekind-domain|Dedekind domains]] with field of fractions $M$. They are finitely generated as modules over $k[x]$ and $k[1/x]$, so they are finitely generated $k$-algebras. We invert $x$ in $B_1$ and $1/x$ in $B_2$. Both times we get the integral closure of $k[x, 1/x]$ in $M$ (A7, @prop:intx-normal-local), so
$$ B_1[1/x] = B_2[x] . $$ {#eq:cdiv-two-rings}

*Step 2. The coordinates.* Let $b_1, \dots, b_r$ be elements that generate $B_1$ together with $x$ as a $k$-algebra, and let $c_1, \dots, c_s$ generate $B_2$ together with $1/x$. By @eq:cdiv-two-rings there is $N \ge 1$ with $x^{-N}b_i \in B_2$ and $x^Nc_j \in B_1$ for all $i$ and $j$. Each $b_i$ and each $c_j$ satisfies an equation
$$ b_i^e + a_1(x) \, b_i^{e - 1} + \dots + a_e(x) = 0 , \qquad c_j^e + a_1'(1/x) \, c_j^{e - 1} + \dots + a_e'(1/x) = 0 $$ {#eq:cdiv-integral-equations}
with polynomials $a_l$ and $a_l'$ that depend on $i$ and $j$, like $e$. We enlarge $N$ until it is at least all degrees of these polynomials. Consider the list
$$ 1, \ x, \ x^2, \ \dots, \ x^N, \ b_1, \ \dots, \ b_r, \ x^Nc_1, \ \dots, \ x^Nc_s $$ {#eq:cdiv-model-list}
of elements $f_0, \dots, f_m$ of $M$. Let $J \subseteq k[X_0, \dots, X_m]$ be the ideal generated by the forms $G$ with $G(f_0, \dots, f_m) = 0$. It is the kernel of the homomorphism $X_i \mapsto f_iT$ to the polynomial ring $M[T]$. So $J$ is a homogeneous prime ideal, and $C = V(J) \subseteq \mathbb{P}^m$ is an irreducible projective variety with $I(C) = J$ (@thm:pvar-nullstellensatz). It is not empty, since no power of $X_0$ lies in $J$.

*Step 3. Two affine pieces.* The coordinate ring of the piece $X_i \ne 0$ of $C$ is the ring $k[f_0/f_i, \dots, f_m/f_i] \subseteq M$, if $f_i \ne 0$. For $f_0 = 1$ all $f_j$ lie in $B_1$, and they include $x$ and the $b_i$. So the ring is $B_1$. For $f_N = x^N$ the quotients are $x^{-N}, \dots, x^{-1}, 1$, the $x^{-N}b_i$ and the $c_j$. They lie in $B_2$ and generate it. So the ring is $B_2$. Hence $k(C) = M$ and $\dim C = 1$ (@thm:vdim-trdeg). The local rings of $C$ at the points of the two pieces are localizations of $B_1$ and $B_2$ at maximal ideals. They are discrete valuation rings (A7, @prop:dede-local), so they are regular, and these points are smooth.

*Step 4. No other points.* Suppose that $q \in C$ has $X_0(q) = 0$ and $X_N(q) = 0$. The forms $X_i^N - X_0^{N - i}X_N^i$ for $0 < i < N$ lie in $J$, so $X_i(q) = 0$ for these $i$ too. Let $X$ be the coordinate of $b_i$. In the first equation of @eq:cdiv-integral-equations we have $\deg a_l \le N \le Nl$. So each power of $x$ in $a_l(x)$ is a product of $l$ of the elements $1, x, \dots, x^N$, and $a_l(x) = A_l(1, x, \dots, x^N)$ with a form $A_l$ of degree $l$. The form $X^e + A_1X^{e - 1} + \dots + A_e$ in $X, X_0, \dots, X_N$ lies in $J$. At $q$ all $A_l$ are $0$, so $X(q) = 0$. Now let $X$ be the coordinate of $x^Nc_j$. We multiply the second equation by $x^{Ne}$. Then the coefficients are $x^{Nl}a_l'(1/x)$. This is a polynomial in $x$ of degree at most $Nl$, since $\deg a_l' \le Nl$. So it is again a form of degree $l$ in $1, x, \dots, x^N$, and $X(q) = 0$ as before. All coordinates of $q$ are $0$, which is impossible.

So $C$ is the union of the two pieces, and it is a smooth projective curve.
:::

::: example ex:cdiv-hyperelliptic-model (Two square roots of a polynomial)
Let $\operatorname{char} k \ne 2$, let $h \in k[x]$ have degree $2m + 1$ or $2m + 2$ with $m \ge 0$ and only simple roots, and let $M = k(x, y)$ with $y^2 = h(x)$. The affine curve $y^2 = h(x)$ is smooth: a singular point would have $2y = 0$ and $h'(x) = 0$, so $x$ would be a double root. So $k[x, y]/(y^2 - h)$ is integrally closed (A7, @prop:dede-local), and it is $B_1$. Let $u = 1/x$ and $c = y/x^{m + 1}$. Then
$$ c^2 = u^{2m + 2} \, h(1/u) = \tilde h(u) , $$ {#eq:cdiv-chart-infinity}
and $\tilde h$ is a polynomial with only simple roots, of degree $2m + 2$ or $2m + 1$. So $B_2 = k[u, c]$. We may take $N = m + 1$, and $b_1 = x^Nc_1 = y$. The smooth projective model is the closure of the image of
$$ (x, y) \mapsto [1 : x : x^2 : \dots : x^{m + 1} : y] \in \mathbb{P}^{m + 2} . $$ {#eq:cdiv-hyperelliptic-model}
It has one or two points over $x = \infty$, those with $u = 0$ and $c^2 = \tilde h(0)$. If $\deg h = 2m + 1$, then $\tilde h(0) = 0$. There is one point, which we call $O$, and $c$ is a uniformizer there. The function $u$ has order $2$. So
$$ \operatorname{ord}_O x = -2 , \qquad \operatorname{ord}_O y = \operatorname{ord}_O (c \, u^{-m - 1}) = -(2m + 1) . $$ {#eq:cdiv-hyperelliptic-orders}
:::

Here $N = m + 1$ is enough: the equation $y^2 - h(x) = 0$ has the coefficient $a_2 = -h$ of degree at most $2N$, and step 4 needs only $\deg a_l \le Nl$. For $m \ge 2$ the projective closure of $y^2 = h(x)$ in $\mathbb{P}^2$ is *not* the smooth model. If $\deg h = 2m + 1 \ge 5$, its equation is $y^2z^{2m - 1} = \dots$, and in the piece $y = 1$ every term has degree at least $2$ in $x$ and $z$. So $[0 : 1 : 0]$ is a singular point. The same holds for $\deg h = 2m + 2 \ge 4$. Section 8.8 shows that for $m = 2$ the smooth model is not isomorphic to any smooth plane curve.

::: check chk:cdiv-curves
1. Find $\operatorname{ord}_p(y - x)$ for $p = (0, 0)$, $p = (1, 0)$ and $p = O$ on $y^2 = x^3 - x$, $\operatorname{char} k \ne 2$.
2. Write the function $x/y$ on this curve as a morphism to $\mathbb{P}^1$ near $p = (1, 0)$, and find its value there.
3. In the example, let $h = x^6 + 1$ with $\operatorname{char} k \ne 2, 3$. Which points of the smooth model lie over $x = \infty$?
:::
