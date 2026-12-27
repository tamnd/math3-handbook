---
title: Local parametrization
---

The cusp $w^2 = z^3$ has two points over each small $z \ne 0$ and one point over $0$. Where $z \ne 0$, the two points are locally the values of two holomorphic functions of $z$. This section shows that each irreducible germ has such a description: over an open set of some $\mathbb{C}^d$, with finitely many sheets. We begin with a curve that needs more than one equation.

::: example ex:aset-space-curve (A curve in space)
Let $A$ be the image of $t \mapsto (t^3, t^4, t^5)$ in $\mathbb{C}^3$, and let $\mathfrak{p} = \mathcal{I}(A_0)$. This is the kernel of $f \mapsto f(t^3, t^4, t^5)$, so it is a prime ideal. Three of its elements are
$$ f_1 = z_2^2 - z_1z_3 , \quad f_2 = z_2z_3 - z_1^3 , \quad f_3 = z_3^2 - z_1^2z_2 . $$ {#eq:aset-space-curve}
They generate $\mathfrak{p}$. Let $I = (f_1, f_2, f_3)$. Modulo $I$ we have $z_2^3 = z_1z_2z_3 = z_1^4$ and $z_3^3 = z_1^2z_2z_3 = z_1^5$. So $I$ contains the Weierstrass polynomials
$$ W_2 = z_2^3 - z_1^4 , \qquad W_3 = z_3^3 - z_1^5 . $$ {#eq:aset-curve-weierstrass}
We divide by them, first in $z_3$ and then in $z_2$. So each germ is modulo $I$ a polynomial in $z_2, z_3$ with coefficients in $\mathcal{O}_1$, the germs in $z_1$. With the $f_i$ we replace $z_2^2$, $z_2z_3$ and $z_3^2$. This leaves $a + bz_2 + cz_3$ with $a, b, c \in \mathcal{O}_1$. If this is in $\mathfrak{p}$, then
$$ a(t^3) + b(t^3) \, t^4 + c(t^3) \, t^5 = 0 . $$
The exponents in the three terms have different remainders modulo 3, so $a = b = c = 0$. Hence $\mathfrak{p} = I$.

Now look at the curve from the $z_1$-axis, as in @fig:aset-cover. Over $z_1 \ne 0$ there are three points, one for each root $t$ of $t^3 = z_1$. The coordinate $z_2 = t^4$ has different values at the three points. So $z_2$ is a root of $W_2(z_1, \cdot)$, and it determines the point: $z_3 = z_2^2/z_1$.
:::

::: figure fig:aset-cover {fig=n15-aset-cover width=1.0 panels=2}
The curve of @ex:aset-space-curve over the disc $|z_1| < 1$. Left: a small disc $U'$ around $\frac12$. Right: the values of $z_2$ over the points of $U'$. They fill three small regions, one for each sheet. All three come together at $0$ when $z_1 \to 0$.
:::

In general we need good coordinates. In this section $z' = (z_1, \dots, z_d)$ and $z'' = (z_{d + 1}, \dots, z_n)$ for a number $d$ with $0 \le d \le n$, and $\mathcal{O}_d$ is the ring of germs in $z'$.

::: lemma lem:aset-coordinates (Coordinates for a prime ideal) {lean="none: rests on thm:wprp-noether"}
Let $\mathfrak{p} \subseteq \mathcal{O}_n$ be a prime ideal, $R = \mathcal{O}_n/\mathfrak{p}$ and $d = \dim R$. Let $x_j \in R$ be the class of $z_j$.

1. After a linear change of coordinates, as close to the identity as we like, $\mathcal{O}_d \to R$ is injective, and $R$ is a finitely generated module over $\mathcal{O}_d$. For $d = n$ we have $\mathfrak{p} = 0$.
2. Let the coordinates be as in part 1, with $d < n$. Let $K$ and $L$ be the fields of fractions of $\mathcal{O}_d$ and $R$, and $k = [L : K]$. If we replace $z_{d + 1}$ by $z_{d + 1} + \sum_{j > d + 1} c_jz_j$ with suitable constants $c_j$, as small as we like, then $L = K(x_{d + 1})$. For each $j > d$ the minimal polynomial $W_j$ of $x_j$ over $K$ is a Weierstrass polynomial in $\mathcal{O}_d[z_j]$, and $W_j \in \mathfrak{p}$. The degree of $W_{d + 1}$ is $k$.
3. In the coordinates of part 2 let $\delta \in \mathcal{O}_d$ be the discriminant of $W_{d + 1}$. Then $\delta \ne 0$. For each $g \in \mathcal{O}_n$ there is exactly one polynomial $G \in \mathcal{O}_d[t]$ of degree less than $k$ with
$$ \delta \, g - G(z_{d + 1}) \in \mathfrak{p} . $$ {#eq:aset-primitive}
:::

::: proof
1. The first sentence is @thm:wprp-noether. For $d = n$ the map $\mathcal{O}_n \to \mathcal{O}_n/\mathfrak{p}$ is injective, so $\mathfrak{p} = 0$.

2. *The polynomials $W_j$.* Let $j > d$. Since $R$ is finite over $\mathcal{O}_d$, the element $x_j$ is a zero of a monic polynomial $F \in \mathcal{O}_d[t]$ (@thm:intx-integral-criteria). By @lem:wprp-hensel $F = F_0F_1$ with a Weierstrass polynomial $F_0$ and $F_1(0, 0) \ne 0$. So $F_1(z', z_j)$ is a unit of $\mathcal{O}_n$, and $F_0(z', z_j) \in \mathfrak{p}$. The ring $\mathcal{O}_d$ is factorial, so $F_0$ is a product of irreducible monic polynomials in $\mathcal{O}_d[t]$. By @lem:wprp-factors they are Weierstrass polynomials. One of them, $W_j$, has $W_j(x_j) = 0$, since $\mathfrak{p}$ is prime. By @prop:pring-irreducible-over-fraction-field it is irreducible over $K$, so it is the minimal polynomial.

   *The primitive element.* We divide a germ $g$ by $W_n$, then the coefficients of the remainder by $W_{n - 1}$, and so on. This shows
   $$ \mathcal{O}_n = \mathcal{O}_d[z_{d + 1}, \dots, z_n] + (W_{d + 1}, \dots, W_n) . $$ {#eq:aset-successive-division}
   So $L = K(x_{d + 1}, \dots, x_n)$. The characteristic is $0$. By @thm:sepn-primitive-element, $K(\alpha, \beta) = K(\alpha + c\beta)$ for all but finitely many $c \in \mathbb{C}$. We apply this to $x_{d + 1}$ and $x_{d + 2}$, then to the new element and $x_{d + 3}$, and so on. The change does not touch $z'$, so part 1 stays true. The argument above gives $W_{d + 1}$ for the new coordinate. Its degree is $[K(x_{d + 1}) : K] = k$.

3. $W_{d + 1}$ is irreducible over a field of characteristic $0$, so it has $k$ different roots $\alpha_1, \dots, \alpha_k$ in an extension of $K$ (@thm:sepn-multiple-root), and $\delta = \prod_{i < l} (\alpha_i - \alpha_l)^2 \ne 0$. Let $\sigma_i$ be the homomorphism from $L$ to this extension with $\sigma_i(x_{d + 1}) = \alpha_i$ that is the identity on $K$. Let $\gamma \in R$ be the class of $g$. Then $\gamma = \sum_{l < k} c_lx_{d + 1}^l$ with unique $c_l \in K$, and so
   $$ \sigma_i(\gamma) = \sum_{l = 0}^{k - 1} c_l \, \alpha_i^l \qquad (i = 1, \dots, k) . $$ {#eq:aset-conjugates}
   This is a linear system for the $c_l$. Its determinant $V = \det(\alpha_i^l)$ has $V^2 = \delta$. By Cramer's rule $Vc_l$ is a determinant in the $\alpha_i$ and the $\sigma_i(\gamma)$. These elements are integral over $\mathcal{O}_d$. So $\delta c_l = V \cdot Vc_l$ is integral over $\mathcal{O}_d$, and it is in $K$. The ring $\mathcal{O}_d$ is integrally closed (@cor:wprp-dimension), so $\delta c_l \in \mathcal{O}_d$. We take $G = \sum_l \delta c_lt^l$. It is unique, since $x_{d + 1}$ is not a zero of a polynomial over $K$ of degree less than $k$, except $0$.
:::

By part 3 there are polynomials $Q_j \in \mathcal{O}_d[t]$ of degree less than $k$ with $\delta z_j - Q_j(z_{d + 1}) \in \mathfrak{p}$ for $j > d + 1$. In @ex:aset-space-curve we have $d = 1$, $k = 3$ and $\delta = -27z_1^8$. From $z_3 = z_2^2/z_1$ we get $Q_3 = -27z_1^7z_2^2$.

A continuous map is *proper* if the inverse image of each compact set is compact.

::: theorem thm:aset-parametrization (Local parametrization theorem) {lean="none: rests on lem:aset-coordinates"}
Let $\mathfrak{p} \subseteq \mathcal{O}_n$ be a prime ideal with $d = \dim \mathcal{O}_n/\mathfrak{p} < n$, and let the coordinates be as in part 2 of @lem:aset-coordinates. Let $A$ be an analytic set in a neighborhood of $0$ with $A_0 = \mathcal{V}(\mathfrak{p})$. Then there are polydiscs $P = P' \times P''$ with center $0$, as small as we like, with $P' \subseteq \mathbb{C}^d$, $P'' \subseteq \mathbb{C}^{n - d}$ and the following properties. We put $P'_\delta = \{z' \in P' : \delta(z') \ne 0\}$, and $A_\delta$ is the part of $A \cap P$ over $P'_\delta$.

*The equations.* The function $\delta$ and the coefficients of all $W_j$ and $Q_j$ are holomorphic on $P'$. The functions $W_j(z', z_j)$ for $j > d$ and $\delta(z') \, z_j - Q_j(z', z_{d + 1})$ for $j > d + 1$ vanish on $A \cap P$. For $z' \in P'$ all zeros of $W_j(z', \cdot)$ are in the disc of $P''$ that belongs to $z_j$.

1. The projection $\pi : A \cap P \to P'$, $\pi(z) = z'$, is proper and onto. Each fiber has at most $k$ points, and $\pi^{-1}(0) = \{0\}$.
2. $A_\delta$ is the set of all $z$ with $z' \in P'_\delta$ and
$$ W_{d + 1}(z', z_{d + 1}) = 0 , \qquad z_j = \frac{Q_j(z', z_{d + 1})}{\delta(z')} \quad (j > d + 1) . $$ {#eq:aset-sheets}
It is a connected complex submanifold of dimension $d$. Each point of $P'_\delta$ has a neighborhood $U'$ such that the part of $A_\delta$ over $U'$ consists of $k$ disjoint graphs of holomorphic maps $U' \to P''$.
3. $A_\delta$ is dense in $A \cap P$.
4. Let $g \in \mathcal{O}(P')$, not identically $0$. The part of $A_\delta$ over the points with $g(z') \ne 0$ is connected and dense in $A \cap P$ too.
:::

This is the **local parametrization theorem**. The number $k$ is the *number of sheets*. Part 2 says that $A_\delta \to P'_\delta$ is a covering map with $k$ sheets. For $d = n$ we have $\mathfrak{p} = 0$, and $A$ is a neighborhood of $0$. Then there are no $W_j$ and $Q_j$, and we take a polydisc $P = P'$ in $A$, $A_\delta = P$, $\delta = 1$ and $k = 1$. All parts hold in this case too, part 2 without equations. Part 4 follows from @cor:hart-connected and @thm:hsev-identity.

The plan of the proof: over $P'_\delta$ the equations @eq:aset-sheets imply all others, since $\delta^Nf$ is a combination of them for each $f \in \mathfrak{p}$. If $A_\delta$ had two parts, the polynomial $W_{d + 1}$ would be a product. For the density we consider a point of $A$ that is no limit of points of $A_\delta$. A linear form separates it from these limits and gives a function in $\mathfrak{p}$ that is not $0$ at the point.

::: proof
*The case $d = 0$.* Here $P'$ is one point. The ring $\mathcal{O}_n/\mathfrak{p}$ has no zero divisors, and it is finite over $\mathbb{C}$. So it is $\mathbb{C}$, and $\mathfrak{p}$ is the maximal ideal. Hence $k = 1$, $W_j = z_j$, $\delta = 1$, $Q_j = 0$, and $A$ is $\{0\}$ near $0$. All claims hold. From now on let $d \ge 1$.

*The choice of $P$.* Let $f_1, \dots, f_m$ generate $\mathfrak{p}$. By @eq:aset-successive-division $f_i$ is modulo $(W_{d + 1}, \dots, W_n)$ a polynomial $F_i \in \mathcal{O}_d[z'']$. We multiply $F_i$ by a power $\delta^N$, replace each $\delta z_j$ with $j > d + 1$ by $Q_j(z_{d + 1})$, and divide by $W_{d + 1}$. The remainder is a polynomial in $z_{d + 1}$ of degree less than $k$. It is in $\mathfrak{p}$, so it is $0$ by the uniqueness in @lem:aset-coordinates. So we have identities of germs

$$ \delta^Nf_i = \sum_{j > d} a_{ij}W_j + \sum_{j > d + 1} b_{ij} (\delta z_j - Q_j) . $$ {#eq:aset-generic-equations}

Next, $\delta^{\deg W_j}W_j(z', Q_j/\delta)$ is for $j > d + 1$ a polynomial in $z_{d + 1}$ over $\mathcal{O}_d$, and $x_{d + 1}$ is a zero of it. So it is a multiple of $W_{d + 1}$ in $\mathcal{O}_d[z_{d + 1}]$. All these identities hold on a polydisc $P_0$ on which all functions are holomorphic and $A = \{f_1 = \dots = f_m = 0\}$. The germs $W_j$ for $j > d$ and $\delta z_j - Q_j(z_{d + 1})$ for $j > d + 1$ are in $\mathfrak{p}$. So we can take $P_0$ so small that these functions vanish on $A \cap P_0$. By @lem:wprp-good we choose first small radii $\rho_j$ for $j > d$, then $P'$ such that $P' \times D(0, \rho_j)$ is good for $W_j$ for each $j > d$. With $P'' = \prod_{j > d} D(0, \rho_j)$ the polydisc $P = P' \times P''$ is in $P_0$ and as small as we like. This also gives the claims on the equations.

*Part 2, the equations.* On $A \cap P$ the functions $W_{d + 1}$ and $\delta z_j - Q_j(z_{d + 1})$ vanish. So @eq:aset-sheets holds on $A_\delta$. Conversely let $z$ satisfy @eq:aset-sheets. Then $W_j(z', z_j) = 0$ for all $j > d$ by the second identity. All zeros of $W_j(z', \cdot)$ are in $D(0, \rho_j)$, so $z \in P$. By @eq:aset-generic-equations $f_i(z) = 0$ for all $i$, so $z \in A$.

*Part 2, the sheets.* Let $c' \in P'_\delta$. By @prop:wprp-discriminant there are a ball $U' \subseteq P'_\delta$ around $c'$ and holomorphic functions $h_1, \dots, h_k$ on $U'$ with different values at each point, such that the $h_i(z')$ are the zeros of $W_{d + 1}(z', \cdot)$. So the part of $A_\delta$ over $U'$ is the union of the graphs of the maps
$$ s_i(z') = \left( h_i(z'), \ \frac{Q_{d + 2}(z', h_i(z'))}{\delta(z')}, \ \dots, \ \frac{Q_n(z', h_i(z'))}{\delta(z')} \right) . $$ {#eq:aset-sections}
This makes $A_\delta$ a complex submanifold of dimension $d$.

*Part 1, except the bound $k$.* Let $C \subseteq P'$ be compact. The set of all $z \in C \times \bar P''$ with $W_j(z', z_j) = 0$ for all $j > d$ is compact. It is in $C \times P''$, since $W_j(z', \cdot)$ has no zeros on the circle $|z_j| = \rho_j$. The set $\pi^{-1}(C)$ is a closed subset of it, so it is compact. Over $0$ we have $W_j(0, z_j) = z_j^{\deg W_j}$, so the fiber is $\{0\}$. The image of $\pi$ contains $P'_\delta$, which is dense in $P'$. The image of a proper map is closed, so $\pi$ is onto.

*Parts 2 and 4, connected.* Let $g$ be as in part 4, or $g = 1$. Let $P'_* = \{\delta g \ne 0\} \subseteq P'$ and let $A_*$ be the part of $A$ over it. By @cor:hart-connected $P'_*$ is connected. Suppose $A_* = B \cup C$ with disjoint, open, non-empty sets $B$ and $C$. Over a small ball $U' \subseteq P'_*$ each of the $k$ graphs is in $B$ or in $C$. So the number $b$ of points of $B$ over $z'$ is locally constant, hence constant, and $0 < b < k$. Let
$$ p_B(z', t) = \prod_{y \in B, \ \pi(y) = z'} (t - y_{d + 1}) , $$
and define $p_C$ in the same way. The coefficients are holomorphic on $P'_*$, since they are symmetric in the functions $h_i$ that belong to $B$. They are bounded, since $|y_{d + 1}| < \rho_{d + 1}$. By @thm:hart-riemann they extend to holomorphic functions on $P'$. Then $W_{d + 1} = p_Bp_C$ holds on $P'_*$, so it holds on $P'$ by @thm:hsev-identity. This is a product of two monic polynomials of positive degree, but $W_{d + 1}$ is irreducible. This contradiction shows that $A_*$ is connected.

*Parts 3, 4 and the bound $k$.* For a number $s$ let $\ell_s(z'') = \sum_{j > d} s^{j - d - 1}z_j$. For a vector $v \in \mathbb{C}^{n - d}$ with $v \ne 0$ the number $\ell_s(v)$ is a polynomial in $s$ of degree at most $n - d - 1$, and it is not $0$. So among the numbers $s = 0, 1, \dots, q$ with $q = k(n - d - 1)$ there is for any $k$ such vectors one $s$ with $\ell_s(v) \ne 0$ for all of them.

For $z' \in P'_\delta$ let $s_1(z'), \dots, s_k(z')$ be the $z''$-coordinates of the points of $A$ over $z'$. As before, @thm:hart-riemann shows that the polynomials
$$ H_s(z', t) = \prod_{i = 1}^{k} \left( t - \ell_s(s_i(z')) \right) \qquad (s = 0, 1, \dots, q) $$ {#eq:aset-separating}
have coefficients that extend to $\mathcal{O}(P')$. Let $h_s(z) = H_s(z', \ell_s(z''))$. This function vanishes on $A_\delta$. *Its germ at $0$ is in $\mathfrak{p}$.* By @eq:aset-primitive there is a polynomial $G$ of degree less than $k$ with $\delta h_s - G(z_{d + 1}) \in \mathfrak{p}$. For $z' \in P'_\delta$ near $0$ all $k$ points of $A$ over $z'$ are near $0$, because the zeros of $W_j(z', \cdot)$ are. So $G(z', \cdot)$ vanishes at the $k$ different numbers $h_i(z')$, and $G(z', \cdot) = 0$. Hence $G = 0$ and $\delta h_s \in \mathfrak{p}$. Since $\mathcal{O}_d \to \mathcal{O}_n/\mathfrak{p}$ is injective, $\delta \notin \mathfrak{p}$. So $h_s \in \mathfrak{p}$.

These are finitely many functions, so they vanish on $A$ in a neighborhood of $0$. We make $P$ smaller, in the way in which we chose it, so that they vanish on $A \cap P$. The functions $H_s$ for the new $P$ are the restrictions of the old ones, by the description @eq:aset-sheets.

Now let $a = (a', a'') \in A \cap P$, and let $g$ be as in part 4, or $g = 1$. Choose points $c^{(m)} \to a'$ in $P'_*$. By part 1 the points of $A$ over the $c^{(m)}$ stay in a compact subset of $A \cap P$. After passing to a subsequence we have $s_i(c^{(m)}) \to y_i \in P''$ for $i = 1, \dots, k$. Then $H_s(a', t) = \prod_i (t - \ell_s(y_i))$ for all $s$. If $a'' \ne y_i$ for all $i$, then for some $s \le q$ the numbers $\ell_s(a'' - y_i)$ are not $0$, and $h_s(a) = H_s(a', \ell_s(a'')) \ne 0$. This contradicts $h_s = 0$ on $A \cap P$. So $a'' = y_i$ for some $i$. This means that $a$ is a limit of points of $A$ over $P'_*$, and that $A$ has at most $k$ points over $a'$.
:::

Often we have a function on $A$ and want to stay where it is not $0$.

::: corollary cor:aset-generic (A large part without zeros) {lean="none: rests on thm:aset-parametrization"}
In @thm:aset-parametrization let $f$ be bounded and holomorphic on $P$, and let its germ at $0$ not be in $\mathfrak{p}$. Then there is $g \in \mathcal{O}(P')$, not identically $0$, such that $f$ has no zeros on the part $S$ of $A_\delta$ over $\{g \ne 0\}$. The set $S$ is a connected complex submanifold of dimension $d$, it is open in $A$, and it is dense in $A \cap P$.
:::

::: proof
For $d = 0$ we have $f(0) \ne 0$ and take $g = 1$. Let $d \ge 1$. For $z' \in P'_\delta$ let $g(z')$ be the product of the $k$ values of $f$ at the points of $A$ over $z'$. It is holomorphic and bounded, so it extends to $P'$ by @thm:hart-riemann. Suppose $g = 0$. Over a small ball $U'$ the product of the $k$ functions $f(z', s_i(z'))$ is $0$, so one of them is $0$. Then $\{f = 0\}$ contains an open part of $A_\delta$. By @lem:aset-identity $f = 0$ on $A_\delta$. As for the functions $h_s$ in the last proof, it follows that the germ of $f$ is in $\mathfrak{p}$. This is a contradiction, so $g$ is not $0$. The other statements are parts 2 and 4 of the theorem.
:::

::: check chk:aset-parametrization
1. For the umbrella $x^2 = y^2z$ take $z' = (y, z)$. Find $k$, $\delta$ and the points over which there are fewer than $k$ points.
2. The cusp $w^2 = z^3$ is a covering over the $z$-axis without $0$, and also over the $w$-axis without $0$. How many sheets are there in each case?
:::
