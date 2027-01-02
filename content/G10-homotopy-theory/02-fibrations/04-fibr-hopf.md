---
title: Hopf bundles and homogeneous spaces
---

The long exact sequence needs fibre bundles to work on. This section builds two families. The first family are the Hopf bundles, with spheres as fibres, over projective spaces and over $S^8$. The second family comes from the classical groups: a group $SO(n + 1)$ or $U(n + 1)$ maps onto a sphere, with the smaller group as its fibre. In both families the local trivializations are given by formulas, and we write them down.

## Projective spaces over the complex numbers and the quaternions

Let $\mathbb{K}$ be $\mathbb{C}$ or the quaternions $\mathbb{H}$, and let $d = 2$ or $d = 4$ be its dimension over $\mathbb{R}$. We use four facts about $\mathbb{H}$: its product is associative, the conjugate satisfies $\overline{pq} = \bar{q} \bar{p}$, $p \bar{p} = \bar{p} p = |p|^2$, and so $|pq|^2 = p q \bar{q} \bar{p} = |p|^2 |q|^2$. A nonzero $p$ has the inverse $p^{-1} = \bar{p} / |p|^2$. The unit elements of $\mathbb{K}$ form the sphere $S^{d-1}$, a group under the product.

In $\mathbb{K}^{n+1}$ let $|z|^2 = \sum_a |z_a|^2$, so the unit sphere is $S^{d(n+1) - 1}$. The group $S^{d-1}$ acts on it from the right by $z \lambda = (z_0 \lambda, \dots, z_n \lambda)$, and $|z \lambda| = |z|$. The quaternionic projective space $\mathbb{H}P^n$ is the orbit space $S^{4n+3} / S^3$ of this action, and we write $[z]$ for the class of $z$. For $\mathbb{K} = \mathbb{C}$ the orbit space is $\mathbb{C}P^n$, as defined in G5 before @prop:cw-projective, since $\mathbb{C}$ is commutative. In both cases we write $q \colon S^{d(n+1)-1} \to \mathbb{K}P^n$ for the quotient map.

The octonions $\mathbb{O}$ are defined below. With them, we state the three Hopf bundles.

::: proposition prop:fibr-hopf-bundles (The Hopf bundles) {lean="none: Mathlib has no quaternionic projective spaces and no octonions"}
1. The quotient map $q \colon S^{2n+1} \to \mathbb{C}P^n$ is a fibre bundle with fibre $S^1$.
2. The quotient map $q \colon S^{4n+3} \to \mathbb{H}P^n$ is a fibre bundle with fibre $S^3$.
3. Let $S^{15} \subseteq \mathbb{O}^2$ and let $S^8 = \mathbb{O} \cup \{ \infty \}$. The map $p(z_0, z_1) = z_0 z_1^{-1}$ for $z_1 \ne 0$, with $p(z_0, 0) = \infty$, is a fibre bundle with fibre $S^7$.
:::

::: proof
*Parts 1 and 2.* For $0 \le i \le n$ let $U_i = \{ [z] : z_i \ne 0 \}$. The set $q^{-1}(U_i) = \{ z : z_i \ne 0 \}$ is open, so $U_i$ is open, and the sets $U_i$ cover $\mathbb{K}P^n$. Define
$$ s_i([z]) = z \, z_i^{-1} |z_i| \quad \text{on } U_i . $$
This does not depend on the choice of $z$: for $|\lambda| = 1$, $(z \lambda)(z_i \lambda)^{-1} |z_i \lambda| = z \lambda \lambda^{-1} z_i^{-1} |z_i| = z z_i^{-1} |z_i|$. The map $s_i$ is continuous. Indeed $q^{-1}(U_i)$ is open and a union of fibres of $q$. So the restriction $q^{-1}(U_i) \to U_i$ is a quotient map: a set $W \subseteq U_i$ with $q^{-1}(W)$ open in $q^{-1}(U_i)$ has $q^{-1}(W)$ open in the sphere, so $W$ is open. Then @thm:spq-quotient-universal applies to the continuous map $z \mapsto z z_i^{-1} |z_i|$. The $i$-th coordinate of $s_i(b)$ is the positive real number $|z_i|$, and $q(s_i(b)) = b$.

Let $h_i(z) = ([z], \, z_i / |z_i|)$ on $q^{-1}(U_i)$, and let $g_i(b, \lambda) = s_i(b) \lambda$ on $U_i \times S^{d-1}$. Both maps are continuous. For $z$ with $z_i \ne 0$, $g_i h_i(z) = z z_i^{-1} |z_i| \, z_i / |z_i| = z$. For $(b, \lambda)$, the point $s_i(b) \lambda$ lies over $b$, and its $i$-th coordinate is $|z_i| \lambda$, so $h_i g_i(b, \lambda) = (b, \lambda)$. So $h_i$ is a local trivialization over $U_i$ with fibre $S^{d-1}$. For $\mathbb{C}P^1$ and $i = 1$ this is the section $\sigma_1$ of Section 2.1.

Part 3 is proved after @lem:fibr-octonions.
:::

Each of the three bundles, and each bundle of part 1 or part 2, is called a **Hopf fibration**. For $n = 1$, part 1 is the Hopf map $\eta \colon S^3 \to \mathbb{C}P^1 = S^2$ of @eq:hhgp-hopf-map. G4 met this map as a submersion, the Hopf map of smooth manifolds. @fig:fibr-hopf-tori shows its fibres.

## The octonions

The octonions are pairs of quaternions, with the product
$$ (a_1, a_2)(b_1, b_2) = (a_1 b_1 - \bar{b}_2 a_2, \; a_2 \bar{b}_1 + b_2 a_1) , $$
the conjugate $\overline{(a_1, a_2)} = (\bar{a}_1, -a_2)$ and the norm $|(a_1, a_2)|^2 = |a_1|^2 + |a_2|^2$. This is the rule of Hatcher [@hatcher2002, Example 4.47]. So $\mathbb{O} = \mathbb{H}^2 = \mathbb{R}^8$ as a real vector space, and the product is bilinear over $\mathbb{R}$. We view $\mathbb{H}$ as the octonions $(a, 0)$, and a real number $r$ as $(r, 0)$. The product is not associative, so each step below uses only the rule above and the five facts of the lemma.

::: lemma lem:fibr-octonions (Five facts about the octonions) {lean="none: Mathlib has no octonions"}
For $z, w \in \mathbb{O}$ and $r \in \mathbb{R}$:

1. $r z = z r$, and this is the product of the vector $z$ with the scalar $r$.
2. $z \bar{z} = \bar{z} z = |z|^2$.
3. $|z w| = |z| \, |w|$.
4. $\overline{z w} = \bar{w} \bar{z}$.
5. $\bar{z} (z w) = |z|^2 w$ and $(z w) \bar{w} = |w|^2 z$.
:::

::: proof
Write $z = (a_1, a_2)$ and $w = (b_1, b_2)$.

*Fact 1.* The rule gives $(r, 0)(b_1, b_2) = (r b_1, b_2 r)$ and $(b_1, b_2)(r, 0) = (b_1 r, b_2 r)$, and real numbers commute with quaternions.

*Fact 2.* $z \bar{z} = (a_1, a_2)(\bar{a}_1, -a_2) = (a_1 \bar{a}_1 + \bar{a}_2 a_2, \; a_2 a_1 - a_2 a_1) = (|a_1|^2 + |a_2|^2, 0)$. In the same way $\bar{z} z = (\bar{a}_1 a_1 + \bar{a}_2 a_2, \; -a_2 \bar{a}_1 + a_2 \bar{a}_1) = (|z|^2, 0)$.

*Fact 4.* $z w = (a_1 b_1 - \bar{b}_2 a_2, \; a_2 \bar{b}_1 + b_2 a_1)$, so $\overline{z w} = (\bar{b}_1 \bar{a}_1 - \bar{a}_2 b_2, \; -a_2 \bar{b}_1 - b_2 a_1)$. The rule gives $\bar{w} \bar{z} = (\bar{b}_1, -b_2)(\bar{a}_1, -a_2) = (\bar{b}_1 \bar{a}_1 - \bar{a}_2 b_2, \; -b_2 a_1 - a_2 \bar{b}_1)$, the same pair.

*Fact 5.* Let $z w = (c_1, c_2)$. Then $\bar{z} (z w) = (\bar{a}_1 c_1 + \bar{c}_2 a_2, \; -a_2 \bar{c}_1 + c_2 \bar{a}_1)$. Insert $c_1 = a_1 b_1 - \bar{b}_2 a_2$ and $\bar{c}_2 = b_1 \bar{a}_2 + \bar{a}_1 \bar{b}_2$. The first entry is $|a_1|^2 b_1 - \bar{a}_1 \bar{b}_2 a_2 + b_1 |a_2|^2 + \bar{a}_1 \bar{b}_2 a_2 = |z|^2 b_1$. With $\bar{c}_1 = \bar{b}_1 \bar{a}_1 - \bar{a}_2 b_2$, the second entry is $-a_2 \bar{b}_1 \bar{a}_1 + |a_2|^2 b_2 + a_2 \bar{b}_1 \bar{a}_1 + b_2 |a_1|^2 = |z|^2 b_2$. For the other equation, $(z w) \bar{w} = (c_1 \bar{b}_1 + \bar{b}_2 c_2, \; c_2 b_1 - b_2 c_1)$. Its first entry is $a_1 |b_1|^2 - \bar{b}_2 a_2 \bar{b}_1 + \bar{b}_2 a_2 \bar{b}_1 + |b_2|^2 a_1 = |w|^2 a_1$, and its second entry is $a_2 |b_1|^2 + b_2 a_1 b_1 - b_2 a_1 b_1 + |b_2|^2 a_2 = |w|^2 a_2$.

*Fact 3.* On $\mathbb{H} = \mathbb{R}^4$ the dot product is $\langle x, y \rangle = \operatorname{Re}(x \bar{y})$. Expand the norm of $z w$:
$$ |z w|^2 = |a_1|^2 |b_1|^2 + |b_2|^2 |a_2|^2 + |a_2|^2 |b_1|^2 + |b_2|^2 |a_1|^2 - 2 \langle a_1 b_1, \bar{b}_2 a_2 \rangle + 2 \langle a_2 \bar{b}_1, b_2 a_1 \rangle . $$
The first four terms add up to $|z|^2 |w|^2$. For quaternions $\operatorname{Re}(x y) = \operatorname{Re}(y x)$: both sides are bilinear, and for two of the units $1, i, j, k$ both products are real and equal, or both are imaginary. Also $\operatorname{Re} \bar{x} = \operatorname{Re} x$. So $\langle a_2 \bar{b}_1, b_2 a_1 \rangle = \operatorname{Re}(a_2 \bar{b}_1 \bar{a}_1 \bar{b}_2) = \operatorname{Re}(b_2 a_1 b_1 \bar{a}_2) = \operatorname{Re}(a_1 b_1 \bar{a}_2 b_2) = \langle a_1 b_1, \bar{b}_2 a_2 \rangle$. The last two terms cancel.
:::

By facts 1 and 2, a nonzero octonion $z$ has the inverse $z^{-1} = \bar{z} / |z|^2$, with $z z^{-1} = z^{-1} z = 1$. Fact 5 gives the two rules that replace associativity here. For $w \ne 0$,
$$ (z w) w^{-1} = z , \qquad (z w^{-1}) w = z , $$ {#eq:fibr-octonion-cancel}
since $(z w) \bar{w} = |w|^2 z$, and fact 5 for $\bar{w}$ in place of $w$ gives $(z \bar{w}) w = |w|^2 z$. Fact 1 moves the real factor $|w|^{-2}$ out of each product.

By @prop:tcpt-sphere the one-point compactification $\mathbb{O} \cup \{ \infty \}$ of $\mathbb{R}^8$ is $S^8$. Let $V_0 = \mathbb{O}$ and $V_1 = (\mathbb{O} \setminus 0) \cup \{ \infty \}$, two open sets that cover $S^8$. The map $u \colon V_1 \to \mathbb{O}$ with $u(z) = z^{-1}$ and $u(\infty) = 0$ is a homeomorphism. On $\mathbb{O} \setminus 0$ it is continuous and its own inverse, and $|z^{-1}| = 1 / |z|$ by fact 3, so $u(z) \to 0$ exactly when $z$ leaves each compact set of $\mathbb{O}$.

::: proof
*Part 3 of @prop:fibr-hopf-bundles.* Let $W_1 = \{ (z_0, z_1) \in S^{15} : z_1 \ne 0 \}$ and $W_0 = \{ z_0 \ne 0 \}$, two open sets that cover $S^{15}$. On $W_1$, $p = z_0 z_1^{-1}$ is continuous with values in $V_0$. On $W_0$ we claim that $u \circ p = z_1 z_0^{-1}$. If $z_1 = 0$, both sides are $0$. If $z_1 \ne 0$, then by facts 1 and 4,
$$ (z_0 z_1^{-1})^{-1} = \frac{\overline{z_0 z_1^{-1}}}{|z_0 z_1^{-1}|^2} = \frac{(z_1 / |z_1|^2) \, \bar{z}_0}{|z_0|^2 / |z_1|^2} = z_1 \frac{\bar{z}_0}{|z_0|^2} = z_1 z_0^{-1} . $$
So $p$ is continuous on $W_0$ and on $W_1$, and so on $S^{15}$. Also $p^{-1}(V_0) = W_1$ and $p^{-1}(V_1) = W_0$.

Over $V_0$ let $h_0(z_0, z_1) = (z_0 z_1^{-1}, \, z_1 / |z_1|)$ and $g_0(z, w) = (z w, w) / |(z w, w)|$, for $z \in \mathbb{O}$ and $w \in S^7$. Both are continuous. Let $N = |(z w, w)| = (|z|^2 + 1)^{1/2}$, by fact 3. The point $g_0(z, w) = (z w / N, w / N)$ has $p = (z w) w^{-1} = z$, by fact 1 and @eq:fibr-octonion-cancel, and its second entry has the direction $w$. So $h_0 g_0 = \mathrm{id}$. Conversely, for $(z_0, z_1) \in W_1$ let $z = z_0 z_1^{-1}$ and $w = z_1 / |z_1|$. Then $z w = (z_0 z_1^{-1}) z_1 / |z_1| = z_0 / |z_1|$ by @eq:fibr-octonion-cancel. So $(z w, w) = (z_0, z_1) / |z_1|$, and after the division by its norm this is $(z_0, z_1)$. So $g_0 h_0 = \mathrm{id}$.

Over $V_1$, with the coordinate $u$, the same formulas with $z_0$ and $z_1$ exchanged work: $h_1(z_0, z_1) = (z_1 z_0^{-1}, \, z_0 / |z_0|)$ and $g_1(u, w) = (w, u w) / |(w, u w)|$. The check is the same. So $p$ is a fibre bundle with fibre $S^7$.
:::

The same formulas with quaternions in place of octonions give a bundle $S^7 \to S^4 = \mathbb{H} \cup \{ \infty \}$ with fibre $S^3$. Its fibres are the classes of $\mathbb{H}P^1$, since $(z_0 \lambda)(z_1 \lambda)^{-1} = z_0 z_1^{-1}$ and the fibre over $z$ is the set of the points $(z w, w) / |(z w, w)|$. So the map $[z_0, z_1] \mapsto z_0 z_1^{-1}$ is a continuous bijection $\mathbb{H}P^1 \to S^4$, from a compact space to a Hausdorff space. By @thm:tcpt-homeomorphism, $\mathbb{H}P^1 \cong S^4$, and the Hopf bundle of part 2 for $n = 1$ is a bundle $S^3 \to S^7 \to S^4$.

## The classical groups

Let $O(n)$ be the group of real orthogonal $n \times n$ matrices and $SO(n)$ its subgroup of determinant $1$. Let $U(n)$ be the group of complex unitary $n \times n$ matrices and $SU(n)$ its subgroup of determinant $1$. They have the topology of subspaces of $\mathbb{R}^{n^2}$ or $\mathbb{C}^{n^2}$, and they are compact. For $1 \le k \le n$ the Stiefel manifold $V_k(\mathbb{R}^n)$ is the space of orthonormal $k$-tuples $(v_1, \dots, v_k)$ in $\mathbb{R}^n$, a compact subspace of $(\mathbb{R}^n)^k$. So $V_1(\mathbb{R}^n) = S^{n-1}$ and $V_n(\mathbb{R}^n) = O(n)$.

We view a matrix $B$ of $G(n)$ as the matrix $\operatorname{diag}(B, 1)$ of $G(n + 1)$, and $\mathbb{R}^{n-1}$ as the vectors of $\mathbb{R}^n$ whose last coordinate is $0$. Let $e_1, \dots, e_{n+1}$ be the standard basis.

::: proposition prop:fibr-homogeneous (Bundles of the classical groups) {lean="none: Mathlib has the orthogonal and unitary groups but no bundle structure on them"}
Let $n \ge 1$, and let $G$ be one of $SO$, $U$ and $SU$, with the sphere $S = S^n \subseteq \mathbb{R}^{n+1}$ for $SO$ and $S = S^{2n+1} \subseteq \mathbb{C}^{n+1}$ for $U$ and $SU$.

1. The map $p \colon G(n + 1) \to S$, $p(A) = A e_{n+1}$, the last column of $A$, is a fibre bundle with fibre $G(n)$.
2. For $n \ge 2$ and $1 \le k \le n$, the map $p \colon V_k(\mathbb{R}^n) \to S^{n-1}$, $p(v_1, \dots, v_k) = v_k$, is a fibre bundle with fibre $V_{k-1}(\mathbb{R}^{n-1})$. Here $V_0$ is a point.
:::

::: proof
*Sections by the Gram-Schmidt process.* Let $\langle v, w \rangle = \sum_a v_a \bar{w}_a$ on $\mathbb{C}^{n+1}$ or on $\mathbb{R}^{n+1}$. For $1 \le j \le n + 1$ let $U_j = \{ u \in S : u_j \ne 0 \}$, an open set. For $u \in U_j$ the $n + 1$ vectors $u, e_1, \dots, e_{j-1}, e_{j+1}, \dots, e_{n+1}$ form a basis, since the matrix with these columns has the determinant $\pm u_j$. The Gram-Schmidt process turns them into an orthonormal basis $u, f_1, \dots, f_n$. Each $f_m$ is the next vector minus its projections $\langle v, f \rangle f$ on the earlier vectors, divided by the norm of the result. This norm is not $0$, so each $f_m$ depends continuously on $u$. Let $S_j(u)$ be the matrix with the columns $f_1, \dots, f_n, u$. It is orthogonal or unitary, and $\delta(u) = \det S_j(u)$ is continuous with $|\delta(u)| = 1$. Let $s_j(u)$ be $S_j(u)$ with its first column $f_1$ replaced by $\overline{\delta(u)} f_1$. Its determinant is $\overline{\delta(u)} \delta(u) = 1$, it is still orthogonal or unitary, and its last column is $u$. So $s_j \colon U_j \to G(n + 1)$ is continuous with $s_j(u) e_{n+1} = u$. We use it for all three groups.

1. The map $p$ is continuous, and onto by the sections. Let $A \in G(n + 1)$ with $A e_{n+1} = e_{n+1}$. The other columns of $A$ are orthogonal to $e_{n+1}$, so $A = \operatorname{diag}(B, 1)$, and $B \in G(n)$ since $\det B = \det A$. So the fibre over $e_{n+1}$ is $G(n)$. Define $\varphi_j \colon U_j \times G(n) \to p^{-1}(U_j)$ by $\varphi_j(u, B) = s_j(u) \operatorname{diag}(B, 1)$, whose last column is $s_j(u) e_{n+1} = u$. Its inverse sends $A$ to $(A e_{n+1}, B)$, where $\operatorname{diag}(B, 1) = s_j(A e_{n+1})^{-1} A$, a matrix that fixes $e_{n+1}$. Both maps are continuous, since the inverse of an orthogonal or unitary matrix is its transpose or conjugate transpose. So $\varphi_j^{-1}$ is a local trivialization over $U_j$.
2. Use the sections $s_j \colon U_j \to SO(n)$ for the sphere $S^{n-1} \subseteq \mathbb{R}^n$, that is, the case $n - 1 \ge 1$ of the construction above. The fibre over $e_n$ is the set of the frames $(v_1, \dots, v_{k-1}, e_n)$ with $v_i \perp e_n$, which is $V_{k-1}(\mathbb{R}^{n-1})$. Define
$$ \psi_j(u, (w_1, \dots, w_{k-1})) = (s_j(u) w_1, \dots, s_j(u) w_{k-1}, u) . $$
The vectors $s_j(u) w_i$ are orthonormal and orthogonal to $s_j(u) e_n = u$, so $\psi_j$ maps $U_j \times V_{k-1}(\mathbb{R}^{n-1})$ into $p^{-1}(U_j)$. Its inverse is $(v_1, \dots, v_k) \mapsto (v_k, (s_j(v_k)^{-1} v_1, \dots, s_j(v_k)^{-1} v_{k-1}))$. Both maps are continuous.
:::

@fig:fibr-stiefel shows the bundle of part 2 for $n = 3$ and $k = 2$.

::: figure fig:fibr-stiefel {fig=g10-fibr-stiefel width=0.85}
The bundle $V_2(\mathbb{R}^3) \to S^2$. A point of $V_2(\mathbb{R}^3)$ is an orthonormal pair $(v_1, v_2)$. The map $p$ sends it to the point $v_2$ of the sphere, and $v_1$ is a unit tangent vector of the sphere at $v_2$. The fibre over $v_2$ is the circle of all unit tangent vectors there, drawn at three points of the sphere.
:::

## First consequences

Each bundle above is a Serre fibration by @thm:fibr-bundle-serre, so it has the sequence @eq:fibr-long-exact. The spheres are the easy terms: $\pi_i(S^m)$ is trivial for $i < m$ by part 1 of @prop:hhgp-spheres.

::: corollary cor:fibr-cpn (Complex projective spaces) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
Let $m \ge 1$. Then $\mathbb{C}P^m$ is simply connected, $\pi_2(\mathbb{C}P^m) \cong \mathbb{Z}$, and $q_* \colon \pi_n(S^{2m+1}) \to \pi_n(\mathbb{C}P^m)$ is an isomorphism for $n \ge 3$.
:::

::: proof
The fibre $S^1$ has $\pi_n(S^1) = 0$ for $n \ge 2$, as in the proof of @cor:fibr-hopf-s2. For $n \ge 3$ the part $\pi_n(S^1) \to \pi_n(S^{2m+1}) \to \pi_n(\mathbb{C}P^m) \to \pi_{n-1}(S^1)$ of the sequence gives the isomorphism. The part $\pi_2(S^{2m+1}) \to \pi_2(\mathbb{C}P^m) \to \pi_1(S^1) \to \pi_1(S^{2m+1})$ has trivial outer terms, since $2m + 1 \ge 3$. So $\pi_2(\mathbb{C}P^m) \cong \pi_1(S^1) \cong \mathbb{Z}$. The part $\pi_1(S^{2m+1}) \to \pi_1(\mathbb{C}P^m) \to \pi_0(S^1)$ has one point at both ends, so $\pi_1(\mathbb{C}P^m)$ is trivial.
:::

The same argument for $S^3 \to S^{4n+3} \to \mathbb{H}P^n$ gives $\pi_i(\mathbb{H}P^n) = 0$ for $i \le 3$ and $\pi_4(\mathbb{H}P^n) \cong \pi_3(S^3)$, which Chapter 3 shows is $\mathbb{Z}$. @exr:fibr-hpn asks for the details.

::: proposition prop:fibr-so3 (The groups SU(2) and SO(3)) {lean="none: Mathlib has the unit quaternions but not this homeomorphism"}
1. The map $SU(2) \to S^3$, $A \mapsto A e_2$, is a homeomorphism.
2. For a unit quaternion $q$ let $c_q(x) = q x \bar{q}$ on the imaginary quaternions $\mathbb{R}^3 = \mathbb{R} i + \mathbb{R} j + \mathbb{R} k$. Then $c_q \in SO(3)$, and $q \mapsto c_q$ induces a homeomorphism $\mathbb{R}P^3 = S^3 / \{ \pm 1 \} \to SO(3)$.
:::

::: proof
1. By part 1 of @prop:fibr-homogeneous the map is a fibre bundle with the fibre $SU(1) = \{ 1 \}$. So it is a continuous bijection from a compact space to a Hausdorff space, and a homeomorphism by @thm:tcpt-homeomorphism.
2. The map $c_q$ is linear over $\mathbb{R}$, and $|c_q(x)| = |x|$. It maps imaginary quaternions to imaginary quaternions, since $\overline{q x \bar{q}} = q \bar{x} \bar{q} = -q x \bar{q}$ for $\bar{x} = -x$. So $c_q \in O(3)$. The entries of $c_q$ are polynomials in the coordinates of $q$, so $q \mapsto c_q$ is continuous. Its determinant is a continuous map from the connected space $S^3$ to $\{ \pm 1 \}$, with the value $1$ at $q = 1$, so $c_q \in SO(3)$. Also $c_{q q'} = c_q c_{q'}$.

*The map is onto.* Let $H$ be its image, a subgroup of $SO(3)$. For $q = \cos \theta + k \sin \theta$ a direct computation gives $c_q(k) = k$ and $c_q(i) = \cos 2\theta \, i + \sin 2\theta \, j$. So $H$ contains all rotations about the axis $k$, which form the fibre $SO(2)$ of $p(A) = A e_3$ over $e_3 = k$. Next let $u$ be a unit imaginary quaternion, so $u^2 = -u \bar{u} = -1$. If $u \ne -k$, let $v = (k + u) / |k + u|$. Then $(k + u) k = -1 + u k = u (k + u)$, so $v k v^{-1} = u$, that is, $c_v(k) = u$. If $u = -k$, then $c_i(k) = i k \bar{i} = -k$. So $p$ maps $H$ onto $S^2$. Now let $A \in SO(3)$, and choose $h \in H$ with $h e_3 = A e_3$. Then $h^{-1} A$ fixes $e_3$, so it lies in $SO(2) \subseteq H$, and $A \in H$.

*The fibres.* If $c_q = \mathrm{id}$, then $q$ commutes with $i$, $j$ and $k$. Write $q = a + b i + c j + d k$. Then $q i = i q$ gives $c = d = 0$, and $q j = j q$ gives $b = 0$, so $q = \pm 1$. So $c_q = c_{q'}$ exactly when $q' = \pm q$. The map induces a continuous bijection $S^3 / \{ \pm 1 \} \to SO(3)$ by @thm:spq-quotient-universal. The quotient is compact and $SO(3)$ is Hausdorff, so this is a homeomorphism by @thm:tcpt-homeomorphism.
:::

::: corollary cor:fibr-classical-groups (Groups and Stiefel manifolds in low degrees) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
1. $\pi_1(SO(2)) \cong \mathbb{Z}$, and $\pi_1(SO(n)) \cong \mathbb{Z}/2$ for $n \ge 3$.
2. The inclusion induces isomorphisms $\pi_i(SO(n)) \to \pi_i(SO(n + 1))$ for $i < n - 1$, and maps onto for $i = n - 1$.
3. The inclusion induces isomorphisms $\pi_i(U(n)) \to \pi_i(U(n + 1))$ for $i < 2n$, and maps onto for $i = 2n$. The same holds for $SU$. The groups $U(n)$ and $SU(n)$ are path-connected, $\pi_1(U(n)) \cong \mathbb{Z}$, and $SU(n)$ is simply connected.
4. For $1 \le k \le n$ the Stiefel manifold $V_k(\mathbb{R}^n)$ is $(n - k - 1)$-connected.
:::

::: proof
For $G(n) \to G(n + 1) \to S$ the sequence has the part
$$ \pi_{i+1}(S) \to \pi_i(G(n)) \to \pi_i(G(n + 1)) \to \pi_i(S) . $$
For $SO$ the sphere is $S^n$, so both ends vanish for $i + 1 < n$, and the right end vanishes for $i = n - 1$. This gives part 2 for $i \ge 1$, by exactness at $\pi_i(G(n))$ and $\pi_i(G(n + 1))$. For $U$ and $SU$ the sphere is $S^{2n+1}$, which gives the first sentence of part 3 for $i \ge 1$ in the same way.

For $i = 0$ exactness at $\pi_0(G(n + 1))$ says that $\pi_0(G(n)) \to \pi_0(G(n + 1))$ is onto, since the sphere is path-connected. The groups $SO(1)$, $SU(1)$ are points and $U(1) = S^1$, so by induction all these groups are path-connected. So part 2 and part 3 hold for $i = 0$, where both sets are points.

*Part 1.* The rotation matrices give a homeomorphism $S^1 \to SO(2)$, so $\pi_1(SO(2)) \cong \mathbb{Z}$ by @thm:fgrp-circle. By part 2 of @prop:fibr-so3, $SO(3) \cong \mathbb{R}P^3$, and $\pi_1(\mathbb{R}P^3) \cong \mathbb{Z}/2$ by @ex:cw-presentations. Part 2 with $i = 1 < n - 1$ gives $\pi_1(SO(n)) \cong \pi_1(SO(n + 1))$ for $n \ge 3$.

*Part 3.* The group $U(1) = S^1$ has $\pi_1 \cong \mathbb{Z}$, and $\pi_1(U(n)) \to \pi_1(U(n + 1))$ is an isomorphism for $1 < 2n$. The group $SU(2) \cong S^3$ is simply connected by @prop:fibr-so3 and @prop:hhgp-spheres, and $\pi_1(SU(n)) \to \pi_1(SU(n + 1))$ is an isomorphism for $n \ge 1$.

*Part 4.* Induction on $k$. For $k = 1$, $V_1(\mathbb{R}^n) = S^{n-1}$ is $(n - 2)$-connected by @prop:hhgp-spheres. Let $k \ge 2$, so $n \ge 2$, and suppose that $V_{k-1}(\mathbb{R}^{n-1})$ is $(n - k - 1)$-connected. Each fibre of $p \colon V_k(\mathbb{R}^n) \to S^{n-1}$ is homeomorphic to $V_{k-1}(\mathbb{R}^{n-1})$, by the local trivializations. Exactness at $\pi_0(V_k(\mathbb{R}^n))$ shows that $V_k(\mathbb{R}^n)$ is path-connected, when $n - k - 1 \ge 0$. For $1 \le i \le n - k - 1$ and any base point, the part $\pi_i(F) \to \pi_i(V_k(\mathbb{R}^n)) \to \pi_i(S^{n-1})$ has trivial ends, since $i \le n - 2$. So $\pi_i(V_k(\mathbb{R}^n))$ is trivial.
:::

For $SO(2) \to SO(3) \to S^2$ the sequence has the part $\pi_2(S^2) \to \pi_1(SO(2)) \to \pi_1(SO(3)) \to \pi_1(S^2)$, that is, $\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$. So the image of $\partial$ is $2 \mathbb{Z}$, and $\partial \iota_2 = \pm 2$. Section 2.9 continues with these groups.

::: check chk:fibr-hopf
1. Write the fibre of $S^{15} \to S^8$ over the point $0 \in \mathbb{O}$.
2. Show that $\pi_2(SO(3))$ is trivial. Then use the sequence of $SO(3) \to SO(4) \to S^3$ to show that $\pi_2(SO(4))$ is trivial.
3. Which sphere is $V_2(\mathbb{R}^3)$ fibred over, and with which fibre?
:::
