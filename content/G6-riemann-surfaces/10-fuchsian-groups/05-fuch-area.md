---
title: Area and signature
---

The angles of a fundamental polygon are fixed by the elliptic points, and the angles determine the area. So the area of $H/\Gamma$ depends on a few integers only. This gives a least area, and with it Hurwitz's bound.

## Cusps and the signature

::: definition def:fuch-cusp (Cusp)
A **cusp of a Fuchsian group** $\Gamma$ is a point of $\mathbb{R} \cup \{ \infty \}$ that is the fixed point of a parabolic element of $\Gamma$.
:::

::: lean def:fuch-cusp
:::

A *fundamental polygon* of $\Gamma$ is a geodesic polygon $P$, perhaps with vertices at infinity, that is a fundamental domain and has a side pairing by elements of $\Gamma$. For instance, a compact Dirichlet domain is one. Such a domain is a geodesic polygon and a fundamental domain by @thm:fuch-dirichlet, and Section 10.3 constructs its side pairing. The modular domain $F$ is one, with one vertex at infinity, the cusp $\infty$.

Add to $P$ its vertices at infinity and glue the sides. The result is a closed surface by @prop:cw-word-surface. Each $g_s$ reverses the direction in which we go round $P$, so in the word of $P$ each letter occurs once with each exponent. So by @thm:cw-classification the surface is $S^2$ or some $M_g$, and it has a genus $g$. Let $v \in H$ be a vertex of $P$ with the cycle $v_1, \dots, v_n$, and let $m = |\Gamma_v|$. If we go round $v$ across the sides as in Section 10.4, we meet only polygons $hP$ with $h v_k = v$ for some $k$. They fill a disc round $v$ once, so no other $hP$ contains $v$. For each $k$ there are $m$ such $h$. So the angle sum of the cycle is $\frac{2 \pi}{m}$.

::: definition def:fuch-signature (Signature) {lean="none: the definition uses the genus of the quotient surface, which Mathlib does not have"}
Let $\Gamma$ have a fundamental polygon $P$. The **signature of the Fuchsian group** $\Gamma$ is $(g; m_1, \dots, m_r; s)$, where $g$ is the genus of the closed surface above. The $m_i$ are the numbers $|\Gamma_v| \geq 2$ for the vertex cycles in $H$, and $s$ is the number of cycles of vertices at infinity. If $s = 0$, we write $(g; m_1, \dots, m_r)$.
:::

The $m_i$ are the orders of the elliptic points in $H/\Gamma$. If $P$ is compact, the closed surface is $H/\Gamma$, as in the proof of @thm:fuch-poincare-polygon. In general it is $H/\Gamma$ together with $s$ points, one for each orbit of cusps. We state this without proof and do not use it. So the signature belongs to $\Gamma$, not to $P$.

## The area

::: theorem thm:fuch-area (The area of a Fuchsian group) {lean="none: Mathlib has no hyperbolic area of a fundamental domain"}
Let $\Gamma$ be a Fuchsian group.

1. Two fundamental domains of $\Gamma$ whose boundaries have area $0$ have the same area. For a subgroup of finite index $n$ in $\Gamma$ this area is $n$ times as large.
2. If $\Gamma$ has a fundamental polygon and the signature $(g; m_1, \dots, m_r; s)$, this area is
$$ 2 \pi \Big( 2g - 2 + s + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$ {#eq:fuch-area}
3. A compact Riemann surface of genus $g \geq 2$ has the hyperbolic area $2 \pi (2g - 2)$.
:::

::: proof
1. Let $A$ and $B$ be the domains. By @thm:fuch-discrete $\Gamma$ is countable. The sets $A \cap gB$ cover $A$ and overlap in sets of area $0$, and the same holds for $B \cap g^{-1} A = g^{-1}(A \cap gB)$. Automorphisms keep areas (@prop:unfm-area). So both areas are equal to $\sum_g \operatorname{area}(A \cap gB)$. If $h_1, \dots, h_n$ represent the cosets $\Gamma' h_i$ of the subgroup $\Gamma'$, then $h_1 A \cup \dots \cup h_n A$ is a fundamental domain of $\Gamma'$.
2. Let $P$ have $2k$ sides, and let there be $V$ vertex cycles in $H$. The closed surface has $V + s$ vertices, $k$ edges and one face, so $V + s - k + 1 = 2 - 2g$. The angle sums are $\frac{2 \pi}{m}$, where $m = 1$ for the cycles that do not count in the signature, and $0$ for the vertices at infinity. By @cor:fuch-polygon-area the area is
$$ (2k - 2) \pi - \sum \frac{2 \pi}{m} = 2 \pi \Big( k - 1 - V + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) , $$
and $k - 1 - V = 2g - 2 + s$.
3. The surface is $H/\Gamma$, where $\Gamma$ is Fuchsian and has no elliptic elements. By @thm:fuch-dirichlet a Dirichlet domain is compact. Its interior is mapped isometrically onto a set whose complement has area $0$. The closed surface of the signature is $H/\Gamma$ itself, so its genus is $g$, and $s = r = 0$.
:::

This proves the formula that Section 9.7 announced. For the modular group, $F$ has the angles $0$, $\frac{\pi}{3}$, $\frac{\pi}{3}$ and $\pi$ at $i$. Its area is $2 \pi - \frac{5 \pi}{3} = \frac{\pi}{3}$. The cycles are $\{ \infty \}$, $\{ i \}$ and $\{ \rho, \rho + 1 \}$, so $k = 2$, $g = 0$, and the signature is $(0; 2, 3; 1)$. A Fuchsian group need not have a fundamental polygon, for instance the trivial group. Siegel proved that a Dirichlet domain of finite area has finitely many sides [@siegel1945]. We do not use this.

::: proposition prop:fuch-least-area (The least area) {lean="none: the proof uses the area formula for a Fuchsian group, which needs hyperbolic area that Mathlib does not have"}
Let $\Gamma$ have a fundamental polygon of area $A$. Then $A \geq \frac{\pi}{21}$, with equality exactly for the signature $(0; 2, 3, 7)$, and $\Delta(2, 3, 7)$ has this signature. If $s \geq 1$, then $A \geq \frac{\pi}{3}$, with equality exactly for the signature $(0; 2, 3; 1)$ of the modular group.
:::

::: proof
If $s = 0$, then $\frac{A}{2 \pi} = 2g - 2 + \sum (1 - \frac{1}{m_i}) > 0$. The proof of @thm:brc-hurwitz-bound shows that a positive number of this form, with integers $g \geq 0$ and $m_i \geq 2$, is at least $\frac{1}{42}$, with equality exactly for $(0; 2, 3, 7)$. By @prop:fuch-triangle-groups the group $\Delta(2, 3, 7)$ has a fundamental polygon with $k = 2$ and $V = 3$, so $g = 0$, and its angle sums give $m_i = 2, 3, 7$.

Let $s \geq 1$. If $g \geq 1$ or $s \geq 3$, then $\frac{A}{2 \pi} \geq 1$. If $g = 0$ and $s = 2$, then $\frac{A}{2 \pi} = \sum (1 - \frac{1}{m_i}) \geq \frac{1}{2}$, since the sum is positive. Let $g = 0$ and $s = 1$, so $\frac{A}{2 \pi} = - 1 + \sum (1 - \frac{1}{m_i})$. Since this is positive, $r \geq 2$. For $r \geq 3$ it is at least $\frac{1}{2}$. For $r = 2$ it is $1 - \frac{1}{m_1} - \frac{1}{m_2}$, and $m_1 = m_2 = 2$ is excluded. So it is at least $1 - \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$, with equality only for $2$ and $3$.
:::

## Hurwitz's bound again

Section 2.7 proved that a finite group of automorphisms of a compact Riemann surface of genus $g \geq 2$ has at most $84(g - 1)$ elements. Now we show that the whole group of automorphisms is always finite, so the bound applies to it.

::: proposition prop:fuch-hurwitz-area (Automorphisms of a compact hyperbolic surface) {lean="none: the proof uses the Hurwitz bound and the area of a Fuchsian group, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g \geq 2$. Then $\operatorname{Aut}(X)$ is finite, with at most $84(g - 1)$ elements.
:::

::: proof
Let $X = H/\Gamma$ as in @thm:unfm-quotients. By part 3 of its proof each automorphism of $X$ lifts to an automorphism $h$ of $H$ with $h \Gamma h^{-1} = \Gamma$, and each such $h$ gives an automorphism of $X$. It is the identity exactly for $h \in \Gamma$. So $\operatorname{Aut}(X) \cong N/\Gamma$ with $N = \{ h : h \Gamma h^{-1} = \Gamma \}$.

*$N$ is discrete.* Otherwise there are $h_n \in N$, $h_n \neq 1$, with $h_n \to 1$. The group $\Gamma \cong \pi_1(X)$ is not abelian (@exr:svk-genus-onto-free), so there are $\gamma_1, \gamma_2 \in \Gamma$ with $\gamma_1 \gamma_2 \neq \gamma_2 \gamma_1$. The elements $h_n \gamma_j h_n^{-1}$ of the discrete group $\Gamma$ converge to $\gamma_j$. So they are equal to $\gamma_j$ for large $n$, and $\gamma_1$, $\gamma_2$ commute with one $h = h_n \neq 1$. We show that all elements that commute with $h$ commute with each other, which is a contradiction. We use the normal forms of @prop:fuch-trace-types. If $h$ is elliptic, such an element fixes the same point $p$, so it is a rotation round $p$. If $h(z) = z \pm 1$, it fixes $\infty$ and is a translation. If $h(z) = \lambda z$, it keeps $\{ 0, \infty \}$, and a map $- \mu/z$ does not commute with $h$, so it is $\mu z$.

*The areas.* Let $E$ be a Dirichlet domain of $N$ with centre $p$. It is contained in the Dirichlet domain $D_p$ of $\Gamma$, which is compact. So $E$ is a fundamental polygon of $N$, with an area $A \geq \frac{\pi}{21}$. If $h_1, \dots, h_n$ are in different cosets $\Gamma h_i$, the interiors of the sets $h_i E$ map to disjoint sets in $X$. So $n A \leq 2 \pi (2g - 2)$, and
$$ |\operatorname{Aut}(X)| = |N/\Gamma| \leq \frac{4 \pi (g - 1)}{\pi/21} = 84 (g - 1) . $$
:::

::: example ex:fuch-genus-three (A surface with 168 automorphisms)
Let $\bar{S}$ and $\bar{T}$ be the images of $S$ and $T$ in $\operatorname{PSL}(2, \mathbb{F}_7)$. Then $\bar{S}^2 = 1$, $(\bar{S} \bar{T})^3 = 1$ and $\bar{T}^7 = 1$. The product of $\bar{S}$ and $\bar{S} \bar{T}$ is $\bar{T}$. So by the relations in @prop:fuch-triangle-groups there is a homomorphism from $\Delta(2, 3, 7)$ onto $\operatorname{PSL}(2, \mathbb{F}_7)$ with $x \mapsto \bar{S}$ and $y \mapsto \bar{S} \bar{T}$. Let $\Gamma$ be its kernel. By part 2 of @thm:fuch-poincare-polygon an elliptic element of $\Delta(2, 3, 7)$ is conjugate to a power of $x$, $y$ or $xy$, and these have the same orders $2$, $3$, $7$ as their images. So $\Gamma$ has no elliptic elements. It has the index $168$, so $X = H/\Gamma$ is compact with the area $168 \cdot \frac{\pi}{21} = 8 \pi$. So $X$ has genus $3$ and reaches the bound $84 \cdot 2 = 168$. It consists of $336$ triangles, that is, of $24$ heptagons (@fig:fuch-klein). It is known that $X$ is the Klein quartic [@klein1879; @elkies1999]. We do not prove this.
:::

::: check chk:fuch-area
1. Find the area for the signature $(1; 2)$, and show that no signature $(0; m_1, m_2)$ occurs.
2. Suppose that a compact surface $X$ of genus $2$ has a fixed-point-free automorphism $\neq 1$ of prime order $p$. Show that this cannot happen.
3. The modular domain has area $\frac{\pi}{3}$. Find the area of a fundamental domain of $\Gamma(7)$.
:::
