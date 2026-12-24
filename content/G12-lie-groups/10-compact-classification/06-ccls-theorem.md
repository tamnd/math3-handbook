---
title: The classification theorem
---

Two questions remain. Is a compact connected group determined by its root datum? And does each root datum belong to a group? For tori the answers are easy: the datum is a lattice with no roots, and a lattice $X^\vee$ gives the torus $iV/2\pi iX^\vee$ with $V = X^\vee \otimes \mathbb{R}$. We now add the roots.

## Uniqueness

::: theorem thm:ccls-uniqueness (The root datum determines the group) {lean="none: the proof is long and is left to a later pass"}
Let $G$ and $G_1$ be compact connected Lie groups with maximal tori $T$ and $T_1$, and let $f \colon X_*(T) \to X_*(T_1)$ be an isomorphism of their root data.

1. There is an isomorphism $\phi \colon G \to G_1$ with $\phi(T) = T_1$ whose derivative on $i\mathfrak{t}$ is $f$.
2. If $\phi'$ is another one, then there is a $t \in T$ with $\phi'(x) = \phi(txt^{-1})$ for all $x \in G$.
:::

::: proof
The plan is this. The isomorphism theorem gives an isomorphism of the complex Lie algebras. We choose the root vectors so that it takes $\mathfrak{g}$ to $\mathfrak{g}_1$. Then the lattices show that it descends from the universal covering groups to $G$ and $G_1$.

*Part 1, the Lie algebras.* We extend $f$ to a linear isomorphism $i\mathfrak{t} \to i\mathfrak{t}_1$. It takes the coroots of $G$ to those of $G_1$. It also takes $i\mathfrak{z}$ to $i\mathfrak{z}_1$, because these are the sets of the common zeros of all roots. Let $\{\alpha_1, \dots, \alpha_\ell\}$ be a base of $\Phi$. The elements $\beta_i = f_*\alpha_i$ are a base of the roots of $G_1$, and $f_*$ gives an isomorphism of root systems. By @thm:mtor-su2-root there are $E_i \in \mathfrak{g}_{\alpha_i}$ such that $F_i = -\sigma E_i$ satisfies $[E_i, F_i] = \alpha_i^\vee$. Choose $E'_i$ and $F'_i = -\sigma_1E'_i$ for $\beta_i$ in the same way, where $\sigma_1$ is the conjugation of $(\mathfrak{g}_1)_{\mathbb{C}}$. By @thm:ccls-isomorphism there is an isomorphism $g \colon \mathfrak{s}_{\mathbb{C}} \to (\mathfrak{s}_1)_{\mathbb{C}}$ with $E_i \mapsto E'_i$ and $F_i \mapsto F'_i$. For $\Phi = \varnothing$ both algebras are $0$.

The maps $g\sigma$ and $\sigma_1g$ are conjugate-linear, keep brackets, and agree on the $E_i$ and $F_i$. These generate $\mathfrak{s}_{\mathbb{C}}$, so $g\sigma = \sigma_1g$, and $g(\mathfrak{s}) = \mathfrak{s}_1$. Also $g(\alpha_i^\vee) = \beta_i^\vee = f(\alpha_i^\vee)$, so $g = f$ on $i\mathfrak{t}_{\mathfrak{s}}$. Together with $f$ on $i\mathfrak{z}$ we get an isomorphism $\psi \colon \mathfrak{g} \to \mathfrak{g}_1$ of Lie algebras whose complex linear extension is $f$ on $i\mathfrak{t}$.

*Part 1, the groups.* Let $q \colon \widehat G \to G$ and $q_1 \colon \widehat G_1 \to G_1$ be the universal coverings. By @thm:lcor-integrate $\psi$ is the derivative of an isomorphism $\Psi \colon \widehat G \to \widehat G_1$. The proof of @thm:ccls-fundamental-group shows that
$$ \ker q = \{ \widehat{\exp}(2\pi iH) : H \in X_*(T) \} , $$ {#eq:ccls-kernel}
and the same holds for $q_1$. As $f$ takes $X_*(T)$ onto $X_*(T_1)$, we get $\Psi(\ker q) = \ker q_1$. So $\Psi$ gives an isomorphism $\phi \colon G \to G_1$ with the derivative $\psi$. And $\phi(T) = \exp(\psi(\mathfrak{t})) = T_1$.

*Part 2.* The automorphism $\chi = \phi^{-1} \circ \phi'$ of $G$ is the identity on $T$. So $d\chi$ maps each root space to itself, and $d\chi(E_i) = c_iE_i$ with a $c_i \in \mathbb{C}$. As $d\chi$ commutes with $\sigma$, we have $d\chi(F_i) = \bar c_iF_i$. The bracket $\alpha_i^\vee$ stays fixed, so $|c_i| = 1$. The $\alpha_i$ are linearly independent on $i\mathfrak{t}$, so there is an $H \in i\mathfrak{t}$ with $e^{i\alpha_i(H)} = c_i$ for all $i$. For $t = \exp(iH)$ the maps $\operatorname{Ad}(t)$ and $d\chi$ agree on $\mathfrak{t}$, on the $E_i$ and on the $F_i$. These generate $\mathfrak{g}_{\mathbb{C}}$, so $\chi(x) = txt^{-1}$.
:::

::: corollary cor:ccls-isomorphic (Isomorphic groups) {lean="none: the proof needs the uniqueness and existence theorems for root data, which this library has not stated yet"}
Two compact connected Lie groups are isomorphic exactly if their root data are isomorphic.
:::

::: proof
If $\phi \colon G \to G_1$ is an isomorphism, then $\phi(T)$ is a maximal torus of $G_1$, and @prop:ccls-datum-of-group applies. The converse is @thm:ccls-uniqueness.
:::

The theorem also describes the automorphisms of $G$. Let $\operatorname{Inn}(G)$ be the group of the inner automorphisms $x \mapsto gxg^{-1}$, and let $\operatorname{Aut}(R)$ be the group of the automorphisms of the root datum $R$ of $G$. It contains $W$.

::: corollary cor:ccls-automorphisms (Outer automorphisms) {lean="none: the proof needs the uniqueness theorem for root data, which this library has not stated yet"}
Let $G$ be a compact connected Lie group with the root datum $R$ and a base $B$ of the roots. Then
$$ \operatorname{Aut}(G)/\operatorname{Inn}(G) \cong \operatorname{Aut}(R)/W \cong \{ f \in \operatorname{Aut}(R) : f_*(B) = B \} . $$ {#eq:ccls-outer}
:::

::: proof
For $f \in \operatorname{Aut}(R)$ let $\phi_f$ be an automorphism of $G$ with the derivative $f$ on $i\mathfrak{t}$. It is unique up to an inner automorphism, so $f \mapsto \phi_f$ gives a homomorphism $\operatorname{Aut}(R) \to \operatorname{Aut}(G)/\operatorname{Inn}(G)$. It is onto: an automorphism of $G$ takes $T$ to a conjugate of $T$, so after an inner automorphism it takes $T$ to $T$. If $\phi_f$ is the conjugation with $g$, then $g \in N(T)$, and $f$ is the action of its class in $W$. So the kernel is $W$. For the second isomorphism we use that bases correspond to chambers, and that for two bases exactly one element of $W$ takes the first to the second (@thm:mtor-weyl-roots). So each coset of $W$ in $\operatorname{Aut}(R)$ contains exactly one $f$ that keeps $B$.
:::

## Existence

The first step takes a semisimple complex Lie algebra to a compact group.

::: corollary cor:ccls-compact-group (A compact group for each algebra) {lean="none: the proof needs the compact real form of a complex Lie algebra, which this library has not stated yet"}
Let $L$ be a semisimple complex Lie algebra, with $H$, $\mathfrak{u}$ and $\mathfrak{t}$ as in @thm:ccls-compact-form. There is a compact simply connected Lie group $G$ with the Lie algebra $\mathfrak{u}$, so $\mathfrak{g}_{\mathbb{C}} \cong L$. The roots of $G$ with respect to the torus with the Lie algebra $\mathfrak{t}$ are the roots of $L$ with respect to $H$.
:::

::: proof
By @thm:lhaa-compact-algebra there is a compact Lie group with the Lie algebra $\mathfrak{u}$, which has the center $0$. Its identity component has a compact universal covering group $G$ (@thm:ccls-weyl-finite). The roots agree by @prop:mtor-roots-a9.
:::

::: theorem thm:ccls-existence (Each root datum belongs to a group) {lean="none: the proof is long and is left to a later pass"}
For each root datum $(X, \Phi, X^\vee, \Phi^\vee)$ there is a compact connected Lie group whose root datum is isomorphic to it. (If $\Phi$ has a part of the type $E_6$, $E_7$, $E_8$ or $F_4$, the proof uses the theorem of Serre that A9 states without proof.)
:::

::: proof
If $\Phi = \emptyset$, then $\Phi^\vee = \emptyset$, and the torus $iV/2\pi iX^\vee$ with $V = X^\vee \otimes \mathbb{R}$ has this datum. Let $\Phi \ne \emptyset$.

*The Lie algebra.* By @lem:ccls-datum-space $\Phi$ is a root system in its real span $E$. It is the orthogonal union of irreducible root systems (@prop:rsys-decomposition), and each of them has one of the types of @thm:dynk-root-systems. For the types $A_n$ to $D_n$ the Lie algebras $\mathfrak{sl}(n + 1, \mathbb{C})$, $\mathfrak{so}(2n + 1, \mathbb{C})$, $\mathfrak{sp}(2n, \mathbb{C})$ and $\mathfrak{so}(2n, \mathbb{C})$ have these root systems. For the exceptional types we use Serre's theorem, which A9 states without proof (@thm:dynk-serre). For $G_2$ we can use the algebra of @thm:ccls-g2 in its place, whose proof does not need this section. The direct sum of these algebras is a semisimple Lie algebra with the root system $\Phi$.

*The covering group.* By @cor:ccls-compact-group there is a compact simply connected group $\widetilde S$ with this complexified Lie algebra. Let $T_S$ be its maximal torus with the roots $\Phi$. Let $V = X^\vee \otimes \mathbb{R} = V_0 \oplus V_1$ as in @lem:ccls-datum-space. The space $V_1$ is the dual of $E$, so we can identify it with $i\mathfrak{t}_S$ in such a way that the elements $\alpha^\vee \in \Phi^\vee$ are the coroots. Then $\widehat G = iV_0 \times \widetilde S$ is a Lie group with the Lie algebra $iV_0 \oplus \mathfrak{s}$, and $iV$ is a maximal abelian subalgebra of it. Let $\Gamma = \{ \widehat{\exp}(2\pi iv) : v \in X^\vee \}$.

*$\Gamma$ is central and discrete.* For $v = v_0 + v_1 \in X^\vee$ and $\alpha \in \Phi$ we have $\alpha(v_1) = \alpha(v) \in \mathbb{Z}$, so $\exp(2\pi iv_1) \in Z(\widetilde S)$ by @thm:ccls-center. So $\Gamma$ is central. The map $v \mapsto \widehat{\exp}(2\pi iv)$ from $V$ onto the closed subgroup $iV_0 \times T_S$ is a covering with the kernel $\{0\} \times X_*(T_S)$. This is $\mathbb{Z}\Phi^\vee$ by @lem:ccls-simply-connected-lattice. The lattice $X^\vee$ contains $\mathbb{Z}\Phi^\vee$ and is discrete in $V$. So its image $\Gamma$ is discrete.

*The group.* Let $G = \widehat G/\Gamma$. It is a connected Lie group with the Lie algebra $iV_0 \oplus \mathfrak{s}$. The image $T$ of $iV$ is isomorphic to $iV/2\pi iX^\vee$, so it is a torus. $G$ is the product of $T$ and the image of $\widetilde S$, which are both compact. So $G$ is compact, and $T$ is a maximal torus. For $H \in V$ we have $\exp(2\pi iH) = e$ in $G$ exactly if $\widehat{\exp}(2\pi iH) \in \Gamma$. This means that $H \in X^\vee + \mathbb{Z}\Phi^\vee = X^\vee$. So $X_*(T) = X^\vee$, and $X^*(T) = X$. The roots of $G$ are those of $\widetilde S$, extended by $0$ on $V_0$. These are the elements of $\Phi$, and the coroots are those of $\Phi^\vee$.
:::

::: theorem thm:ccls-classification (Classification of compact connected Lie groups) {lean="none: the proof needs the uniqueness and existence theorems for root data, which this library has not stated yet"}
The root datum gives a bijection from the isomorphism classes of compact connected Lie groups to the isomorphism classes of root data. Let $G$ have the root datum $(X, \Phi, X^\vee, \Phi^\vee)$. Then:

1. $\dim G$ is the rank of $X$ plus $|\Phi|$.
2. $G$ is a torus exactly if $\Phi$ is empty. It is semisimple exactly if $\Phi$ spans $X \otimes \mathbb{R}$.
3. $\pi_1(G) \cong X^\vee/\mathbb{Z}\Phi^\vee$ and $Z(G) \cong \operatorname{Hom}(X/\mathbb{Z}\Phi, U(1))$. So $G$ is simply connected exactly if $X^\vee = \mathbb{Z}\Phi^\vee$, and it has a trivial center exactly if $X = \mathbb{Z}\Phi$.
:::

::: proof
The map is well defined and injective by @cor:ccls-isomorphic, and onto by @thm:ccls-existence. Statement 1 is part of @prop:mtor-roots-a9, and so is the first half of statement 2. The roots span $i\mathfrak{t}^*$ exactly if they have no common zero $\ne 0$, so exactly if $\mathfrak{z} = 0$. Statement 3 collects @thm:ccls-fundamental-group and @thm:ccls-center.
:::

One step rests on a theorem that this handbook does not prove. For the types $E_6$, $E_7$, $E_8$ and $F_4$ the existence of the Lie algebra comes from Serre's theorem. For $G_2$ Section 10.8 gives a construction that does not need it. All other statements of this section have full proofs.

## The groups with one pair of roots

As an example we find all compact connected groups with $\mathfrak{s} \cong \mathfrak{su}(2)$. So $\Phi = \{\pm\alpha\}$.

::: proposition prop:ccls-one-root (One pair of roots) {lean="none: the proof needs the classification by root data, which this library has not stated yet"}
Let $k \ge 1$. A compact connected group with the Lie algebra $\mathfrak{su}(2) \oplus \mathbb{R}^k$ is isomorphic to exactly one of
$$ SU(2) \times U(1)^k , \qquad SO(3) \times U(1)^k , \qquad U(2) \times U(1)^{k - 1} . $$
:::

::: proof
We classify the pairs $\alpha \in X$, $\alpha^\vee \in X^\vee$ with $\langle\alpha, \alpha^\vee\rangle = 2$. Write $\alpha = a\alpha_0$ and $\alpha^\vee = b\beta_0$ with integers $a, b \ge 1$ and elements $\alpha_0$, $\beta_0$ that are not $m$ times an element of their lattices for any integer $m \ge 2$. Then $ab\langle\alpha_0, \beta_0\rangle = 2$. So $(a, b)$ is $(2, 1)$, $(1, 2)$ or $(1, 1)$. An isomorphism keeps $a$ and $b$, so the three cases exclude each other.

Let $K \subset X^\vee$ be the kernel of $\alpha_0$, which has the rank $k$. In the first two cases $\alpha_0(\beta_0) = 1$, so $X^\vee = \mathbb{Z}\beta_0 \oplus K$. In the basis of $\beta_0$ and a basis of $K$ we have $\alpha = (2, 0)$ and $\alpha^\vee = (1, 0)$, or $\alpha = (1, 0)$ and $\alpha^\vee = (2, 0)$. These are the data of $SU(2) \times U(1)^k$ and of $SO(3) \times U(1)^k$.

In the third case there is a $v \in X^\vee$ with $\alpha(v) = 1$, because $\alpha = \alpha_0$ is not $m$ times an element of $X$ for any $m \ge 2$. Then $X^\vee = \mathbb{Z}v \oplus K$ and $\alpha^\vee = 2v + u$ with $u \in K$. As $\alpha^\vee$ is not twice an element, $u \notin 2K$. If we replace $v$ by $v + w$ with $w \in K$, then $u$ becomes $u - 2w$. So we can reach that $u$ has only the coordinates $0$ and $1$ in a basis of $K$, and not all are $0$. Such a $u$ is part of a basis of $K$. So all data of the third case are isomorphic. The group $U(2) \times U(1)^{k - 1}$ belongs to this case, because $\alpha$ and $\alpha^\vee$ of $U(2)$ are both $(1, -1)$.
:::

For $k = 1$ these are the three compact connected groups with the Lie algebra $\mathfrak{u}(2)$. For $k = 0$ there are two groups, $SU(2)$ and $SO(3)$.

::: check chk:ccls-theorem
1. Is each automorphism of a torus of dimension $2$ inner? What is $\operatorname{Aut}(R)$ here?
2. In the proof of @thm:ccls-existence, why does $X^\vee$ contain $\mathbb{Z}\Phi^\vee$?
3. Which root datum belongs to $SO(3) \times SO(3)$? Find $\operatorname{Aut}(G)/\operatorname{Inn}(G)$ for this group.
4. Can two compact connected groups with isomorphic lattices $X$ and isomorphic root systems $\Phi$ be different?
:::
