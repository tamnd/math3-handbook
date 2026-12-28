---
title: Cycles
---

## Sums of subvarieties

Let $V$ be a subvariety of $X$ of dimension $k$. Then $k$ is the transcendence degree of $K(V)$ over $K$, and $\dim\mathcal{O}_{W,V} = \dim W - \dim V$ for each subvariety $W \supseteq V$ (@prop:mph-dimension).

::: definition def:chgr-cycle (Cycle) {lean="none: Mathlib has cycles as AlgebraicGeometry.AlgebraicCycle, without the grading by dimension and without the cycle of a sheaf"}
An **algebraic cycle** of dimension $k$ on $X$, or a *$k$-cycle*, is a finite formal sum $\sum_i n_i[V_i]$ with integers $n_i$ and subvarieties $V_i$ of dimension $k$. The $k$-cycles form the free abelian group $Z_k(X)$ on the subvarieties of dimension $k$. A cycle is *effective* if all $n_i \geq 0$.

Let $\mathcal{F}$ be a coherent sheaf on $X$ with $\dim\operatorname{Supp}\mathcal{F} \leq k$. We put $[\mathcal{F}]_k = \sum_V \ell(\mathcal{F}_V)\,[V]$, where $V$ runs through the subvarieties of dimension $k$, and $\ell(\mathcal{F}_V)$ is the length of the stalk at the generic point of $V$ over $\mathcal{O}_{X,V}$. Let $Z$ be a closed subscheme of $X$ whose irreducible components all have dimension $k$. The **fundamental cycle of a scheme** $Z$ is $[Z] = [\mathcal{O}_Z]_k$. For $Z = \emptyset$ it is $0$.
:::

The sum is finite. If $\mathcal{F}_V \neq 0$, then $V \subseteq \operatorname{Supp}\mathcal{F}$, and for reasons of dimension $V$ is an irreducible component of the support. So $\mathcal{F}_V$ is a finitely generated module whose support is the closed point, and its length is finite. Length is additive (@thm:flen-length-additive). Hence $[\mathcal{F}]_k = [\mathcal{F}']_k + [\mathcal{F}'']_k$ for each exact sequence $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ of coherent sheaves with supports of dimension at most $k$.

::: example ex:chgr-cycles (Lines with multiplicity)
In $\mathbb{A}^2_K$ let $L_y$ be the line $y = 0$.

1. The scheme $y^2 = 0$ has one component. Its local ring there is $K(x)[y]/(y^2)$, of length $2$. So its cycle is $2[L_y]$.
2. The ideal $(xy, y^2)$ defines the line $L_y$ with an embedded point at the origin. At the generic point of $L_y$ the function $x$ is a unit, so the ideal is $(y)$ there. The cycle $[L_y]$ does not see the embedded point.
:::

## The order of a function

Let $V$ be a subvariety of codimension $1$ in a variety $W$. The local ring $A = \mathcal{O}_{W,V}$ is a Noetherian local domain of dimension $1$, with the fraction field $K(W)$. If $W$ is normal, $A$ is a discrete valuation ring. In general we count with lengths. We do it in vector spaces, because the push-forward needs this.

Let $A$ be a Noetherian local domain of dimension $1$ with the fraction field $L$ and the residue field $\kappa$. Let $E$ be an $L$-vector space of finite dimension $n \geq 1$. A *lattice* in $E$ is a finitely generated $A$-submodule of $E$ that spans $E$ over $L$.

::: lemma lem:chgr-lattice (Lattices and determinants) {lean="none: Mathlib has Ring.ord and Ring.ordFrac for elements, and no index of two lattices over a ring of this kind"}

1. Let $M$ and $N$ be lattices in $E$. There is a lattice $P \subseteq M \cap N$. The lengths of $M/P$ and $N/P$ are finite, and the integer $d(M, N) = \ell(M/P) - \ell(N/P)$ does not depend on $P$. We have $d(M, N) + d(N, Q) = d(M, Q)$ for a third lattice $Q$.
2. For $\varphi \in \operatorname{GL}(E)$ the integer $\delta(\varphi) = d(M, \varphi M)$ does not depend on $M$, and $\delta : \operatorname{GL}(E) \to \mathbb{Z}$ is a homomorphism.
3. There is exactly one homomorphism $\operatorname{ord}_A : L^\times \to \mathbb{Z}$ with $\operatorname{ord}_A(a) = \ell(A/aA)$ for all nonzero $a \in A$. We have $\delta(\varphi) = \operatorname{ord}_A(\det\varphi)$.
4. Let $B \supseteq A$ be a domain that is a finitely generated $A$-module, with the fraction field $L'$. Then $L'/L$ is a finite extension, and $B$ has finitely many maximal ideals $\mathfrak{m}$. Each $B_{\mathfrak{m}}$ has dimension $1$, and for $r \in L'^\times$
$$ \operatorname{ord}_A(N_{L'/L}(r)) = \sum_{\mathfrak{m}}\,[B/\mathfrak{m} : \kappa]\,\operatorname{ord}_{B_{\mathfrak{m}}}(r) . $$ {#eq:chgr-norm-order}
:::

::: proof

1. Let $P \subseteq M$ be two lattices. Each generator of $M$ is a combination of elements of $P$ with coefficients in $L$. So $aM \subseteq P$ for a common denominator $a \neq 0$ in $A$. The module $M/aM$ is finitely generated over $A/aA$. This ring is Noetherian of dimension $0$, so it is Artinian, and $M/aM$ has finite length. Hence $\ell(M/P)$ is finite. For lattices $M$ and $N$ we also find $a \neq 0$ with $aM \subseteq N$, and $P = aM$ lies in $M \cap N$. If we replace $P$ by a smaller lattice $P'$, then both lengths grow by $\ell(P/P')$. Two lattices in $M \cap N$ contain a common one, so $d(M, N)$ does not depend on $P$. For the last claim use a lattice $P$ in $M \cap N \cap Q$.

2. A bijective map keeps lengths, so $d(\varphi N, \varphi M) = d(N, M) = -d(M, N)$. Hence $d(M, \varphi M) = d(M, N) + d(N, \varphi N) + d(\varphi N, \varphi M) = d(N, \varphi N)$. Moreover $d(M, \varphi\psi M) = d(M, \varphi M) + d(\varphi M, \varphi\psi M) = \delta(\varphi) + \delta(\psi)$.

3. For $E = L$ let $\operatorname{ord}_A(r)$ be $\delta$ of the multiplication by $r$. With $M = A$ we get $\operatorname{ord}_A(a) = \ell(A/aA)$ for $a \in A$. Each $r \in L^\times$ is a quotient of two elements of $A$, so there is no other homomorphism with these values. Now let $e_1, \dots, e_n$ be a basis of $E$. The group $\operatorname{GL}(E)$ is generated by the maps of two kinds, and we compare both sides on them. The map $\varphi$ with $e_1 \mapsto re_1$ and $e_j \mapsto e_j$ for $j \geq 2$ has the determinant $r$. For $M = \bigoplus_j Ae_j$ only the first summand changes, so $\delta(\varphi) = \operatorname{ord}_A(r)$. The other kind is $e_j \mapsto e_j + \frac{u}{v}e_i$ with $i \neq j$, $u, v \in A$ and $v \neq 0$, where the other basis vectors are fixed. Its determinant is $1$. The lattice with the basis $ve_j$ and the $e_l$ for $l \neq j$ is mapped onto itself. So $\delta(\varphi) = 0$.

4. The ring $B \otimes_A L$ is a localization of $B$, so it is a domain. It is finite over the field $L$, so it is a field, and it is $L'$. Thus $B$ is a lattice in $E = L'$. The multiplication by $r$ has the determinant $N_{L'/L}(r)$ by @def:fext-norm-trace. By part 3 the left side is $d(B, rB)$. Since $B$ is integral over $A$, its maximal ideals are the primes over $\mathfrak{m}_A$. They correspond to the maximal ideals of the Artinian ring $B/\mathfrak{m}_AB$, so they are finite in number. Two primes of $B$, one inside the other, have different intersections with $A$. So $0$ and $\mathfrak{m}$ are the only primes of $B$ in $\mathfrak{m}$, and $\dim B_{\mathfrak{m}} = 1$. Both sides are homomorphisms in $r$, so let $r = b \in B$. Then $d(B, bB) = \ell_A(B/bB)$. The ring $B/bB$ is Artinian, hence the product of the rings $B_{\mathfrak{m}}/bB_{\mathfrak{m}}$ (@thm:nart-structure). A composition series of $B_{\mathfrak{m}}/bB_{\mathfrak{m}}$ over $B_{\mathfrak{m}}$ has $\operatorname{ord}_{B_{\mathfrak{m}}}(b)$ quotients $B/\mathfrak{m}$. Each of them has the length $[B/\mathfrak{m} : \kappa]$ over $A$.
:::

::: proposition prop:chgr-order (Order along a subvariety) {lean="none: Mathlib has the order at a point of codimension 1 of a scheme as AlgebraicGeometry.Scheme.ord, without the comparison with the normalization"}
Let $W$ be a variety, and for a subvariety $V$ of codimension $1$ put $\operatorname{ord}_V = \operatorname{ord}_{\mathcal{O}_{W,V}} : K(W)^\times \to \mathbb{Z}$. Let $r \in K(W)^\times$.

1. $\operatorname{ord}_V(rr') = \operatorname{ord}_V(r) + \operatorname{ord}_V(r')$. For $r \in \mathcal{O}_{W,V}$ we have $\operatorname{ord}_V(r) = \ell(\mathcal{O}_{W,V}/r\mathcal{O}_{W,V}) \geq 0$, and it is $0$ exactly for the units.
2. Only finitely many $V$ have $\operatorname{ord}_V(r) \neq 0$.
3. Let $\nu : \widetilde{W} \to W$ be the normalization. Then
$$ \operatorname{ord}_V(r) = \sum_{\widetilde{V}}\,[K(\widetilde{V}) : K(V)]\,v_{\widetilde{V}}(r) , $$ {#eq:chgr-normal-order}
where $\widetilde{V}$ runs through the finitely many subvarieties of $\widetilde{W}$ with $\nu(\widetilde{V}) = V$ of codimension $1$, and $v_{\widetilde{V}}$ is the valuation of the discrete valuation ring $\mathcal{O}_{\widetilde{W},\widetilde{V}}$. In particular $\operatorname{ord}_V = v_V$ if $W$ is normal.

4. If $r$ is algebraic over $K$, then $\operatorname{ord}_V(r) = 0$ for all $V$.
:::

::: proof
Part 1 is part 3 of the lemma. For part 2 take a nonempty affine open set $U = \operatorname{Spec} R$ in $W$ and write $r = a/b$ with $a, b \in R$. If $V$ meets $U$ and is not in the closed set $ab = 0$, then $a$ and $b$ are units in $\mathcal{O}_{W,V}$. So a $V$ with $\operatorname{ord}_V(r) \neq 0$ is an irreducible component of $W \setminus U$ or of the closure of $V(ab) \subset U$.

3. The normalization is finite (@thm:mph-normalization). Over $A = \mathcal{O}_{W,V}$ it is given by a ring $B$, finite over $A$, with the fraction field $K(W)$. The localizations $B_{\mathfrak{m}}$ are the rings $\mathcal{O}_{\widetilde{W},\widetilde{V}}$. They are normal Noetherian local domains of dimension $1$, so they are discrete valuation rings (@thm:dede-dvr). In such a ring with the uniformizer $\pi$ the length of $B_{\mathfrak{m}}/(\pi^n)$ is $n$. Now use @eq:chgr-norm-order with $L' = L$.

4. The ring $K[r]$ is a field. So $r$ is a unit in $B = A[r]$, and $B$ is finite over $A$. All summands on the right of @eq:chgr-norm-order are $0$.
:::

::: example ex:chgr-node-cusp (A node and a cusp)
Let $r = y/x$. We compute the order at the origin $o$ in two ways.

*Node.* Let $W$ be the curve $y^2 = x^2 + x^3$ and $A = \mathcal{O}_{W,o}$. The ring $A/xA = K[x, y]/(x, y^2)$ has length $2$. The ring $A/yA$ is the local ring of $K[x, y]/(y, x^2(1 + x))$ at $o$, where $1 + x$ is a unit. Its length is $2$ too. So $\operatorname{ord}_o(y/x) = 0$. On the normalization we have the coordinate $t = y/x$, with $x = t^2 - 1$ and $y = t(t^2 - 1)$. Over $o$ lie the points $t = 1$ and $t = -1$, one point in characteristic $2$. The function $t$ is a unit there, and the order is $0$ again. But $y/x$ is not in $A$: if $\operatorname{char}K \neq 2$, it has two different values over $o$.

*Cusp.* Let $W$ be the curve $y^2 = x^3$. Here $\ell(A/xA) = 2$ and $\ell(A/yA) = \ell(K[x, y]/(y, x^3)) = 3$, so $\operatorname{ord}_o(y/x) = 1$. The normalization has the coordinate $t = y/x$ with $x = t^2$ and $y = t^3$. One rational point lies over $o$, and $t$ has the order $1$ there.
:::

The package `examples/G14/chow` does the same with polynomials over $\mathbb{Q}$. Its function `Intersection` returns the length of the local ring of the scheme $f = g = 0$ at the origin. The order of $g/h$ on the curve $f = 0$ is a difference of two such lengths.

```go file=examples/G14/chow/chow.go region=order
// Order returns the order of the function g/h at the origin of the integral curve f = 0.
func Order(f, g, h Poly) (int, error) {
    a, err := Intersection(f, g)
    if err != nil {
        return 0, err
    }
    b, err := Intersection(f, h)
    return a - b, err
}
```

For $g = y$ and $h = x$ it returns $2 - 2 = 0$ at the node and $3 - 2 = 1$ at the cusp.

So on a singular variety a function of order $0$ need not be a unit. The order forgets how the branches are glued.

## Rational equivalence

::: definition def:chgr-rational-equivalence (Rational equivalence, Chow group) {lean="none: Mathlib has cycles and orders, and we found no rational equivalence of cycles there"}
Let $W$ be a subvariety of $X$ of dimension $k + 1$ and $r \in K(W)^\times$. The *divisor* of $r$ is the $k$-cycle
$$ \operatorname{div}_W(r) = \sum_V\operatorname{ord}_V(r)\,[V] , $$ {#eq:chgr-div}
where $V$ runs through the subvarieties of $W$ of codimension $1$. Let $\operatorname{Rat}_k(X) \subseteq Z_k(X)$ be the subgroup generated by all these cycles, for all $W$ and all $r$. The relation $\alpha - \beta \in \operatorname{Rat}_k(X)$ is **rational equivalence**, and we write $\alpha \sim \beta$. The **Chow group** of $X$ in dimension $k$ is $A_k(X) = Z_k(X)/\operatorname{Rat}_k(X)$. For $k < 0$ it is $0$.
:::

The class of a $k$-cycle $\alpha$ in $A_k(X)$ is written $\alpha$ again, as long as no confusion is possible. Some facts follow at once.

- The schemes $X$ and $X_{\mathrm{red}}$ have the same subvarieties. So they have the same Chow groups.
- If $\dim X = n$, there is no subvariety of dimension $n + 1$. So $A_n(X) = Z_n(X)$ is the free group on the irreducible components of dimension $n$, and $A_k(X) = 0$ for $k > n$.
- Let $X$ be a normal variety of dimension $n$. In dimension $n - 1$ the only possible $W$ is $X$. So $A_{n-1}(X)$ is the [[weil-divisor-class-group|divisor class group]] $\operatorname{Cl}(X)$ of @def:lbd-class-group.

For the conic $C$ of Section 12.1 the zeros of $G$ and the zeros of $H$ differ by $\operatorname{div}_C(G/H)$. So they are one class in $A_0(C)$.

There is another way to see the relation. A nonconstant function $r$ on $W$ is a rational map from $W$ to $\mathbb{P}^1$, and its divisor is the fibre over $0$ minus the fibre over $\infty$. So cycles that move in a family over a projective line are equivalent. @prop:chgr-families makes this exact with the help of the push-forward.

::: check chk:chgr-cycles

1. Find the cycle of the scheme $x^2(x - 1)y = 0$ in $\mathbb{A}^2_K$.
2. Let $W$ be the curve $y^2 = x^5$ and $o$ the origin. Compute $\operatorname{ord}_o(y)$, $\operatorname{ord}_o(x)$ and $\operatorname{ord}_o(y/x^2)$ by lengths, and compare with the parameter $t = y/x^2$.
3. Let $W$ be the curve $x^2 + y^2 = 0$ in $\mathbb{A}^2_{\mathbb{R}}$ and $o$ the origin. Compute $\operatorname{ord}_o(x)$. Which point lies over $o$ in the normalization?
:::
