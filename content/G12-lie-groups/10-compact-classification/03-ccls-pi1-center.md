---
title: The fundamental group and the center
---

Which loops in a compact group can we shrink to a point? Look at $SO(3)$, where the rotations about one axis form a maximal torus $T$. One full turn, as a path of rotations from $I$ to $I$, is a loop that we cannot shrink. But two full turns form a loop that we can shrink. The reason is that the double turn is the image of a loop in $SU(2)$, and $SU(2)$ is simply connected. The double turn belongs to a coroot. We now show that coroots give all relations between loops in $T$.

For $H \in X_*(T)$ let $\ell_H$ be the loop $\ell_H(s) = \exp(isH)$ with $0 \le s \le 2\pi$. For a coroot, $\ell_{\alpha^\vee}(s) = \varphi_\alpha(d(s))$ by @eq:mtor-phi-torus. This is the image of a loop in $SU(2)$, so it shrinks to a point in $G$ (@fig:ccls-loop).

::: figure fig:ccls-loop {fig=g12-ccls-loop width=1.0}
Why the loop of a coroot shrinks. Left: the path from $0$ to $\alpha^\vee$ in $i\mathfrak{t}$ gives a closed curve in $T$. Middle: the curve in $T$ is the image of the great circle of the matrices $d(s)$ in the sphere $SU(2)$. Right: in the sphere the circle shrinks to a point, through circles that pass through $I$.
:::

## The coroot lattice of a simply connected group

::: lemma lem:ccls-simply-connected-lattice (Cocharacters of a simply connected group) {lean="none: the statement uses the coroots of a compact Lie group, which this library has not defined yet"}
Let $\widetilde S$ be a compact simply connected Lie group with a maximal torus $T$, and let $\{\alpha_1, \dots, \alpha_\ell\}$ be a base of $\Phi$. Then $X_*(T) = \mathbb{Z}\Phi^\vee$, and $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ is a basis of this lattice.
:::

::: proof
Let $\mathfrak{s}$ be the Lie algebra of $\widetilde S$. The group is semisimple by @cor:ccls-semisimple. So $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ is a basis of $i\mathfrak{t}$. All coroots are in $X_*(T)$ by @thm:mtor-su2-root. Let $H \in X_*(T)$. The [[fundamental-weight|fundamental weights]] $\omega_1, \dots, \omega_\ell$ satisfy $\omega_i(\alpha_j^\vee) = \delta_{ij}$, so $H = \sum_i \omega_i(H)\alpha_i^\vee$. We show that $\omega_i(H)$ is an integer. The weight $\omega_i$ is dominant, so there is an irreducible module of finite dimension of $\mathfrak{s}_{\mathbb{C}}$ with the highest weight $\omega_i$ (@cor:hwm-finite-classification). As $\widetilde S$ is simply connected, this module is the derivative of a representation $\rho$ of $\widetilde S$ (@thm:lcor-integrate). For a vector $v \ne 0$ of the weight $\omega_i$ we get $v = \rho(e)v = \rho(\exp(2\pi iH))v = e^{2\pi i\omega_i(H)}v$. So $\omega_i(H) \in \mathbb{Z}$.
:::

## The fundamental group

::: theorem thm:ccls-fundamental-group (The fundamental group from coroots) {lean="none: the statement uses the coroots of a compact Lie group, which this library has not defined yet"}
Let $T$ be a maximal torus of a compact connected Lie group $G$. The map $H \mapsto [\ell_H]$ is a homomorphism from $X_*(T)$ onto $\pi_1(G, e)$, and its kernel is $\mathbb{Z}\Phi^\vee$. So
$$ \pi_1(G) \cong X_*(T)/\mathbb{Z}\Phi^\vee . $$ {#eq:ccls-pi1}
:::

::: proof
Let $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$, and let $p \colon \widetilde S \to G$ be as in @thm:ccls-structure. The group $\widehat G = \mathfrak{z} \times \widetilde S$ is simply connected, and $q(Z, k) = \exp(Z)p(k)$ is a homomorphism to $G$ with a bijective derivative. So $q$ is the universal covering of $G$, and we can use the Lie algebra $\mathfrak{g}$ for $\widehat G$. Let $\widehat{\exp}$ be the exponential map of $\widehat G$. Let $\mathfrak{t}_{\mathfrak{s}} = \mathfrak{t} \cap \mathfrak{s}$, and let $T_S$ be the maximal torus of $\widetilde S$ with this Lie algebra.

*The lift of $\ell_H$.* The path $s \mapsto \widehat{\exp}(isH)$ is the lift of $\ell_H$ that starts at $e$. By @thm:lcor-universal-cover-group the map that takes a class of loops to the end of the lift is an isomorphism from $\pi_1(G, e)$ to $\ker q$. So we must study the map $H \mapsto \widehat{\exp}(2\pi iH)$ from $X_*(T)$ to $\ker q$. It is a homomorphism, because $\mathfrak{t}$ is abelian.

*The kernel.* Write $H = H_1 + H_2$ with $H_1 \in i\mathfrak{z}$ and $H_2 \in i\mathfrak{t}_{\mathfrak{s}}$. Then $\widehat{\exp}(2\pi iH)$ is the pair of $2\pi iH_1$ and $\exp(2\pi iH_2) \in \widetilde S$. It is the neutral element exactly if $H_1 = 0$ and $H_2 \in X_*(T_S)$. By @lem:ccls-simply-connected-lattice this means that $H \in \mathbb{Z}\Phi^\vee$.

*Onto.* An element of $\ker q$ is central in $\widehat G$. The center of $\widehat G$ is $\mathfrak{z} \times Z(\widetilde S)$, and $Z(\widetilde S) \subseteq T_S$ by @cor:mtor-center. So each element of $\ker q$ is $\widehat{\exp}(2\pi iH)$ with an $H \in i\mathfrak{t}$. As $q$ takes it to $e$, we have $\exp(2\pi iH) = e$ in $G$, so $H \in X_*(T)$.
:::

::: corollary cor:ccls-simply-connected (Simply connected groups) {lean="none: the statement uses the coroots of a compact Lie group, which this library has not defined yet"}
A compact connected Lie group $G$ is simply connected exactly if $X_*(T) = \mathbb{Z}\Phi^\vee$, and also exactly if $G$ is semisimple and $X^*(T) = P$.
:::

::: proof
The first statement is @eq:ccls-pi1. If $X_*(T) = \mathbb{Z}\Phi^\vee$, then the coroots span $i\mathfrak{t}$, so no $H \ne 0$ in $i\mathfrak{t}$ is a zero of all roots, and $\mathfrak{z} = 0$. For a semisimple $G$ the lattice $P$ is the dual of $\mathbb{Z}\Phi^\vee$ by @eq:ccls-weight-lattice, and $X^*(T)$ is the dual of $X_*(T)$. So the two equations are equivalent.
:::

::: example ex:ccls-classical-pi1 (The classical groups)
We use the coordinates of @ex:mtor-classical-tori, so $X_*(T) = \mathbb{Z}^n$ for $U(n)$, $SO(2n)$, $SO(2n + 1)$ and $Sp(n)$. Let $\mathbf{e}_1, \dots, \mathbf{e}_n$ be the standard basis. If a root is $\alpha$ in the dual coordinates, then $\alpha^\vee = 2\alpha/(\alpha, \alpha)$ for the standard scalar product, which $W$ keeps.

- $U(n)$: the coroots are $\mathbf{e}_j - \mathbf{e}_k$. They generate the integer vectors with the sum $0$. So $\pi_1(U(n)) \cong \mathbb{Z}$, by the sum of the coordinates.
- $SU(n)$: here $X_*(T)$ consists of the integer vectors with the sum $0$. So $\pi_1(SU(n)) = 0$.
- $SO(2n + 1)$: the roots $\pm\mathbf{e}_j \pm \mathbf{e}_k$ are their own coroots, and $\pm\mathbf{e}_j$ has the coroot $\pm2\mathbf{e}_j$. They generate the integer vectors with an even sum. So $\pi_1 \cong \mathbb{Z}/2$.
- $SO(2n)$ with $n \ge 2$: the coroots $\pm\mathbf{e}_j \pm \mathbf{e}_k$ generate the same lattice, and $\pi_1 \cong \mathbb{Z}/2$. For $n = 1$ there are no coroots, and $\pi_1(SO(2)) \cong \mathbb{Z}$.
- $Sp(n)$: the root $\pm2\mathbf{e}_j$ has the coroot $\pm\mathbf{e}_j$. So $\mathbb{Z}\Phi^\vee = \mathbb{Z}^n$ and $\pi_1(Sp(n)) = 0$.

These are the groups of @thm:gsub-pi1-classical, which came from spheres and exact sequences.
:::

## The center

Let $P^\vee = \{H \in i\mathfrak{t} : \alpha(H) \in \mathbb{Z} \text{ for all } \alpha \in \Phi\}$. If $G$ is semisimple, then this is the dual lattice of $\mathbb{Z}\Phi$.

::: theorem thm:ccls-center (The center from roots) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $T$ be a maximal torus of a compact connected Lie group $G$.

1. $Z(G) \cong \operatorname{Hom}(X^*(T)/\mathbb{Z}\Phi, U(1))$, and $H \mapsto \exp(2\pi iH)$ gives an isomorphism $P^\vee/X_*(T) \cong Z(G)$.
2. If $G$ is semisimple, then $|Z(G)| \cdot |\pi_1(G)| = [P : \mathbb{Z}\Phi]$. This number is the determinant of the Cartan matrix.
3. Let $\widetilde S$ be compact and simply connected, with the lattices $\mathbb{Z}\Phi \subseteq P$. For each lattice $L$ with $\mathbb{Z}\Phi \subseteq L \subseteq P$ there is exactly one subgroup $\Gamma$ of $Z(\widetilde S)$ such that the maximal torus of $\widetilde S/\Gamma$ has the character lattice $L$. So these quotients correspond to the subgroups of $P/\mathbb{Z}\Phi$.
:::

::: proof
*Part 1.* The first statement is @lem:ccls-center-bound. For $t = \exp(2\pi iH)$ we have $e^\alpha(t) = e^{2\pi i\alpha(H)}$. So $t$ is central exactly if $H \in P^\vee$, and $t = e$ exactly if $H \in X_*(T)$.

*Part 2.* For two lattices $M \subseteq N$ of the same rank there are a basis $n_1, \dots, n_r$ of $N$ and integers $d_j \ge 1$ such that $d_1n_1, \dots, d_rn_r$ is a basis of $M$ (@prop:snf-stacked). So $N/M$ and the quotient $M^*/N^*$ of the dual lattices are both isomorphic to $\bigoplus_j \mathbb{Z}/d_j$. With $M = \mathbb{Z}\Phi^\vee$ and $N = X_*(T)$ we get $|\pi_1(G)| = [P : X^*(T)]$. As $|Z(G)| = [X^*(T) : \mathbb{Z}\Phi]$, the product is $[P : \mathbb{Z}\Phi]$. This index is the determinant by @prop:hwm-index.

*Part 3.* By part 1 and @lem:ccls-simply-connected-lattice we have $Z(\widetilde S) \cong P^\vee/\mathbb{Z}\Phi^\vee$. So the subgroups $\Gamma$ correspond to the lattices $L'$ with $\mathbb{Z}\Phi^\vee \subseteq L' \subseteq P^\vee$, and $L'$ is the cocharacter lattice of $\widetilde S/\Gamma$. Its dual $L$ is the character lattice, and $L' \mapsto L$ is a bijection to the lattices between $\mathbb{Z}\Phi$ and $P$.
:::

The largest lattice $L = P$ gives $\widetilde S$, and the smallest one $L = \mathbb{Z}\Phi$ gives $\widetilde S/Z(\widetilde S)$, which has a trivial center. Different lattices can give isomorphic groups, as @prop:ccls-four-groups shows.

::: proposition prop:ccls-centers (Centers of the simply connected groups) {lean="none: the proof is long and is left to a later pass"}
Let $\Phi$ be irreducible. The group $P/\mathbb{Z}\Phi$ is cyclic of order $n + 1$ for the type $A_n$, and of order $2$ for $B_n$ and $C_n$. For $D_n$ it is $\mathbb{Z}/4$ if $n$ is odd, and $\mathbb{Z}/2 \times \mathbb{Z}/2$ if $n$ is even. It has the order $3$ for $E_6$ and $2$ for $E_7$, and it is trivial for $E_8$, $F_4$ and $G_2$.
:::

::: proof
The orders are the determinants in @prop:dynk-det. A group of order $1$, $2$ or $3$ is cyclic. For $A_n$ the group is dual to the center of $SU(n + 1)$, which is cyclic (@prop:mtor-classical). Let the type be $D_n$ with $n \ge 4$. The lattice $\mathbb{Z}\Phi$ consists of the $m \in \mathbb{Z}^n$ with an even sum. A vector $\lambda$ is in $P$ exactly if all $\lambda_j \pm \lambda_k$ with $j \ne k$ are integers. So either all $\lambda_j$ are integers, or all are in $\tfrac{1}{2} + \mathbb{Z}$. With $\mathbf{s} = \tfrac{1}{2}(1, \dots, 1)$ the four classes are those of $0$, $\mathbf{e}_1$, $\mathbf{s}$ and $\mathbf{s} + \mathbf{e}_1$. Here $2\mathbf{e}_1 \in \mathbb{Z}\Phi$. The vector $2\mathbf{s} = (1, \dots, 1)$ has the sum $n$, so it is in $\mathbb{Z}\Phi$ exactly if $n$ is even. If $n$ is odd, then the class of $\mathbf{s}$ has the order $4$. If $n$ is even, then all classes have an order at most $2$.
:::

::: example ex:ccls-su4 (The three groups of $\mathfrak{su}(4)$)
Here $P/\mathbb{Z}\Phi$ is cyclic of order $4$, so it has three subgroups. They give $SU(4)$ with $\pi_1 = 0$, $SU(4)/\{\pm I\}$ with $\pi_1 \cong \mathbb{Z}/2$, and $PSU(4) = SU(4)/Z(SU(4))$ with $\pi_1 \cong \mathbb{Z}/4$. The three fundamental groups are different, so the three groups are not isomorphic. The second one is $SO(6)$: by @thm:lcor-low-rank it has the algebra $\mathfrak{su}(4)$, and its fundamental group has the order $2$.
:::

::: check chk:ccls-pi1
1. What are the coroots and $X_*(T)$ for $SO(3)$, in the coordinate for which $X_*(T) = \mathbb{Z}$?
2. Why is the loop of a coroot in $T$ contractible in $G$, but not in $T$?
3. What does @thm:ccls-center say about $Z(G)$ if $G$ is a torus?
:::
