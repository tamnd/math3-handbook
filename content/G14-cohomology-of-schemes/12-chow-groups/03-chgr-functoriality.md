---
title: Push-forward and pull-back
---

## Push-forward

The map $s \mapsto s^2$ folds a line, and it should carry $[a] + [-a]$ to $2[a^2]$. A subvariety can also cover its image several times.

::: definition def:chgr-push-forward (Push-forward of cycles) {lean="none: Mathlib has a push-forward of cycles as AlgebraicGeometry.AlgebraicCycle.map, with weight functions in place of the dimension"}
Let $f : X \to Y$ be a proper morphism and $V$ a subvariety of $X$ of dimension $k$. The image $f(V)$ is closed. With its reduced structure it is a subvariety of $Y$. If $\dim f(V) = k$, then $K(V)$ is a finite extension of $K(f(V))$, and we put $f_\ast[V] = [K(V) : K(f(V))]\,[f(V)]$. If $\dim f(V) < k$, we put $f_\ast[V] = 0$. The **push-forward of cycles** is the homomorphism $f_\ast : Z_k(X) \to Z_k(Y)$ with these values.
:::

The extension is finite because both fields are finitely generated of transcendence degree $k$ over $K$. For proper $g : Y \to Z$ we have $(gf)_\ast = g_\ast f_\ast$, since degrees of field extensions multiply. For a closed immersion $i : Z \to X$ the map $i_\ast$ reads a cycle on $Z$ as a cycle on $X$.

::: theorem thm:chgr-push-forward (Push-forward and rational equivalence) {lean="none: left to a later pass"}
Let $f : X \to Y$ be a proper morphism.

1. We have $f_\ast\operatorname{Rat}_k(X) \subseteq \operatorname{Rat}_k(Y)$. So $f_\ast$ is defined as a homomorphism $A_k(X) \to A_k(Y)$.
2. Let $X$ and $Y$ be varieties, $f(X) = Y$ and $r \in K(X)^\times$. If $\dim Y = \dim X$, then
$$ f_\ast\operatorname{div}_X(r) = \operatorname{div}_Y(N_{K(X)/K(Y)}(r)) . $$ {#eq:chgr-norm}
If $\dim Y < \dim X$, then $f_\ast\operatorname{div}_X(r) = 0$.
:::

::: proof
Part 1 follows from part 2 for the proper morphisms $W \to f(W)$, where $W \subseteq X$ is a subvariety of dimension $k + 1$. For part 2 let $\dim X = k + 1$.

*Equal dimensions.* Let $V' \subset Y$ be a subvariety of codimension $1$, $A = \mathcal{O}_{Y,V'}$ and $\kappa = K(V')$. The scheme $X' = X \times_Y \operatorname{Spec} A$ consists of the points $x \in X$ that map to the generic point of $Y$ or of $V'$. In the first case $\overline{\{x\}}$ maps onto $Y$, so it has dimension $k + 1$, and $x$ is the generic point of $X$. In the second case $\overline{\{x\}}$ maps onto $V'$ and is not $X$. So it has dimension $k$, and $\kappa(x)$ is finite over $\kappa$. The fibre over $V'$ is of finite type over $\kappa$. All its points are closed, so it is finite. Hence $X' \to \operatorname{Spec} A$ is proper with finite fibres, and it is finite by @cor:cohb-finite. So $X' = \operatorname{Spec} B$ with a finite $A$-module $B$. The ring $B$ is a domain with the fraction field $K(X)$, and $A \subseteq B$ because $f$ is dominant. Its maximal ideals correspond to the subvarieties $V$ of codimension $1$ with $f(V) = V'$, with $B_{\mathfrak{m}} = \mathcal{O}_{X,V}$ and $B/\mathfrak{m} = K(V)$. So @eq:chgr-norm-order says that $[V']$ has the same coefficient on both sides of @eq:chgr-norm.

*One dimension less.* Let $\dim Y = k$ and $F = K(Y)$. The generic fibre $C$ of $f$ is a variety over $F$ of dimension $1$, proper over $F$, with the function field $K(X)$. Its closed points $P$ correspond to the subvarieties $V$ of $X$ of dimension $k$ with $f(V) = Y$, and $\mathcal{O}_{C,P} = \mathcal{O}_{X,V}$. So we have to show that $\sum_P\operatorname{ord}_P(r)[\kappa(P) : F] = 0$. If $r$ is algebraic over $F$, all orders are $0$ by @prop:chgr-order. Otherwise $r$ defines a morphism from a nonempty open part of $C$ to $\mathbb{P}^1_F$. Let $C' \subset C \times_F \mathbb{P}^1_F$ be the closure of its graph, with the projections $p : C' \to C$ and $q : C' \to \mathbb{P}^1_F$. Both are proper. The map $p$ is birational and surjective. The map $q$ is surjective too, because $r$ is not algebraic, and $r = q^\ast t$ for the coordinate $t$ of $\mathbb{P}^1_F$. We apply the first case over the field $F$. For $p$ it gives $p_\ast\operatorname{div}_{C'}(r) = \operatorname{div}_C(r)$. For $q$ we have $N(t) = t^d$ with $d = [K(C') : F(t)]$ (@prop:fext-norm-multiplicative), so $q_\ast\operatorname{div}_{C'}(r) = d([0] - [\infty])$. For a $0$-cycle $\sum n_P[P]$ the number $\sum n_P[\kappa(P) : F]$ does not change under $p_\ast$ and $q_\ast$, because degrees of fields multiply. It is $0$ for $d([0] - [\infty])$. So it is $0$ for $\operatorname{div}_{C'}(r)$ and for $\operatorname{div}_C(r)$.

*At least two dimensions less.* No subvariety of dimension $k$ has an image of dimension $k$.
:::

::: example ex:chgr-norm (A double cover)
Let $f : \mathbb{A}^1 \to \mathbb{A}^1$ be the finite map $x = s^2$ over $\mathbb{R}$, and let $r = s(s - 1)^2(s + 1)/(s - 2)$ (@fig:chgr-norm). The conjugate of $s$ over $\mathbb{R}(x)$ is $-s$, so $N(s - a) = (s - a)(-s - a) = a^2 - x$. Hence $N(r) = -x(1 - x)^3/(4 - x)$. On the other side $\operatorname{div}(r) = [0] + 2[1] + [-1] - [2]$, and its push-forward is $[0] + 3[1] - [4]$. This is the divisor of $N(r)$. For $r = s^2 + 1$ the divisor is one point with the residue field $\mathbb{C}$. Its image is $2[-1]$, and $N(r) = (x + 1)^2$.
:::

::: figure fig:chgr-norm {fig=g14-chgr-norm width=0.9}
The curve $x = s^2$ over the $x$-axis, with the orders of $r$ on the curve and the orders of its norm below. Each order below is the sum of the orders above it.
:::

## The degree of a zero-cycle

Let $X$ be proper over $K$ and $p : X \to \operatorname{Spec}K$. We have $A_0(\operatorname{Spec}K) = \mathbb{Z}$. So $p_\ast$ is a homomorphism
$$ \deg : A_0(X) \to \mathbb{Z} , \qquad \deg\Bigl(\sum_P n_P[P]\Bigr) = \sum_P n_P[\kappa(P) : K] . $$ {#eq:chgr-degree}
It is the **degree of a zero-cycle**. A morphism $f : X \to Y$ of proper schemes satisfies $\deg f_\ast\alpha = \deg\alpha$. On a proper scheme equivalent $0$-cycles have the same degree. This is false on $\mathbb{A}^1$, where $[0] = \operatorname{div}(t)$.

## Families over the projective line

Let $W \subseteq X \times \mathbb{P}^1$ be a subvariety with a dense image in $\mathbb{P}^1$. The fibres $W(0)$ and $W(\infty)$ of $W \to \mathbb{P}^1$ are closed subschemes of $X$ (@fig:chgr-family). If $X$ is not proper, a fibre can be empty, and then its cycle is $0$.

::: figure fig:chgr-family {fig=g14-chgr-family width=0.85}
A curve $W$ in $X \times \mathbb{P}^1$ for $X = \mathbb{P}^1$. It is the graph of a function with two double zeros and two double poles. The vertical axis shows the part of $\mathbb{P}^1$ from $0$ to $\infty$.
:::

::: proposition prop:chgr-families (Rational equivalence by families) {lean="none: left to a later pass"}

1. Let $W \subseteq X \times \mathbb{P}^1$ be a subvariety of dimension $k + 1$ with a dense image in $\mathbb{P}^1$. Each of the fibres $W(0)$ and $W(\infty)$ is empty, or all its irreducible components have dimension $k$. We have $[W(0)] \sim [W(\infty)]$ in $Z_k(X)$.
2. For a $k$-cycle $\alpha$ on $X$ we have $\alpha \sim 0$ if and only if $\alpha = \sum_i([W_i(0)] - [W_i(\infty)])$ for finitely many subvarieties $W_i$ as in part 1.
:::

::: proof

1. Let $t$ be the coordinate of $\mathbb{P}^1$ as a function on $W$. It is not constant. Near $t = 0$ the fibre $W(0)$ is given by the one equation $t = 0$ in the variety $W$. So its components, if there are any, have codimension $1$ (@thm:kpit-principal). At such a component $V$ the coefficient of $[W(0)]$ is $\ell(\mathcal{O}_{W,V}/(t)) = \operatorname{ord}_V(t)$. In the same way $1/t$ gives $[W(\infty)]$. Everywhere else $t$ is a unit. So $\operatorname{div}_W(t)$ is the difference of the two fibres as cycles on $X \times \mathbb{P}^1$. The projection $p : X \times \mathbb{P}^1 \to X$ is proper, and it maps $X \times \{0\}$ and $X \times \{\infty\}$ isomorphically to $X$. Hence $p_\ast\operatorname{div}_W(t) = [W(0)] - [W(\infty)]$, and by @thm:chgr-push-forward this cycle is equivalent to $0$.

2. Let $\alpha = \sum_i\operatorname{div}_{U_i}(r_i)$ with subvarieties $U_i$ of dimension $k + 1$. We leave out the $r_i$ that are algebraic over $K$, because their divisors are $0$. Each other $r_i$ defines a morphism from a nonempty open part of $U_i$ to $\mathbb{P}^1$. Let $W_i \subseteq X \times \mathbb{P}^1$ be the closure of its graph. It is a subvariety of dimension $k + 1$. Its image in $\mathbb{P}^1$ is dense, because $r_i$ is transcendental over $K$. The projection $W_i \to U_i$ is proper and birational, and $t$ on $W_i$ is $r_i$. So part 2 of @thm:chgr-push-forward gives $\operatorname{div}_{U_i}(r_i) = p_\ast\operatorname{div}_{W_i}(t) = [W_i(0)] - [W_i(\infty)]$.
:::

## Flat pull-back

We call $f : X \to Y$ *flat of relative dimension $n$* if $f$ is flat and all irreducible components of all nonempty fibres have dimension $n$. Examples are open immersions with $n = 0$, and the projections $Y \times \mathbb{A}^n \to Y$ and $Y \times \mathbb{P}^n \to Y$. By @cor:flm-equal-dimension a flat morphism between irreducible schemes has a relative dimension.

Let $f$ be of this kind, and let $V \subseteq Y$ be a subvariety of dimension $k$. *Each irreducible component $T$ of $f^{-1}(V)$ has dimension $k + n$ and maps to a dense subset of $V$.* For $f^{-1}(V) \to V$ is flat. By going down (@thm:flt-going-down) the generic point $x$ of $T$ maps to the generic point of $V$. So $x$ is the generic point of a component of the fibre over it, and $\kappa(x)$ has the transcendence degree $n$ over $K(V)$, hence $k + n$ over $K$. So $f^\ast[V] = [f^{-1}(V)]$ defines a homomorphism $f^\ast : Z_k(Y) \to Z_{k+n}(X)$, the **flat pull-back of cycles**. For an open immersion $f^\ast$ restricts a cycle to the open set.

::: lemma lem:chgr-length (Length and components) {lean="none: left to a later pass"}
Let $B$ be a Noetherian local ring of dimension $1$, $M$ a finitely generated $B$-module, and $a \in B$ an element of no minimal prime ideal. Let $M[a] = \{x \in M : ax = 0\}$. Then $M/aM$ and $M[a]$ have finite length, and
$$ \ell(M/aM) - \ell(M[a]) = \sum_{\mathfrak{p}}\ell(M_{\mathfrak{p}})\operatorname{ord}_{B/\mathfrak{p}}(a) , $$ {#eq:chgr-length}
where $\mathfrak{p}$ runs through the minimal prime ideals of $B$.
:::

::: proof
Both modules are finitely generated over $B/aB$. This ring has dimension $0$, so it is Artinian, and the lengths are finite. By the snake lemma for the multiplication by $a$, the left side is additive in short exact sequences. The right side is additive too. The module $M$ has a finite filtration whose quotients have the form $B/\mathfrak{q}$ with prime ideals $\mathfrak{q}$. So let $M = B/\mathfrak{q}$. If $\mathfrak{q}$ is the maximal ideal, then $a$ acts on the field $M$ as $0$ or as a bijection. Both sides are $0$. If $\mathfrak{q}$ is minimal, then $a$ is not $0$ in the domain $B/\mathfrak{q}$, so $M[a] = 0$ and $\ell(M/aM) = \operatorname{ord}_{B/\mathfrak{q}}(a)$. On the right $M_{\mathfrak{p}} = 0$ for $\mathfrak{p} \neq \mathfrak{q}$, and $M_{\mathfrak{q}}$ is a field.
:::

::: theorem thm:chgr-pull-back (Flat pull-back) {lean="none: left to a later pass"}
Let $f : X \to Y$ be flat of relative dimension $n$.

1. Let $Z \subseteq Y$ be a closed subscheme whose components all have dimension $k$. Then $f^\ast[Z] = [f^{-1}(Z)]$. If $g : Y \to S$ is flat of relative dimension $m$, then $gf$ is flat of relative dimension $m + n$ and $(gf)^\ast = f^\ast g^\ast$.
2. Let $W \subseteq Y$ be a subvariety, $r \in K(W)^\times$ and $[f^{-1}(W)] = \sum_i m_i[X_i]$. Let $r_i$ be the image of $r$ in $K(X_i)$. Then
$$ f^\ast\operatorname{div}_W(r) = \sum_i m_i\operatorname{div}_{X_i}(r_i) . $$ {#eq:chgr-pull-div}
So $f^\ast$ is defined as a homomorphism $A_k(Y) \to A_{k+n}(X)$.

3. Let $h : S \to Y$ be a proper morphism and $S' = S \times_Y X$, with the projections $f' : S' \to S$ and $h' : S' \to X$. Then $f'$ is flat of relative dimension $n$, $h'$ is proper, and $f^\ast h_\ast = h'_\ast f'^\ast$ on $Z_k(S)$.
:::

::: proof

1. Let $T$ be a component of $f^{-1}(Z)$ with the generic point $x$. As above $f(x)$ is the generic point of a component $V$ of $Z$. Let $R = \mathcal{O}_{Z,V}$ and $R' = \mathcal{O}_{f^{-1}(Z),T}$, and let $\mathfrak{m}$ be the maximal ideal of $R$. The ring $R'$ is flat over $R$. A composition series of $R$ has $\ell(R)$ quotients $R/\mathfrak{m}$. After the tensor product with $R'$ we get a filtration of $R'$ with $\ell(R)$ quotients $R'/\mathfrak{m}R'$. So
$$ \ell(R') = \ell(R)\,\ell(R'/\mathfrak{m}R') . $$ {#eq:chgr-flat-length}
Here $R'/\mathfrak{m}R'$ is the local ring of $f^{-1}(V)$ at $x$. So $\ell(R')$ is the coefficient of $[T]$ in $f^\ast[Z]$. The fibre of $gf$ over $s$ is flat of relative dimension $n$ over the fibre $Y_s$. So its components have dimension $m + n$, by the argument above over the field $\kappa(s)$. Finally $f^\ast g^\ast[V] = f^\ast[g^{-1}(V)] = [f^{-1}(g^{-1}(V))]$.

2. We may replace $Y$ by $W$ and $X$ by $f^{-1}(W)$. Let $\dim W = k + 1$, let $T \subset X$ be a subvariety of dimension $k + n$, and let $V$ be the closure of $f(T)$. We compare the coefficients of $[T]$. If $V = W$, then $r$ is a unit in $\mathcal{O}_{W,V} = K(W)$, and so is its image in the local ring of each $X_i \supset T$. Both coefficients are $0$, because each component of the preimage of a $V' \neq W$ maps into $V'$. If $V \neq W$, then $T \subseteq f^{-1}(V)$ gives $k + n \leq \dim V + n$. So $\dim V = k$, and $T$ is a component of $f^{-1}(V)$. It is a component of no other $f^{-1}(V')$ with $\dim V' = k$.

Let $A = \mathcal{O}_{W,V}$ and $B = \mathcal{O}_{X,T}$, with $B$ flat over $A$. All $X_i$ have dimension $k + 1 + n$, so $\dim B = 1$. Both sides are additive in $r$, so let $r = a \in A$. As in @eq:chgr-flat-length a filtration of $A/aA$ gives $\ell(B/aB) = \operatorname{ord}_V(a)\,\ell(B/\mathfrak{m}_AB)$. This is the coefficient of $[T]$ on the left. Since $B$ is flat, $a$ is not a zero divisor on $B$. So $a$ lies in no minimal prime, and @lem:chgr-length for $M = B$ gives $\ell(B/aB) = \sum_i m_i\operatorname{ord}_T(r_i)$, the coefficient on the right.

3. Base change keeps flat and proper morphisms. The fibre of $f'$ over $s \in S$ is the base change of the fibre $X_{h(s)}$ from $\kappa = \kappa(h(s))$ to $\kappa' = \kappa(s)$. We show that its components have dimension $n$. Let $T$ be a component of $X_{h(s)}$ with its reduced structure, and $t_1, \dots, t_n$ a transcendence basis of its function field $M$ over $\kappa$. By going down each component of $T_{\kappa'}$ has its generic point over that of $T$, so it is given by a minimal prime of $M \otimes_\kappa\kappa'$. This ring is flat and integral over the domain $\kappa(t_1, \dots, t_n) \otimes_\kappa\kappa'$, whose fraction field has transcendence degree $n$ over $\kappa'$. A minimal prime lies over $0$, so its residue field has the same transcendence degree.

For the formula let $\alpha = [V]$. We may replace $S$ by $V$, $Y$ by $h(V)$ and $X$ by $f^{-1}(h(V))$. So $S$ and $Y$ are varieties, and $h$ is surjective. If $\dim Y < \dim S$, then $h_\ast[S] = 0$. Each component of $S'$ has dimension $\dim S + n$, and its image in $X$ has at most the dimension $\dim Y + n$. So $h'_\ast[S'] = 0$. Now let $\dim Y = \dim S$ and $d = [K(S) : K(Y)]$. Let $T$ be a component of $X$ with the generic point $x$, and $B = \mathcal{O}_{X,T}$, an Artinian local $K(Y)$-algebra. As in the proof of @thm:chgr-push-forward the generic fibre of $h$ is one point, $\operatorname{Spec}K(S)$. So $S' \times_X \operatorname{Spec}B = \operatorname{Spec}C$ with $C = K(S) \otimes_{K(Y)} B$. This is a free $B$-module of rank $d$, and it is the product of its local rings $C_j$. They are the local rings of $S'$ at the generic points of the components that map onto $T$. Let $\kappa_j$ be their residue fields. The coefficient of $[T]$ in $h'_\ast[S']$ is $\sum_j\ell(C_j)[\kappa_j : \kappa(x)] = \ell_B(C) = d\,\ell(B)$. This is the coefficient of $[T]$ in $f^\ast h_\ast[S] = d\,[X]$.
:::

::: check chk:chgr-functoriality

1. Let $f : \mathbb{P}^1 \to \mathbb{P}^1$ be the map $x = s^2$ and $a \neq 0$, $\operatorname{char}K \neq 2$. Compute $f^\ast[a^2]$, $f^\ast[0]$ and $f_\ast f^\ast[0]$.
2. Let $p : \mathbb{P}^1 \times \mathbb{P}^1 \to \mathbb{P}^1$ be the first projection. Compute $p_\ast$ of the diagonal, of a fibre of $p$ and of a fibre of the other projection.
3. Let $W \subset \mathbb{A}^1 \times \mathbb{P}^1$ be the graph of $r = x$, and $X = \mathbb{A}^1$. Which relation in $A_0(\mathbb{A}^1)$ does it give, and which one in $A_0(\mathbb{P}^1)$?
:::
