---
title: Solutions
---

## Check yourself

::: answer chk:cohb-opening

1. Since $H^1(\mathbb{P}^1_k, \mathcal{O}(-1)) = 0$, each such extension splits. The bundle is always $\mathcal{O}(-1) \oplus \mathcal{O}$, and nothing jumps.
2. For $c \neq 0$ the bundle is $\mathcal{O} \oplus \mathcal{O}$, and for $c = 0$ it is $\mathcal{O}(-1) \oplus \mathcal{O}(1)$. In both cases $h^0 = 2$ and $h^1 = 0$. So the bundle changes, although these numbers do not.
3. Only for $P = Q$. A nonzero section for $P \neq Q$ is a function with exactly one simple pole, as before.
:::

::: answer chk:cohb-complex

1. For $m \geq 0$ it is $A^{m+1}$ in degree $0$, for $m \leq -2$ it is $A^{-m-1}$ in degree $1$, and for $m = -1$ it is $0$. All of this follows from @thm:cpsp-cohomology.
2. In the construction the submodules of finitely generated modules, such as kernels, must be finitely generated again. And at the end a finitely generated flat module over a Noetherian ring is projective.
3. The complex is $B \xrightarrow{t} B$. So $H^0 = tB$ and $H^1 = B/tB$. Both have dimension $1$ over $k$.
:::

::: answer chk:cohb-semicontinuity

1. For curves $\chi = h^0 - h^1$ is constant. So $h^1(y_0) - h^1(y) = h^0(y_0) - h^0(y) = 2$.
2. A finitely generated module whose fibres have constant dimension is locally free if the base is reduced (@thm:qcoh-constant-rank). Without this hypothesis $k[t]/(t)$ over $k[t]/(t^2)$ is a counterexample.
3. Here $\chi(y) = -h^1(y)$, and $\chi$ is locally constant. So $h^1$ is locally constant, and @thm:cohb-grauert applies.
:::

::: answer chk:cohb-base-change

1. The map $\varphi^2(y)$ is onto, since its target is $0$. So $R^2f_\ast\mathcal{F}$ commutes with base change, and it is $0$, because its fibres are $0$. It is locally free, hence $\varphi^1(y)$ is onto for all $y$, and $R^1f_\ast\mathcal{F}$ commutes with base change too. Higher degrees need not vanish, and then we know nothing about them.
2. The map $\varphi^0(O)$ is $0 \to k$, and it is not onto. The map $\varphi^1(O)$ is an isomorphism $k \to k$.
3. The map $d^0$ is $(t, t^2) : k[t]^2 \to k[t]$, and $H^0(K^\bullet)$ is free with the basis $(-t, 1)$. For $c \neq 0$ the fibre has the kernel of $(c, c^2)$, which is spanned by $(-c, 1)$. So $\varphi^0(c)$ is an isomorphism. For $c = 0$ the kernel is $k^2$, and the image of $\varphi^0(0)$ is spanned by $(0, 1)$. So $\varphi^0(0)$ is not onto.
:::

::: answer chk:cohb-seesaw

1. By @cor:cohb-projective-bundle-picard, for $T$ nonempty and connected, $\mathcal{L} = p^\ast\mathcal{M} \otimes \mathcal{O}(d)$. The fibres of $\mathcal{L}$ are $\mathcal{O}(d)$. So $T_1 = T$ for $d = 0$ and $T_1 = \varnothing$ otherwise.
2. The proof uses it for the product of two nonzero sections, which is nonzero on an integral scheme. Let $X$ be two lines $L_1, L_2$ that meet in one point, and let $\mathcal{L}$ have the degree $1$ on $L_1$ and $-1$ on $L_2$. A section is $0$ on $L_2$, so on $L_1$ it is a section of $\mathcal{O}(1)$ that vanishes at the common point. So $h^0(\mathcal{L}) = 1$. In the same way $h^0(\mathcal{L}^\vee) = 1$. But $\mathcal{L}$ is not trivial, and the product of the two sections is $0$.
3. If $Y$ is a disjoint union $Y_1 \sqcup Y_2$, then a line bundle on $\mathbb{P}(\mathcal{E})$ can have different degrees $d_1$ and $d_2$ on the fibres over the two parts.
:::

::: answer chk:cohb-deformations

1. $h^1(X, \mathcal{O}_X) = \binom{3}{2} = 3$ by @prop:cpsp-hypersurface. Each line bundle on $X$ has a space of first-order deformations of dimension $3$.
2. The sheaf $\mathcal{N}_{Z/X}$ is $\mathcal{H}om(\mathcal{I}/\mathcal{I}^2, \mathcal{O}_Z)$. At each point it is the dual of $\mathfrak{m}/\mathfrak{m}^2$, a space of dimension $2$. So $h^0 = 2n$: each point moves in two directions.
3. Both are $0$ by @thm:cech-affine, because $\mathcal{T}_X$ is quasi-coherent. This agrees with @lem:cohb-affine-deformation.
:::

::: answer chk:cohb-formal-functions

1. Here $\mathcal{F}$ is the sheaf of a finitely generated module $M$, and $H^0(X_m, \mathcal{F}_m) = M/I^mM$. So both sides are the completion of $M$ by definition.
2. In @lem:cohb-rees, where @thm:sfin-proper gives finitely generated modules over the Rees algebra. Everything else follows from this.
3. The bundles are $\mathcal{O}_E(m)$ with $m \geq 0$ on $\mathbb{P}^2$. They have $H^1 = H^2 = 0$. So $H^i(X_m, \mathcal{O}) = 0$ for all $i > 0$, and $R^ib_\ast\mathcal{O}_X = 0$ for $i > 0$.
:::

::: answer chk:cohb-connectedness

1. Only $X_0$ is connected, and it is geometrically connected, since the two lines and their common point are defined over $k$. This is no contradiction, because $f_\ast\mathcal{O}_X$ has rank $2$ and is not $\mathcal{O}_Y$.
2. It is $f = f \circ \operatorname{id}$ with $Y' = X$. In fact $\operatorname{Spec}_Y f_\ast\mathcal{O}_X = X$, since $f$ is affine.
3. We can take $Y' = \mathbb{A}^1_k$, with the inclusion $j$ and $g = \operatorname{id}$. It is not unique. Another choice is $Y' = \mathbb{A}^1_k \sqcup \operatorname{Spec} k$, with a second component over any $k$-rational point of $\mathbb{A}^1_k$.
:::

## Exercises

::: solution exr:cohb-sum
The sum of the complexes for $\mathcal{O}(a)$ and $\mathcal{O}(b)$ works. So $K^0 = A^r$ with $r = \max(a + 1, 0) + \max(b + 1, 0)$ and $K^1 = A^s$ with $s = \max(-a - 1, 0) + \max(-b - 1, 0)$. The matrix $d^0$ is $0$. By @thm:cpsp-cohomology the cohomology is right after each base change. Let $A \neq 0$. Both terms are nonzero exactly if one of the numbers $a, b$ is $\geq 0$ and the other one is $\leq -2$.
:::

::: solution exr:cohb-constant
The morphism $Y \to \operatorname{Spec} k$ is flat. By @thm:cech-flat-base-change $R^if_\ast\mathcal{F} \cong H^i(X_0, \mathcal{F}_0) \otimes_k \mathcal{O}_Y$. This is a free sheaf of rank $\dim_k H^i(X_0, \mathcal{F}_0)$. The same theorem for $\operatorname{Spec}\kappa(y) \to \operatorname{Spec} k$ gives $h^i(y) = \dim_k H^i(X_0, \mathcal{F}_0)$ for all $y$.
:::

::: solution exr:cohb-plane-normal
Let $C = V_+(F)$ with $F$ of degree $d \geq 1$. The ideal sheaf is $\mathcal{I} = F \cdot \mathcal{O}(-d) \cong \mathcal{O}(-d)$, so $\mathcal{I}/\mathcal{I}^2 = \mathcal{I}|_C \cong \mathcal{O}_C(-d)$ and $\mathcal{N}_{C/\mathbb{P}^2} \cong \mathcal{O}_C(d)$. The sequence $0 \to \mathcal{O} \xrightarrow{F} \mathcal{O}(d) \to \mathcal{O}_C(d) \to 0$ and $H^1(\mathbb{P}^2_k, \mathcal{O}) = 0$ give
$$ h^0(\mathcal{N}_{C/\mathbb{P}^2}) = \binom{d+2}{2} - 1 . $$
The forms of degree $d$ have $\binom{d+2}{2}$ coefficients, and $F$ and $cF$ give the same curve for $c \in k^\times$. So the curves have $\binom{d+2}{2} - 1$ parameters, the same number. For $d = 1, 2, 3$ it is $2, 5, 9$.
:::

::: solution exr:cohb-projective-rigid
The dual of the Euler sequence (@thm:smo-euler) is
$$ 0 \to \mathcal{O} \to \mathcal{O}(1)^{n+1} \to \mathcal{T}_{\mathbb{P}^n} \to 0 . $$
The groups $H^i(\mathcal{O})$ and $H^i(\mathcal{O}(1))$ are $0$ for $i > 0$, by @thm:cpsp-cohomology. So $h^i(\mathcal{T}_{\mathbb{P}^n}) = 0$ for $i > 0$, and $h^0(\mathcal{T}_{\mathbb{P}^n}) = (n + 1)^2 - 1$. By @thm:cohb-kodaira-spencer each first-order deformation of $\mathbb{P}^n$ is trivial. The number $(n + 1)^2 - 1$ is the dimension of the group of the invertible matrices of size $n + 1$ modulo scalars.
:::

::: solution exr:cohb-stein-finite
Let $f$ be the composite and $\pi : \mathbb{P}^r_Z \to Z$. It is proper, as a composite of proper morphisms. Since $\pi_\ast\mathcal{O} = \mathcal{O}_Z$ (@thm:cpsp-projective-bundle), we have $f_\ast\mathcal{O} = g_\ast\mathcal{O}_Z$. The morphism $g$ is affine, so $\operatorname{Spec}_Y g_\ast\mathcal{O}_Z = Z$ (@thm:qcoh-relative-spec). Hence $Y' = Z$, and the factorization is $f = g \circ \pi$.
:::

::: solution exr:cohb-double-covers

1. The functions without poles outside of $\infty$ are $k[t] \oplus k[t]w$. The elements $t^i$ and $t^jw$ have poles of the orders $2i$ and $2j + 5$ at $\infty$. All these numbers are different, so the order of a sum is the largest one that occurs. The basis is $1$ for $m = 0, 1$. It is $1, t$ for $m = 2, 3$. For $m = 4$ it is $1, t, t^2$, and for $m = 5$ it is $1, t, t^2, w$.
2. For $Q = \infty$ this is $m = 2$. Let $Q = (a, b)$ be another point, and let $s$ be a section of $\mathcal{O}_C(Q + \infty)$. The function $t - a$ has the zeros $(a, b)$ and $(a, -b)$, and a double zero at $Q$ if $b = 0$. So $(t - a)s$ has no pole outside of $\infty$ and a pole of order at most $3$ there. By part 1 it is $\alpha + \beta t$. It vanishes at $(a, -b)$: for $b \neq 0$ the function $s$ has no pole there, and for $b = 0$ the pole of $s$ at $Q$ is at most simple. So $\alpha + \beta a = 0$, and $s = \beta$ is constant. The constants are sections. Hence $h^0 = 1$.
3. The sheaf is $\mathcal{O}(\Delta + \{\infty\} \times C)$ on $C \times C$, with the projection to the second factor. It is a line bundle, and the projection is flat. We have $\chi(\mathcal{O}_C) = 1 - 2$ by @ex:cech-double-cover. Each point adds $1$ to $\chi$, so $\chi(\mathcal{O}_C(Q + \infty)) = 1$ for all $Q$, as @thm:cohb-semicontinuity says. So $h^1 = h^0 - 1$ is $1$ for $Q = \infty$ and $0$ for all other closed points.
:::

::: solution exr:cohb-not-flat
Outside of the origin $b$ is an isomorphism. So the fibre is one point with the residue field $\kappa(y)$, and $h^0(y) = 1$, $h^1(y) = 0$ for all $m$. The fibre over the origin is $E \cong \mathbb{P}^1$ with the bundle $\mathcal{O}(m)$, since $E = \operatorname{Proj} \bigoplus_n \mathfrak{m}^n/\mathfrak{m}^{n+1}$ for $\mathfrak{m} = (x, y)$. So at the origin
$$ h^0 = \max(m + 1, 0) , \qquad h^1 = \max(-m - 1, 0) . $$
For $m \geq 0$ the function $h^0$ is upper semicontinuous. For $m < 0$ it is $0$ at the origin and $1$ at all other points. The set $\{h^0 \geq 1\}$ is $\mathbb{A}^2_k \setminus \{0\}$, which is not closed. So $h^0$ is not semicontinuous for $m < 0$. The line bundles are not flat over $\mathbb{A}^2_k$, since $\chi(y)$ is not locally constant for $m \neq 0$. For $m = 0$ the values of $\chi$ agree, but if $\mathcal{O}_X$ were flat, then all $\mathcal{O}(m)$ would be flat.
:::

::: solution exr:cohb-plane-family
*Flatness.* Let $p$ be a point of $X$ over the prime ideal $\mathfrak{q}$ of $A$, let $P$ be the local ring of $\mathbb{P}^2_A$ at $p$, and let $g \in P$ be the local equation of $X$. The ring $P$ is flat over $A_{\mathfrak{q}}$. The coefficients of $F$ generate $A$, so not all of them are $0$ in $\kappa(\mathfrak{q})$. Hence $g$ is not $0$ in the local ring $P/\mathfrak{q}P$ of $\mathbb{P}^2_{\kappa(\mathfrak{q})}$, which is a domain. By @lem:flm-slicing the multiplication by $g$ is injective on $P$, and $P/gP$ is flat over $A_{\mathfrak{q}}$.

*Cohomology.* So there is an exact sequence $0 \to \mathcal{O}(-d) \xrightarrow{F} \mathcal{O} \to \mathcal{O}_X \to 0$ on $\mathbb{P}^2_A$. Since $\mathcal{O}_X$ is flat over $A$, it stays exact after each base change $A \to B$. On $\mathbb{P}^2_B$ we have $H^1(\mathcal{O}) = H^2(\mathcal{O}) = 0$. So the connecting map is an isomorphism
$$ H^1(X_B, \mathcal{O}_{X_B}) \to H^2(\mathbb{P}^2_B, \mathcal{O}(-d)) . $$
The right side is a free $B$-module with the basis $x^{-a}y^{-b}z^{-c}$ for $a, b, c \geq 1$ and $a + b + c = d$. There are $\binom{d-1}{2}$ of these monomials. The connecting maps are compatible with base change, and so is this basis. So $H^1(X, \mathcal{O}_X) \otimes_A B \to H^1(X_B, \mathcal{O}_{X_B})$ is an isomorphism. The classes that belong to these monomials are a basis of $H^1(X, \mathcal{O}_X)$. For $d \leq 2$ the module is $0$.
:::

::: solution exr:cohb-projective-fibres
The question is local on $Y$, so let $\mathcal{E}$ be free. Then $\mathbb{P}(\mathcal{E}) = \mathbb{P}^{r-1}_Y$, and $\mathcal{O}(m)$ is flat over $Y$. Let $y \in Y$ and $m \geq 0$. Then $H^1(\mathbb{P}^{r-1}_{\kappa(y)}, \mathcal{O}(m)) = 0$. By @cor:cohb-vanishing with $i = 0$ the sheaf $\pi_\ast\mathcal{O}(m)$ is locally free, and it commutes with base change. So its fibre at $y$ is the space of the forms of degree $m$ over $\kappa(y)$ in $r$ variables. The map $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$ is an isomorphism on each fibre. By @prop:qcoh-nakayama it is onto. A map of locally free sheaves of the same finite rank that is onto is an isomorphism.
:::

::: solution exr:cohb-curve-line
*Line bundles.* We have $C \times_k \mathbb{P}^1_k = \mathbb{P}(\mathcal{O}_C^2)$ with $\mathcal{O}(1) = q^\ast\mathcal{O}(1)$. The curve $C$ is Noetherian, connected and nonempty. So the first claim is @cor:cohb-projective-bundle-picard. By the Künneth formula (@thm:cech-kunneth)
$$ h^0(p^\ast\mathcal{M} \otimes q^\ast\mathcal{O}(m)) = h^0(C, \mathcal{M}) \cdot \max(m + 1, 0) . $$

*The diagonal.* On $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ with the coordinates $(x_0 : x_1)$ and $(y_0 : y_1)$ the diagonal has the equation $x_0y_1 - x_1y_0 = 0$. This is a section of $p^\ast\mathcal{O}(1) \otimes q^\ast\mathcal{O}(1)$. So $\mathcal{O}(\Delta)$ belongs to $\mathcal{M} = \mathcal{O}(1)$ and $m = 1$.

*The graph.* The graph $\Gamma_\varphi$ is the preimage of the diagonal under $\varphi \times \operatorname{id}$. The pullback of the equation is a local equation of $\Gamma_\varphi$. It is not a zero divisor: near each point it is $1 \cdot y - a$ or $1 - ay$ with a function $a$ on $C$ and a coordinate $y$ of $\mathbb{P}^1$, a nonzero element of a domain. So $\mathcal{O}(\Gamma_\varphi) = (\varphi \times \operatorname{id})^\ast\mathcal{O}(\Delta)$, with $\mathcal{M} = \varphi^\ast\mathcal{O}(1)$ and $m = 1$.
:::

::: solution exr:cohb-conic
*The normal sheaf.* Multiplication by $l$ and $q$ gives a map $\mathcal{O}_C(-1) \oplus \mathcal{O}_C(-2) \to \mathcal{I}/\mathcal{I}^2$ onto. We show that it is injective in the local ring $B$ of $\mathbb{P}^3_k$ at each point of $C$. We write $l$ and $q$ also for the local equations. In $B$ the element $l$ is not a zero divisor, and $q$ is not a zero divisor modulo $l$, because $B/(l)$ is a domain and $q \neq 0$ in it. Suppose that $al + bq \in (l, q)^2$, say $al + bq = \alpha l^2 + \beta lq + \gamma q^2$. Then $(b - \gamma q)q$ is a multiple of $l$. So $b - \gamma q = el$ for some $e$, and $b \in (l, q)$. We put this in and divide by $l$. This gives $a = \alpha l + \beta q - eq \in (l, q)$. So the map is an isomorphism, and the dual is $\mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}_C(1) \oplus \mathcal{O}_C(2)$.

*The dimension.* By @thm:cpsp-intersection $H^0(C, \mathcal{O}_C(m))$ is the part of degree $m$ of $k[x_0, \dots, x_3]/(l, q)$. This is a polynomial ring in three variables modulo a quadratic form. The dimensions are $3$ for $m = 1$ and $6 - 1 = 5$ for $m = 2$. So $h^0 = 8$.

*Parameters.* A plane in $\mathbb{P}^3$ has $3$ parameters, and a conic in a given plane has $5$. The sum is $8$. The summand $H^0(\mathcal{O}_C(1))$ moves the plane, and $H^0(\mathcal{O}_C(2))$ moves the conic in the plane.
:::

::: solution exr:cohb-quartic-surface
Let $P = \mathbb{P}^3_k$. As in @exr:cohb-plane-normal $\mathcal{N}_{X/P} = \mathcal{O}_X(4)$. The sequence $0 \to \mathcal{O}_P \to \mathcal{O}_P(4) \to \mathcal{O}_X(4) \to 0$ gives $h^0 = \binom{7}{3} - 1 = 34$.

*The restriction of $\mathcal{T}_P$.* The dual of the Euler sequence stays exact on $X$, since its terms are locally free:
$$ 0 \to \mathcal{O}_X \to \mathcal{O}_X(1)^4 \to \mathcal{T}_P|_X \to 0 . $$
From $0 \to \mathcal{O}_P(m - 4) \to \mathcal{O}_P(m) \to \mathcal{O}_X(m) \to 0$ we get the following numbers.

| sheaf | $h^0$ | $h^1$ | $h^2$ |
| --- | --- | --- | --- |
| $\mathcal{O}_X$ | $1$ | $0$ | $1$ |
| $\mathcal{O}_X(1)$ | $4$ | $0$ | $0$ |
| $\mathcal{T}_P\vert_X$ | $15$ | $1$ | $0$ |

*The image.* The kernel of $H^0(\mathcal{N}_{X/P}) \to H^1(X, \mathcal{T}_X)$ is the image of $H^0(\mathcal{T}_P|_X)$, of dimension $15 - h^0(\mathcal{T}_X)$. So the image has the dimension $34 - 15 + h^0(\mathcal{T}_X) = 19 + h^0(\mathcal{T}_X)$. The cokernel lies in $H^1(\mathcal{T}_P|_X)$, so its dimension is at most $1$.

*The meaning.* A section of $\mathcal{N}_{X/P}$ is a family over $k[\varepsilon]$ of surfaces in $P$, by @prop:cohb-hilbert-tangent. The map forgets the embedding and keeps the family as a deformation of $X$. The kernel comes from vector fields on $P$, which move $X$ without a change of its isomorphism class: the map $H^0(\mathcal{T}_P) \to H^0(\mathcal{T}_P|_X)$ is injective, since $H^0(\mathcal{T}_P(-4)) = 0$, and both sides have dimension $15$. The cokernel measures the first-order deformations of $X$ that do not come from surfaces in $P$, and they form at most one more direction.
:::

::: solution exr:cohb-torsion
Let $P = (x_P, y_P) \neq O$ and $n \geq 1$. The function $x - x_P$ has the divisor $P + (-P) - 2O$. Let $f$ be a section of $\mathcal{O}_E(nP - nO)$. So $f$ has a pole of order at most $n$ at $P$, a zero of order at least $n$ at $O$, and no other poles. Then $h = f \cdot (x - x_P)^n$ has a pole of order at most $n$ at $O$, no other poles, and a zero of order at least $n$ at $-P$. This also holds for $P = -P$, because $x - x_P$ then has a double zero at $P$. Conversely each such $h$ gives a section $h/(x - x_P)^n$.

The space $H^0(E, \mathcal{O}_E(nO))$ has the basis of the $x^i$ with $2i \leq n$ and the $x^iy$ with $2i + 3 \leq n$. The program expands these functions in a power series at $-P$. The first $n$ coefficients must be $0$. So $h^0$ is the size of the basis minus the rank of a matrix over $\mathbb{F}_p$.

```go file=examples/G14/basechange/cubic.go region=torsion
// Sections returns h^0 of O(nP - nO) for n > 0. For P != O these are the functions in H^0(O(nO)) that vanish to order n
// at -P, and H^0(O(nO)) has the basis x^i with 2i <= n and x^i y with 2i + 3 <= n.
func (e Cubic) Sections(n int, q Point) int {
    if q.Infinity {
        return 1
    }
    x, y := e.expand(n, Point{X: q.X, Y: mod(e.P, -q.Y)})
    var rows [][]int
    power := make([]int, n) // the expansion of x^i
    power[0] = 1
    for i := 0; 2*i <= n; i++ {
        rows = append(rows, power)
        if 2*i+3 <= n {
            rows = append(rows, multiply(e.P, power, y))
        }
        power = multiply(e.P, power, x)
    }
    return len(rows) - cech.Rank(e.P, rows)
}
```

The curve has $8$ points over $\mathbb{F}_7$: the point $O$, the points $(0, 0)$, $(1, 0)$, $(6, 0)$, and four points with $x = 4, 5$. The program finds these numbers of points $P$ with $h^0(\mathcal{O}_E(nP - nO)) = 1$. For all other points $h^0 = 0$.

| $n$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| number of points | $1$ | $4$ | $1$ | $8$ |

The bundle $\mathcal{O}_E(nP - nO)$ has degree $0$. So it has a nonzero section exactly if it is trivial, and this means $nP = O$ in the group. The group $E(\mathbb{F}_7)$ has $8$ elements, four of them with $2P = O$, and all of them have $4P = O$. So it is $\mathbb{Z}/2 \times \mathbb{Z}/4$. The test of the program computes $nP$ by the formulas for the addition and gets the same answer for this curve and three others.
:::

::: solution exr:cohb-complex-flat

1. For $B = \kappa(y)$ the alternating sum $\sum_i (-1)^i\dim H^i(K^\bullet \otimes \kappa(y)) = \sum_i (-1)^i\operatorname{rank} K^i$ does not depend on $y \in \mathbb{A}^1_k$, because all $K^i$ are free over $k[t]$. But $M \otimes \kappa(y)$ has the dimension $1$ for $y = 0$ and $0$ for all other $y$.
2. By hypothesis $H^i(K^\bullet \otimes_A B) = 0$ for $i \neq 0$ and all $B$, and $H^0(K^\bullet) \cong M$. Let $n$ be the largest degree with $K^n \neq 0$. If $n > 0$, then $K^{n-1} \to K^n$ is onto and splits. So we can remove $K^n$ and replace $K^{n-1}$ by the kernel, which is projective and finitely generated. This changes no cohomology, also after each base change. After finitely many steps $K^i = 0$ for $i > 0$. Now $K^\bullet$ is a projective resolution of $M$, with $K^{-j}$ in the place $j$. So
$$ \operatorname{Tor}_j^A(M, B) = H^{-j}(K^\bullet \otimes_A B) = 0 \quad\text{for all } j > 0 $$
and all $A$-algebras $B$. Let $N$ be any $A$-module, and let $B = A \oplus N$ be the ring with $N^2 = 0$. Then $\operatorname{Tor}_1^A(M, N)$ is a direct summand of $\operatorname{Tor}_1^A(M, B) = 0$. By @thm:exto-flat $M$ is flat.
:::

::: solution exr:cohb-node

1. On $\nu^{-1}(p)$ we have $s^2 - 1 = 0$, so the fibre is $\operatorname{Spec} k[s]/(s^2 - 1)$. It consists of the two points $s = 1$ and $s = -1$. Let
$$ e_2(s) = \tfrac{1}{4}(s + 1)^2(2 - s) , \qquad 1 - e_2(s) = \tfrac{1}{4}(s - 1)^2(s + 2) . $$
The product $e_2(1 - e_2)$ is divisible by $(s^2 - 1)^2$, so $e_2$ is an idempotent modulo $(s^2 - 1)^2$. It is $1$ at $s = 1$ and $0$ at $s = -1$.

2. The map $\mathcal{O}_C \to \nu_\ast\mathcal{O}$ is not onto: $s$ is not in $k[s^2 - 1, s(s^2 - 1)]$, because a function in this ring has the same value at $s = 1$ and $s = -1$. The completion of $\mathcal{O}_{C,p}$ is a local ring (@prop:acmp-local), and it has only the idempotents $0$ and $1$. By @cor:cohb-formal-local the limit of the rings of the thickenings is the completion of $(\nu_\ast\mathcal{O})_p$. This larger ring contains the limit of the idempotents.
3. Outside of $(0, 0)$ the morphism is an isomorphism with the inverse $s = y/x$, so the fibre over a point $c$ is $\operatorname{Spec}\kappa(c)$. The fibre over $(0, 0)$ is $\operatorname{Spec} k[s]/(s^2)$. For each extension field $K$ of $k$ the scheme $\operatorname{Spec} K[s]/(s^2)$ is one point. So all fibres are geometrically connected. But $s$ is not in $k[s^2, s^3]$. Hence the converse of @thm:cohb-connected is false.
:::

::: solution exr:cohb-birational
By @thm:cohb-zariski there are an open immersion $j : X \to Y'$ and a finite morphism $g : Y' \to Y$ with $f = g \circ j$. We replace $Y'$ by the scheme-theoretic image of $j$. By @prop:fpr-image this is the reduced structure on the closure of $X$, so it is integral and has the function field $K(X)$, and $X$ is still open in it.

Let $V = \operatorname{Spec} A$ be a nonempty affine open set of $Y$ and $g^{-1}(V) = \operatorname{Spec} B$. The generic point of $Y'$ goes to the generic point of $Y$. So $A \to B$ is injective, $B$ is a domain, and $A \subseteq B \subseteq K(X) = K(Y)$. The ring $B$ is finite over $A$, so its elements are integral over $A$. The ring $A$ is integrally closed in $K(Y)$, because $Y$ is normal. Hence $B = A$. So $g$ is an isomorphism, and $f$ is an open immersion.

If $f$ is finite, then its image is also closed. It is not empty, and $Y$ is irreducible. So the image is $Y$, and $f$ is an isomorphism.
:::

::: solution exr:cohb-reduced-fibres

1. Let $\kappa = \kappa(y)$, let $\overline\kappa$ be an algebraic closure, and $R = H^0(X_y, \mathcal{O})$. By @thm:cech-flat-base-change $R \otimes_\kappa \overline\kappa$ is the ring of functions on $(X_y)_{\overline\kappa}$. It has finite dimension (@cor:sfin-functions). It is reduced, since the scheme is reduced, so it is a product of fields $\overline\kappa$. The scheme is connected and nonempty, so there is exactly one factor. Hence $\dim_\kappa R = 1$.
2. The section $1$ of $f_\ast\mathcal{O}_X$ goes to $1 \neq 0$ in $H^0(X_y, \mathcal{O}_{X_y})$, which has dimension $1$. So $\varphi^0(y)$ is onto. By @thm:cohb-base-change with $i = 0$ the sheaf $f_\ast\mathcal{O}_X$ commutes with base change near $y$. Since $\varphi^{-1}(y)$ is a map to $0$, it is onto. So $f_\ast\mathcal{O}_X$ is locally free near $y$, and its rank is $1$. The map $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ is onto on the fibre at $y$. So it is onto near $y$ (@prop:qcoh-nakayama), and between locally free sheaves of rank $1$ it is an isomorphism. This holds for all $y$. After a base change $Y' \to Y$ the direct image is the pullback of $f_\ast\mathcal{O}_X = \mathcal{O}_Y$, so it is $\mathcal{O}_{Y'}$.
3. @ex:flm-cubic is a flat family over $\mathbb{A}^1_k$. All fibres for $a \neq 0$ are twisted cubics, isomorphic to $\mathbb{P}^1$ over their residue field. The fibre $X_0$ is a plane cubic $C$ with an embedded point. The functions that are $0$ on $C$ are the multiples of one function $z$ at the embedded point, a space of dimension $1$. From $0 \to \kappa(p) \to \mathcal{O}_{X_0} \to \mathcal{O}_C \to 0$ and $h^0(\mathcal{O}_C) = 1$ we get $h^0(\mathcal{O}_{X_0}) = 2$. The fibre $X_0$ is geometrically connected, but it is not reduced.
:::

::: solution exr:cohb-obstructed
Let $S = k[w, x, y, z]$. In degree $m \geq 1$ the space $(S/I)_m$ has the basis $w^{m-j}x^j$ for $0 \leq j \leq m$, $w^{m-j}y^j$ for $1 \leq j \leq m$, and $w^{m-1}z$. Four linear relations generate all relations between the generators $xy, xz, yz, z^2$:
$$ z \cdot xy = y \cdot xz , \quad x \cdot yz = y \cdot xz , \quad z \cdot xz = x \cdot z^2 , \quad z \cdot yz = y \cdot z^2 . $$

1. Let $u$ be the map with these values. It must respect the relations modulo $I$. The values of the left and the right sides are $-wz^2$ and $-wxy$, then $0$ and $-wxy$, then $-wxz$ and $-wxz$, and $0$ and $-wyz$. All of them are $0$ in $S/I$. So $u$ is a homomorphism $I \to S/I$ of degree $0$, and it gives a section of the normal sheaf.
2. We work in the chart $w = 1$. Suppose that there is a flat family over $R = k[t]/(t^3)$ with the ideal $J \subset R[x, y, z]$ that restricts to the given one. Then $J$ contains elements
$$ F_1 = xy - tz + t^2a , \quad F_2 = xz - tx + t^2b , \quad F_3 = yz + t^2c $$
with $a, b, c \in k[x, y, z]$. In fact by @prop:cohb-hilbert-tangent the family over $k[t]/(t^2)$ has the ideal of all $f + tv$ with $f \in I$ and $v \equiv u(f)$ modulo $I$, and we can lift its elements. Now
$$ xF_3 - yF_2 - tF_1 = t^2(xc - yb + z) $$
in $R[x, y, z]$, since $t^3 = 0$. This is an element of $J$. By flatness $t^2v \in J$ implies $v \in I$. So $xc - yb + z = 0$ in $k[x, y, z]/I$. This ring has the basis $1, x, x^2, \dots, y, y^2, \dots, z$. The products $xc$ and $yb$ have no term with $z$, because $x$ and $y$ kill $z$. This is a contradiction.

3. The family of the skew lines in Section 8.8 has the ideal $(xy, xz - twx, yz, z^2 - twz)$. It gives the section with $xz \mapsto -wx$, $z^2 \mapsto -wz$ and $0$ for the other generators. The second family has the generators
$$ xy - twz + t^3w^2 , \quad xz , \quad yz , \quad z^2 - t^2wz . $$
It gives $xy \mapsto -wz$ and $0$ for the others. The sum of the two sections is $u$. For $t \neq 0$ the second scheme consists of the conic $z = 0$, $xy = -t^3w^2$ and the point $(1 : 0 : 0 : t^2)$: the last three equations say that $z = 0$, or that $x = y = 0$ and $z = t^2w$, and the first one holds at this point.

   The second family is flat. As in @ex:flm-lines we use the generators as rules, now $xy \mapsto twz - t^3w^2$, $xz \mapsto 0$, $yz \mapsto 0$, $z^2 \mapsto t^2wz$. The only products with two different reductions are $xyz$, $xz^2$ and $yz^2$. For $xyz$ the first rule gives $twz^2 - t^3w^2z$, and this is $t \cdot t^2w^2z - t^3w^2z = 0$. The other rules give $0$. For $xz^2$ and $yz^2$ all rules give $0$. So the monomials above are a basis of the quotient over $k[t]$ in each degree $m \geq 1$.
4. By the relations a section of $\mathcal{N}_{Z/\mathbb{P}^3}$ is given by the images $a, b, c, d \in H^0(Z, \mathcal{O}_Z(2))$ of $xy, xz, yz, z^2$, with
$$ za = yb , \quad xc = yb , \quad zb = xd , \quad zc = yd \quad\text{in } H^0(Z, \mathcal{O}_Z(3)) . $$
For $m \geq 1$ the map $(S/I)_m \to H^0(Z, \mathcal{O}_Z(m))$ is an isomorphism. It is injective, since no nonzero element of $S/I$ in degree $m \geq 1$ is killed by a power of $w$. Both sides have dimension $2m + 2$: the sheaf $\mathcal{O}_Z(m)$ is an extension of $\mathcal{O}_D(m)$ by $\kappa(p)$, where $D$ is the plane conic $xy = 0$ and $p$ the embedded point, and $h^0(\mathcal{O}_D(m)) = 2m + 1$.

   So $a, b, c, d$ are combinations of $w^2, wx, x^2, wy, y^2, wz$. The product $za$ is a multiple of $w^2z$, $yb$ is a combination of $w^2y, wy^2, y^3$, and $xc$ is one of $w^2x, wx^2, x^3$. So in the first two equations all sides are $0$. Hence $a$ has no term $w^2$, $b$ has no terms $w^2, wy, y^2$, and $c$ has no terms $w^2, wx, x^2$. In the last two equations then $zb = zc = 0$, so $xd = yd = 0$ and $d$ is a multiple of $wz$. These conditions are also sufficient. There remain $5 + 3 + 3 + 1 = 12$ parameters, so $h^0(\mathcal{N}_{Z/\mathbb{P}^3}) = 12$.

   Two lines have $4 + 4 = 8$ parameters. A conic and a point have $8 + 3 = 11$. Both numbers are smaller than $12$. A pair of skew lines has $h^0(\mathcal{N}) = 8$, since each line has $\mathcal{N} = \mathcal{O}(1)^2$. A smooth conic and a point outside of it have $h^0(\mathcal{N}) = 8 + 3 = 11$ by @exr:cohb-conic. Both families meet at $Z$. By parts 2 and 3 the sum of a tangent direction of each family can be obstructed.
:::

::: solution exr:cohb-lean
The first statement holds because a relation over $k[t]$ can be divided by $t$ until one coefficient is not $0$ at $t = 0$. For the second one we choose columns of $M(0)$ that form a basis of the span of its columns. By the first statement the same columns of $M$ are linearly independent over $k[t]$, and so over $k(t)$.

```lean
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.FieldTheory.RatFunc.Basic

open Polynomial

variable {k : Type*} [Field k] {m n : Type*}

theorem linearIndependent_of_eval_zero {ι : Type*} [Fintype ι] (v : ι → m → k[X])
    (h : LinearIndependent k fun i a => (v i a).eval 0) : LinearIndependent k[X] v := by
  rw [Fintype.linearIndependent_iff] at h ⊢
  have key : ∀ N (g : ι → k[X]), ∑ i, g i • v i = 0 → ∀ i, X ^ N ∣ g i := by
    intro N
    induction N with
    | zero => intro g _ i; simp
    | succ N ih =>
      intro g hg
      have h0 : ∀ i, X ∣ g i := by
        intro i
        rw [X_dvd_iff, coeff_zero_eq_eval_zero]
        refine h (fun i => (g i).eval 0) ?_ i
        ext a
        simpa [eval_finsetSum] using congrArg (eval 0) (congrFun hg a)
      choose q hq using h0
      have hq0 : ∑ i, q i • v i = 0 := by
        have : (X : k[X]) • ∑ i, q i • v i = 0 := by
          rw [Finset.smul_sum, ← hg]
          exact Finset.sum_congr rfl fun i _ => by rw [hq i, mul_smul]
        exact (smul_eq_zero.mp this).resolve_left X_ne_zero
      intro i
      rw [hq i, pow_succ']
      exact mul_dvd_mul_left X (ih q hq0 i)
  intro g hg i
  ext d
  exact X_pow_dvd_iff.mp (key (d + 1) g hg i) d (Nat.lt_succ_self d)

theorem rank_eval_zero_le [Fintype m] [Fintype n] (M : Matrix m n k[X]) :
    (M.map (eval 0)).rank ≤ (M.map (algebraMap k[X] (RatFunc k))).rank := by
  classical
  obtain ⟨κ, c, hc, hspan, hind⟩ := exists_linearIndependent' k (M.map (eval 0)).col
  have := Fintype.ofInjective c hc
  have hv := linearIndependent_of_eval_zero (fun i a => M a (c i)) hind
  have hw : LinearIndependent (RatFunc k)
      ((M.map (algebraMap k[X] (RatFunc k))).col ∘ c) := by
    rw [← LinearIndependent.iff_fractionRing k[X] (RatFunc k)]
    refine hv.map' ((Algebra.linearMap k[X] (RatFunc k)).compLeft m) ?_
    rw [LinearMap.ker_eq_bot]
    intro x y hxy
    ext1 a
    exact IsFractionRing.injective k[X] (RatFunc k) (congrFun hxy a)
  rw [Matrix.rank_eq_finrank_span_cols, Matrix.rank_eq_finrank_span_cols, ← hspan,
    finrank_span_eq_card hind, ← finrank_span_eq_card hw]
  exact Submodule.finrank_mono (Submodule.span_mono (Set.range_comp_subset_range c _))
```
:::
