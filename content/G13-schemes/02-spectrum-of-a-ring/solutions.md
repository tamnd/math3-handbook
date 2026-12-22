---
title: Solutions
---

## Check yourself

::: answer chk:aff-opening
1. $100 = 2^2 \cdot 5^2$, so the zeros are $2$ and $5$, both of order $2$. The value at $3$ is $1$, and at $7$ it is $2$.
2. $45/14 = 3^2 \cdot 5/(2 \cdot 7)$. There is a zero of order $2$ at $3$ and one of order $1$ at $5$. The poles are $2$ and $7$, of order $1$. At $11$ we have $45 = 1$ and $14 = 3$, so the value is $1/3 = 4$.
3. Their difference is divisible by $30$. If they have the same values at all primes, their difference is divisible by each prime, so it is $0$, and the numbers are equal.
:::

::: answer chk:aff-points
1. $x^4 - 4 = (x^2 - 2)(x^2 + 2)$, and both factors are irreducible over $\mathbb{Q}$. The points are $(x^2 - 2)$ with the residue field $\mathbb{Q}(\sqrt{2})$ and $(x^2 + 2)$ with $\mathbb{Q}(\sqrt{-2})$.
2. At $(2)$, but not at $(3)$, where the value is $1$. The elements with the values $0$ and $1$ are $4$ and $10$. Their difference is the nilpotent element $6$.
3. The value is $x^2 + 1 \in k(x)$. It is never $0$.
4. Over $2$ the polynomial is $x - 1$, so the point is $(2, x - 1)$. Over $3$ it is $-1$, so there is no point. Over $5$ we have $3 \cdot 2 = 1$, so the point is $(5, x - 2)$.
:::

::: answer chk:aff-structure-sheaf
1. For the numbers $n$ whose prime factors are exactly $2$ and $3$, that is, $n = \pm 2^i3^j$ with $i, j \ge 1$. Since $144 = 8 \cdot 18$, we have $5/18 = 40/144 = 40/12^2$.
2. $\mathcal{O}_X(D(2)) = (\mathbb{Z}/12)_2 = \mathbb{Z}/3$, because $2$ is a unit modulo $3$ and nilpotent modulo $4$. In the same way $\mathcal{O}_X(D(3)) = \mathbb{Z}/4$. By @thm:rcrt-crt we have $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. This is the sheaf condition for the cover by $D(2)$ and $D(3)$, whose overlap is empty.
3. If $b$ is the common value, then $a_1 = 4b$ and $a_2 = 9b$. From $1 = 9 - 2 \cdot 4$ we get $b = a_2 - 2a_1$.
4. The relation @eq:aff-relation fails, since $1$ is not a multiple of $2^N$ for $N \ge 1$. The gluing statement fails: $1/2 \in \mathbb{Z}[1/2]$ agrees with itself on the only overlap, and it is not an integer. The map $\mathbb{Z} \to \mathbb{Z}[1/2]$ is still injective, but only because $\mathbb{Z}$ is a domain.
:::

::: answer chk:aff-duality
1. They are the homomorphisms $\mathbb{Z}[i] \to \mathbb{F}_5$. The image of $i$ is a root of $x^2 + 1$, so it is $2$ or $3$, and there are two morphisms. In $\mathbb{F}_3$ there is no root, so there is no morphism from $\operatorname{Spec}\mathbb{F}_3$.
2. A homomorphism $\mathbb{Z}[t, t^{-1}] \to \Gamma(X, \mathcal{O}_X)$ is given by the image of $t$, which can be any unit. So the morphisms are the invertible functions on $X$.
3. The image is the generic point $(0)$. It is not open, since a nonempty open set of $\operatorname{Spec}\mathbb{Z}$ leaves out only finitely many points. It is not closed, since its closure is the whole space.
4. No. In a homomorphism $\mathbb{Q} \to \mathbb{F}_2$ the image of the unit $2$ is a unit, but $2 = 0$ in $\mathbb{F}_2$. From $\operatorname{Spec} 0 = \varnothing$ there is exactly one.
:::

::: answer chk:aff-nilpotents
1. A larger ideal gives a smaller subscheme. So $\operatorname{Spec}\mathbb{Z}/2 \subseteq \operatorname{Spec}\mathbb{Z}/4 \subseteq \operatorname{Spec}\mathbb{Z}/12$ and $\operatorname{Spec}\mathbb{Z}/2 \subseteq \operatorname{Spec}\mathbb{Z}/6 \subseteq \operatorname{Spec}\mathbb{Z}/12$. Neither of $(4)$ and $(6)$ contains the other.
2. Those with $F(0, y) = 0$ and $F_x(0, 0) = 0$. These are the elements of $(x^2, xy)$.
3. The ring is $k[x, y]/(x^2 + y^2 - 1, y - 1) = k[x]/(x^2)$. So the intersection is the point $(0, 1)$ with the horizontal direction. This holds in each characteristic.
4. For $\mathbb{Z}/6$ yes, of first order: the ideal is $(6)$, and $6^2 = 0$ in $\mathbb{Z}/12$. For $\mathbb{Z}/4$ no: the ideal $(4)$ is not nilpotent, since $4^2 = 16 = 4$. Also, $\operatorname{Spec}\mathbb{Z}/4$ has only one point.
:::

::: answer chk:aff-gallery
1. $\operatorname{Spec}\mathbb{Z}/30$ has the points $(2)$, $(3)$, $(5)$, and all $8$ subsets are open. Only $0$ is nilpotent. The ring $k[x]/(x^2(x - 1))$ is $k[\varepsilon] \times k$. Its spectrum has the points $(x)$ and $(x - 1)$, and all $4$ subsets are open. The nilpotent functions are the multiples of $x(x - 1)$. They are $0$ near $(x - 1)$, so they live at $(x)$.
2. The complement of $V(xy)$ is $D(xy)$. It is affine by @prop:aff-basic-affine, with the ring $k[x, y]_{xy} = k[x, x^{-1}, y, y^{-1}]$.
3. The ring is $k[x]_x = k[x, x^{-1}]$, which is larger than $k[x]$. The function $1/x$ has its pole at the point that was removed.
4. Yes. Since $1 = 3 - 2$, no prime contains $2$ and $3$. So the union is the whole space $\operatorname{Spec}\mathbb{Z}[x]$.
:::

::: answer chk:aff-fibres
1. The rings are $\mathbb{F}_p[x]/(x^2 - 2)$. Over $2$ it is $\mathbb{F}_2[x]/(x^2)$, a double point. Over $3$ the number $2$ is not a square, and the ring is $\mathbb{F}_9$, one point of degree $2$. Over $7$ we have $3^2 = 2$, and the ring is $\mathbb{F}_7 \times \mathbb{F}_7$, two points.
2. The ring is $k[x, y]/(xy - c)$. For $c \ne 0$ it is $k[x, x^{-1}]$, an integral domain. For $c = 0$ it is not, since $xy = 0$.
3. The rings are $\mathbb{F}_2$, $\mathbb{F}_3$, $0$ and $0$. So the fibres over $5$ and over $(0)$ are empty. The dimensions $1, 1, 0, 0$ are not all equal, so $\mathbb{Z}/12$ is not free, by @prop:aff-fibre-degree.
4. The fibres are all empty exactly when $\operatorname{Spec} B$ is empty, and this means $B = 0$.
:::

::: answer chk:aff-computing
1. Here $a_1f_2 - a_2f_1 = 3 - 2 = 1$, and $f_1f_2 = 6 = 0$ in $\mathbb{Z}/6$. So $N = 1$. A relation is $1 \cdot 2^2 + 5 \cdot 3^2 = 49 = 1$. So $b = 1 \cdot 1 \cdot 2 + 5 \cdot 1 \cdot 3 = 17 = 5$. Check: $5 \cdot 2 = 1$ in $\mathbb{Z}/3$ and $5 \cdot 3 = 1$ in $\mathbb{Z}/2$.
2. The numbers $4$ and $6$ have the common factor $2$, so $D(4)$ and $D(6)$ do not cover the point $(2)$. The fractions $2/4 = 3/6$ are equal, and they are not an integer.
3. Over $2$: the point $(2, x)$ of degree $1$ and multiplicity $2$. Over $3$: the point $(3, x^2 - 2)$ of degree $2$ and multiplicity $1$. Over $7$: the points $(7, x - 3)$ and $(7, x - 4)$, both of degree $1$ and multiplicity $1$.
4. The ring is $\mathbb{Z}/(3^2 + 1) = \mathbb{Z}/10 \cong \mathbb{Z}/2 \times \mathbb{Z}/5$. The curves meet over $2$ and over $5$.
:::

## Exercises

::: solution exr:aff-eighty-four
1. $84 = 2^2 \cdot 3 \cdot 7$. The zeros are $2$ of order $2$, and $3$ and $7$ of order $1$. The values at $5$, $11$ and $13$ are $4$, $7$ and $6$. The value at $(0)$ is $84 \in \mathbb{Q}$.
2. The number is $n = 2^a3^b7^c$ with $a, b, c \ge 1$, so it is a multiple of $42$. The multiples $42$ and $84$ have the values $2$ and $4$ at $5$. The next one is $126 = 2 \cdot 3^2 \cdot 7$, with the value $1$. So $n = 126$.
:::

::: solution exr:aff-real-points
1. Over $\mathbb{R}$ we have $f = (x - 1)(x + 1)(x^2 + 1)$. The zeros are $(x - 1)$ and $(x + 1)$ with the residue field $\mathbb{R}$, and $(x^2 + 1)$ with $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. Over $\mathbb{C}$ there are four zeros, the points $(x - a)$ with $a = 1, -1, i, -i$, all with the residue field $\mathbb{C}$.
2. At this point $x^2 = -x - 1$, so $x^3 = -x^2 - x = 1$. The value is $1$, although $x$ does not have the value $1$. The class of $x$ is a third root of $1$ in $\mathbb{C}$.
3. Write $f = c \prod_i g_i^{m_i}$ with different monic irreducible $g_i$. The closed points with $\operatorname{ord}_x(f) \ne 0$ are the $(g_i)$, with $\operatorname{ord} = m_i$ and $[\kappa : \mathbb{R}] = \deg g_i$. The sum is $\sum_i m_i\deg g_i = \deg f$.
:::

::: solution exr:aff-z12-open-sets
The point $(2)$ is in $D(f)$ when $f$ is odd, and $(3)$ is in $D(f)$ when $3$ does not divide $f$.

| $U$ | elements $f$ | functions on $U$ |
| --- | --- | --- |
| $\varnothing$ | $0, 6$ | $0$ |
| $\{ (3) \}$ | $2, 4, 8, 10$ | $\mathbb{Z}/3$ |
| $\{ (2) \}$ | $3, 9$ | $\mathbb{Z}/4$ |
| the whole space | $1, 5, 7, 11$ | $\mathbb{Z}/12$ |

Here $(\mathbb{Z}/12)_4 = \mathbb{Z}/3$ and $(\mathbb{Z}/12)_9 = \mathbb{Z}/4$. The idempotents are $0, 4, 9, 1$, one for each open set, as @prop:prsp-idempotents says, since every open set is closed too.
:::

::: solution exr:aff-value-fraction
1. At $(x - 2)$ the value is $5/2$. At $(x^2 - 2)$ we have $x^2 = 2$ and $1/x = x/2$ in $\mathbb{Q}[x]/(x^2 - 2)$, so the value is $3x/2$, or $\frac{3}{2}\sqrt{2}$ if we write $\sqrt{2}$ for the class of $x$.
2. The value is $0$ when $x^2 + 1 \in \mathfrak{p}$, so only at the point $(x^2 + 1)$, whose residue field is $\mathbb{Q}(i)$. The value is $2$ when $s - 2 = (x - 1)^2/x$ has the value $0$, so only at $(x - 1)$. At the generic point the value is $s$ itself, which is neither $0$ nor $2$.
:::

::: solution exr:aff-empty-basic
1. By @thm:prsp-nilradical an element is nilpotent exactly when its value is $0$ at all points. For $f$ this says that $D(f)$ is empty. Now look at $fs$. At the points outside $D(f)$ its value is $0$ because of $f$. At a point $x \in D(f)$ we have $f(x) \ne 0$, so $(fs)(x) = 0$ exactly when $s(x) = 0$. So $fs$ is nilpotent exactly when $s$ has the value $0$ on $D(f)$.
2. The function is $s/1 \in A_f$, and a fraction $s/1$ is $0$ exactly when a power of $f$ kills $s$.
3. The monomials $x^iy^j$ outside the ideal $(x^2, xy^3)$ form a basis. So $y^2x \ne 0$ and $y^3x = 0$, and the smallest $n$ is $3$. So $x$ is $0$ on $D(y)$. The space is the line $V(x)$, with $y$ as coordinate. At the origin, the only point outside $D(y)$, the germ of $x$ is not $0$: an element $s \notin (x, y)$ has a constant term $c \ne 0$, and $sx = cx + \dots \ne 0$. So $x$ is $0$ exactly on $D(y)$.
:::

::: solution exr:aff-product
1. Let $R = A \times B$, $e = (1, 0)$ and $e' = (0, 1)$. Then $e + e' = 1$ and $ee' = 0$, so $\operatorname{Spec} R$ is the disjoint union of the open sets $D(e)$ and $D(e')$. In the homomorphism $R \to A$ the image of $e$ is $1$, so it gives $R_e \to A$. This is onto. If $(a, b)/e^n$ goes to $0$, then $a = 0$ and $e(a, b) = 0$, so the fraction is $0$. Hence $R_e \cong A$, and by @prop:aff-basic-affine $D(e)$ is isomorphic to $\operatorname{Spec} A$. In the same way $D(e') \cong \operatorname{Spec} B$. For finite products use induction. The empty product is the zero ring, with the empty spectrum.
2. Let $R = \prod_{i \in I} A_i$ with infinite $I$, and let $e_i$ be the element with the entry $1$ at $i$ and $0$ elsewhere. As in part 1, $D(e_i)$ is $\operatorname{Spec} A_i$. The elements with finitely many nonzero entries form an ideal, and it is not $R$, since $1$ is not in it. So it lies in a maximal ideal $\mathfrak{m}$. All $e_i$ are in $\mathfrak{m}$, so the point $\mathfrak{m}$ is in none of the sets $D(e_i)$.
:::

::: solution exr:aff-injective
1. If $f^\flat$ is injective, then so is the map $\varphi$ on global functions. Conversely, let $\varphi$ be injective, and let $a \in A$. The map $f^\flat$ on $D(a)$ is $A_a \to B_{\varphi(a)}$. If $c/a^n$ goes to $0$, then $\varphi(a)^m\varphi(c) = 0$ for some $m$. So $\varphi(a^mc) = 0$ and $a^mc = 0$, and $c/a^n = 0$. Let $s$ be a section over any open set $U$ with $f^\flat(s) = 0$. Then $s$ is $0$ on each $D(a) \subseteq U$, so $s = 0$.
2. Suppose that $D(a)$ does not meet the image. Then $f^{-1}(D(a)) = D(\varphi(a))$ is empty, and $\varphi(a)$ is nilpotent. Since $\varphi$ is injective, $a$ is nilpotent and $D(a)$ is empty. So the image is dense. The converse is false. The quotient map $k[\varepsilon] \to k$ gives a homeomorphism, and it is not injective. (If $A$ is reduced, the converse is true: for $a \in \ker\varphi$ the set $D(a)$ does not meet the image, so it is empty and $a = 0$.)
:::

::: solution exr:aff-contact
1. With $y = x^2$ the ring is $k[x]/(x^3 - x^2) = k[x]/(x^2(x - 1)) \cong k[x]/(x^2) \times k$. The origin is the point $x = 0$, and its local ring is $k[x]/(x^2)$. It has the ideals $0 \subset (x) \subset (1)$, so its length is $2$. The other point is $(1, 1)$, with the local ring $k$.
2. With $y = F(x)$ the ring is $k[x]/(F - G)$. Write $F - G = x^mH$ with $H(0) \ne 0$ and $m \ge 1$. Then the local ring at $x = 0$ is $k[x]_{(x)}/(x^mH) = k[x]/(x^m)$, since $H$ is a unit in $k[x]_{(x)}$. Its length is $m$, the order of the zero of $F - G$ at $0$.
:::

::: solution exr:aff-reducible-curve
We have $4x - 2 = 2(2x - 1)$. The ideals $(2)$ and $(2x - 1)$ of $\mathbb{Z}[x]$ have the sum $(1)$, because $1 = x \cdot 2 - (2x - 1)$. So their intersection is their product, and by @thm:rcrt-crt
$$ B \cong \mathbb{Z}[x]/(2) \times \mathbb{Z}[x]/(2x - 1) \cong \mathbb{F}_2[x] \times \mathbb{Z}[1/2] . $$
By @exr:aff-product the spectrum is the disjoint union of two pieces. The first one is the whole fibre over $2$: the points $(2)$ and $(2, g)$ with $\bar g \in \mathbb{F}_2[x]$ irreducible. The second one is the curve $V(2x - 1)$: the points $(2x - 1)$ and $(p, 2x - 1)$ for all odd primes $p$. The idempotent $e = 2x$ is $0$ in $\mathbb{F}_2[x]$ and $1$ in $\mathbb{Z}[1/2]$. Check: $e^2 - e = 2x(2x - 1) = x(4x - 2) = 0$ in $B$.
:::

::: solution exr:aff-infinite-cover
1. The relation $1 = \sum_i c_if_i$ has finitely many terms, so there is a finite $J \subseteq I$ such that the $f_j$ with $j \in J$ generate the unit ideal. If $m \in M$ goes to $0$ in all $M_{f_i}$, then $m = 0$ by the theorem for $J$. Now let $(m_i)_{i \in I}$ go to $0$ in all $M_{f_if_{i'}}$. The theorem for $J$ gives $m \in M$ with $m/1 = m_j$ in $M_{f_j}$ for all $j \in J$. Let $i \in I$. We have to show that $n = m/1 - m_i$ is $0$ in $M_{f_i}$. For $j \in J$ the image of $n$ in $M_{f_if_j}$ is the difference of the images of $m_j$ and $m_i$, and this is $0$. So $n$ goes to $0$ in $(M_{f_i})_{f_j}$ for all $j \in J$. By the injectivity for the module $M_{f_i}$ and the family $J$ we get $n = 0$.
2. For $M = k[x]/(x)$ we have $M_x = 0$, so $M \to M_x$ is not injective. For $M = k[x]$ the second map $M_x \to M_{x^2}$ is the difference of two equal maps, so it is $0$, and its kernel is $k[x, x^{-1}]$. The image of the first map is $k[x]$. So the sequence is not exact in the middle.
:::

::: solution exr:aff-punctured-ring
1. A function on $U$ is a pair of $g \in A[x, y]_x$ and $h \in A[x, y]_y$ with the same image in $A[x, y]_{xy}$. The ring $A[x, y]_{xy}$ is a free $A$-module with the basis $x^iy^j$, $i, j \in \mathbb{Z}$. The elements $x$ and $y$ are no zero divisors in $A[x, y]$, so the two rings $A[x, y]_x$ and $A[x, y]_y$ are subrings. The first is spanned by the monomials with $j \ge 0$, and the second by those with $i \ge 0$. An element of both has only monomials with $i, j \ge 0$, since its coordinates in the basis are unique. So $g = h \in A[x, y]$. The restriction is injective, since $A[x, y] \to A[x, y]_{xy}$ is injective.
2. Only for $A = 0$. If $U$ is affine, then the inclusion $U \to X$ is a morphism of affine schemes that is an isomorphism on global functions. So it is an isomorphism (@cor:aff-duality), and $V(x, y) = X \setminus U$ is empty. But $V(x, y)$ is homeomorphic to the spectrum of $A[x, y]/(x, y) = A$. So $A = 0$. For $A = 0$ the set $U$ is empty, and it is affine.
:::

::: solution exr:aff-quasi-compact
1. The set $U$ is a union of basic open sets. If $U$ is quasi-compact, finitely many of them are enough. Conversely, each $D(f)$ is quasi-compact (@exr:prsp-basic-open), and a finite union of quasi-compact sets is quasi-compact. The complement of $D(f_1) \cup \dots \cup D(f_n)$ is $V(f_1, \dots, f_n)$, and this gives the last equivalence.
2. Let $e_n$ be the sequence with the only entry $1$ at the place $n$. The ideal $I$ is generated by all $e_n$, so $U = \bigcup_n D(e_n)$. As in @exr:aff-product, $D(e_n) = \operatorname{Spec}\mathbb{F}_2$ is one point, and $D(e_n) \cap D(e_m) = D(0) = \varnothing$ for $n \ne m$. So $U$ is an infinite set in which each point is open. The cover by its points has no finite subcover.
3. By the sheaf condition a function on $U$ is a family of functions on the disjoint sets $D(e_n)$, that is, a family of elements $a_n \in A_{e_n} = \mathbb{F}_2$. So $\Gamma(U, \mathcal{O}) = \prod_n \mathbb{F}_2 = A$, and the restriction of $a \in A$ to $D(e_n)$ is $a_n$.
:::

::: solution exr:aff-ultrafilters
1. Each element of $A$ is $1_P$ for exactly one $P$. We have $1_P1_Q = 1_{P \cap Q}$ and $1_P + 1_Q = 1_{P \triangle Q}$, where $P \triangle Q$ is the set of the elements in exactly one of $P$ and $Q$.

   Let $\mathfrak{p}$ be a prime and $F = \{ P : 1_P \notin \mathfrak{p} \}$. If $P, Q \in F$, then $1_P1_Q \notin \mathfrak{p}$, so $P \cap Q \in F$. If $P \in F$ and $P \subseteq Q$, then $1_P = 1_P1_Q \notin \mathfrak{p}$, so $1_Q \notin \mathfrak{p}$ and $Q \in F$. For $P' = \mathbb{N} \setminus P$ we have $1_P1_{P'} = 0 \in \mathfrak{p}$ and $1_P + 1_{P'} = 1 \notin \mathfrak{p}$. So exactly one of the two elements is in $\mathfrak{p}$. Hence $F$ is an ultrafilter.

   Conversely, let $F$ be an ultrafilter and $\mathfrak{p} = \{ 1_P : P \notin F \}$. One of $\mathbb{N}$ and $\varnothing$ is in $F$, so $\mathbb{N} \in F$ by the second property, and $\varnothing \notin F$. So $0 \in \mathfrak{p}$ and $1 \notin \mathfrak{p}$. If $P, Q \notin F$, then their complements are in $F$, so the complement of $P \cup Q$ is in $F$, and $P \cup Q \notin F$. Then the smaller set $P \triangle Q$ is not in $F$. If $P \notin F$, then $P \cap Q \notin F$ for all $Q$. So $\mathfrak{p}$ is an ideal. If $P, Q \in F$, then $P \cap Q \in F$, so $\mathfrak{p}$ is prime. The two constructions are inverse to each other.
2. The ultrafilters in $D(1_P)$ are those that contain $P$. For $n \in \mathbb{N}$ the evaluation $A \to \mathbb{F}_2$ at $n$ has a prime kernel, and it belongs to the ultrafilter of all sets that contain $n$. An ultrafilter $F$ with $\{ n \} \in F$ is this one: for $P$ with $n \notin P$ the complement of $P$ contains $\{ n \}$, so it is in $F$. The functions $1_P$ with finite $P$ form an ideal that does not contain $1$. A maximal ideal that contains it gives an ultrafilter without finite sets, and this one belongs to no $n$.
:::

::: solution exr:aff-unit-counit
1. The unit $u_X$ belongs to the identity of $\Gamma(X, \mathcal{O}_X)$. By @eq:aff-point-map it sends $x$ to the prime ideal of all global functions $s$ with $s(x) = 0$. The counit is a morphism from $\Gamma(\operatorname{Spec} A, \mathcal{O})$ to $A$ in the opposite category, that is, a homomorphism $A \to \Gamma(\operatorname{Spec} A, \mathcal{O})$. It belongs to the identity of $\operatorname{Spec} A$, so it is the identification of @thm:aff-structure-sheaf, an isomorphism.

   For the first identity, the composite $\Gamma(X) \to \Gamma(\operatorname{Spec}\Gamma(X)) \to \Gamma(X)$ of the counit with $u_X^\flat$ is the identity by the definition of $u_X$. For the second, the composite of $u_{\operatorname{Spec} A} : \operatorname{Spec} A \to \operatorname{Spec}\Gamma(\operatorname{Spec} A)$ with the morphism of spectra of the counit $A \to \Gamma(\operatorname{Spec} A)$ is a morphism $\operatorname{Spec} A \to \operatorname{Spec} A$. On global functions it is the identity of $A$. By @cor:aff-duality it is the identity.
2. Here $\Gamma(X, \mathcal{O}_X)$ is the ring $A$ of all functions $\mathbb{N} \to \mathbb{F}_2$, and $u_X$ sends $n$ to the kernel of the evaluation at $n$. By @exr:aff-ultrafilters this is the only point for which $\{ n \}$ is in the ultrafilter, so it is the open set $D(1_{\{ n \}})$. Hence $u_X$ sends every subset of $X$ to an open set, and it is an open map. It is injective and not surjective. It is an isomorphism onto the open set $U$ of @exr:aff-quasi-compact.
:::

::: solution exr:aff-hausdorff
1. In a Hausdorff space each point is closed, and the closed points of $\operatorname{Spec} A$ are the maximal ideals. So each prime is maximal. Conversely, let each prime be maximal. The nilradical $\mathfrak{n}$ lies in all primes, so $\operatorname{Spec} A/\mathfrak{n} \to \operatorname{Spec} A$ is a homeomorphism (@prop:prsp-functorial), and we may assume that $A$ is reduced. Let $\mathfrak{p} \ne \mathfrak{q}$ be primes. Since $\mathfrak{p}$ is maximal, it is not contained in $\mathfrak{q}$, and there is $f \in \mathfrak{p}$ with $f \notin \mathfrak{q}$. By @exr:prsp-reduced-dim-zero the open set $D(f)$ is also closed. So $D(f)$ and its complement are disjoint open sets that contain $\mathfrak{q}$ and $\mathfrak{p}$.
2. Let $\mathfrak{p}$ be a prime. The primes of $A_{\mathfrak{p}}$ are the primes of $A$ inside $\mathfrak{p}$, so $\mathfrak{p}A_{\mathfrak{p}}$ is the only one. By @thm:prsp-nilradical all its elements are nilpotent. But a localization of a reduced ring is reduced: if $(a/s)^n = 0$, then $ta^n = 0$ for some $t \notin \mathfrak{p}$, so $(ta)^n = 0$, $ta = 0$ and $a/s = 0$. So $\mathfrak{p}A_{\mathfrak{p}} = 0$, and $A_{\mathfrak{p}}$ is a field.

   The ring $A$ need not be a product of fields. Take the ring $A$ of the sequences in $\mathbb{F}_2$ that are constant from some place on. It is reduced. Every element satisfies $a^2 = a$, so each quotient $A/\mathfrak{p}$ is a domain with $a(a - 1) = 0$ for all $a$. This is $\mathbb{F}_2$, and all primes are maximal. If $A$ were a product of fields, the product would be infinite, since a finite product of fields has finitely many idempotents and $A$ has infinitely many. An infinite product of fields is uncountable, but $A$ is countable.
:::

::: solution exr:aff-finite-space
We show by induction on the number of points that there is a $\mathbb{Q}$-algebra $A$ with $\operatorname{Spec} A \cong X$. For $X = \varnothing$ take $A = 0$.

*The point $w$.* Let $X$ be nonempty. For $x, y \in X$ write $x \le y$ if $y$ is in the closure of $x$. This is a partial order, since $X$ is a $T_0$ space. Let $w$ be a minimal element. No other point has $w$ in its closure. So $X' = X \setminus \{ w \}$ is the union of the closures of its points, which are finitely many closed sets. Hence $X'$ is closed and $\{ w \}$ is open. By induction there are a $\mathbb{Q}$-algebra $C$ and a homeomorphism $X' \cong \operatorname{Spec} C$. Let $F$ be the closure of $w$ without the point $w$. This is a closed subset of $X'$, so $F = V(J)$ for the ideal $J = \bigcap_{\mathfrak{p} \in F}\mathfrak{p}$ of $C$. Let $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ be the minimal elements of $F$. Then $J = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r$, and $C/J$ is a subring of the product of the fields $\kappa(\mathfrak{p}_i)$.

*A domain with finitely many maximal ideals.* There is a field $E$ that contains a copy of each $\kappa(\mathfrak{p}_i)$. For this take the tensor product of the $\kappa(\mathfrak{p}_i)$ over $\mathbb{Q}$, which is not $0$, and divide by a maximal ideal. So we have a homomorphism $\delta : C \to E^r$ with the kernel $J$. Let $a_1, \dots, a_r \in \mathbb{Q}$ be different numbers, and let $B \subseteq E(t)$ be the ring of all fractions $g/h$ with $g, h \in E[t]$, $h \ne 0$ and $h(a_i) \ne 0$ for all $i$. The evaluation $\operatorname{ev} : B \to E^r$, $b \mapsto (b(a_1), \dots, b(a_r))$ is onto, by interpolation. Let $I$ be its kernel. The ring $B$ is a localization of the principal ideal domain $E[t]$. So its primes are $(0)$ and the $(t - a_i)$. For $r = 0$ this means $B = E(t)$ and $I = B$.

*The ring.* Let
$$ A = \{ (c, b) \in C \times B : \delta(c) = \operatorname{ev}(b) \} . $$
This is a $\mathbb{Q}$-algebra. The projection $A \to C$ is onto, because $\operatorname{ev}$ is onto, and its kernel is $I_1 = 0 \times I$. The projection $A \to B$ has the kernel $J_1 = J \times 0$ and the image $D = \{ b \in B : \operatorname{ev}(b) \in \delta(C) \}$, a domain that contains $I$. Since $I_1J_1 = 0$, each prime of $A$ contains $I_1$ or $J_1$. So $\operatorname{Spec} A$ is the union of two closed subsets,
$$ \operatorname{Spec} A = V(I_1) \cup V(J_1) , \qquad V(I_1) \cong \operatorname{Spec} C \cong X' , \qquad V(J_1) \cong \operatorname{Spec} D . $$

*The primes of $D$.* The primes that contain $I$ are the primes of $D/I \cong \delta(C) \cong C/J$. They form the set $F$. Let $\mathfrak{q}$ be a prime of $D$ that does not contain $I$, and let $f \in I \setminus \mathfrak{q}$. Then $D_f = B_f$, since $b/f^n = bf/f^{n + 1}$ and $bf \in I \subseteq D$. As $f \ne 0$ is in all ideals $(t - a_i)$, the only prime of $B_f$ is $(0)$. So $\mathfrak{q} = (0)$. Conversely, $(0)$ does not contain $I$, because $I \ne 0$: for $r \ge 1$ the product of the $t - a_i$ is in $I$, and for $r = 0$ we have $I = B \ne 0$. So $\operatorname{Spec} D = F \cup \{ (0) \}$, and the closure of $(0)$ is all of $\operatorname{Spec} D$.

*The space.* The intersection $V(I_1) \cap V(J_1) = V(I_1 + J_1)$ belongs to the ring $A/(I_1 + J_1) \cong C/J$. So it is the set $F$, in $\operatorname{Spec} C$ and in $\operatorname{Spec} D$. Send $w$ to the point $(0)$ of $\operatorname{Spec} D$, and $X'$ to $V(I_1)$. This is a bijection $X \to \operatorname{Spec} A$. A subset of $\operatorname{Spec} A$ is closed exactly when its intersections with $V(I_1)$ and $V(J_1)$ are closed. A subset of $X$ is closed exactly when its intersections with $X'$ and with the closure $F \cup \{ w \}$ of $w$ are closed. On $X'$ and $V(I_1)$ the closed sets correspond by the choice of $C$. On $F \cup \{ w \}$ the closed sets are the whole set and the closed subsets of $F$, and the same is true for $\operatorname{Spec} D$. So the bijection is a homeomorphism.
:::

::: solution exr:aff-five-fractions
The calls are in the tests `TestGlueFiveIntegers`, `TestGlueFivePolynomials` and `TestGlueFivePoints`.

1. The result is $b = 17$, with $N = 0$. A relation that you can check by hand is $1155 - 770 - 2 \cdot 462 + 330 + 210 = 1$. It gives $19635 - 13090 - 2 \cdot 7854 + 5610 + 3570 = 17$. No fraction can be left out. The denominators are $2310/p$ for $p = 2, 3, 5, 7, 11$, and four of them have a common prime factor. So four of the sets do not cover $\operatorname{Spec}\mathbb{Z}$, and the program reports this.
2. Both results are $g = 5x^3 + x^2 + 3$, and $N = 0$. On the line the fractions $gf_i/f_i$ are all equal to $g$. On the closed subscheme, which has the five points $0, \dots, 4$, the open set $D(f_i)$ is the one point $x = i$, and the fraction $v_if_i/f_i$ is the constant $v_i$ there. The numbers $v_i$ are the values $g(0) = 3$, $g(1) = 9 = 2$, $g(2) = 47 = 5$, $g(3) = 147 = 0$ and $g(4) = 339 = 3$. Only one polynomial of degree at most $4$ has these five values. So gluing is interpolation, and the sum $\sum_i c_if_iv_i$ with constants $c_i = 1/f_i(i)$ is the formula of Lagrange.
3. The result is $b = 22313$, with $N = 0$. The set $D(f_i)$ is the point of the prime that divides $q_i$, and its ring is $\mathbb{Z}/q_i$. So $b$ solves $b \equiv 1 \pmod 8$, $b \equiv 2 \pmod 9$, $b \equiv 3 \pmod 5$, $b \equiv 4 \pmod 7$ and $b \equiv 5 \pmod{11}$, and it is the only solution from $0$ to $27719$.
:::

::: solution exr:aff-lean
A point $x$ is in $D(fg)$ when $fg \notin \mathfrak{p}_x$. If $f \in \mathfrak{p}_x$ or $g \in \mathfrak{p}_x$, then $fg \in \mathfrak{p}_x$, because $\mathfrak{p}_x$ is an ideal. If $fg \in \mathfrak{p}_x$, then $f \in \mathfrak{p}_x$ or $g \in \mathfrak{p}_x$, because it is prime.

```lean
import Mathlib.RingTheory.Spectrum.Prime.Topology

open PrimeSpectrum in
example (R : Type*) [CommRing R] (f g : R) :
    basicOpen (f * g) = basicOpen f ⊓ basicOpen g := by
  ext x
  constructor
  · intro h
    exact ⟨fun hf => h (x.asIdeal.mul_mem_right g hf),
      fun hg => h (x.asIdeal.mul_mem_left f hg)⟩
  · rintro ⟨hf, hg⟩ h
    exact (x.isPrime.mem_or_mem h).elim hf hg
```
:::
