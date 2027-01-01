---
title: The Euler class
---

The Thom class lives on the pair $(E, E_0)$. Its pullback to the base by the zero section is a class of $B$ itself. In this section $E$ is an oriented bundle of rank $k$ over a base $B$, with the Thom class $u_E$ of @thm:thsm-thom. We write $j \colon (E, \emptyset) \to (E, E_0)$ for the map of pairs, so that $j^*$ forgets that a class is relative.

::: definition def:thsm-euler (Euler class) {lean="none: Mathlib has no singular cohomology and no Thom class"}
The **Euler class** of $E$ is
$$ e(E) = s_0^* \, j^* u_E \in H^k(B; \mathbb{Z}) , $$ {#eq:thsm-euler}
where $s_0 \colon B \to E$ is the zero section. For a bundle without orientation, the same formula with the class $u_E \in H^k(E, E_0; \mathbb{Z}/2)$ of part 3 of @thm:thsm-thom gives the *Euler class modulo* $2$, $e_2(E) \in H^k(B; \mathbb{Z}/2)$.
:::

If $E$ is oriented, $e_2(E)$ is the reduction of $e(E)$ modulo $2$, since the reduction of $u_E$ restricts to the nonzero class on each fibre. The maps $\pi s_0 = \mathrm{id}_B$ and $s_0 \pi \simeq \mathrm{id}_E$, by the homotopy $(v, t) \mapsto t v$, show that $s_0$ is a homotopy equivalence with the inverse $\pi$. So $\pi^* e(E) = j^* u_E$, and $e(E)$ is the class of $B$ that corresponds to $j^* u_E$. For rank $0$ we get $e(E) = \epsilon$, the orientation sign.

::: proposition prop:thsm-euler (Properties of the Euler class) {lean="none: Mathlib has no singular cohomology and no Euler class"}
Let $E$ and $F$ be oriented bundles of ranks $k$ and $l$ over a base $B$.

1. *Naturality.* For a map $g \colon X \to B$ from a base, $e(g^* E) = g^* e(E)$. Isomorphic oriented bundles have the same Euler class.
2. *Orientation.* The other orientation of $E$ gives the class $-e(E)$.
3. *Odd rank.* If $k$ is odd, then $2 e(E) = 0$.
4. *Sums.* $e(E \oplus F) = e(E) \cup e(F)$, with $E \oplus F$ oriented with $E$ first.
5. *Sections.* If $E$ has a section without zeros and $k \geq 1$, then $e(E) = 0$.
6. *Squares.* $\varphi(e(E)) = u_E \cup u_E$ in $H^{2k}(E, E_0)$.

Parts 1, 4 and 5 also hold for $e_2$, without orientations.
:::

::: proof
*Part 1.* Let $\tilde{g} \colon g^* E \to E$ be the map of the pullback, and $s_0'$ the zero section of $g^* E$. Then $\tilde{g} s_0' = s_0 g$, and $u_{g^* E} = \tilde{g}^* u_E$ by @prop:thsm-thom-natural. So $e(g^* E) = s_0'^* j^* \tilde{g}^* u_E = g^* s_0^* j^* u_E = g^* e(E)$. An isomorphism is the case $g = \mathrm{id}$ of the same proposition.

*Part 2.* By part 2 of @prop:thsm-thom-natural the Thom class changes its sign.

*Part 3.* Let $N \colon E \to E$ be $v \mapsto -v$. It maps $E_0$ onto $E_0$, and on each fibre it is $-I$, with the determinant $(-1)^k$. So $N^* u_E$ restricts to $(-1)^k u_b$ on each fibre, by @lem:thsm-linear, and $N^* u_E = (-1)^k u_E$ by the uniqueness in @thm:thsm-thom. Since $N s_0 = s_0$, we get $e(E) = s_0^* N^* j^* u_E = (-1)^k e(E)$. For odd $k$ this says $2 e(E) = 0$.

*Part 4.* The zero section of $E \oplus F$ is $s_0 = (s_0^E, s_0^F)$, so $\mathrm{pr}_1 s_0 = s_0^E$ and $\mathrm{pr}_2 s_0 = s_0^F$. The cup product is natural for the maps of pairs that forget the relative parts. So @eq:thsm-thom-sum gives $j^* u_{E \oplus F} = \mathrm{pr}_1^* j^* u_E \cup \mathrm{pr}_2^* j^* u_F$, and $s_0^*$ of this is $e(E) \cup e(F)$.

*Part 5.* Let $s$ be a section without zeros. The maps $t s$ for $t \in I$ form a homotopy from $s_0$ to $s$, so $e(E) = s^* j^* u_E$. The map $j s$ is the composite of $s \colon (B, \emptyset) \to (E_0, E_0)$ and the inclusion $(E_0, E_0) \to (E, E_0)$. Since $H^k(E_0, E_0) = 0$, we get $e(E) = 0$.

*Part 6.* We have $\pi^* e(E) = j^* u_E$, so $\varphi(e(E)) = j^* u_E \cup u_E$. On cochains the product $H^k(E) \times H^k(E, E_0) \to H^{2k}(E, E_0)$ and the product of two relative classes have the same formula. So $j^* u_E \cup u_E = u_E \cup u_E$.
:::

Part 6 gives a definition of $e(E)$ without the zero section: $e(E) = \varphi^{-1}(u_E \cup u_E)$. Part 4 agrees with the rule for $F \oplus E$. Its orientation differs from that of $E \oplus F$ by $(-1)^{kl}$, and $e(F) \cup e(E) = (-1)^{kl} e(E) \cup e(F)$ by @thm:cup-commutative.

## First examples

*Trivial bundles.* The bundle $\varepsilon^k$ with $k \geq 1$ has a constant section without zeros, so $e(\varepsilon^k) = 0$. By part 4, $e(E \oplus \varepsilon^1) = e(E) \cup 0 = 0$ for each oriented $E$. So the Euler class is not a stable invariant: it changes when a trivial bundle is added. The Stiefel-Whitney classes of Chapter 2 do not change.

*Spheres of odd dimension.* For odd $n$ the field $x \mapsto (-x_2, x_1, -x_4, x_3, \dots, -x_{n+1}, x_n)$ on $S^n$ has no zero, so $e(TS^n) = 0$. Section 3.6 shows that $\langle e(TS^n), [S^n] \rangle = 2$ for even $n$.

*Products.* Let $M$ and $N$ be oriented manifolds of dimensions $m$ and $n$. Then $T(M \times N) \cong \mathrm{pr}_1^* TM \oplus \mathrm{pr}_2^* TN$, with the product orientation. By parts 1 and 4, $e(T(M \times N)) = e(TM) \times e(TN)$. For $S^2 \times S^2$, Section 3.6 turns this into $\chi(S^2 \times S^2) = 4$.

*Odd rank.* Part 3 says that the Euler class of a bundle of odd rank has order at most $2$. It need not be $0$. An example is in @exr:thsm-odd-rank.

The sign of the Euler class depends on conventions. With our choices the tautological line bundle $\gamma$ over $\mathbb{C}P^n$ has $e(\gamma) = -h$, where $h \in H^2(\mathbb{C}P^n)$ is the generator with $\langle h, [\mathbb{C}P^1] \rangle = 1$ for the complex orientation of $\mathbb{C}P^1$. Section 3.5 shows that $e(\gamma)$ is $h$ or $-h$, and Section 3.6 fixes the sign by counting the zeros of a section.

::: check chk:thsm-euler

1. Let $E$ be oriented of rank $2$. Express $e(E \oplus E)$ by $e(E)$, and $e(E \oplus \varepsilon^2)$.
2. Let $E$ have rank $k \geq 1$ and a section without zeros. Why is then $u_E \cup u_E = 0$?
3. Where does the proof of part 5 use that the section has no zeros?
:::
