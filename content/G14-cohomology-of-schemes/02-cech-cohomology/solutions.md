---
title: Solutions
---

## Check yourself

::: answer chk:cech-opening

1. A power $t^e$ is missing for $m < e < 0$. So nothing is missing for $m \geq -1$. A power belongs to both sets for $0 \leq e \leq m$, so there is none for $m \leq -1$. For $m = -1$ both statements hold: each power belongs to exactly one set.
2. A combination of monomials with no negative exponent of $y$ and no negative exponent of $x$ is a polynomial. So the functions that belong to both are $k[x, y]$, and every function on the punctured plane is a polynomial, as in @prop:aff-punctured.
3. We have $\frac{(x+y)^2}{x^2y} = \frac{1}{y} + \frac{2}{x} + \frac{y}{x^2} = \left(\frac{2}{x} + \frac{y}{x^2}\right) - \left(-\frac{1}{y}\right)$.
:::

::: answer chk:cech-complex

1. The ordered complex has $4, 6, 4, 1$ terms, the numbers of subsets with $p + 1$ elements. The full complex has $4^{p+1}$ terms: $4, 16, 64, 256$.
2. We have $(dc)_{iii} = c_{ii} - c_{ii} + c_{ii} = c_{ii}$, so $c_{ii} = 0$. Then $(dc)_{iji} = c_{ji} - c_{ii} + c_{ij} = c_{ji} + c_{ij}$, so $c_{ij} = -c_{ji}$.
3. It is $0 \to \check{H}^1(\mathfrak{U}, \mathcal{F}) \to H^1(X, \mathcal{F}) \to H^1(U_1, \mathcal{F}) \times H^1(U_2, \mathcal{F})$, and $\check{H}^1(\mathfrak{U}, \mathcal{F})$ is the cokernel of $\mathcal{F}(U_1) \times \mathcal{F}(U_2) \to \mathcal{F}(U_{12})$. This is the part of the Mayer-Vietoris sequence around the first connecting map.
:::

::: answer chk:cech-affine

1. We need $\frac{u}{6} + \frac{v}{10} + \frac{w}{15} = \frac{1}{30}$, so $5u + 3v + 2w = 1$. One solution is $u = 1$, $v = -2$, $w = 1$: $\frac{1}{6} - \frac{1}{5} + \frac{1}{15} = \frac{1}{30}$. This shows that the element $\frac{1}{30}$ is in the image of the last map of the complex, which is onto $\mathbb{Z}[\frac{1}{30}]$.
2. In step 1. The class dies on the sets of some cover by basic open sets, and we need a finite one, since @lem:cech-standard is about finitely many elements.
3. For $n = 1$ the element $f_1$ generates $A$, so it is a unit. The sequence is $0 \to M \to M_{f_1} \to 0$, and it is exact since $M \to M_{f_1}$ is an isomorphism.
:::

::: answer chk:cech-covers

1. No. In a separated scheme all intersections of affine open sets are affine. So three sets would give $H^3(X, \mathcal{F}) = 0$ by @cor:cech-bound.
2. We need $-j < m < 0$ and $j \leq 3$: $x^2y^{-1}$, $x^3y^{-1}$ and $x^3y^{-2}$.
3. The intersection $U_1 \cap U_2$ is the punctured plane, and $H^1$ of it is not $0$. So the hypothesis of @lem:cech-low fails for $i = 2$ and $q = 1$. In fact $\kappa^2 : 0 \to H^2(X, \mathcal{O}_X)$ is not onto.
:::

::: answer chk:cech-criterion

1. Since $15 = 1$ in $\mathbb{F}_7$, we can take $f = 15$. Then $X_f = D(15) = U$. Another choice is $f = 15 \cdot 8 = 120$, and then $X_f = D(30)$ is smaller than $U$.
2. First, for the existence of closed points: a decreasing chain of nonempty closed sets has a nonempty intersection. Second, for the choice of finitely many sets $X_{f_i}$ that cover $X$.
3. The sheaf $\mathcal{I} = \mathcal{O}_X$ is an ideal sheaf, and $H^1(X, \mathcal{O}_X)$ has the basis $t^{-1}, t^{-2}, \dots$ by @ex:cech-doubled.
:::

::: answer chk:cech-direct-image

1. The morphism $f$ is affine, so $R^1f_\ast\mathcal{O} = 0$. The sheaf $f_\ast\mathcal{O}$ belongs to the $k[t]$-module $k[t, t^{-1}]$. This is not finitely generated, so $f_\ast\mathcal{O}$ is not coherent.
2. We need $5 \leq 2g + 2$, so $g \geq 2$. For $g = 2$ we get $h^1(C, \mathcal{O}_C) = 2$.
3. By the projection formula $f_\ast f^\ast\mathcal{O}(1) \cong \mathcal{O}(1) \oplus \mathcal{O}(-g)$. For $g = 1$ this gives $h^0 = 2$ and $h^1 = 0$. For $g = 2$ it gives $h^0 = 2$ and $h^1 = 1$.
:::

::: answer chk:cech-flat-base-change

1. Since $\mathbb{Q}$ is flat over $\mathbb{Z}$, $H^i(X_{\mathbb{Q}}, \mathcal{F}_{\mathbb{Q}}) = \mathbb{Q} \otimes H^i(X, \mathcal{F})$. The class $\alpha$ goes to $1 \otimes \alpha = \frac{1}{6} \otimes 6\alpha = 0$.
2. The first map is flat and not faithfully flat, since $\mathbb{Z}/2 \otimes \mathbb{Q} = 0$. The second one is faithfully flat. It is flat, and if $N[\frac{1}{2}] = 0$ and $N[\frac{1}{3}] = 0$, then each $x \in N$ is killed by some $2^m$ and by some $3^m$, so $x = 0$.
3. The left side is $H^1(X, \mathcal{O}_X)/x$. This is $0$, since $x^{-a}y^{-b} = x \cdot x^{-a-1}y^{-b}$. The right side is $0$, since $X_0$ is affine. So the map is an isomorphism for $i = 1$.
:::

::: answer chk:cech-products

1. The sheaf $\mathcal{L}$ has locally one generator $e$, and $\tau(ae \otimes be) = be \otimes ae = ae \otimes be$. So $\tau$ is the identity of $\mathcal{L}^{\otimes 2}$. With $p = q = 1$ we get $\alpha \cup \alpha = -\alpha \cup \alpha$, so $2(\alpha \cup \alpha) = 0$, and $2$ is invertible.
2. For $\mathcal{O}(2, -4)$ the numbers are $0, 3 \cdot 3 = 9, 0$. For $\mathcal{O}(-3, -3)$ they are $0, 0, 2 \cdot 2 = 4$. For $\mathcal{O}(-1, 7)$ all are $0$.
3. We use the Künneth formula two times. The factors have cohomology only in the degrees $1$, $1$ and $0$, of the dimensions $1$, $1$ and $2$. So only $H^2$ is not $0$, and its dimension is $2$.
:::

## Exercises

::: solution exr:cech-one-set
The ordered complex has one increasing sequence, so it is $\mathcal{G}(X)$ in degree $0$, and $\check{H}^0 = \mathcal{G}(X)$ is the only group that can be nonzero.

The full complex has one sequence $(1, \dots, 1)$ in each degree, so all its terms are $\mathcal{G}(X)$. The differential from degree $p$ to degree $p + 1$ is the multiplication by $\sum_{k=0}^{p+1} (-1)^k$. This is $0$ for $p$ even and $1$ for $p$ odd. So the complex is
$$ \mathcal{G}(X) \xrightarrow{0} \mathcal{G}(X) \xrightarrow{1} \mathcal{G}(X) \xrightarrow{0} \mathcal{G}(X) \xrightarrow{1} \cdots , $$
and again only $H^0 = \mathcal{G}(X)$ remains, as @prop:cech-alternating says.
:::

::: solution exr:cech-degree-zero

1. A cocycle of degree $0$ is a family $(c_i)$ with $c_j - c_i = 0$ on $U_i \cap U_j$ for $i < j$. By the sheaf condition such families are the families $c_i = s|_{U_i}$ for exactly one $s \in \Gamma(X, \mathcal{F})$.
2. The two sets of the cover do not meet. The differential is $\mathbb{Z}^2 \to \mathcal{G}(\varnothing)$, $(c_1, c_2) \mapsto c_2 - c_1$. For $\mathcal{G}(\varnothing) = 0$ we get $\check{H}^0 = \mathbb{Z}^2$, although $\mathcal{G}(X) = \mathbb{Z}$. For $\mathcal{G}(\varnothing) = \mathbb{Z}$ we get $\check{H}^0 = \mathbb{Z}$, the pairs $(c, c)$, and $\check{H}^1 = 0$. The sheaf associated with both presheaves has $\Gamma = \mathbb{Z}^2$.
:::

::: solution exr:cech-minus-four
The missing monomials $x^{-a}y^{-b}$ with $a, b \geq 1$ and $a + b = 4$ are $e_1 = x^{-1}y^{-3}$, $e_2 = x^{-2}y^{-2}$ and $e_3 = x^{-3}y^{-1}$. We have
$$ \frac{(x+y)^2}{x^3y^3} = \frac{1}{xy^3} + \frac{2}{x^2y^2} + \frac{1}{x^3y} = e_1 + 2e_2 + e_3 . $$
The basis for $\mathcal{O}(-3)$ is $f_1 = x^{-1}y^{-2}$, $f_2 = x^{-2}y^{-1}$. A product with a monomial that is not missing is $0$. So $xe_1 = 0$, $ye_1 = f_1$, $xe_2 = f_1$, $ye_2 = f_2$, $xe_3 = f_2$ and $ye_3 = 0$. The matrix of $x + y$ is
$$ \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} , $$
it has rank $2$, and the kernel has the basis $e_1 - e_2 + e_3$.
:::

::: solution exr:cech-punctured-module
We have $x \cdot x^{-a}y^{-b} = x^{-(a-1)}y^{-b}$ for $a \geq 2$ and $x \cdot x^{-1}y^{-b} = 0$, since $y^{-b}$ is a function on $D(y)$. The same holds for $y$.

An element of $N$ is a finite combination of basis elements $x^{-a}y^{-b}$ with $a, b \leq m$ for some $m$. Each monomial of degree $2m$ in $x$ and $y$ has one exponent $\geq m$, so it kills the element. Hence $(x, y)^{2m}$ kills it. If $N$ had finitely many generators, then one power $(x, y)^{2m}$ would kill all of $N$. But $x^{2m}$ does not kill $x^{-2m-1}y^{-1}$.

Let $n = \sum c_{ab}x^{-a}y^{-b}$ with $xn = 0$. The elements $x \cdot x^{-a}y^{-b}$ with $a \geq 2$ are different basis elements, so $c_{ab} = 0$ for $a \geq 2$. In the same way $yn = 0$ gives $c_{ab} = 0$ for $b \geq 2$. So $n = c_{11}\frac{1}{xy}$.
:::

::: solution exr:cech-two-sets
All five schemes are separated. So a cover by two affine open sets gives $H^i = 0$ for $i \geq 2$ and quasi-coherent sheaves, by @cor:cech-bound.

$\mathbb{P}^1$ has the two standard sets, $\mathbb{A}^2 \setminus \{0\} = D(x) \cup D(y)$, and the cubic is the union of its parts with $z \neq 0$ and $y \neq 0$, by @ex:cech-plane-curve. For these three the answer is yes.

For $\mathbb{A}^3 \setminus \{0\}$ it is no, since $H^2(\mathcal{O}) \neq 0$ by @ex:cech-three-pieces. For $\mathbb{P}^1 \times \mathbb{P}^1$ it is no, since $h^2(\mathcal{O}(-2, -2)) = 1$ by @ex:cech-quadric.
:::

::: solution exr:cech-three-sets
Call the first cover $\mathfrak{V}$, and let $\mathfrak{U} = (V_1, V_2)$. Then $\mathfrak{U}$ is a refinement of $\mathfrak{V}$ by $\lambda(1) = 1$ and $\lambda(2) = 2$. The map $\lambda^\ast$ leaves out the components with the index $3$, and $\kappa_{\mathfrak{U}}\lambda^\ast = \kappa_{\mathfrak{V}}$ by @prop:cech-map. Both covers are affine and $\mathbb{P}^1_k$ is separated, so both maps $\kappa$ are isomorphisms by @thm:cech-compare. Hence $\lambda^\ast$ is an isomorphism on $\check{H}^p$. @prop:cech-refinement does not give this: $V_3$ lies in neither $V_1$ nor $V_2$, so $\mathfrak{V}$ is not a refinement of $\mathfrak{U}$.

The two fractions with the denominators $y(x + y)$ and $x(x + y)$ add up to $c_{12}$:
$$ \frac{1}{xy} = \frac{x + y}{xy(x + y)} = \frac{1}{y(x + y)} + \frac{1}{x(x + y)} . $$
Take $c_{12} = \frac{1}{xy}$, $c_{13} = \frac{1}{x(x + y)}$ and $c_{23} = -\frac{1}{y(x + y)}$. Each $c_{ij}$ is a section over $V_i \cap V_j$, and $c_{23} - c_{13} + c_{12} = 0$ by the identity.
:::

::: solution exr:cech-own-cover
By @exr:cech-one-set $\check{H}^1(\mathfrak{V}, \mathcal{O}_X) = 0$. But $H^1(X, \mathcal{O}_X)$ has the basis $x^{-a}y^{-b}$ with $a, b \geq 1$. The hypothesis on the intersections fails already for the one set of the cover: $X$ is not affine.

For $\mathfrak{W}$ we have $X \cap D(x) = D(x)$, and the ordered complex is $\mathcal{O}(X) \times \mathcal{O}(D(x)) \to \mathcal{O}(D(x))$, $(c_1, c_2) \mapsto c_2 - c_1$. This map is onto, so $\check{H}^1(\mathfrak{W}, \mathcal{O}_X) = 0$. We see this also from @prop:cech-refinement, since each of $\mathfrak{V}$ and $\mathfrak{W}$ is a refinement of the other one.
:::

::: solution exr:cech-punctured-space
Take the cover by $U_i = D(x_i)$. All intersections are affine, so @thm:cech-compare holds. As in @ex:cech-three-pieces the complex is a direct sum of small complexes, one for each $(a_1, \dots, a_n) \in \mathbb{Z}^n$. Let $N$ be the set of the places with a negative exponent. The small complex has a copy of $k$ for each nonempty set $T = \{i_0, \dots, i_p\}$ with $N \subseteq T$.

1. *$N = \{1, \dots, n\}$.* Only $T = N$ occurs. The cohomology is $k$ in degree $n - 1$.
2. *$N$ is not the full set.* Choose $j \notin N$. We use alternating cochains and $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$ for $p \geq 1$. This makes sense, since $N \subseteq T \cup \{j\}$ exactly when $N \subseteq T$. The calculation @eq:cech-homotopy gives $hd + dh = 1$ in the degrees $p \geq 1$. So only degree $0$ can have cohomology. There a cocycle is a family of equal constants $c_i$ for $N = \varnothing$. For $N \neq \varnothing$ we have $c_j = 0$, and $0 = (dc)_{ji} = c_i - c_j$ gives $c = 0$.

So $H^0$ has the basis of monomials without negative exponents, $H^{n-1}$ has the basis of monomials with only negative exponents, and all other groups are $0$.

The $n$ sets $D(x_i)$ cover $X$. The scheme $X$ is separated. If $r < n$ affine open sets covered it, then $H^{n-1}(X, \mathcal{O}_X) = 0$ by @cor:cech-bound. So $n$ is the smallest number.
:::

::: solution exr:cech-complements

1. Let $X = \mathbb{P}^2_k \setminus V_+(F)$ and $F = \sum a_m m$ with $a_m \in k$, over the monomials $m$ of degree $d$. The functions $m/F$ on $X$ satisfy $\sum a_m \cdot (m/F) = 1$, so they generate the ideal $\Gamma(X, \mathcal{O}_X)$. The set where $m/F$ is invertible is $X \cap D_+(m)$. Since $d \geq 1$, one of the variables divides $m$, say $x$. So this set is the part of the affine set $D_+(x)$ where the function $mF/x^{2d}$ is invertible, and it is affine. By @thm:schm-affine-criterion $X$ is affine.
2. Let $X$ be the complement of the point. The affine sets $D_+(y)$ and $D_+(z)$ cover $X$, and $X$ is separated. So $H^1(X, \mathcal{O}_X)$ is the cokernel of the Čech complex. The functions on $D_+(yz)$ are the combinations of monomials of degree $0$ with a nonnegative exponent of $x$. On $D_+(y)$ also the exponent of $z$ is nonnegative, and on $D_+(z)$ also the exponent of $y$. In $\frac{x^2}{yz}$ both exponents are negative. So its class is not $0$, and $X$ is not affine by @thm:cech-affine.
:::

::: solution exr:cech-closed

1. Let $i : Z \to X$ be the inclusion and $\mathcal{G}$ quasi-coherent on $Z$. Then $i_\ast\mathcal{G}$ is quasi-coherent (@thm:qcoh-direct-image). By @eq:shfc-closed and @thm:cech-affine $H^1(Z, \mathcal{G}) \cong H^1(X, i_\ast\mathcal{G}) = 0$. The space $Z$ is closed in a quasi-compact space, so it is quasi-compact. By @thm:cech-serre-criterion $Z$ is affine.
2. The sets $D(h) \subseteq V_j$ with $h \in \Gamma(V_j, \mathcal{O}_X)$ are a basis of $X$. The set $f^{-1}(D(h))$ is a basic open set of the affine scheme $f^{-1}(V_j)$, so it is affine. Hence $R^if_\ast\mathcal{G} = 0$ for $i > 0$ and $\mathcal{G}$ quasi-coherent on $Z$, by the argument of @cor:cech-affine-morphism. So $H^1(Z, \mathcal{G}) \cong H^1(X, f_\ast\mathcal{G})$ by @cor:shfc-leray. Finitely many $V_j$ cover $X$. So $Z$ is quasi-compact, $f$ is quasi-compact and quasi-separated, $f_\ast\mathcal{G}$ is quasi-coherent, and $H^1(X, f_\ast\mathcal{G}) = 0$. By the criterion $Z$ is affine.
:::

::: solution exr:cech-quadric-cup
By @thm:cech-kunneth $H^1(Q, \mathcal{O}(-2, 0)) = H^1(\mathcal{O}(-2)) \otimes H^0(\mathcal{O})$ has the generator $\alpha = \mathrm{pr}_1^\ast a$, where $a$ is the class of $\frac{1}{x_0x_1}$. In the same way $\beta = \mathrm{pr}_2^\ast b$ with $b$ the class of $\frac{1}{y_0y_1}$ generates $H^1(Q, \mathcal{O}(0, -2))$. For $n = 2$ the Künneth formula has the one term $H^1(\mathcal{O}(-2)) \otimes H^1(\mathcal{O}(-2))$, and $a \otimes b$ goes to $\alpha \cup \beta$. So the product is not $0$, and $H^2(Q, \mathcal{O}(-2, -2))$ has dimension $1$.

We order the pairs by $(0,0) < (0,1) < (1,0) < (1,1)$. On the triple $(i_0, j_0) < (i_1, j_1) < (i_2, j_2)$ the product has the value $a_{i_0i_1}b_{j_1j_2}$, with $a_{ii} = 0$ and $b_{jj} = 0$.

| triple | $a_{i_0i_1}$ | $b_{j_1j_2}$ | product |
| --- | --- | --- | --- |
| $(0,0), (0,1), (1,0)$ | $a_{00} = 0$ | $b_{10}$ | $0$ |
| $(0,0), (0,1), (1,1)$ | $a_{00} = 0$ | $b_{11} = 0$ | $0$ |
| $(0,0), (1,0), (1,1)$ | $a_{01}$ | $b_{01}$ | $\frac{1}{x_0x_1y_0y_1}$ |
| $(0,1), (1,0), (1,1)$ | $a_{01}$ | $b_{01}$ | $\frac{1}{x_0x_1y_0y_1}$ |

Finally $\alpha \cup \alpha = \mathrm{pr}_1^\ast(a \cup a)$ by @prop:cech-cup, and $a \cup a$ lies in $H^2(\mathbb{P}^1_k, \mathcal{O}(-4)) = 0$. So $\alpha \cup \alpha = 0$.
:::

::: solution exr:cech-projection-fails
The sheaf $\kappa(0)$ is $0$ outside the origin. So $j^\ast\kappa(0) = 0$, and the right side is $0$ for all $i$.

For $i = 0$ the left side is $j_\ast\mathcal{O} \otimes \kappa(0) = \mathcal{O} \otimes \kappa(0) = \kappa(0) \neq 0$. So $\pi^0$ is not injective.

For $i = 1$ let $N$ be the module of $R^1j_\ast\mathcal{O}$. The left side belongs to $N/(x, y)N$. Each basis element is $x^{-a}y^{-b} = x \cdot x^{-a-1}y^{-b}$, so $N = xN$ and the left side is $0$. The map $\pi^1 : 0 \to 0$ is an isomorphism. For $i \geq 2$ both sides are $0$ too, since two affine sets cover the punctured plane.
:::

::: solution exr:cech-curves
The sections of $f^\ast\mathcal{O}(m)$ over the overlap are $x^m$ times the combinations of $t^e$ and $wt^e$ with $e \in \mathbb{Z}$. Over the first piece we have $e \geq 0$ for both kinds. Over the second piece we have $e \leq m$ for $t^e$ and $e \leq m - g - 1$ for $wt^e$, as in @ex:cech-double-cover. The matrix has one row for each monomial in a piece, with one entry $1$ in the column of that monomial. (The sign of $c_1 - c_0$ does not change the rank.) If its rank is $r$, then $h^0$ is the number of rows minus $r$, and $h^1$ is the number of columns minus $r$.

Finitely many monomials are enough. For $|e| > |m| + g + 1$ the monomial occurs in exactly one of the two pieces. So it adds one row, one column and one to the rank, and it does not change $h^0$ and $h^1$.

```go file=examples/G14/cech/cech.go region=double
bound := max(m, -m) + g + 2 // the monomials t^e and w t^e with |e| <= bound
size := 2 * (2*bound + 1)
unit := func(e, w int) []int {
    row := make([]int, size)
    row[2*(e+bound)+w] = 1
    return row
}
var rows [][]int
for e := 0; e <= bound; e++ { // functions on the first piece
    rows = append(rows, unit(e, 0), unit(e, 1))
}
for n := 0; m-n >= -bound; n++ { // t^m u^n on the second piece
    rows = append(rows, unit(m-n, 0))
}
for n := 0; m-g-1-n >= -bound; n++ { // t^m v u^n on the second piece
    rows = append(rows, unit(m-g-1-n, 1))
}
count := len(rows)
rank := Rank(p, rows)
return count - rank, size - rank
```

The polynomial $q$ does not occur in the matrix. It enters only when we multiply two functions with $w$, since $w^2 = q$. So the numbers depend on $g$ and $m$ only. For $m = 0$ all $h^0$ are $1$, and

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| $g = h^1$ | 1 | 1 | 2 | 2 | 3 | 3 |

For $n = 5$, so $g = 2$, the program gives

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | 0 | 0 | 0 | 1 | 2 | 3 | 5 | 7 | 9 |
| $h^1$ | 7 | 5 | 3 | 2 | 1 | 0 | 0 | 0 | 0 |

This agrees with $f_\ast f^\ast\mathcal{O}(m) \cong \mathcal{O}(m) \oplus \mathcal{O}(m - 3)$. In all columns $h^0 - h^1 = 2m - 1$.
:::

::: solution exr:cech-chevalley
*Part 1.* For a closed subscheme $Z$ of $Y$ the morphism $X \times_Y Z \to Z$ is finite and surjective, and $X \times_Y Z$ is a closed subscheme of $X$, so it is affine. If $Y$ is not affine, then among the closed sets that carry a closed subscheme that is not affine there is a minimal one, since $Y$ is Noetherian. We replace $Y$ by this subscheme. Then every closed subscheme with a smaller underlying set is affine. By @cor:cech-reduced we may replace $Y$ by $Y_{\mathrm{red}}$.

Let $Y$ be reduced with more than one irreducible component. Let $Y_1$ be one of them and $Y_2$ the union of the others, with the reduced ideal sheaves $\mathcal{I}_1$ and $\mathcal{I}_2$. Since $Y$ is reduced, $\mathcal{I}_1\mathcal{I}_2 \subseteq \mathcal{I}_1 \cap \mathcal{I}_2 = 0$. Let $\mathcal{F}$ be quasi-coherent on $Y$. In the sequence
$$ 0 \to \mathcal{I}_1\mathcal{F} \to \mathcal{F} \to \mathcal{F}/\mathcal{I}_1\mathcal{F} \to 0 $$
the ideal $\mathcal{I}_2$ kills the first sheaf, and $\mathcal{I}_1$ kills the last one. So they are direct images of quasi-coherent sheaves on $Y_2$ and $Y_1$, which are affine. By @eq:shfc-closed and @thm:cech-affine both have $H^1 = 0$. So $H^1(Y, \mathcal{F}) = 0$, and $Y$ is affine by @thm:cech-serre-criterion.

*Part 2.* Now $Y$ is integral with the generic point $\eta$. Some $x \in X$ lies over $\eta$. Let $X' \subseteq X$ be the closure of $x$ with the reduced structure. It is integral and affine, and $X' \to Y$ is finite. Its image is closed and contains $\eta$, so it is $Y$. We replace $X$ by $X'$, so $X = \operatorname{Spec} B$ with a domain $B$. The fibre over $\eta$ is the spectrum of a finite $K(Y)$-algebra that is a domain, so it is the field $K(X)$, and $K(X)$ is finite over $K(Y)$. The $K(Y)$-span of $B$ in $K(X)$ is a ring between $K(Y)$ and $K(X)$, so it is a field. It contains $B$, so it is $K(X)$. Hence there are $b_1, \dots, b_r \in B$ that form a basis of $K(X)$ over $K(Y)$, and $r \geq 1$. Put
$$ u : \mathcal{O}_Y^r \to f_\ast\mathcal{O}_X , \qquad (a_1, \dots, a_r) \mapsto \sum a_ib_i . $$
It is an isomorphism at $\eta$. It is injective, since the $b_i$ are independent over $K(Y)$.

*Part 3.* Put $\mathcal{A} = f_\ast\mathcal{O}_X$, a coherent sheaf, since $f$ is finite. The sheaf $\mathcal{H} = \mathcal{H}om(\mathcal{A}, \mathcal{F})$ is coherent. It is a module over $\mathcal{A}$ by $(a\varphi)(b) = \varphi(ab)$. Since $f$ is affine, $\mathcal{H} = f_\ast\mathcal{G}$ for a quasi-coherent sheaf $\mathcal{G}$ on $X$. By @cor:cech-affine-morphism $H^i(Y, \mathcal{H}) \cong H^i(X, \mathcal{G}) = 0$ for $i > 0$.

The composition with $u$ is a morphism $u^\ast : \mathcal{H} \to \mathcal{H}om(\mathcal{O}_Y^r, \mathcal{F}) = \mathcal{F}^r$. Let $\mathcal{K}$ be its kernel, $\mathcal{M}$ its image and $\mathcal{Q}$ its cokernel. The sheaves $\mathcal{K}$ and $\mathcal{Q}$ are coherent, and their stalks at $\eta$ are $0$. So each of them is killed by an ideal sheaf whose closed subscheme does not contain $\eta$. This subscheme is affine by part 1, and as before $H^i(Y, \mathcal{K}) = H^i(Y, \mathcal{Q}) = 0$ for $i > 0$. The two sequences
$$ 0 \to \mathcal{K} \to \mathcal{H} \to \mathcal{M} \to 0 , \qquad 0 \to \mathcal{M} \to \mathcal{F}^r \to \mathcal{Q} \to 0 $$
give first $H^1(Y, \mathcal{M}) = 0$, between $H^1(Y, \mathcal{H})$ and $H^2(Y, \mathcal{K})$. Then they give $H^1(Y, \mathcal{F}^r) = 0$, between $H^1(Y, \mathcal{M})$ and $H^1(Y, \mathcal{Q})$. So $H^1(Y, \mathcal{F})^r = 0$ and $H^1(Y, \mathcal{F}) = 0$ for every coherent sheaf, in particular for every coherent sheaf of ideals. By @thm:cech-serre-criterion $Y$ is affine.
:::

::: solution exr:cech-codimension-two
Let $K$ be the field of fractions of $A$. The restriction maps of $\mathcal{O}_U$ are injective, and $A \subseteq \Gamma(U, \mathcal{O}_U) \subseteq K$. Each prime ideal $\mathfrak{p}$ of height $1$ is a point of $U$, so $\Gamma(U, \mathcal{O}_U) \subseteq A_{\mathfrak{p}}$. By @eq:lbd-intersection the intersection of these rings is $A$. So $\Gamma(U, \mathcal{O}_U) = A$.

If $U$ were affine, then the inclusion $U \to \operatorname{Spec} A$ would belong to the ring homomorphism $A \to \Gamma(U, \mathcal{O}_U)$, which is an isomorphism. So $U = \operatorname{Spec} A$, and $Z$ would be empty.

For the example send $x \mapsto s^2$, $y \mapsto t^2$ and $z \mapsto st$. The basis $x^iy^j$, $x^iy^jz$ of $A$ goes to the different monomials $s^{2i}t^{2j}$, $s^{2i+1}t^{2j+1}$. So $A$ is the ring of the polynomials in $k[s, t]$ with only monomials $s^at^b$ of even degree $a + b$. It is normal. Indeed let $h \in \operatorname{Frac} A$ be integral over $A$. Then $h \in k[s, t]$, since this ring is normal. Write $h = h_0 + h_1$ with the parts of even and odd degree, and $bh = c$ with $b, c \in A$ and $b \neq 0$. The odd part of $bh$ is $bh_1 = 0$, so $h = h_0 \in A$. The ring $k[s, t]$ is integral over $A$, so $\dim A = 2$, and the origin is a maximal ideal of height $2$.

The sets $D(x)$ and $D(y)$ cover $U$, since $z^2 = xy$. The functions on $D(xy)$ are the combinations of $s^at^b$ with $a + b$ even. On $D(x)$ we have $b \geq 0$, and on $D(y)$ we have $a \geq 0$. So $\frac{1}{z} = s^{-1}t^{-1}$ is no difference of functions on $D(x)$ and $D(y)$, and its class in $H^1(U, \mathcal{O}_U)$ is not $0$.
:::

::: solution exr:cech-affine-factor

1. The morphism $p$ is a base change of $\operatorname{Spec} B \to \operatorname{Spec} k$, so it is affine, and we can use @cor:cech-affine-morphism. For $\mathcal{F} = \mathcal{G} \boxtimes \widetilde{N}$ we have $p_\ast\mathcal{F} = \mathcal{G} \otimes_k N$ by @eq:cech-box. A basis of $N$ over $k$ makes this a direct sum of copies of $\mathcal{G}$. So $H^i(X \times_k \operatorname{Spec} B, \mathcal{G} \boxtimes \widetilde{N}) \cong H^i(X, \mathcal{G}) \otimes_k N$ by part 2 of @prop:cech-localize. This is the Künneth formula for an affine factor.
2. The function $x^2 - sy^2$ is a section of $\mathcal{O}(2) \boxtimes \mathcal{O}$, and the product is an integral scheme. So
$$ 0 \to \mathcal{O}(-2) \boxtimes \mathcal{O} \xrightarrow{\ x^2 - sy^2\ } \mathcal{O} \to \mathcal{O}_D \to 0 $$
is exact. By part 1 $H^1$ of the first sheaf is $k[s] \cdot \frac{1}{xy}$, its $H^0$ is $0$, and $H^1$ of the second sheaf is $0$. We get $0 \to k[s] \to \Gamma(D, \mathcal{O}_D) \xrightarrow{\delta} k[s] \cdot \frac{1}{xy} \to 0$. So $\Gamma(D, \mathcal{O}_D)$ is free of rank $2$ over $k[s]$.

Directly: for $y = 0$ the equation gives $x = 0$, which is impossible on $\mathbb{P}^1$. So $D$ lies in $y \neq 0$, and with $u = x/y$ it is $\operatorname{Spec} k[s, u]/(u^2 - s) = \operatorname{Spec} k[u]$. The basis over $k[s] = k[u^2]$ is $1, u$. The function $u$ lifts to $\frac{x}{y}$ on $y \neq 0$ and to $\frac{sy}{x}$ on $x \neq 0$. The difference is $\frac{x}{y} - \frac{sy}{x} = \frac{x^2 - sy^2}{xy}$. So $\delta(u) = \pm\frac{1}{xy}$, the generator.
:::

::: solution exr:cech-two-planes
The example is a known one. The steps and the proof here are ours.

1. We have $U_1 \cap U_2 = U$ and $U_1 \cup U_2 = \mathbb{A}^4_k \setminus (P_1 \cap P_2) = \mathbb{A}^4_k \setminus \{0\}$. The sets $D(x)$ and $D(y)$ cover $U_1$, and $D(z)$ and $D(w)$ cover $U_2$. So $H^i(U_1, \mathcal{O}) = H^i(U_2, \mathcal{O}) = 0$ for $i \geq 2$ by @cor:cech-bound.
2. In the Mayer-Vietoris sequence
$$ H^2(U_1, \mathcal{O}) \oplus H^2(U_2, \mathcal{O}) \to H^2(U, \mathcal{O}) \to H^3(\mathbb{A}^4_k \setminus \{0\}, \mathcal{O}) \to H^3(U_1, \mathcal{O}) \oplus H^3(U_2, \mathcal{O}) $$
both ends are $0$. The third group is not $0$ by @exr:cech-punctured-space with $n = 4$. It has the basis $x^{-a}y^{-b}z^{-c}w^{-d}$ with all exponents of the denominators at least $1$.

3. If $P_1 \cup P_2 = V(f, g)$, then $U = D(f) \cup D(g)$, and $D(f) \cap D(g) = D(fg)$. So $H^2(U, \mathcal{O}) = 0$ by @cor:cech-bound, in contradiction to part 2. Three functions are $xz$, $yw$ and $xw + yz$. They are $0$ on both planes. Conversely let all three be $0$ at a point. If $x = 0$, then $yz = yw = 0$, so $y = 0$ or $z = w = 0$. If $x \neq 0$, then $z = 0$, and $xw = 0$ gives $w = 0$.

So $P_1 \cup P_2$ is a closed set of codimension $2$ that needs three equations, even if we only ask for the set of zeros.
:::

::: solution exr:cech-lean
```lean
import Mathlib.RingTheory.Localization.Away.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

variable {A F G FG : Type*} [CommRing A] [CommRing F] [CommRing G] [CommRing FG]
  [Algebra A F] [Algebra A G] [Algebra A FG] [Algebra F FG] [Algebra G FG]
  [IsScalarTower A F FG] [IsScalarTower A G FG]
  (f g : A) [IsLocalization.Away f F] [IsLocalization.Away g G]

include f g in
/-- The first map of the standard complex is injective. -/
theorem standard_injective (h : IsCoprime f g) (a : A)
    (hf : algebraMap A F a = 0) (hg : algebraMap A G a = 0) : a = 0 := by
  obtain ⟨n, hn⟩ := IsLocalization.Away.exists_of_eq (S := F) f
    (hf.trans (map_zero _).symm)
  obtain ⟨m, hm⟩ := IsLocalization.Away.exists_of_eq (S := G) g
    (hg.trans (map_zero _).symm)
  obtain ⟨u, v, huv⟩ := h.pow (m := n) (n := m)
  linear_combination (-a) * huv + u * hn + v * hm

/-- Two fractions that agree on the overlap come from one element of `A`. -/
theorem standard_exact [IsLocalization.Away (f * g) FG] (h : IsCoprime f g)
    (x : F) (y : G) (hxy : algebraMap F FG x = algebraMap G FG y) :
    ∃ a : A, algebraMap A F a = x ∧ algebraMap A G a = y := by
  obtain ⟨n, a, ha⟩ := IsLocalization.Away.surj f x
  obtain ⟨m, b, hb⟩ := IsLocalization.Away.surj g y
  -- the numerators agree after multiplication by a power of `f * g`
  have key : algebraMap A FG (a * g ^ m) = algebraMap A FG (b * f ^ n) := by
    have h1 := congrArg (algebraMap F FG) ha
    have h2 := congrArg (algebraMap G FG) hb
    simp only [map_mul, map_pow, ← IsScalarTower.algebraMap_apply] at h1 h2 ⊢
    rw [← h1, ← h2, hxy]
    ring
  obtain ⟨N, hN⟩ := IsLocalization.Away.exists_of_eq (f * g) key
  obtain ⟨u, v, huv⟩ := h.pow (m := n + N) (n := m + N)
  refine ⟨u * (a * f ^ N) + v * (b * g ^ N), ?_, ?_⟩
  · have hu : IsUnit (algebraMap A F f ^ (n + N)) :=
      (IsLocalization.Away.algebraMap_isUnit f).pow _
    refine hu.mul_right_cancel ?_
    have e : (u * (a * f ^ N) + v * (b * g ^ N)) * f ^ (n + N) = a * f ^ N := by
      linear_combination (a * f ^ N) * huv - v * hN
    rw [← map_pow, ← map_mul, e, map_mul, ← ha, map_pow, map_pow]
    ring
  · have hu : IsUnit (algebraMap A G g ^ (m + N)) :=
      (IsLocalization.Away.algebraMap_isUnit g).pow _
    refine hu.mul_right_cancel ?_
    have e : (u * (a * f ^ N) + v * (b * g ^ N)) * g ^ (m + N) = b * g ^ N := by
      linear_combination (b * g ^ N) * huv + u * hN
    rw [← map_pow, ← map_mul, e, map_mul, ← hb, map_pow, map_pow]
    ring
```

On paper: write $xf^n = a$ in $F$ and $yg^m = b$ in $G$ with $a, b \in A$. In $FG$ the elements $ag^m$ and $bf^n$ are equal, so $(fg)^N(ag^m - bf^n) = 0$ in $A$ for some $N$. Put $a' = af^N$ and $b' = bg^N$. Then $a'g^{m+N} = b'f^{n+N}$. The powers $f^{n+N}$ and $g^{m+N}$ generate $A$ too, so $uf^{n+N} + vg^{m+N} = 1$ for some $u, v$. Take $c = ua' + vb'$. Then $cf^{n+N} = a'(uf^{n+N} + vg^{m+N}) = a'$, so $c = x$ in $F$, and in the same way $c = y$ in $G$. The first theorem is the same idea with $af^n = 0$ and $ag^m = 0$. In the program `IsLocalization.Away.surj` gives the numerators, `IsLocalization.Away.exists_of_eq` gives the exponent $N$, and `linear_combination` checks the two identities.
:::
