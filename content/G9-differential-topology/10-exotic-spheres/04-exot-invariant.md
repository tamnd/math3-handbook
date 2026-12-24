---
title: A number modulo 7
---

The number that we look for comes from the tangent bundle of the 8-manifold $W_{h,j}$. We need two classes of a vector bundle that G11 constructs. We state their properties here and use nothing else.

## Facts that we use

::: theorem thm:exot-pontryagin-facts (Pontryagin classes, stated) {lean="none: Mathlib has no characteristic classes of vector bundles"}
Each real vector bundle $\xi$ over a CW complex $B$ has *Pontryagin classes* $p_1(\xi) \in H^4(B; \mathbb{Z})$ and $p_2(\xi) \in H^8(B; \mathbb{Z})$ with these properties.

1. Isomorphic bundles have the same classes. For a map $g$ we have $p_i(g^*\xi) = g^* p_i(\xi)$. If $\varepsilon$ is a trivial bundle, then $p_i(\xi \oplus \varepsilon) = p_i(\xi)$.
2. If $H^4(B; \mathbb{Z})$ has no elements of order $2$, then $p_1(\xi \oplus \eta) = p_1(\xi) + p_1(\eta)$.
3. $p_1$ of the tautological bundle $E_{1,0}$ over $S^4$ is $2$ times a generator of $H^4(S^4; \mathbb{Z})$.
4. Let $N$ be a closed oriented 8-manifold. Let $p_1^2[N]$ and $p_2[N]$ be the values of $p_1(TN)^2$ and $p_2(TN)$ on the class $[N]$. Then
$$ 45 \, \sigma(N) = 7 \, p_2[N] - p_1^2[N] . $$ {#eq:exot-signature-theorem}
:::

The classes are defined in Section 15 of the book by Milnor and Stasheff [@milnorstasheff1974] from the Chern classes of $\xi \otimes \mathbb{C}$. Part 1 is Lemma 15.2 there, and part 2 follows from Theorem 15.3. Part 3 is Lemma 20.9. Part 4 is the signature theorem of Hirzebruch in dimension $8$, Theorem 19.4 there, and we met it as @eq:cobd-l-genus. G11 proves all of them.

In part 4 the important word is *integers*. The number $p_2[N]$ is an integer. So $45\sigma(N) + p_1^2[N]$ is divisible by $7$ for each closed smooth manifold $N$. In this form we do not need to know $p_2$.

## The class of the bundle

The facts do not contain the class of $E_{h,j}$. But they determine it.

::: proposition prop:exot-p1-bundle (The first Pontryagin class of $E_{h,j}$) {lean="none: Mathlib has no Pontryagin classes"}
There is a generator $\iota$ of $H^4(S^4; \mathbb{Z})$ such that $p_1(E_{h,j}) = 2(h - j) \, \iota$ for all integers $h$ and $j$.
:::

::: proof
A continuous map $c \colon S^3 \to GL_m(\mathbb{R})$ gives a bundle $E_c$ over $S^4$. We glue $D^4 \times \mathbb{R}^m$ and $D^4 \times \mathbb{R}^m$ along $S^3 \times \mathbb{R}^m$ by $(u, v) \sim (u, c(u)v)$. For $c_{h,j}(u)v = u^hvu^j$ we get $E_{h,j}$.

*Homotopic maps give isomorphic bundles.* Let $c_t$ be a homotopy. Then $c_tc_0^{-1}$ is a homotopy from the constant map $1$ to $d = c_1c_0^{-1}$. So $D(su) = c_s(u)c_0(u)^{-1}$ for $0 \leq s \leq 1$ extends $d$ to a continuous map $D \colon D^4 \to GL_m(\mathbb{R})$. Take the identity on the first half and $(u', v') \mapsto (u', D(u')v')$ on the second half. On the boundary $D(u)c_0(u) = c_1(u)$. So the two maps fit together and give an isomorphism from $E_{c_0}$ to $E_{c_1}$.

*Products become sums.* Let $f, g \colon S^3 \to GL_4(\mathbb{R})$. Let $R_t$ be the rotation of $\mathbb{R}^4 \oplus \mathbb{R}^4$ by the angle $t$ that moves the first summand to the second. The homotopy
$$ \begin{pmatrix} f & 0 \\ 0 & 1 \end{pmatrix} R_t \begin{pmatrix} 1 & 0 \\ 0 & g \end{pmatrix} R_t^{-1} , \qquad 0 \leq t \leq \tfrac{\pi}{2} , $$ {#eq:exot-rotation}
goes from the matrix with the blocks $f, g$ to the matrix with the blocks $fg, 1$. So $E_f \oplus E_g \cong E_{fg} \oplus \varepsilon$ with a trivial bundle $\varepsilon$ of rank $4$. By parts 1 and 2 of the facts $p_1(E_{fg}) = p_1(E_f) + p_1(E_g)$.

*The formula.* We have $c_{h,j}c_{h',j'} = c_{h+h',\,j+j'}$. So $p_1(E_{h,j})$ is additive in $(h, j)$. For a fixed generator $\iota$ it has the form $(rh + sj)\iota$ with integers $r$ and $s$. For $|u| = 1$ the conjugate of $u^hvu^j$ is $u^{-j}\bar{v}u^{-h}$. So $v \mapsto \bar{v}$ in both halves is an isomorphism $E_{h,j} \cong E_{-j,-h}$. Hence $rh + sj = -rj - sh$ for all $h$ and $j$, and this means $s = -r$. By part 3 of the facts $r = \pm 2$. We choose the generator with $r = 2$.
:::

## Numbers of a manifold with boundary

Let $W$ be a compact oriented 8-manifold whose boundary is empty or has the homology of $S^7$. Then $H^3(\partial W) = H^4(\partial W) = 0$. So the sequence of the pair gives an isomorphism
$$ J \colon H^4(W, \partial W) \to H^4(W) . $$ {#eq:exot-lift}
The intersection form $Q_W$ of @eq:hndl-form lives on the left side, and the class $p_1(TW)$ lies on the right side.

::: definition def:exot-pontryagin-number (The number $p_1^2[W]$) {lean="none: Mathlib has no Pontryagin classes"}
Let $W$ be as above, and let $\hat{p} = J^{-1}(p_1(TW))$. Then $p_1^2[W] = Q_W(\hat{p}, \hat{p})$. This is an integer.
:::

For $\partial W = \emptyset$ this is the number of @thm:exot-pontryagin-facts. Elements of finite order in $H^4(W)$ cause no problem: $Q_W$ is defined on the whole group and has values in $\mathbb{Z}$. For $-W$ the form and both numbers $\sigma$ and $p_1^2$ change the sign.

If two such manifolds have the same boundary, then we can glue them, as in @fig:exot-closed. The numbers of the closed manifold are differences.

::: lemma lem:exot-signature-gluing (Numbers of a glued manifold) {lean="none: Mathlib has no signature of a manifold"}
Let $W$ and $W'$ be compact oriented 8-manifolds with $\partial W = \partial W' = M$ as oriented manifolds, and let $M$ have the homology of $S^7$. Let $N = W \cup_M (-W')$. Then $N$ is a closed oriented smooth 8-manifold with
$$ H^4(N) \cong H^4(W) \oplus H^4(W') , \qquad \sigma(N) = \sigma(W) - \sigma(W') , \qquad p_1^2[N] = p_1^2[W] - p_1^2[W'] . $$ {#eq:exot-gluing-numbers}
:::

::: proof
The smooth structure and the orientation come from collars, by @prop:tubn-gluing. In the collars we can thicken $W$ and $W'$ a little without a change of the homotopy type. So we may use excision and the sequence of Mayer and Vietoris for them.

*The group.* The restrictions give a map $(r, r') \colon H^4(N) \to H^4(W) \oplus H^4(W')$. In the Mayer-Vietoris sequence it stands between $H^3(M) = 0$ and $H^4(M) = 0$. So it is an isomorphism.

*Extension by zero.* By excision $H^4(W, M) \cong H^4(N, W')$. Let $e \colon H^4(W, M) \to H^4(N)$ be the composition with the map $H^4(N, W') \to H^4(N)$, and define $e'$ on $H^4(W', M)$ in the same way. Then
$$ r \circ e = J_W , \qquad r' \circ e = 0 , \qquad r' \circ e' = J_{W'} , \qquad r \circ e' = 0 . $$ {#eq:exot-extension}
The first equation holds since both sides come from the inclusions $W \to N \to (N, W')$. The second holds since the sequence of the pair $(N, W')$ is exact. So $(r, r') \circ (e + e')$ is the isomorphism $J_W \oplus J_{W'}$. Hence $e + e' \colon H^4(W, M) \oplus H^4(W', M) \to H^4(N)$ is an isomorphism.

*The form.* Let $a, b \in H^4(W, M)$. The product of two classes of $(N, W')$ lies in $H^8(N, W')$. The image of $[N]$ in $H_8(N, W') \cong H_8(W, M)$ is $[W]$. So $Q_N(ea, eb) = Q_W(a, b)$. On the other side the image of $[N]$ is $-[W']$, and $Q_N(e'a, e'b) = -Q_{W'}(a, b)$. A mixed product $ea \cup e'b$ comes from $H^8(N, W \cup W') = 0$. So $Q_N$ is the orthogonal sum of $Q_W$ and $-Q_{W'}$. This gives the formula for the signature.

*The class.* The restriction of $TN$ to $W$ is $TW$. So $r(p_1(TN)) = p_1(TW) = J_W(\hat{p})$, and in the same way for $W'$. By @eq:exot-extension the class $e(\hat{p}) + e'(\hat{p}')$ has the same restrictions, so it is $p_1(TN)$. The formula for $Q_N$ gives the last equation.
:::

The proof does not need that $W$ or $W'$ is connected.

::: figure fig:exot-closed {fig=g9-exot-closed width=1.0}
Closing a manifold with boundary. (a) Two compact 8-manifolds $W$ and $W'$ with the same boundary $M$ give a closed smooth manifold $N$. (b) The case $M \cong S^7$ with $W' = D^8$. For $W = W_{2,-1}$ this manifold would have $45\sigma + p_1^2 = 81$, which is no multiple of $7$. So its boundary is not diffeomorphic to $S^7$.
:::

## Milnor's invariant

::: theorem thm:exot-milnor-invariant (Milnor's invariant) {lean="none: it uses the signature theorem, which Mathlib does not have"}
Let $M$ be a closed oriented 7-manifold with the homology of $S^7$, and let $M = \partial W$ for a compact oriented 8-manifold $W$. Then
$$ \ell(M) = 2 p_1^2[W] - \sigma(W) \bmod 7 $$ {#eq:exot-invariant}
does not depend on $W$. It has these properties.

1. If $M$ and $M'$ are diffeomorphic by a map that preserves the orientation, then $\ell(M) = \ell(M')$.
2. $\ell(-M) = -\ell(M)$ and $\ell(S^7) = 0$.
3. $\ell(M \# M') = \ell(M) + \ell(M')$.
:::

The number $\ell(M) \in \mathbb{Z}/7$ is called **Milnor's invariant**.

::: proof
Let $M = \partial W$ and $M' = \partial W'$, and let $g \colon M \to M'$ be a diffeomorphism that preserves the orientation. We use $g$ to identify the two boundaries. The manifold $N$ of @lem:exot-signature-gluing is closed and smooth. So by @eq:exot-signature-theorem the number $45\sigma(N) + p_1^2[N]$ is divisible by $7$. Multiply it by $2$. Since $90 \equiv -1$ modulo $7$, we get
$$ 0 \equiv 2p_1^2[N] - \sigma(N) = \bigl( 2p_1^2[W] - \sigma(W) \bigr) - \bigl( 2p_1^2[W'] - \sigma(W') \bigr) \pmod 7 . $$ {#eq:exot-well-defined}
For $M = M'$ and $g = \mathrm{id}$ this shows that $\ell(M)$ does not depend on $W$. For general $g$ it is part 1.

*Part 2.* The boundary of $-W$ is $-M$, and both numbers change their sign. The sphere $S^7$ is the boundary of $D^8$, and $H^4(D^8) = 0$.

*Part 3.* A component of $W$ without boundary is a closed manifold and adds $0$ to $\ell(M)$, so we can remove it. Let $W$ and $W'$ be connected. The boundary connected sum $V = W \natural W'$ of @sec:hndl-order is $W \sqcup W'$ with one 1-handle, and $\partial V = M \# M'$. A 1-handle does not change $H^4$. So restriction gives $H^4(V) \cong H^4(W) \oplus H^4(W')$, and $p_1(TV)$ goes to $(p_1(TW), p_1(TW'))$. By @exr:hndl-boundary-sum the form of $V$ is the orthogonal sum of the forms of $W$ and $W'$. So both numbers add up.
:::

Why modulo $7$? The equation @eq:exot-signature-theorem contains the unknown number $p_2$ with the factor $7$. All other numbers in it can be computed from $W$.

*Does each $M$ bound?* Yes: the group $\Omega_7$ of [[cobordism-group|cobordism classes]] of oriented 7-manifolds is $0$ [@milnorstasheff1974]. So $\ell$ is defined for each closed oriented 7-manifold with the homology of $S^7$. In this section we do not need this, because our manifolds come with a $W$. We use it once, in @sec:exot-group.

## Seven-spheres that are not the sphere

::: theorem thm:exot-seven-spheres (Milnor's exotic spheres) {lean="none: Mathlib has no example of an exotic sphere"}
Let $k$ be odd, $h = (1 + k)/2$ and $j = (1 - k)/2$. Orient $M_{h,j}$ as the boundary of $W_{h,j}$ with the orientation for which $\sigma(W_{h,j}) = 1$. Then
$$ \ell(M_{h,j}) = k^2 - 1 \bmod 7 . $$ {#eq:exot-value}
If $k^2 \not\equiv 1$ modulo $7$, then $M_{h,j}$ is an exotic sphere: it is homeomorphic to $S^7$ and not diffeomorphic to $S^7$.
:::

::: proof
Let $W = W_{h,j}$ and let $s \colon S^4 \to W$ be the zero section. It is a homotopy equivalence. So $H^4(W) = \mathbb{Z}x$, where $s^*x$ is the generator $\iota$ of @prop:exot-p1-bundle.

*The signature.* Let $\hat{x} = J^{-1}(x)$. By @prop:hndl-radical the form $Q_W$ is unimodular on $H^4(W, M) = \mathbb{Z}\hat{x}$. So $Q_W(\hat{x}, \hat{x}) = \pm 1$. We choose the orientation of $W$ for which this number is $1$. Then $\sigma(W) = 1$.

*The class.* Along the zero section $TW$ is the sum of $TS^4$ and the normal bundle, and the normal bundle is $E_{h,j}$. The bundle $TS^4 \oplus \varepsilon^1$ is trivial by @exr:vbd-tsn-sum, so $p_1(TS^4) = 0$. Hence
$$ s^* p_1(TW) = p_1(TS^4) + p_1(E_{h,j}) = 2k \, \iota , \qquad p_1(TW) = 2k\,x , \qquad p_1^2[W] = 4k^2 . $$ {#eq:exot-p1-w}
Now $\ell(M_{h,j}) = 8k^2 - 1 \equiv k^2 - 1$ modulo $7$.

*The conclusion.* By @thm:exot-topological-sphere $M_{h,j}$ is homeomorphic to $S^7$. Let there be a diffeomorphism from $M_{h,j}$ to $S^7$. It preserves or reverses the orientation. In the first case $\ell(M_{h,j}) = \ell(S^7) = 0$. In the second case $-\ell(M_{h,j}) = 0$. Both contradict $k^2 \not\equiv 1$.
:::

::: example ex:exot-first-sphere (The number $81/7$)
Let $h = 2$ and $j = -1$. Then $k = 3$ and $\ell(M_{2,-1}) = 8 \equiv 1$. We look at this case without the general theorem, as in part (b) of @fig:exot-closed. We have $\sigma(W) = 1$ and $p_1^2[W] = 4 \cdot 9 = 36$. Let $M_{2,-1}$ be diffeomorphic to $S^7$. Then we close $W$ with a disc $D^8$ to a smooth manifold $N$. Its orientation is that of $W$. The disc adds nothing to $H^4$. So $\sigma(N) = 1$, $p_1^2[N] = 36$ and
$$ p_2[N] = \frac{45 \cdot 1 + 36}{7} = \frac{81}{7} . $$ {#eq:exot-eighty-one}
This is not an integer. So the disc does not fit.

For $h = 1$ the same count gives $p_2 = (45 + 4)/7 = 7$, and here the disc fits: $N$ is the quaternionic projective plane, with $\sigma = 1$, $p_1^2 = 4$ and $p_2 = 7$, as in @eq:cobd-hp2.
:::

If we glue the disc with a homeomorphism, then $N$ is still a closed topological manifold. The computation shows that $N$ has no smooth structure that agrees with the one on $W$.

*Which values occur?* The square of $k$ modulo $7$ is $0$, $1$, $4$ or $2$ for $k \equiv 0, \pm 1, \pm 2, \pm 3$. So
$$ k^2 - 1 \bmod 7 \in \{ 6, 0, 3, 1 \} \quad \text{for} \quad k \equiv 0, \ \pm 1, \ \pm 2, \ \pm 3 . $$ {#eq:exot-values}
All four values occur for odd $k$, since $k$ and $k + 7$ have different parity. So the $M_{h,j}$ contain at least three exotic spheres that are different as oriented manifolds. The values $1$ and $6 = -1$ can belong to one manifold with its two orientations. So without orientations the number $\ell$ shows only two. If $\ell(M) = 0$, then we know nothing: the number is not strong enough to recognise the standard sphere. A finer number is in @sec:exot-table.

::: check chk:exot-invariant
1. Is $M_{3,-2}$ exotic? Is $M_{4,-3}$ exotic?
2. Where in the proof of @thm:exot-milnor-invariant do we use that the diffeomorphism $g$ is smooth?
3. The manifold $W_{h,j}$ with the opposite orientation has $\sigma = -1$. Compute $\ell(-M_{2,-1})$ from the definition.
4. Why does $p_1^2[W]$ need a condition on the boundary of $W$?
:::
