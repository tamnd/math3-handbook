---
title: Solutions
---

## Check yourself

::: answer chk:vlc-opening
1. The first has the limit $1$. The second is $1 + 1/t$, and it is not in $k[t]_{(t)}$, so it has no limit. The third is $1/(1 + t)$, with the limit $1$.
2. In the plane the first motion has the limit $(0, 0)$, and this point is not in $X$. So there is no limit in $X$. The second has the limit $(0, 1)$, which is in $X$.
3. This is the projective line. The motion $t$ has the limit $0$ in the first piece. In the second piece it is $u = 1/t$, and it has no limit there. For the line with two origins the motion has the coordinate $t$ in both pieces.
4. For all $p$ except $2$ and $3$. Modulo $5$ we have $7/12 = 2/2 = 1$.
:::

::: answer chk:vlc-separated
1. For $\operatorname{Spec} A \to \operatorname{Spec} R$ the diagonal is given by $A \otimes_R A \to A$, $a \otimes a' \mapsto aa'$. This is surjective, so the diagonal is a closed immersion.
2. The closure contains all pairs $(o_i, o_j)$ of origins. There are $9$, and $3$ of them are on the diagonal. So $6$ points are missing.
3. Yes. The image of the diagonal is closed, and this is enough by @prop:vlc-diagonal.
4. The diagonal of the identity is an isomorphism $S \to S \times_S S$. So the identity is separated. The second morphism is not separated, by @ex:vlc-two-gluings.
:::

::: answer chk:vlc-consequences
1. Yes, for $n \ge 1$. By induction it is the intersection of the affine open sets $U_1 \cap \dots \cap U_{n - 1}$ and $U_n$, and @prop:vlc-affine-intersection applies.
2. The ideal of the graph is $(y - x^2)$. The subscheme $E$ of the line has the ideal $(x^2 - x)$. It consists of the points $0$ and $1$.
3. The scheme $\operatorname{Spec}\mathbb{Z}$ is integral with the residue field $\mathbb{Q}$ at the generic point. So this is part 2 of @prop:vlc-agree.
4. It uses that $E$ is closed. In a scheme that is not separated the set where two morphisms agree can be dense and different from $T$, as in @ex:vlc-agree-fails.
:::

::: answer chk:vlc-specialization
1. The pairs $(\mathfrak{p}, \mathfrak{p})$ for all $\mathfrak{p}$, and the pairs $((0), (p))$ for all primes $p$.
2. The image is $\{(0), (3)\}$. The point $(5)$ is a specialization of $(0)$ and not in the image. So it is not stable, and not closed.
3. The image is $\{(0)\}$, and its closure is $\operatorname{Spec}\mathbb{Z}$. Each point is a specialization of $(0)$, as the theorem says.
4. The ring $R$ contains $k[t]_{(t)}$ and dominates it. If $R$ contained another element, it would contain $t^{-m}$ for some $m \ge 1$, since each nonzero element of $k(t)$ is a unit times a power of $t$. But $t$ lies in the maximal ideal of $R$. So $R = k[t]_{(t)}$.
:::

::: answer chk:vlc-valuative-separated
1. Let $X = \operatorname{Spec} B$. A lift is a homomorphism $B \to R$, and its composite with $R \to K$ is given. The map $R \to K$ is injective, so there is at most one.
2. The local ring at $z$ is a local domain with the right fraction field, but it need not be a valuation ring. The hypothesis speaks only of valuation rings. So we need a larger ring that dominates it.
3. A diagram for $U \to S$ with two lifts gives a diagram for $X \to S$ with two lifts. They are different, because $U \to X$ is an open immersion, so it is a monomorphism.
4. In the product $\operatorname{Spec} A \times_k \operatorname{Spec} A$ the diagonal of $X$ consists of the points $(n, n)$. Its closure is the whole diagonal, with the one new point $(\infty, \infty)$.
:::

::: answer chk:vlc-proper
1. The first is finite, so it is proper. The image of the second is $D(2)$, which is not closed. So it is not proper.
2. The line $X$ with two origins is a union of two copies of $\mathbb{A}^1_k$, so it is of finite type over $\mathbb{A}^1_k$. After a base change to $T$ it is a union of two copies $T_1$ and $T_2$ of $T$. A closed set $Z$ has closed parts $Z \cap T_i$, and its image is the union of two closed sets of $T$. The morphism is not separated.
3. If $X = \operatorname{Spec} A$, then $A$ is finite over $k$ by @exr:vlc-proper-affine. So $X$ is finite and discrete. It is connected, so it is one point.
4. We use that $X$ is quasi-compact, for the finite affine cover. The first part uses only that $X$ is universally closed.
:::

::: answer chk:vlc-valuative-proper
1. Take $a = \mathrm{id}$ and $b = \mathrm{id}$. A lift would be a homomorphism $K \to R$ whose composite with $R \to K$ is the identity of $K$. So $R = K$, which is not the case.
2. Choose different elements $a_n \in k$, and take the point $a_n$ in the copy of $\mathbb{A}^1_k$ with the number $n$. The set of these points is closed. Its image is an infinite set of closed points, and it is not closed.
3. The values are $-1$, $0$ and $-2$. So we multiply by $9$ and get $(3 : 18 : 5)$, with the limit $(0 : 0 : 1)$.
4. At the claim $O = R$. For a local domain $R$ an element $e \in O \setminus R$ need not have its inverse in $\mathfrak{m}_R$.
:::

::: answer chk:vlc-curves
1. We have $(t^2 : t^3 : t) = (t : t^2 : 1)$. At $t = 0$ this gives $(0 : 0 : 1)$. With $s = 1/t$ it is $(s : 1 : s^2)$, so $\infty$ goes to $(0 : 1 : 0)$.
2. An element $f$ of the function field is a section on a nonempty open set $U$, so it is a morphism $U \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. It extends by @thm:vlc-extend. The constant morphism with the value $\infty$ does not come from a function. For any other morphism the preimage of $\mathbb{A}^1_k$ is not empty, so it comes from a function.
3. Here $h$ is the identity of $\operatorname{Spec} k[t]_{(t)}$. A morphism $V \to X$ on a neighbourhood $V \supseteq D(g)$ of $0$, with $g(0) \ne 0$, would make every polynomial $q$ with $q(0) \ne 0$ a unit in $k[t]_g$. Only the prime factors of $g$ become units there, and there are infinitely many irreducible polynomials. The ring $k[t]_{(t)}$ is not of finite type over $k$.
4. No. The set $X(\mathbb{Z})$ is empty, and $X(\mathbb{Q})$ has the one point $1/2$. The scheme is $\operatorname{Spec}\mathbb{Z}[1/2]$, and it is not proper over $\mathbb{Z}$.
:::

::: answer chk:vlc-computing
1. At $t = 0$ the least exponent is $1$, and the limit is $(1 : 3 : 0)$. At $t = \infty$ the largest exponent counts. It is $4$, and the limit is $(0 : 0 : 1)$.
2. The values at $2$ are $-1$, $0$ and $-2$, so the reduction is $(0 : 0 : 1)$. At $3$ they are $0$, $-1$ and $0$, so it is $(0 : 1 : 0)$. The common vector is $(6 : 4 : 3)$, with the same reductions.
3. Let $M(t)$ be the diagonal matrix with the entries $t$ and $1$, and $f = (1, t)$. The limit of $f$ is $(1 : 0)$, and $M(0)$ maps $(1, 0)$ to the zero vector. This is not a point. The limit of $M(t)f = (t, t)$ is $(1 : 1)$.
4. Let $\lambda(2, 1 + \sqrt{-5})$ be unimodular with $\lambda \in K^\times$. Then $\lambda I = A$ for the ideal $I = (2, 1 + \sqrt{-5})$, so $I = \lambda^{-1}A$ is principal. A generator would have a norm that divides $4$ and $6$, so norm $1$ or $2$. The equation $a^2 + 5b^2 = 2$ has no solution. Norm $1$ would give $I = A$. But $A/I = \mathbb{F}_2$, so $I \ne A$.
:::

## Exercises

::: solution exr:vlc-limits
At $t = 0$ the first point has the limit $(0 : 0 : 1)$. The second is $(t : 1 : t^2)$ after multiplication by $t^2$, so its limit is $(0 : 1 : 0)$. At $t = \infty$ the first is $(1 : 1/t : 1/t^2)$ with the limit $(1 : 0 : 0)$, and the second has the limit $(0 : 0 : 1)$.
:::

::: solution exr:vlc-reduction
The entries are integers without a common factor. So we reduce them: $(0 : 0 : 1)$ modulo $2$, $(0 : 1 : 0)$ modulo $3$ and $(1 : 0 : 0)$ modulo $5$. For the second part solve the congruences for each entry. The vector $(3, 1, 4)$ is $(1, 1, 0)$ modulo $2$ and $(0, 1, 1)$ modulo $3$.
:::

::: solution exr:vlc-diagonal-line
1. The diagonal is given by $k[x, y] \to k[x]$ with $x, y \mapsto x$. The kernel is $(x - y)$: modulo $x - y$ each polynomial is a polynomial in $x$.
2. By @prop:fpr-points these points are the points of $\operatorname{Spec}(\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}) = \operatorname{Spec}(\mathbb{C} \times \mathbb{C})$. There are two, $(x^2 + 1, y - x)$ and $(x^2 + 1, y + x)$. Only the first contains $x - y$. So a point over the pair $(P, P)$ need not be on the diagonal.
:::

::: solution exr:vlc-closed-immersion
A closed immersion $f$ is affine, so it is separated by @prop:vlc-examples and @prop:vlc-separated-rules. On affine pieces it is $\operatorname{Spec} A/I \to \operatorname{Spec} A$, so it is of finite type. It is closed, because it is a homeomorphism onto a closed set. Every base change is a closed immersion (@prop:fpr-immersions), so it is closed too.

An open immersion $U \to X$ is proper exactly when $U$ is closed in $X$. If it is proper, then the image is closed. If $U$ is open and closed, then $U \to X$ is also a closed immersion.
:::

::: solution exr:vlc-composition
The diagonal of $X$ over $Z$ is the composite
$$ X \xrightarrow{\ \Delta_{X/Y}\ } X \times_Y X \xrightarrow{\ i\ } X \times_Z X . $$
On points with values in $T$ the set $(X \times_Y X)(T)$ consists of the pairs $(a, a')$ in $(X \times_Z X)(T)$ with $f(a) = f(a')$. So $i$ is the base change of $\Delta_{Y/Z} : Y \to Y \times_Z Y$ along $X \times_Z X \to Y \times_Z Y$. It is a closed immersion, because $g$ is separated. The first morphism is a closed immersion, because $f$ is separated. Closed immersions are kept under composition (@prop:fpr-immersions).
:::

::: solution exr:vlc-two-planes
1. The intersection is the plane without the origin. Its functions are $k[x, y]$, as for the plane. If it were affine, then the inclusion into the plane would be an isomorphism, but the origin is missing. In a separated scheme over $k$ the intersection of two affine open sets is affine (@prop:vlc-affine-intersection). So $X$ is not separated.
2. Let $R = k[t]_{(t)}$, and let $a$ be the point $(t, t)$ of $U_1 \cap U_2$ with values in $k(t)$. It has one lift to $U_1$ and one to $U_2$. They map the closed point to different origins.
3. Yes. The scheme $X$ is Noetherian, so each morphism from $X$ is quasi-separated.
:::

::: solution exr:vlc-open-point
Let $\pi$ be a uniformizer. Then $K = R[1/\pi]$ is generated by one element. The fibres have one point and no point, so the morphism is quasi-finite. The image is the generic point, and its closure is $\operatorname{Spec} R$. So the morphism is not closed.

For general $R$ the answer is no. Let $K$ be generated over $R$ by finitely many elements. They have a common denominator $g \in R$, so $K = R_g$. Then every nonzero prime of $R$ contains $g$. So it is enough to find a valuation ring in which the nonzero primes have the intersection $(0)$.

Let $K = k(x_1, x_2, x_3, \dots)$ with infinitely many variables. The exponents of a monomial are a sequence of integers with finitely many nonzero entries. Compare two such sequences at the last place where they differ. For a polynomial $f \ne 0$ let $v(f)$ be the smallest exponent that occurs in $f$, and let $v(f/g) = v(f) - v(g)$. This is a valuation, as in @ex:dede-lex, because the product of the smallest terms of $f$ and $g$ is the smallest term of $fg$. Let $R$ be its valuation ring.

Let $\mathfrak{p}_n$ consist of $0$ and of all $f$ with $v(f) > m\,v(x_n)$ for each integer $m$. This is a prime ideal of $R$, and it contains $x_{n + 1}$, so it is not $0$. Let $f \in R$ with $f \ne 0$, and let all entries of $v(f)$ after the place $n$ be $0$. Then $v(f) \le m\,v(x_n)$ for some $m$, so $f \notin \mathfrak{p}_n$. So the intersection of all $\mathfrak{p}_n$ is $(0)$.
:::

::: solution exr:vlc-proper-affine
The scheme $\operatorname{Spec} A$ is of finite type over $k$, so $A = k[a_1, \dots, a_m]$. Let $a$ be one of the $a_i$. The homomorphism $k[x] \to A$ with $x \mapsto a$ gives $\operatorname{Spec} A \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. By @prop:vlc-image the image is closed in $\mathbb{P}^1_k$. It does not contain $\infty$, so it is a finite set of closed points of $\mathbb{A}^1_k$. Let $g \in k[x]$ be the product of their monic polynomials. Then $g(a)$ lies in every prime of $A$, so $g(a)^N = 0$ for some $N$. So $a$ is integral over $k$. An algebra that is generated by finitely many integral elements is a finite module.
:::

::: solution exr:vlc-image
1. By @eq:vlc-graph $u$ is the composite of a closed immersion and a base change of $X \to S$, so it is quasi-compact. By @thm:vlc-closed-image it is enough that $u(X)$ is stable under specialization. Let $x \in X$ and let $y'$ be a specialization of $u(x)$. By @prop:vlc-valuation there are a valuation ring $R$ of $\kappa(x)$ and $h : \operatorname{Spec} R \to Y$ such that $h \circ j = u \circ i_x$ and $h$ maps the closed point to $y'$. Let $b$ be the composite of $h$ with $Y \to S$. Then $(i_x, b)$ is a diagram for $X \to S$, and it has a lift $c$, since $X \to S$ is proper. The morphisms $u \circ c$ and $h$ agree at the generic point, and $Y$ is separated. So $u \circ c = h$ by @prop:vlc-agree. Then $y'$ is the image under $u$ of a point of $X$.
2. By @prop:vlc-image $u(X)$ with its reduced structure is proper over $k$. It is closed in $Y$, so it is affine. By @exr:vlc-proper-affine it is the spectrum of an algebra of finite dimension, and this has finitely many points.
:::

::: solution exr:vlc-cancel
As in @eq:vlc-graph, $f$ is the composite of the graph $X \to X \times_Z Y$ and the projection $X \times_Z Y \to Y$. The graph is a closed immersion, because $g$ is separated. The projection is a base change of $g \circ f$, so it is proper. So $f$ is proper by @prop:vlc-proper-rules.

For the example let $Y$ be the line with two origins, $g : Y \to \mathbb{A}^1_k$ the morphism $t$, and $f$ the inclusion of one of the two lines. Then $g \circ f$ is the identity. The image of $f$ is open and dense, and it is not $Y$. So it is not closed, and $f$ is not proper.
:::

::: solution exr:vlc-g7
1. Cover $Y$ by affine open sets $V_i = \operatorname{Spec} A_i$. Then $Y \times_k Y$ is covered by the $\operatorname{Spec}(A_i \otimes_k A_j)$. The ring $A_j$ embeds in a finite product of fields $K_l$. So $A_i \otimes_k A_j$ embeds in the product of the rings $A_i \otimes_k K_l$. These are reduced by @prop:fpr-perfect, because $k$ is perfect. The closed points are the pairs of closed points, since $\kappa = k$ at each of them. In G7 the product $Y_0 \times Y_0$ is covered by the affine varieties $(V_i)_0 \times (V_j)_0$, with the coordinate rings $A_i \otimes_k A_j$. So the pieces and their gluing are the same, and $(Y \times_k Y)_0 = Y_0 \times Y_0$ as prevarieties by @thm:schm-varieties. The closed sets of $Y_0 \times Y_0$ are the sets of closed points of closed sets of $Y \times_k Y$ (@lem:schm-closed-points). The same argument holds for $Y \times_k T$, where $T$ is a second reduced scheme of finite type over $k$.

The set $\Delta(Y)$ is locally closed in $Y \times_k Y$ by @prop:vlc-diagonal, and its closed points are the diagonal of $Y_0 \times Y_0$. If $\Delta(Y)$ is closed, then the diagonal of $Y_0$ is closed. Conversely let the diagonal of $Y_0$ be closed. Let $W$ be the closure of $\Delta(Y)$, and let $F$ be the closed set of $Y \times_k Y$ whose closed points are the diagonal of $Y_0$. The closed points of $\Delta(Y)$ are dense in it, so $W \subseteq F$. The set $W \setminus \Delta(Y)$ is closed, because $\Delta(Y)$ is open in its closure. All closed points of $W$ are in $F$, so they are diagonal pairs, and they lie in $\Delta(Y)$. So the closed set $W \setminus \Delta(Y)$ has no closed point, and it is empty.

2. By part 1 $Y_0$ is a variety. We use the definition of a complete variety in @sec:vspc-complete. Let $T_0$ be a variety with the scheme $T$, and let $C_0$ be a closed set of $Y_0 \times T_0$. It consists of the closed points of a closed set $C$ of $Y \times_k T$. The image $D$ of $C$ in $T$ is closed. A closed point of $C$ goes to a closed point of $T$. Let $t$ be a closed point of $D$. The points of $C$ over $t$ form a nonempty closed set of $Y \times_k T$, so it has a closed point. So the image of $C_0$ is the set of closed points of $D$, and it is closed in $T_0$.
:::

::: solution exr:vlc-dvr-not-enough
1. The rings $V_n = k[x^{1/n}]_{(x^{1/n})}$ are discrete valuation rings with the uniformizer $x^{1/n}$. If $n$ divides $m$, then $V_n \subseteq V_m$, and $V_m$ dominates $V_n$. Each $f \in K^\times$ lies in some $k(x^{1/n})$, and $f$ or $f^{-1}$ lies in $V_n$. So $V$ is a valuation ring of $K$. Let $v(f) = \operatorname{ord}(f)/n$, with the order in $V_n$. This does not depend on $n$, and its values are all rational numbers. For $f \in V$ with $f \ne 0$ there is an $N$ with $v(x^N) = N \ge v(f)$. So $f$ divides $x^N$ in $V$, and every nonzero prime of $V$ contains $x$. Also $1/f = (x^N/f)\,x^{-N}$ lies in $V[1/x]$, so $K = V[1/x]$. So $j$ is the open immersion of $D(x)$, and it is of finite type.
2. Let $D$ be a discrete valuation ring with the valuation $w$ and the fraction field $L$. A diagram is a homomorphism $\varphi : K \to L$ with $\varphi(V) \subseteq D$. For each $n$ we have $w(\varphi(x)) = n \cdot w(\varphi(x^{1/n}))$. So the integer $w(\varphi(x))$ is divisible by all $n$, and it is $0$. Then $\varphi(x)$ is a unit of $D$, and $\varphi(K) = \varphi(V[1/x]) \subseteq D$. This is a lift, and it is the only one, because $D \to L$ is injective.
3. The image of $j$ is the generic point, and it is not closed. Or take the diagram with the ring $V$ and two identities: it has no lift. The ring $V$ is not Noetherian, since the ideal of the elements with $v > 0$ is not finitely generated. So the base is not locally Noetherian. All other hypotheses hold.
:::

::: solution exr:vlc-plane
Let $w$ be an extension. On the line $\mathbb{A}^1_k \to \mathbb{A}^2_k$, $s \mapsto (s, 0)$, the morphism is constant with the value $(1 : 0)$ for $s \ne 0$. By @prop:vlc-agree it is constant on the whole line, so $w(0) = (1 : 0)$. On the line $s \mapsto (0, s)$ we get $w(0) = (0 : 1)$. This is a contradiction.

The proof of the theorem fails at "a lift at each missing point". The local ring at the origin has dimension $2$. It is not a valuation ring, since neither $x/y$ nor $y/x$ lies in it.
:::

::: solution exr:vlc-valuations
Let $K = k(t)$. The local ring at the generic point is $K$. At a closed point the local ring is a localization of $k[t]$ or $k[1/t]$ at a nonzero prime, so it is a discrete valuation ring with the fraction field $K$.

Let $V$ be a valuation ring of $K$ with $k \subseteq V$. The generic point gives $a : \operatorname{Spec} K \to \mathbb{P}^1_k$. Since $\mathbb{P}^1_k$ is proper over $k$, there is exactly one lift $c : \operatorname{Spec} V \to \mathbb{P}^1_k$. Let $x$ be the image of the closed point. Then $V$ dominates $O = \mathcal{O}_{\mathbb{P}^1_k, x}$. The ring $O$ is a valuation ring, so $V = O$ by the argument after @eq:vlc-domination. If $\mathcal{O}_{\mathbb{P}^1_k, x} = \mathcal{O}_{\mathbb{P}^1_k, y} = V$, then the canonical morphisms of $x$ and $y$ are two lifts for $V$. They are equal, so $x = y$.
:::

::: solution exr:vlc-curves-isomorphic
Let $K$ be the common function field. The generic point of $C'$ gives a morphism $\operatorname{Spec} K \to C'$ over $k$. The local ring of $C$ at its generic point is $K$. By @lem:vlc-spread the morphism extends to a nonempty open set $U$ of $C$, and by @thm:vlc-extend to a morphism $u : C \to C'$. In the same way we get $u' : C' \to C$. The composite $u' \circ u$ agrees with the identity of $C$ at the generic point, so it is the identity by @prop:vlc-agree. The same holds for $u \circ u'$.
:::

::: solution exr:vlc-quasi-finite
A proper morphism is separated, so @thm:mph-zariski gives $f = g \circ j$ with an open immersion $j : X \to \overline{X}$ and a finite morphism $g$. Since $g$ is separated and $f$ is proper, $j$ is proper by @exr:vlc-cancel. So $j(X)$ is open and closed in $\overline{X}$, and $j$ is a closed immersion (@exr:vlc-closed-immersion). Closed immersions are finite, and a composite of finite morphisms is finite.

For the example take the disjoint union of $\mathbb{A}^1_k \setminus \{0\}$ and $\mathbb{A}^1_k$ with its morphism to $\mathbb{A}^1_k$. The fibres have one or two points. The part $\mathbb{A}^1_k \setminus \{0\}$ is closed, and its image is not closed. So the morphism is not finite.
:::

::: solution exr:vlc-random
Multiply by a common denominator and divide by the greatest common divisor.

```go file=examples/G13/limits/limits.go region=primitive
// Primitive returns integers without a common factor that give the same point of projective space over Q as a.
func Primitive(a []*big.Rat) []*big.Int {
    d, g := big.NewInt(1), new(big.Int)
    for _, x := range a { // d becomes a common denominator
        d.Mul(d, new(big.Int).Div(x.Denom(), new(big.Int).GCD(nil, nil, d, x.Denom())))
    }
    z := make([]*big.Int, len(a))
    for i, x := range a {
        z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Div(d, x.Denom()))
        g.GCD(nil, nil, g, new(big.Int).Abs(z[i]))
    }
    for i := range z {
        z[i].Quo(z[i], g)
    }
    return z
}
```

The reduction of this vector is not $0$ modulo any prime. The test `TestReduceCommonDenominator` makes the $1000$ comparisons and finds no difference. The two vectors differ in general by a factor in $\mathbb{F}_p^\times$. The first is a multiple of the second by a rational number that is a unit in $\mathbb{Z}_{(p)}$. So the test compares the products $a_ib_j$ and $a_jb_i$ modulo $p$, and it checks that both vectors are not $0$.
:::

::: solution exr:vlc-lean
In Mathlib `IsProper` extends the three classes `IsSeparated`, `UniversallyClosed` and `LocallyOfFiniteType`. The missing condition "quasi-compact" is a consequence of the second one. For the first part the diagonal of a monomorphism is an isomorphism, as in @prop:vlc-examples. For the second part each base change `f'` is a closed immersion, so it is a closed map.

```lean
import Mathlib.AlgebraicGeometry.Morphisms.Proper

open AlgebraicGeometry CategoryTheory Limits

theorem isProper_of_isClosedImmersion' {X Y : Scheme} (f : X ⟶ Y) [IsClosedImmersion f] :
    IsProper f := by
  have separated : IsSeparated f :=
    ⟨by
      -- a closed immersion is a monomorphism, so its diagonal is an isomorphism
      have : IsIso (pullback.diagonal f) := inferInstance
      infer_instance⟩
  have closed : UniversallyClosed f :=
    ⟨fun _ _ _ _ f' h ↦
      have : IsClosedImmersion f' := MorphismProperty.of_isPullback h.flip inferInstance
      f'.isClosedEmbedding.isClosedMap⟩
  have finiteType : LocallyOfFiniteType f := inferInstance
  exact { separated, closed, finiteType with }
```
:::
