---
title: The root datum
---

In Section 10.1 the coroots of $SO(4)$ and of $SO(3) \times SU(2)$ were the same vectors, but they had a different position in the lattice. We now collect the lattices, the roots and the coroots into one object. It is defined with integers and finite sets only.

::: definition def:ccls-root-datum (Root datum)
Let $X$ and $X^\vee$ be free abelian groups of finite rank. Let $\langle\ , \ \rangle \colon X \times X^\vee \to \mathbb{Z}$ be a bilinear map that makes each of them the dual of the other one. Let $\Phi \subseteq X$ and $\Phi^\vee \subseteq X^\vee$ be finite sets with a bijection $\alpha \mapsto \alpha^\vee$. Then $(X, \Phi, X^\vee, \Phi^\vee)$ is a root datum if for all $\alpha \in \Phi$:

1. $\langle\alpha, \alpha^\vee\rangle = 2$;
2. $x \mapsto x - \langle x, \alpha^\vee\rangle\alpha$ maps $\Phi$ to $\Phi$, and $y \mapsto y - \langle\alpha, y\rangle\alpha^\vee$ maps $\Phi^\vee$ to $\Phi^\vee$;
3. the only rational multiples of $\alpha$ in $\Phi$ are $\pm\alpha$.

Let $T$ be a maximal torus of a compact connected Lie group $G$. The **root datum of a compact group** $G$ with respect to $T$ is $(X^*(T), \Phi, X_*(T), \Phi^\vee)$, where $\Phi^\vee$ is the set of the coroots.
:::

::: lean def:ccls-root-datum
:::

An isomorphism from $(X, \Phi, X^\vee, \Phi^\vee)$ to $(X_1, \Phi_1, X_1^\vee, \Phi_1^\vee)$ is an isomorphism of groups $f \colon X^\vee \to X_1^\vee$ with the following property. Let $f_* \colon X \to X_1$ be the map with $\langle f_*\lambda, f(y)\rangle = \langle\lambda, y\rangle$. Then $f_*\Phi = \Phi_1$, and $f(\alpha^\vee) = (f_*\alpha)^\vee$ for all $\alpha \in \Phi$.

::: proposition prop:ccls-datum-of-group (The datum of a group) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $G$ and $G_1$ be compact connected Lie groups with maximal tori $T$ and $T_1$.

1. $(X^*(T), \Phi, X_*(T), \Phi^\vee)$ is a root datum.
2. Let $\phi \colon G \to G_1$ be an isomorphism with $\phi(T) = T_1$. Then its derivative on $i\mathfrak{t}$ gives an isomorphism of the root data. In particular the datum does not depend on $T$, up to isomorphism.
:::

::: proof
*Part 1.* The two lattices are dual to each other by @eq:mtor-lattices. The coroots are cocharacters, $\alpha(\alpha^\vee) = 2$, and the reflections of condition 2 are the actions of $s_\alpha \in W$ on $i\mathfrak{t}^*$ and on $i\mathfrak{t}$ (@thm:mtor-su2-root). An element of $W$ permutes the roots, and so also the coroots. Condition 3 is @prop:mtor-roots-a9, and it gives $\alpha^\vee \ne \beta^\vee$ for $\alpha \ne \beta$.

*Part 2.* The map $d\phi$ takes the kernel of $H \mapsto \exp(2\pi iH)$ to the one for $T_1$, and root spaces to root spaces. The coroot $\alpha^\vee$ is the element of $[\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}]$ with $\alpha(\alpha^\vee) = 2$. So $d\phi$ keeps the coroots too. Two maximal tori of $G$ are conjugate (@thm:mtor-conjugacy), and a conjugation is an isomorphism.
:::

We need one fact about abstract root data.

::: lemma lem:ccls-datum-space (Roots in a root datum) {lean="none: the proof is long and is left to a later pass"}
Let $(X, \Phi, X^\vee, \Phi^\vee)$ be a root datum with $\Phi \ne \emptyset$. Then $\Phi$ is a root system in its real span $E$, and $\langle\beta, \alpha^\vee\rangle$ are its integers. The space $V = X^\vee \otimes \mathbb{R}$ is the direct sum of $V_0 = \{v : \langle\alpha, v\rangle = 0 \text{ for all } \alpha \in \Phi\}$ and of the span $V_1$ of $\Phi^\vee$.
:::

::: proof
The reflections $s_\alpha$ map $E$ to itself and permute the finite set $\Phi$, which spans $E$. So they generate a finite group. The average of a scalar product over this group is a scalar product on $E$ that all $s_\alpha$ keep. As $s_\alpha\alpha = -\alpha$ and $s_\alpha$ is the identity on a hyperplane, it is the orthogonal reflection. So $\langle\beta, \alpha^\vee\rangle = 2(\beta, \alpha)/(\alpha, \alpha)$, and $\Phi$ is a root system (@def:rsys-root-system).

For a base $\{\alpha_1, \dots, \alpha_\ell\}$ the matrix $(\langle\alpha_i, \alpha_j^\vee\rangle)$ has a determinant $\ne 0$ (@prop:dynk-det). So $\dim V_1 \ge \dim E$. On $E$ the function $\langle\,\cdot\,, \alpha^\vee\rangle$ determines $\alpha$, so $\Phi^\vee$ satisfies condition 3 too. Hence we can exchange $\Phi$ and $\Phi^\vee$, and get $\dim V_1 = \dim E$. So $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ is a basis of $V_1$. An element of $V_0 \cap V_1$ is $0$ by the same determinant. And $\dim V_0 = \dim V - \dim E$.
:::

::: pitfall pit:ccls-coroots-needed (The roots do not determine the coroots)
For a semisimple group the lattice $X$ with the roots determines the datum. In general it does not. The root of $U(2)$ is $\alpha = (1, -1) \in \mathbb{Z}^2$, and the root of $SO(3) \times U(1)$ is $(1, 0) \in \mathbb{Z}^2$. In both cases $\alpha$ is part of a basis of $X$, so an isomorphism of lattices takes one pair $(X, \Phi)$ to the other one. But the coroot of $U(2)$ is $(1, -1)$, which is part of a basis of $X^\vee$. The coroot of $SO(3) \times U(1)$ is $(2, 0)$, which is not.
:::

## The classical groups and duality

For the classical groups the lattices are $\mathbb{Z}^n$, except for $SU(n)$. The table follows from @prop:mtor-classical and @ex:ccls-classical-pi1, with $j < k$.

| Group | $X$ | Roots | $X^\vee$ | Coroots |
|---|---|---|---|---|
| $U(n)$ | $\mathbb{Z}^n$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ | $\mathbb{Z}^n$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ |
| $SU(n)$ | $\mathbb{Z}^n/\mathbb{Z}(1, \dots, 1)$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ | $\{m \in \mathbb{Z}^n : \sum m_j = 0\}$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ |
| $SO(2n + 1)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm\mathbf{e}_j$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm2\mathbf{e}_j$ |
| $Sp(n)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm2\mathbf{e}_j$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm\mathbf{e}_j$ |
| $SO(2n)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$ |

The rows of $SO(2n + 1)$ and $Sp(n)$ differ by an exchange of the two halves. The definition of a root datum allows this exchange in general.

::: definition def:ccls-dual-datum (Dual root datum)
The **dual datum of a compact group** with the root datum $(X, \Phi, X^\vee, \Phi^\vee)$ is $(X^\vee, \Phi^\vee, X, \Phi)$.
:::

::: lean def:ccls-dual-datum
:::

So the datum of $Sp(n)$ is the dual of the datum of $SO(2n + 1)$. The data of $U(n)$ and $SO(2n)$ are their own duals. @fig:ccls-dual shows the case $n = 2$.

::: figure fig:ccls-dual {fig=g12-ccls-dual width=1.0}
Root data in the plane, with all lattice points of $\mathbb{Z}^2$. Left: roots and coroots of $SO(5)$. Right: roots and coroots of $Sp(2)$. The roots of one group are the coroots of the other one.
:::

::: proposition prop:ccls-dual-invariants (Duality exchanges center and fundamental group) {lean="none: the proof needs the center and the fundamental group from the roots, which this library has not stated yet"}
Let $G$ and $G^\vee$ be compact connected Lie groups whose root data are dual to each other. Then $Z(G^\vee) \cong \operatorname{Hom}(\pi_1(G), U(1))$ and $Z(G) \cong \operatorname{Hom}(\pi_1(G^\vee), U(1))$. So $G$ is simply connected exactly if $G^\vee$ has a trivial center.
:::

::: proof
By @thm:ccls-center $Z(G^\vee) \cong \operatorname{Hom}(X^\vee/\mathbb{Z}\Phi^\vee, U(1))$, and $X^\vee/\mathbb{Z}\Phi^\vee \cong \pi_1(G)$ by @thm:ccls-fundamental-group. The second statement is the first one for $G^\vee$. A finitely generated abelian group $A \ne 0$ has a homomorphism to $U(1)$ that is not trivial, because it is a sum of cyclic groups.
:::

For example $Sp(n)$ is simply connected, and its dual partner $SO(2n + 1)$ has a trivial center. The group $Sp(2) \cong \mathrm{Spin}(5)$ and its partner $SO(5)$ have the same Lie algebra. For $n \ge 3$ the partners have different Lie algebras.

::: check chk:ccls-root-datum
1. Write down the root datum of $SU(2)$ and of $SO(3)$, with $X = X^\vee = \mathbb{Z}$. Are they dual to each other?
2. What is the root datum of a torus of dimension $r$?
3. Which condition of @def:ccls-root-datum excludes the set $\{\pm1, \pm2\} \subset \mathbb{Z}$ of roots?
4. Which compact group has a root datum that is dual to the one of $SO(3) \times SO(3)$?
:::
