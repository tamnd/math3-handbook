---
title: Computing
---

This section collects what the exact sequences of Section 2.3 give for the classical groups. Section 2.4 found $\pi_1$ and the ranges where the inclusions $G(n) \to G(n + 1)$ induce isomorphisms. Here we add the quaternionic group $Sp(n)$, fill in the groups $\pi_i$ for $i \le 2$, and express the groups $\pi_3$ by the one group $\pi_3(S^3)$. Section 3.5 shows that $\pi_3(S^3) \cong \mathbb{Z}$. The last part turns the reasoning with exact sequences into an algorithm, and it shows where the algorithm stops.

## The symplectic groups

Let $\mathbb{H}^n$ be the set of columns $v = (v_1, \dots, v_n)$ of quaternions. We multiply vectors by scalars on the right, $v \lambda = (v_1 \lambda, \dots, v_n \lambda)$, and quaternionic $n \times n$ matrices act on the left by $(A v)_a = \sum_b A_{ab} v_b$. Since $\mathbb{H}$ is associative, $A (v \lambda) = (A v) \lambda$ and $(A B) v = A (B v)$. As a real vector space $\mathbb{H}^n = \mathbb{R}^{4n}$, and each matrix $A$ gives a real linear map of $\mathbb{R}^{4n}$, with products going to composites. Put
$$ \langle v, w \rangle = \sum_a \bar{w}_a v_a \in \mathbb{H} , \qquad |v|^2 = \langle v, v \rangle = \sum_a |v_a|^2 . $$
Then $\langle v \lambda, w \rangle = \langle v, w \rangle \lambda$ and $\langle v, w \lambda \rangle = \bar{\lambda} \langle v, w \rangle$, since $\overline{w_a \lambda} = \bar{\lambda} \bar{w}_a$. Let $A^*$ be the conjugate transpose of $A$, with the entries $(A^*)_{ab} = \overline{A_{ba}}$. The entry $(A^* A)_{ab} = \sum_c \overline{A_{ca}} A_{cb}$ is $\langle A e_b, A e_a \rangle$. So $A^* A = I$ exactly when the columns of $A$ are orthonormal.

The [[quaternionic-unitary-group|compact symplectic group]] is
$$ Sp(n) = \{ A \in M_n(\mathbb{H}) : A^* A = I \} , $$
with the topology of a subspace of $\mathbb{H}^{n^2} = \mathbb{R}^{4 n^2}$. It is closed and bounded, since each column is a unit vector, so it is compact. If $A^* A = I$, then the real linear map of $A$ is one to one, so it is onto, and the real map of $A^*$ is its inverse. So $A A^* = I$ as well. Since $\overline{x y} = \bar{y} \bar{x}$ in $\mathbb{H}$, we have $(A B)^* = B^* A^*$, so $(A B)^* A B = I$ for $A, B \in Sp(n)$, and $Sp(n)$ is a group. Products and $A \mapsto A^*$ are polynomial in the real coordinates, so they are continuous. For $n = 1$ the condition is $\bar{q} q = 1$, so $Sp(1) = S^3$, the unit quaternions.

::: proposition prop:fibr-symplectic-bundle (The symplectic bundles) {lean="none: Mathlib has no quaternionic matrix groups and no bundle structure on them"}
Let $n \ge 1$, and let $S^{4n+3}$ be the unit sphere of $\mathbb{H}^{n+1}$. The map $p \colon Sp(n + 1) \to S^{4n+3}$, $p(A) = A e_{n+1}$, is a fibre bundle with fibre $Sp(n)$.
:::

::: proof
We follow the proof of @prop:fibr-homogeneous, with two changes. The projection of $v$ on a unit vector $f$ is now $f \langle v, f \rangle$, with the scalar on the right, so that $\langle v - f \langle v, f \rangle, f \rangle = \langle v, f \rangle - \langle f, f \rangle \langle v, f \rangle = 0$. There is no determinant to correct.

Let $U_j = \{ u \in S^{4n+3} : u_j \ne 0 \}$. For $u \in U_j$ the vectors $u$ and $e_b$, $b \ne j$, form a basis of $\mathbb{H}^{n+1}$ for right scalars. They are independent: if $u \lambda + \sum_{b \ne j} e_b \mu_b = 0$, the coordinate $j$ gives $u_j \lambda = 0$, so $\lambda = 0$ and then each $\mu_b = 0$. They span, since $w = u u_j^{-1} w_j + \sum_{b \ne j} e_b (w_b - u_b u_j^{-1} w_j)$. Apply the Gram-Schmidt process to this list, with $u$ first. Each new vector minus its projections on the earlier ones is not $0$, by independence, so dividing by its norm gives orthonormal vectors $u, f_1, \dots, f_n$ that depend continuously on $u$. Let $s_j(u)$ be the matrix with the columns $f_1, \dots, f_n, u$. Its columns are orthonormal, so $s_j(u) \in Sp(n + 1)$, and $s_j(u) e_{n+1} = u$.

The map $p$ is continuous, and onto by the sections. If $A e_{n+1} = e_{n+1}$, then each other column $A e_a$ is orthogonal to $e_{n+1}$, so $A_{n+1, a} = \langle A e_a, e_{n+1} \rangle = 0$. So $A = \operatorname{diag}(B, 1)$ with $B^* B = I$, and the fibre over $e_{n+1}$ is $Sp(n)$. The map $\varphi_j(u, B) = s_j(u) \operatorname{diag}(B, 1)$ sends $U_j \times Sp(n)$ into $p^{-1}(U_j)$. Its inverse sends $A$ to $(u, B)$ with $u = A e_{n+1}$ and $\operatorname{diag}(B, 1) = s_j(u)^* A$, a matrix that fixes $e_{n+1}$ since $s_j(u)^* u = e_{n+1}$. Both maps are continuous, so $\varphi_j^{-1}$ is a local trivialization over $U_j$.
:::

::: corollary cor:fibr-symplectic-stable (The symplectic groups in low degrees) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
Let $n \ge 1$.

1. The inclusion induces isomorphisms $\pi_i(Sp(n)) \to \pi_i(Sp(n + 1))$ for $i < 4n + 2$, and maps onto for $i = 4n + 2$.
2. The group $Sp(n)$ is path-connected, and $\pi_1(Sp(n))$ and $\pi_2(Sp(n))$ are trivial.
3. The inclusion $S^3 = Sp(1) \to Sp(n)$ induces an isomorphism on $\pi_3$.
:::

::: proof
The bundle of @prop:fibr-symplectic-bundle is a Serre fibration by @thm:fibr-bundle-serre. Its sequence has the part $\pi_{i+1}(S^{4n+3}) \to \pi_i(Sp(n)) \to \pi_i(Sp(n + 1)) \to \pi_i(S^{4n+3})$, and the argument of @cor:fibr-classical-groups gives part 1, with $4n + 3$ in place of $n$. For part 2, $Sp(1) = S^3$ is path-connected with $\pi_1$ and $\pi_2$ trivial by @prop:hhgp-spheres, and part 1 with $i \le 2 < 4n + 2$ carries this to each $Sp(n)$. Part 3 is part 1 with $i = 3 < 4n + 2$.
:::

## Degrees up to two

::: proposition prop:fibr-low-degrees (The classical groups in degrees one and two) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
All the groups $SO(n)$, $U(n)$, $SU(n)$ and $Sp(n)$ with $n \ge 1$ are path-connected, and their groups $\pi_2$ are trivial. Their groups $\pi_1$ are $0$ for $SO(1)$, $SU(n)$ and $Sp(n)$, $\mathbb{Z}$ for $SO(2)$ and $U(n)$, and $\mathbb{Z}/2$ for $SO(n)$ with $n \ge 3$.
:::

::: proof
Path-connectedness and the groups $\pi_1$ are @cor:fibr-classical-groups and @cor:fibr-symplectic-stable, and $SO(1)$ is a point. For $\pi_2$ we start each family and then go up. The sequence of $G(n) \to G(n + 1) \to S$ has the part $\pi_2(G(n)) \to \pi_2(G(n + 1)) \to \pi_2(S)$, and $\pi_2(S) = 0$ for the spheres $S^n$ with $n \ge 3$ and $S^{2n+1}$ with $n \ge 1$. So $\pi_2(G(n)) = 0$ gives $\pi_2(G(n + 1)) = 0$ in these cases.

1. $SO(2)$ is a circle, and $\pi_2(S^1) = 0$, as in the proof of @cor:fibr-hopf-s2. The map $\rho \colon S^3 \to SO(3)$ of @prop:covr-so3 is a covering, so $\pi_2(SO(3)) \cong \pi_2(S^3) = 0$ by @prop:hhgp-covering. Then induction on $n \ge 3$ gives $\pi_2(SO(n)) = 0$.
2. $U(1) = S^1$ and $SU(1)$ is a point, and induction on $n \ge 1$ gives $\pi_2(U(n)) = \pi_2(SU(n)) = 0$.
3. For $Sp(n)$ this is part 2 of @cor:fibr-symplectic-stable.
:::

We write $0$ for a trivial group.

| $G$ | $\pi_1(G)$ | $\pi_2(G)$ |
| --- | --- | --- |
| $SO(1)$ | $0$ | $0$ |
| $SO(2)$ | $\mathbb{Z}$ | $0$ |
| $SO(n)$, $n \ge 3$ | $\mathbb{Z}/2$ | $0$ |
| $U(n)$, $n \ge 1$ | $\mathbb{Z}$ | $0$ |
| $SU(n)$, $n \ge 1$ | $0$ | $0$ |
| $Sp(n)$, $n \ge 1$ | $0$ | $0$ |

The proof used the sequences only to go up from the first group of each family. The first groups need other facts: a circle, the covering of $SO(3)$ by $S^3$, and the sphere $S^3$.

## The groups in degree three

In degree $3$ the spheres $S^3$ in the bundles stop being trivial terms, and each family starts with the group $\pi_3(S^3)$. For a unit quaternion $q$ let $L_q(x) = q x$ on $\mathbb{H} = \mathbb{R}^4$. We order the real basis of $\mathbb{H}$ as $i, j, k, 1$, so that $e_4 = 1$ and $SO(3) = \{ \operatorname{diag}(C, 1) \}$ acts on the imaginary quaternions, as in @prop:fibr-so3.

::: proposition prop:fibr-pi3 (The groups in degree three) {lean="none: Mathlib has no long exact sequence of homotopy groups and no homotopy groups of spheres"}
1. $\pi_3(SO(3)) \cong \pi_3(S^3)$.
2. The map $\Phi \colon S^3 \times SO(3) \to SO(4)$, $\Phi(q, C) = L_q \operatorname{diag}(C, 1)$, is a homeomorphism. So $\pi_i(SO(4)) \cong \pi_i(S^3) \times \pi_i(SO(3))$ for $i \ge 1$, and $\pi_3(SO(4)) \cong \pi_3(S^3) \times \pi_3(S^3)$.
3. The map $S^1 \times SU(n) \to U(n)$, $(z, B) \mapsto \operatorname{diag}(z, 1, \dots, 1) B$, is a homeomorphism. So $\pi_i(U(n)) \cong \pi_i(SU(n))$ for $i \ge 2$. Also $\pi_3(U(1)) = 0$, and $\pi_3(U(n)) \cong \pi_3(SU(n)) \cong \pi_3(S^3)$ for $n \ge 2$.
4. $\pi_3(Sp(n)) \cong \pi_3(S^3)$ for $n \ge 1$.
5. $\pi_3(SO(n)) \cong \pi_3(SO(5))$ for $n \ge 5$, and $\pi_3(SO(5))$ is the quotient of $\pi_3(SO(4))$ by the image of $\partial \colon \pi_4(S^4) \to \pi_3(SO(4))$.
:::

::: proof
1. The covering $\rho$ of @prop:covr-so3 induces an isomorphism on $\pi_3$ by @prop:hhgp-covering.
2. The map $L_q$ is real linear with $|q x| = |x|$, so $L_q \in O(4)$. Its entries are linear in $q$, and $\det L_q$ is a continuous map from the connected space $S^3$ to $\{ \pm 1 \}$ with $\det L_1 = 1$, so $L_q \in SO(4)$. Also $L_q L_{q'} = L_{q q'}$. So $\Phi$ is continuous, and $\Phi(q, C)(1) = q$ since $\operatorname{diag}(C, 1)$ fixes $e_4 = 1$. Define $\Psi(B) = (q, C)$ with $q = B(1)$ and $\operatorname{diag}(C, 1) = L_{\bar{q}} B$. This matrix lies in $SO(4)$ and fixes $1$, since $\bar{q} q = 1$, so it has this form with $C \in SO(3)$, as in the proof of @prop:fibr-homogeneous. Both composites are the identity, since $L_q L_{\bar{q}} = L_1 = I$, and $\Psi$ is continuous. The map $\Phi$ sends the base point $(1, I)$ to $I$, so @prop:hhgp-product gives the isomorphisms, and part 1 gives the last one.
3. For $A \in U(n)$ we have $|\det A|^2 = \det(A^* A) = 1$. The inverse map is $A \mapsto (\det A, \operatorname{diag}(\overline{\det A}, 1, \dots, 1) A)$, and the second matrix has the determinant $\overline{\det A} \det A = 1$. Both maps are continuous and keep the base points $(1, I)$ and $I$. So $\pi_i(U(n)) \cong \pi_i(S^1) \times \pi_i(SU(n))$ by @prop:hhgp-product, and $\pi_i(S^1) = 0$ for $i \ge 2$. So $\pi_3(U(1)) = \pi_3(S^1) = 0$. By part 1 of @prop:fibr-so3, $SU(2) \cong S^3$, and part 3 of @cor:fibr-classical-groups with $i = 3 < 2n$ gives $\pi_3(SU(2)) \cong \pi_3(SU(n))$ for $n \ge 2$.
4. This is part 3 of @cor:fibr-symplectic-stable.
5. Part 2 of @cor:fibr-classical-groups with $i = 3 < n - 1$ gives the isomorphisms for $n \ge 5$. The sequence of $SO(4) \to SO(5) \to S^4$ has the part $\pi_4(S^4) \to \pi_3(SO(4)) \to \pi_3(SO(5)) \to \pi_3(S^4)$, and $\pi_3(S^4) = 0$. So the middle map is onto, and its kernel is the image of $\partial$.
:::

With $\pi_3(S^3) \cong \mathbb{Z}$ from Section 3.5, this gives $\pi_3(SO(3)) \cong \mathbb{Z}$, $\pi_3(SO(4)) \cong \mathbb{Z}^2$, $\pi_3(U(n)) \cong \pi_3(SU(n)) \cong \mathbb{Z}$ for $n \ge 2$, and $\pi_3(Sp(n)) \cong \mathbb{Z}$ for $n \ge 1$. The same section shows $\pi_4(S^4) \cong \mathbb{Z}$, so the image of $\partial$ in part 5 is a cyclic subgroup of $\mathbb{Z}^2$. @exr:fibr-pi3-so finds a generator and shows $\pi_3(SO(n)) \cong \mathbb{Z}$ for $n \ge 5$.

The map $\Phi$ is a homeomorphism, not a group isomorphism. So the bundle $SO(3) \to SO(4) \to S^3$ is trivial, with the section $q \mapsto L_q$. The bundle $SO(2) \to SO(3) \to S^2$ has no section, since a section $s$ would give $p_* s_* = \mathrm{id}$ on $\pi_2(S^2)$, which maps onto $\mathbb{Z}$ by @prop:hhgp-spheres, while $\pi_2(SO(3)) = 0$.

## The stable ranges

::: corollary cor:fibr-stable-ranges (Stable ranges) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
Let $i \ge 0$. The inclusions induce isomorphisms
$$ \begin{array}{ll} \pi_i(SO(n)) \cong \pi_i(SO(n + 1)) & \text{for } n \ge i + 2 , \\ \pi_i(U(n)) \cong \pi_i(U(n + 1)) & \text{for } 2n > i , \\ \pi_i(Sp(n)) \cong \pi_i(Sp(n + 1)) & \text{for } 4n + 2 > i , \end{array} $$ {#eq:fibr-stable-ranges}
and the same for $SU$ as for $U$.
:::

::: proof
These are part 2 and part 3 of @cor:fibr-classical-groups and part 1 of @cor:fibr-symplectic-stable.
:::

So for fixed $i$ the group $\pi_i(G(n))$ does not depend on $n$ once $n$ is large. This common group is the stable group, and @eq:fibr-stable-ranges says where it starts. In degrees up to $3$ the stable groups are as follows, where $0$ in the column $i = 0$ means one path component.

| $i$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $SO$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\pi_3(SO(5))$ |
| $U$ | $0$ | $\mathbb{Z}$ | $0$ | $\pi_3(S^3)$ |
| $Sp$ | $0$ | $0$ | $0$ | $\pi_3(S^3)$ |

For $U$ the stable $\pi_3$ starts at $U(2)$ by part 3 of @prop:fibr-pi3, and for $Sp$ at $Sp(1)$. For $SO$ the rule $n \ge i + 2$ gives $SO(5)$, and $SO(4)$ has the larger group $\pi_3(S^3)^2$ by part 2 of @prop:fibr-pi3.

## Ranks and orders

The computations above have a common pattern. Some terms of an exact sequence are known, and exactness gives the others. Part of this pattern is a counting rule. Let $G$ be a finitely generated abelian group. By @thm:fab-structure, $G \cong \mathbb{Z}^s \times T$ with $T$ finite, and $s$ is determined by $G$. We call $s$ the rank of $G$, as for free groups in @def:fab-rank.

::: lemma lem:fibr-ranks-orders (Ranks and orders fit) {lean="none: Mathlib has ranks of modules, but math3-lean has no tie to this label yet"}
Let $0 \to G_1 \to G_2 \to \dots \to G_m \to 0$ be an exact sequence of finitely generated abelian groups. Then $\sum_k (-1)^k \operatorname{rank} G_k = 0$. If all the $G_k$ are finite, then $\prod_k |G_k|^{(-1)^k} = 1$.
:::

::: proof
*The rank is the largest number of independent elements.* Let $G = \mathbb{Z}^s \times T$, and let $x_1, \dots, x_t \in G$ be independent, that is, $\sum n_l x_l = 0$ with integers $n_l$ only for $n_1 = \dots = n_t = 0$. Let $y_l \in \mathbb{Z}^s$ be the first component of $x_l$. If $\sum n_l y_l = 0$, then $\sum n_l x_l \in T$, so $|T| \sum n_l x_l = 0$ and all $n_l = 0$. So the $y_l$ are independent over $\mathbb{Z}$, hence over $\mathbb{Q}$ after clearing denominators, and $t \le s$. The basis vectors of $\mathbb{Z}^s$ give $s$ independent elements.

*Short sequences.* Let $0 \to A \xrightarrow{\alpha} G \xrightarrow{\beta} B \to 0$ be exact, with $r = \operatorname{rank} A$ and $s = \operatorname{rank} B$. Choose $r$ independent elements $a_i$ of $A$ and elements $g_j$ of $G$ whose images $\beta(g_j)$ are $s$ independent elements of $B$. If $\sum m_i \alpha(a_i) + \sum n_j g_j = 0$, then $\beta$ gives $\sum n_j \beta(g_j) = 0$, so all $n_j = 0$, and then all $m_i = 0$ since $\alpha$ is one to one. So $\operatorname{rank} G \ge r + s$. Conversely let $x_1, \dots, x_t \in G$ be independent. Write $B = \mathbb{Z}^s \times T_B$, and let $M$ be the integer $s \times t$ matrix whose column $l$ is the first component of $\beta(x_l)$. Its kernel over $\mathbb{Q}$ has dimension at least $t - s$, so it contains $t - s$ independent integer vectors $n$. For each, $\sum n_l \beta(x_l) \in T_B$, so $N = |T_B| n$ gives $\beta(\sum N_l x_l) = 0$, and $\sum N_l x_l \in \alpha(A)$. These $t - s$ elements of $\alpha(A) \cong A$ are independent, since the $x_l$ are. So $t - s \le r$, and $\operatorname{rank} G = r + s$.

*Long sequences.* Let $d_k \colon G_k \to G_{k+1}$ be the maps, and let $I_k \subseteq G_k$ be the image of $d_{k-1}$, with $I_1 = 0$ and $I_{m+1} = 0$. By exactness $I_k$ is the kernel of $d_k$, so $0 \to I_k \to G_k \to I_{k+1} \to 0$ is exact. The groups $I_k$ are finitely generated, by @cor:fab-subgroup-fg applied to their preimages in a group $\mathbb{Z}^a$ that maps onto $G_k$. So $\operatorname{rank} G_k = \operatorname{rank} I_k + \operatorname{rank} I_{k+1}$, and in $\sum_k (-1)^k \operatorname{rank} G_k$ each $\operatorname{rank} I_k$ appears twice with opposite signs. For finite groups, $|G_k| = |I_k| \, |I_{k+1}|$ by Lagrange's theorem, and the product telescopes in the same way.
:::

A finite abelian group of order $1$ is trivial, and one of prime order $p$ is cyclic by Lagrange's theorem, so it is $\mathbb{Z}/p$. An exact sequence $0 \to A \xrightarrow{\alpha} G \xrightarrow{\beta} B \to 0$ with $B$ free splits. Send a basis of $B$ to chosen preimages in $G$. This gives $\sigma \colon B \to G$ with $\beta \sigma = \mathrm{id}$, and then $(a, b) \mapsto \alpha(a) + \sigma(b)$ is an isomorphism $A \times B \to G$. These facts give the rules of the algorithm below.

::: algorithm alg:fibr-exact-solve (Filling in an exact sequence)
1. input: an exact sequence $G_1 \to \dots \to G_m$ of finitely generated abelian groups, where each term is given as $(s; d_1, \dots, d_t)$, meaning $\mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$, or is unknown. Exactness holds at $G_2, \dots, G_{m-1}$.
2. rule (a): if $G_{k-1} = 0$ and $G_{k+1} = 0$, set $G_k = 0$
3. rule (b): if $G_{k-1} = 0$ and $G_{k+2} = 0$, and one of $G_k$ and $G_{k+1}$ is known, set the other one equal to it
4. rule (c): if $G_{k-1} = 0$ and $G_{k+3} = 0$, and $G_k$ and $G_{k+2}$ are known with $G_{k+2}$ free, set $G_{k+1} = G_k \times G_{k+2}$
5. rule (d): for each stretch $0 \to G_a \to \dots \to G_b \to 0$ with exactly one unknown term $X$, set the rank of $X$ by @lem:fibr-ranks-orders. If this rank is $0$ and the other terms are finite, set the order of $X$ by the lemma. If the order is $1$ or a prime $p$, set $X = 0$ or $X = \mathbb{Z}/p$
6. repeat steps 2 to 5 until no rule changes a term. Return the terms, with the ranks and orders found for the terms that stay unknown
:::

Rule (a) and rule (b) are the two uses of exactness in Section 2.4: a term between two zeros is $0$, and $0 \to G_k \to G_{k+1} \to 0$ is an isomorphism. Rule (c) is the splitting above, and rule (d) is the counting of @lem:fibr-ranks-orders. Each rule sets a term only to a group that exactness forces, so the output is correct. It need not be complete. The function `Solve` in `examples/G10/fibrations/exact.go` follows the algorithm. The function `BundleSequence` in the same package writes down the sequence of one bundle from degree $N$ down to degree $1$. The bundles are those of Section 2.4 other than the Stiefel bundles, and those of @prop:fibr-symplectic-bundle. The known terms are $\pi_i(S^m) = 0$ for $i < m$ and $\pi_m(S^m) = \mathbb{Z}$, which Section 3.5 proves for $m \ge 3$. It ends the sequence with $0$ when the fibre is path-connected, since then $\pi_1(E) \to \pi_1(B)$ is onto. All the groups $\pi_1$ in these bundles are abelian: the groups and the spheres $S^1$ and $S^3$ are H-spaces (@cor:hhgp-h-space-sum), and the other spaces are simply connected. The function `Table` runs `Solve` up each family from its first group and prints the table of @prop:fibr-low-degrees.

::: example ex:fibr-solver (What the rules see)
1. For $SO(3) \to SO(4) \to S^3$ in degree $1$ the sequence is $0 = \pi_2(S^3) \to \mathbb{Z}/2 \to \pi_1(SO(4)) \to \pi_1(S^3) = 0$. Rule (b) gives $\pi_1(SO(4)) = \mathbb{Z}/2$.
2. For $SO(2) \to SO(3) \to S^2$, with $\pi_2(SO(3)) = 0$ known, the sequence ends with $0 \to \mathbb{Z} \to \mathbb{Z} \to \pi_1(SO(3)) \to 0$. Rule (d) gives the rank $1 - 1 = 0$, but no order, since the other terms are infinite. The order $2$ is the index of the image of the map $\mathbb{Z} \to \mathbb{Z}$, and Section 2.4 found this map from the covering by $S^3$. The rules see the groups, not the maps.
3. For $SO(3) \to SO(4) \to S^3$ in degree $3$, with $\pi_3(S^3) = \mathbb{Z}$ given, the sequence is $\pi_4(S^3) \to \mathbb{Z} \to \pi_3(SO(4)) \to \mathbb{Z} \to 0$. The term $\pi_4(S^3)$ is unknown, so no rule applies. If we knew that $\pi_3(SO(3)) \to \pi_3(SO(4))$ is one to one, rule (c) would give $\mathbb{Z}^2$. Part 2 of @prop:fibr-pi3 gets this from the section $q \mapsto L_q$.
:::

So an exact sequence gives a group only when the neighbouring terms are $0$ or are known through other facts, such as a covering, a section or a product. This is the reason for the care with the first group of each family above.

::: check chk:fibr-computing
1. Which of the groups $SO(5)$, $U(3)$ and $Sp(2)$ are simply connected?
2. Is the homeomorphism $\Phi$ of part 2 of @prop:fibr-pi3 a homomorphism for the product group structure on $S^3 \times SO(3)$? Compare $\Phi(1, C) \Phi(q, I)$ with $\Phi(q, C)$ at the vector $1$.
3. What does rule (d) of @alg:fibr-exact-solve give for $0 \to \mathbb{Z}/2 \to X \to \mathbb{Z}/3 \to 0$?
:::
