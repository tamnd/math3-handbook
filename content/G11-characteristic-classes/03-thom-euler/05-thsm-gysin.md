---
title: The Gysin sequence
---

Let $E$ be an oriented bundle of rank $k \geq 1$ over a base $B$, with a metric. The sphere bundle $S(E)$ has the projection $p = \pi|_{S(E)} \colon S(E) \to B$, and each fibre of $p$ is a sphere $S^{k-1}$. In this section we compare the cohomology of $S(E)$ with that of $B$. The Euler class controls the difference, and in good cases it gives the whole ring $H^*(B)$.

Let $R$ be a commutative ring with $1$. We use the name $e(E)$ also for the image of $e(E)$ in $H^k(B; R)$. This image is $s_0^* j^* u_E$ for the reduction of $u_E$ to $R$, since reduction of coefficients commutes with the maps $s_0^*$ and $j^*$.

::: theorem thm:thsm-gysin (Gysin sequence) {lean="none: Mathlib has no singular cohomology and no Euler class"}
Let $E$ be an oriented bundle of rank $k \geq 1$ over a base $B$, with a metric, and let $R$ be a commutative ring with $1$. There are maps $p_! \colon H^{n}(S(E); R) \to H^{n-k+1}(B; R)$ such that the sequence
$$ \cdots \to H^{i}(B; R) \xrightarrow{\ \cup e(E)\ } H^{i+k}(B; R) \xrightarrow{\ p^*\ } H^{i+k}(S(E); R) \xrightarrow{\ p_!\ } H^{i+1}(B; R) \to \cdots $$ {#eq:thsm-gysin}
is exact, where the first map is $x \mapsto x \cup e(E)$. If $E$ is not oriented, the same holds for $R = \mathbb{Z}/2$, with $e_2(E)$ in place of $e(E)$.
:::

::: proof
We start from the exact sequence of the pair $(E, E_0)$, part 2 of @thm:coh-cohomology-axioms, with coefficients in $R$:
$$ \cdots \to H^{n}(E, E_0) \xrightarrow{\ j^*\ } H^{n}(E) \xrightarrow{\ \iota^*\ } H^{n}(E_0) \xrightarrow{\ \delta\ } H^{n+1}(E, E_0) \to \cdots $$
Here $\iota \colon E_0 \to E$ is the inclusion. We replace three groups by isomorphic groups.

1. By part 2 of @thm:thsm-thom, $\varphi \colon H^{n-k}(B) \to H^{n}(E, E_0)$ is an isomorphism.
2. The projection $\pi$ is a homotopy equivalence with the inverse $s_0$, as in Section 3.4. So $\pi^* \colon H^{n}(B) \to H^{n}(E)$ is an isomorphism with the inverse $s_0^*$.
3. The inclusion $S(E) \to E_0$ is a homotopy equivalence: the maps $v \mapsto ((1 - t) + t / |v|) \, v$ deform $E_0$ onto $S(E)$ inside $E_0$. So the restriction $H^{n}(E_0) \to H^{n}(S(E))$ is an isomorphism.

We compute the three new maps. For $x \in H^{i}(B)$ the map $j$ forgets the relative part, and the cup product is natural. So
$$ s_0^* j^* \varphi(x) = s_0^* (\pi^* x \cup j^* u_E) = s_0^* \pi^* x \cup s_0^* j^* u_E = x \cup e(E) . $$
For $y \in H^{n}(B)$ the restriction of $\iota^* \pi^* y$ to $S(E)$ is $p^* y$, since $\pi|_{S(E)} = p$. For the third map we define $p_!$ as the composite of the inverse of the restriction in item 3, the map $\delta$, and $\varphi^{-1}$. The new sequence is the old one, with each group replaced by an isomorphic group and each map conjugated by these isomorphisms. So it is exact.

Without an orientation, part 3 of @thm:thsm-thom gives the isomorphism $\varphi$ with coefficients in $\mathbb{Z}/2$, and the same computation gives $x \cup e_2(E)$.
:::

The exact sequence @eq:thsm-gysin is the **Gysin sequence** of $E$. Some books put a sign in front of $p_!$, or they build $p_!$ from an integration over the fibres. A sign does not change kernels and images, so the sequence stays exact with each of these choices. Milnor and Stasheff state the sequence with $H^*(E_0)$ in place of $H^*(S(E))$ [@milnorstasheff1974, Theorem 12.2], and Hatcher states it for sphere bundles [@hatcher2002, §4.D, p. 438].

@fig:thsm-gysin shows the pattern of the sequence. The map $\cup e(E)$ raises the degree by $k$, the map $p^*$ keeps it, and $p_!$ lowers it by $k - 1$.

::: figure fig:thsm-gysin {fig=g11-thsm-gysin width=0.9}
The Gysin sequence as a triangle. The map $\cup e(E)$ goes from $H^*(B)$ to $H^*(B)$ and raises the degree by $k$. Then $p^*$ goes to $H^*(S(E))$, and $p_!$ goes back to $H^*(B)$ and lowers the degree by $k - 1$. At each corner the image of the incoming map is the kernel of the outgoing map.
:::

Since $H^{i}(B) = 0$ for $i < 0$, the start of the sequence is short. For $n \leq k - 2$ the map $p^* \colon H^{n}(B) \to H^{n}(S(E))$ is an isomorphism. In degree $k - 1$ we get the exact sequence
$$ 0 \to H^{k-1}(B) \xrightarrow{\ p^*\ } H^{k-1}(S(E)) \xrightarrow{\ p_!\ } H^{0}(B) \xrightarrow{\ \cup e(E)\ } H^{k}(B) \xrightarrow{\ p^*\ } H^{k}(S(E)) . $$ {#eq:thsm-gysin-start}
If $E$ has a section $s$ without zeros, then $s / |s|$ is a section of $p$. So $p^*$ is injective, and $e(E) = 0$, as in part 5 of @prop:thsm-euler. Then the sequence breaks into the short exact sequences $0 \to H^{n}(B) \to H^{n}(S(E)) \to H^{n-k+1}(B) \to 0$, and each of them splits by $(s/|s|)^*$.

## Projective spaces

*Complex projective space.* Let $n \geq 1$, and let $\gamma$ be the tautological line bundle over $\mathbb{C}P^n$, with the fibre $L$ over the point $L$. It is a complex line bundle, so it has the standard orientation of Section 3.2, and it is an oriented real bundle of rank $2$. With the metric of $\mathbb{C}^{n+1}$, the map $(L, v) \mapsto v$ is a continuous bijection from $S(\gamma)$ onto $S^{2n+1}$. Its inverse $v \mapsto (\mathbb{C} v, v)$ is continuous, because the quotient map $S^{2n+1} \to \mathbb{C}P^n$ is continuous. So $S(\gamma) \cong S^{2n+1}$, and $p$ becomes the quotient map.

::: example
Write $e = e(\gamma) \in H^2(\mathbb{C}P^n)$. In the Gysin sequence @eq:thsm-gysin with $k = 2$, the map $\cup e \colon H^{i}(\mathbb{C}P^n) \to H^{i+2}(\mathbb{C}P^n)$ lies between $H^{i+1}(S^{2n+1})$ and $H^{i+2}(S^{2n+1})$. These groups are $0$ for $0 \leq i \leq 2n - 2$. So $\cup e$ is an isomorphism in this range. With $i = -1$ the sequence gives $0 \to H^{1}(\mathbb{C}P^n) \to H^{1}(S^{2n+1}) = 0$, so $H^1(\mathbb{C}P^n) = 0$. Induction on the degree then gives $H^{2m}(\mathbb{C}P^n) \cong \mathbb{Z}$, generated by $e^m$, and $H^{2m+1}(\mathbb{C}P^n) = 0$, for $0 \leq m \leq n - 1$, and also $H^{2n}(\mathbb{C}P^n) = \mathbb{Z} e^n$.

Above the degree $2n$ the sequence does not decide. Here we use the cells. By @prop:cell-cpn, $H_{j}(\mathbb{C}P^n) = 0$ for $j > 2n$ and $H_{2n}(\mathbb{C}P^n) \cong \mathbb{Z}$, so $H^{j}(\mathbb{C}P^n) = 0$ for $j > 2n$ by @thm:coh-uct. So
$$ H^*(\mathbb{C}P^n) \cong \mathbb{Z}[e] / (e^{n+1}) , \qquad e = e(\gamma) \text{ of degree } 2 . $$
This is a second proof of part 2 of @thm:cup-projective. It shows more: the Euler class of $\gamma$ generates $H^2(\mathbb{C}P^n)$. So $e(\gamma) = h$ or $e(\gamma) = -h$. Section 3.6 shows that $e(\gamma) = -h$.
:::

*Quaternionic projective space.* Let $\mathbb{H}$ be the quaternions, and let $\mathbb{H}$ act on $\mathbb{H}^{n+1}$ from the right. A *quaternionic line* is a set $x \mathbb{H}$ with $x \neq 0$. The space $\mathbb{H}P^n$ of these lines is the quotient of $S^{4n+3}$ by the relation $x \sim x q$ for the unit quaternions $q$. It is a CW complex with one cell in each of the dimensions $0, 4, \dots, 4n$, and $H^*(\mathbb{H}P^n) \cong \mathbb{Z}[\alpha] / (\alpha^{n+1})$ with $\alpha$ of degree $4$ [@hatcher2002, p. 222]. So it is a base, by @prop:clsp-cw-paracompact. We now get this ring from a bundle.

The tautological bundle is $\gamma_{\mathbb{H}} = \{ (L, v) \in \mathbb{H}P^n \times \mathbb{H}^{n+1} : v \in L \}$, with the map $(L, v) \mapsto L$. Each fibre $L$ is a real vector space of dimension $4$. Let $U_i$ be the set of the lines $L$ such that $x_i \neq 0$ for $x \in L \setminus 0$. For $L \in U_i$ the point $y(L) = x \, x_i^{-1}$ does not depend on the choice of $x$, since $(x q)(x_i q)^{-1} = x \, x_i^{-1}$. It is the point of $L$ with $y_i = 1$. It depends continuously on $L$: the map $x \mapsto x \, x_i^{-1}$ is continuous on the open preimage of $U_i$ in $S^{4n+3}$, and it is constant on the classes. Each $v \in L$ is $v = y(L) \, c$ with $c = v_i$. So the map $h_i(L, v) = (L, v_i)$ is a local trivialization $E_{U_i} \to U_i \times \mathbb{H}$, linear over $\mathbb{R}$ on each fibre, with the inverse $(L, c) \mapsto (L, y(L) \, c)$.

On $U_i \cap U_l$ the transition function is $c \mapsto y(L)_l \, c$, the left multiplication by the quaternion $q = y(L)_l \neq 0$. The determinant of $c \mapsto q c$ as a real linear map of $\mathbb{H} = \mathbb{R}^4$ is a continuous function of $q$ on the connected set $\mathbb{H} \setminus 0$. It has no zero, and it is $1$ at $q = 1$. So it is positive, and by part 3 of @prop:thsm-orientation-forms the trivializations $h_i$ define an orientation of $\gamma_{\mathbb{H}}$. As for the complex case, $(L, v) \mapsto v$ gives $S(\gamma_{\mathbb{H}}) \cong S^{4n+3}$.

::: example
Let $n \geq 1$ and $e = e(\gamma_{\mathbb{H}}) \in H^4(\mathbb{H}P^n)$. The Gysin sequence with $k = 4$ reads $H^{i+3}(S^{4n+3}) \to H^{i}(\mathbb{H}P^n) \to H^{i+4}(\mathbb{H}P^n) \to H^{i+4}(S^{4n+3})$. For $i = -3, -2, -1$ it shows that $H^1$, $H^2$ and $H^3$ of $\mathbb{H}P^n$ are $0$. For $0 \leq i \leq 4n - 2$ the outer groups are $0$, so $\cup e$ is an isomorphism. The cells give $H^{j}(\mathbb{H}P^n) = 0$ for $j > 4n$, by cellular homology and @thm:coh-uct. So
$$ H^*(\mathbb{H}P^n) \cong \mathbb{Z}[e] / (e^{n+1}) , \qquad e = e(\gamma_{\mathbb{H}}) \text{ of degree } 4 . $$
In particular the Euler class of $\gamma_{\mathbb{H}}$ generates $H^4(\mathbb{H}P^n)$.
:::

The same argument with the real tautological line bundle over $\mathbb{R}P^n$ and coefficients in $\mathbb{Z}/2$ gives $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[e_2] / (e_2^{n+1})$. This is @exr:obst-rpn.

## Sphere bundles over spheres

*The unit tangent bundle of $S^2$.* A point of $S(TS^2)$ is a pair $(x, v)$ of unit vectors in $\mathbb{R}^3$ with $x \perp v$. Send it to the matrix $A(x, v)$ with the columns $x$, $v$ and $x \times v$. These columns are orthonormal, and $\det A(x, v) = (x \times v) \cdot (x \times v) = 1$. So $A(x, v) \in SO(3)$. Conversely, the columns $a_1, a_2, a_3$ of a matrix in $SO(3)$ form a positive orthonormal basis, so $a_3 = a_1 \times a_2$, and $A(a_1, a_2)$ is the matrix. Thus $A$ is a continuous bijection from the compact space $S(TS^2)$ onto the Hausdorff space $SO(3)$, and so a homeomorphism. By part 3 of @prop:smf-so3-ball, $SO(3)$ is homeomorphic to $\mathbb{R}P^3$.

::: example
Orient $S^2$, and write $\langle e(TS^2), [S^2] \rangle = m$. In the Gysin sequence with $k = 2$ we have
$$ H^{0}(S^2) \xrightarrow{\ \cup e\ } H^{2}(S^2) \xrightarrow{\ p^*\ } H^{2}(S(TS^2)) \to H^{1}(S^2) = 0 . $$
The first map is multiplication by $m$ on $\mathbb{Z}$, so $H^2(S(TS^2)) \cong \mathbb{Z}/m$. On the other side, $H^2(\mathbb{R}P^3) \cong \mathbb{Z}/2$ by @prop:coh-rpn. So $m = \pm 2$. Section 3.6 shows that $m = 2$, in agreement with part 4 of @prop:clsp-over-s2.
:::

The computation does not depend on the tangent bundle. Let $E$ be an oriented bundle of rank $2$ over $S^2$ with $\langle e(E), [S^2] \rangle = m$. The same sequence gives $H^2(S(E)) \cong \mathbb{Z}/m$, where $\mathbb{Z}/0 = \mathbb{Z}$. So the number $m$ is an invariant of the total space $S(E)$, up to its sign.

*Rank $4$ over $S^4$.* Let $E$ be an oriented bundle of rank $4$ over $S^4$, with $\langle e(E), [S^4] \rangle = m$. The groups $H^{i}(S^4)$ are $0$ except for $i = 0, 4$. So the Gysin sequence gives
$$ H^{3}(S(E)) \cong \ker(m) , \quad H^{4}(S(E)) \cong \mathbb{Z}/m , \quad H^{7}(S(E)) \cong \mathbb{Z} , $$
where $\ker(m)$ is the kernel of multiplication by $m$ on $\mathbb{Z}$. The groups in the degrees $1, 2, 5, 6$ are $0$. If $m = \pm 1$, then $S(E)$ has the cohomology of $S^7$. An example is $\gamma_{\mathbb{H}}$ over $\mathbb{H}P^1$. This space is the sphere $S^4$ [@hatcher2002, Example 4.46], and $S(\gamma_{\mathbb{H}}) \cong S^7$. By the last example, $e(\gamma_{\mathbb{H}})$ generates $H^4(S^4)$, so $m = \pm 1$.

::: check chk:thsm-gysin

1. Let $E = B \times \mathbb{R}^k$ be trivial. What does the Gysin sequence say about $H^*(B \times S^{k-1})$?
2. Let $E$ be oriented of rank $2$ over $S^2$ with $\langle e(E), [S^2] \rangle = m \neq 0$. Compute $H^1(S(E))$ and $H^3(S(E))$.
3. In the computation for $\mathbb{C}P^n$, the Gysin sequence does not show that $H^{2n+2}(\mathbb{C}P^n) = 0$. Why not, and which fact fills the gap?
:::
