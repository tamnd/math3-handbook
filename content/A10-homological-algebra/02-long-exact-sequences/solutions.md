---
title: Solutions
---

## Check yourself

::: answer chk:lexh-opening
1. $H_0(C) = \mathbb{Z}/3$ and $H_1(C) = 0$. Modulo $2$ the map $3$ is an isomorphism, so the homology of $C/2C$ is $0$. Modulo $3$ the map is $0$, so $C/3C$ has the homology $\mathbb{Z}/3$ in both degrees.
2. The ranks give $1 - 0 + 0 = 1$, and the dimensions give $1 - 1 + 1 = 1$. By @prop:chcx-euler both are the alternating sum of the ranks of the terms: the rank of $C_i$ is the dimension of $C_i/2C_i$.
:::

::: answer chk:lexh-sequence
1. It is $0$. Take $a = 0$. This is a part of the exactness at $H^i(C)$.
2. $\delta\colon H^i(C) \to H^{i+1}(A)$ is an isomorphism for every $i$, since its neighbors are $0$.
3. All three complexes are acyclic, so $\delta$ is the morphism $0 \to 0$.
:::

::: answer chk:lexh-bockstein
1. By @eq:lexh-bockstein, $H^3(C/4C) \cong (\mathbb{Z}/6)/4(\mathbb{Z}/6)$ and $H^2(C/4C) \cong {}_4(\mathbb{Z}/6) = \{0, 3\}$. Both have order $\gcd(4, 6) = 2$. The other groups are $0$.
2. Otherwise $n\colon C \to C$ is not mono. For $C = \mathbb{Z}/2$ and $n = 2$ we have $C/2C = C$, so $H^{-1}(C/2C) = 0$. But ${}_2H^0(C) = \mathbb{Z}/2$.
3. $dc = 4 \cdot 1$, so $\delta[c] = 1$, and $\delta\colon \mathbb{Z}/4 \to \mathbb{Z}/4$ is an isomorphism. The reduction $\mathbb{Z}/4 \to H^1(C/4C) = \mathbb{Z}/4$ is also one. So $\beta$ is an isomorphism.
:::

::: answer chk:lexh-cone
1. They are $A[1]$ and $A$.
2. $\operatorname{cone}(f)$ is $\mathbb{Z} \xrightarrow{-2} \mathbb{Z} \to \mathbb{Z}/2$ in the degrees $-2, -1, 0$. It is acyclic. It is not contractible, since $f$ is not a homotopy equivalence. We also see it directly: the map onto $\mathbb{Z}/2$ has no section.
3. Then $d^2(a, b) = (0,\ fda + dfa) = (0,\ 2fda)$, and this is not $0$ in general.
:::

::: answer chk:lexh-ses-cone
1. It is $0$. The quotient $B/f(A)$ is quasi-isomorphic to $\operatorname{cone}(f)$, and this is acyclic.
2. $\theta = rds = rsd = 0$, so $\delta = 0$ in the abelian case.
3. For $A = 0$ the cylinder is $B$. For $B = 0$ it is $\operatorname{cone}(1_A)[-1]$ up to the signs: the terms are $A^i \oplus A^{i+1}$ and $d(a, a') = (da - a',\ -da')$. It is contractible, since it is homotopy equivalent to $B = 0$.
:::

::: answer chk:lexh-rotation
1. Here $f\colon 0 \to B$, $\operatorname{cone}(f) = B$ and $\iota = 1_B$. The theorem says that $\operatorname{cone}(1_B)$ is homotopy equivalent to $0$.
2. $[\mathbb{Z}, C[i]] = H^i(C)$. So it is $0 \to H^{-1}(\operatorname{cone}(f)) \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to H^0(\operatorname{cone}(f)) \to 0$.
3. Take $X = A$ and $n = 0$. The composite $[A, A] \to [A, B] \to [A, \operatorname{cone}(f)]$ is $0$, and it sends $1_A$ to $\iota f$. The homotopy is $s(a) = (a, 0)$: $ds(a) + sd(a) = (-da, fa) + (da, 0) = (0, fa)$.
:::

::: answer chk:lexh-mayer-vietoris
1. Then $P = \ker f$ and $f$ is epi. We get the long exact sequence of $0 \to \ker f \to B \to D \to 0$.
2. Now $z = b - c$ with $b = -e_{02}$ and $c = -(e_{01} + e_{12})$. So $db = v_0 - v_2$ and $\delta[z] = [v_0 - v_2]$. The class changes its sign.
3. By the long exact sequences, $H^i(A) \cong H^i(B)$ and $H^i(C/A) \cong H^i(C/B)$ for all $i$.
:::

## Exercises

::: solution exr:lexh-mod-three
The quotient $H^0(C)/3H^0(C)$ is $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, and ${}_3H^0(C) = \{0, 3, 6\} \cong \mathbb{Z}/3$. By @eq:lexh-bockstein, $H^0(C/3C) \cong (\mathbb{Z}/3)^2$, since ${}_3H^1(C) = 0$, and $H^{-1}(C/3C) \cong \mathbb{Z}/3$. The other groups are $0$.
:::

::: solution exr:lexh-zero-map
For $f = 0$ the differential is $d(a, b) = (-da, db)$. This is the differential of $A[1] \oplus B$. In @eq:lexh-cone-long the morphisms $H(f)$ are $0$, so the sequence breaks into short exact sequences $0 \to H^i(B) \to H^i(A[1]) \oplus H^i(B) \to H^{i+1}(A) \to 0$, with the inclusion and the projection.
:::

::: solution exr:lexh-cone-iso
Let $h(a, b) = (f^{-1}b, 0)$. Then $dh(a, b) = (-df^{-1}b,\ b)$ and $hd(a, b) = (f^{-1}(fa + db),\ 0) = (a + df^{-1}b,\ 0)$. The sum is $(a, b)$.
:::

::: solution exr:lexh-acyclic-term
All $H^i(A)$ vanish. So $H^i(B) \to H^i(C)$ is an isomorphism for every $i$, and $B \to C$ is a quasi-isomorphism. If only $H^0(A)$ may be nonzero, then $H^i(B) \cong H^i(C)$ for $i \neq -1, 0$, and there is an exact sequence $0 \to H^{-1}(B) \to H^{-1}(C) \to H^0(A) \to H^0(B) \to H^0(C) \to 0$.
:::

::: solution exr:lexh-natural
Let $c\colon X \to C^i$ be a cocycle, and choose $p$, $b$ and $a$ as in @eq:lexh-chase. Write $f'$ and $g'$ for the morphisms of the second sequence. Then $\gamma c$ is a cocycle of $C'$, $g'\beta b = \gamma gb = \gamma cp$, and $f'\alpha a = \beta fa = \beta db = d\beta b$. By @prop:lexh-delta-formula for the second sequence, $\delta'[\gamma c]p = [\alpha a] = H(\alpha)[a] = H(\alpha)\delta[c]p$. Since $p$ is epi, $\delta' H(\gamma)[c] = H(\alpha)\delta[c]$. With the inclusion of $Z^i(C)$ for $c$, whose class is epi, the claim follows. The other squares commute because $H^i$ is a functor.
:::

::: solution exr:lexh-homotopic-cones
1. We compute $du(a, b) = (-d\alpha a,\ f'\alpha a + d\beta b + dta)$ and $ud(a, b) = (-\alpha da,\ \beta fa + \beta db - tda)$. The first components agree. The difference of the second ones is $(\beta f - f'\alpha - dt - td)a = 0$. Also $u(0, b) = (0, \beta b)$, and the first component of $u(a, b)$ is $\alpha a$.
2. Let $f - f' = dt + td$. Take $\alpha = 1$ and $\beta = 1$. Then $u(a, b) = (a,\ b + ta)$ is a morphism $\operatorname{cone}(f) \to \operatorname{cone}(f')$, and $(a, b) \mapsto (a,\ b - ta)$ is its inverse in each degree.
:::

::: solution exr:lexh-composite
The square with $\alpha = e$ and $\beta = 1_B$ commutes, since $1_B \circ (fe) = f \circ e$. So $u(a', b) = (ea', b)$ is a morphism $\operatorname{cone}(fe) \to \operatorname{cone}(f)$, by @exr:lexh-homotopic-cones with $t = 0$. For every $X$ it gives a morphism between the long exact sequences @eq:lexh-hom-out of $fe$ and $f$. It is $[X, e[n]]$ on the terms with $A'$ and $A$ and the identity on the terms with $B$, and these are bijective. By the five lemma, $[X, \operatorname{cone}(fe)] \to [X, \operatorname{cone}(f)]$ is bijective for every $X$. By the Yoneda lemma $u$ is an isomorphism in $\mathsf{K}(\mathcal{A})$. For $gf$ use $\alpha = 1_A$ and $\beta = g$, so $u(a, b) = (a, gb)$, in the same way.
:::

::: solution exr:lexh-euler
1. In the long exact sequence each group stands between two groups of the other two complexes. So $\dim H^i(B) \leq \dim H^i(A) + \dim H^i(C)$, and similar bounds hold for the other two. This gives the finiteness. The long exact sequence is then a bounded exact complex of finite dimensional spaces. Put $H^i(A)$, $H^i(B)$ and $H^i(C)$ in the degrees $3i$, $3i + 1$ and $3i + 2$. By @prop:chcx-euler the alternating sum of the dimensions is $0$. Since $(-1)^{3i} = (-1)^i$, this says $\chi(A) - \chi(B) + \chi(C) = 0$.
2. Apply part 1 to @eq:lexh-cone-ses. We have $\chi(A[1]) = \sum_i (-1)^i \dim H^{i+1}(A) = -\chi(A)$.
:::

::: solution exr:lexh-filtered
1. Write $u_j\colon A_j \to B_j$ and $v_j\colon B_j \to C_j$, and $u$, $v$ for the colimits. The colimit of modules has the underlying set of the colimit of sets, so @prop:lim-filtered-set applies. We have $vu = 0$, since every element of $\operatorname{colim} A_j$ comes from some $A_j$. Let $y \in \operatorname{colim} B_j$ satisfy $v(y) = 0$. It comes from some $y_j \in B_j$, and $v_j(y_j)$ becomes $0$ in some $C_k$ under a morphism $j \to k$. Let $y_k$ be the image of $y_j$ in $B_k$. Then $v_k(y_k) = 0$, so $y_k = u_k(x_k)$, and $y = u(x)$ for the class $x$ of $x_k$.
2. The functors $J \to \mathsf{Mod}_R$ form an abelian category in which exactness is tested at each $j$ (@prop:abc-functor-category). By part 1 the functor $\operatorname{colim}$ from it to $\mathsf{Mod}_R$ is exact. A functor $j \mapsto C_j$ to complexes is a complex in the functor category, with the cohomology $j \mapsto H^i(C_j)$. So @prop:chcx-exact-functors gives the isomorphism.
3. The colimit of the short exact sequences is a short exact sequence by part 1, and part 2 identifies the groups. For $\delta$ use @prop:lexh-natural for the morphism from the sequence of index $j$ to the colimit. So $\delta$ of the colimit agrees with the colimit of the $\delta_j$ on every class that comes from some $H^i(C_j)$, and these are all classes.
:::

::: solution exr:lexh-two-of-three
By @prop:lexh-natural the morphism gives a commutative diagram of two long exact sequences. Let $\alpha$ and $\gamma$ be quasi-isomorphisms. The five terms $H^{i-1}(C)$, $H^i(A)$, $H^i(B)$, $H^i(C)$, $H^{i+1}(A)$ have isomorphisms on all places except the middle, so @thm:chcx-five gives the middle one. The other two cases use five neighbors around $H^i(C)$ and around $H^i(A)$.

For the example take $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ in degree $0$, and multiplication by $2$ on all three groups. It is $0$ on $\mathbb{Z}/2$, and it sends $1$ to $2$ in $\mathbb{Z}/4$.
:::

::: solution exr:lexh-not-split
1. Let $s'$ and $r'$ be another choice. Then $g(s' - s) = 0$, so $s' - s = fr(s' - s) = fu$ with $u = rs'$. From $fr' = 1 - s'g = fr - fug$ we get $r' = r - ug$. Conversely, these formulas satisfy @eq:lexh-split: for instance $r's' = rs + rfu - ugs - ugfu = u - u = 0$. By @eq:lexh-ds, $f\theta' = ds' - s'd = f\theta + f(du - ud)$, so $\theta' = \theta + du - ud$.
2. By @eq:lexh-ds, $s'$ commutes with $d$ exactly when $\theta' = 0$, that is when $\theta = -(du - ud) = d_{A[1]}u + ud$. This says that $u$, read as a family $C^i \to A[1]^{i-1}$, is a homotopy from $0$ to $\theta$.
3. The sequence is @eq:lexh-cone-ses for $f = 1_{\mathbb{Z}}$, so it splits in each degree. If it split as a sequence of complexes, then $\operatorname{cone}(1_{\mathbb{Z}}) \cong \mathbb{Z} \oplus \mathbb{Z}[1]$ would have nonzero cohomology. But it is contractible.
:::

::: solution exr:lexh-hexagon
1. The proof of @thm:lexh-long-exact works with $i$ modulo $2$: @eq:chcx-four-term and the snake lemma use only $d^2 = 0$ in neighboring degrees. We get the exact hexagon $H^0(A) \to H^0(B) \to H^0(C) \to H^1(A) \to H^1(B) \to H^1(C) \to H^0(A)$.
2. In an exact hexagon of finite groups $G_1, \dots, G_6$ let $k_j$ be the order of the image of $G_{j-1} \to G_j$. Then $|G_j| = k_j k_{j+1}$, with $k_7 = k_1$. So $|G_1||G_3||G_5| = k_1 \cdots k_6 = |G_2||G_4||G_6|$. That is $|H^0(A)|\,|H^0(C)|\,|H^1(B)| = |H^0(B)|\,|H^1(A)|\,|H^1(C)|$, and this is the claim.
3. Let $z_i$ and $b_i$ be the orders of the kernel and the image in $C^i$. Then $|C^0| = z_0 b_1$ and $|C^1| = z_1 b_0$. In general $h(C) = (z_0/b_0)/(z_1/b_1) = z_0b_1/(z_1b_0) = |C^0|/|C^1|$. This is $1$ only when $C^0$ and $C^1$ have the same order. So the claim needs this hypothesis.
:::

::: solution exr:lexh-triple
Part 1. The exactness is @lem:chcx-three-by-three, part 1, for the columns $0 \to A \to A \to 0 \to 0$, $0 \to B \to C \to C/B \to 0$ and $0 \to B/A \to C/A \to C/B \to 0$.
:::
