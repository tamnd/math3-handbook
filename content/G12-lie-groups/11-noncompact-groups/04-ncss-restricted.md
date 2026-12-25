---
title: Restricted roots
---

For $X \in \mathfrak{p}$ the map $\operatorname{ad} X$ is symmetric for $\kappa_\theta$, so it has real eigenvalues. If the elements of a subspace of $\mathfrak{p}$ commute, then their maps have a common basis of eigenvectors.

::: definition def:ncss-restricted-roots (Restricted roots)
Let $\mathfrak{a}$ be a maximal abelian subspace of $\mathfrak{p}$. For a linear form $\alpha$ on $\mathfrak{a}$ let $\mathfrak{g}_\alpha$ be the space of the $X \in \mathfrak{g}$ with $[H, X] = \alpha(H)X$ for all $H \in \mathfrak{a}$. A form $\alpha \ne 0$ with $\mathfrak{g}_\alpha \ne 0$ is a **restricted root**, and $m_\alpha = \dim\mathfrak{g}_\alpha$ is its *multiplicity*. The set of the restricted roots is $\Phi$.
:::

::: lean def:ncss-restricted-roots
:::

::: example ex:ncss-roots-sln (The group $SL(n, \mathbb{R})$)
Here $\mathfrak{a}$ is the space of the diagonal matrices $H = \operatorname{diag}(t_1, \dots, t_n)$ of trace $0$. As $[H, E_{ij}] = (t_i - t_j)E_{ij}$, the restricted roots are $t_i - t_j$ for $i \ne j$, all with multiplicity $1$. They form the system $A_{n - 1}$. For $SL(n, \mathbb{C})$ the space $\mathfrak{a}$ is the same, but $E_{ij}$ and $iE_{ij}$ span $\mathfrak{g}_\alpha$ over $\mathbb{R}$, so $m_\alpha = 2$.
:::

::: lemma lem:ncss-root-spaces (The decomposition) {lean="none: the proof is long and is left to a later pass"}
1. $\mathfrak{g} = \mathfrak{g}_0 \oplus \bigoplus_{\alpha \in \Phi} \mathfrak{g}_\alpha$, an orthogonal sum for $\kappa_\theta$, and $\Phi$ is finite and spans $\mathfrak{a}^*$.
2. $[\mathfrak{g}_\alpha, \mathfrak{g}_\beta] \subseteq \mathfrak{g}_{\alpha + \beta}$ and $\theta\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$.
3. $\mathfrak{g}_0 = \mathfrak{m} \oplus \mathfrak{a}$, where $\mathfrak{m} = \{U \in \mathfrak{k} : [U, \mathfrak{a}] = 0\}$.
4. If $H \in \mathfrak{a}$ is *regular*, that is, $\alpha(H) \ne 0$ for all $\alpha \in \Phi$, then the elements of $\mathfrak{p}$ that commute with $H$ are exactly those of $\mathfrak{a}$.
:::

::: proof
1\. This is the spectral theorem for commuting symmetric maps. If all $\alpha(H)$ are $0$, then $\operatorname{ad} H = 0$ and $H = 0$. So $\Phi$ spans $\mathfrak{a}^*$.

2\. The first part is the Jacobi identity. The second one holds because $\theta H = -H$.

3\. By part 2 $\theta\mathfrak{g}_0 = \mathfrak{g}_0$, so $\mathfrak{g}_0$ is the sum of its parts in $\mathfrak{k}$ and in $\mathfrak{p}$. The first is $\mathfrak{m}$. An element of $\mathfrak{p}$ that commutes with $\mathfrak{a}$ lies in $\mathfrak{a}$, because $\mathfrak{a}$ is maximal.

4\. For a regular $H$ the kernel of $\operatorname{ad} H$ is $\mathfrak{g}_0$, and $\mathfrak{g}_0 \cap \mathfrak{p} = \mathfrak{a}$.
:::

## The choice of $\mathfrak{a}$ {#sec:ncss-choice}

A symmetric matrix can be diagonalized by a rotation. We find such a rotation by a maximum. The fixed element $Z$ in the lemma will help us later.

::: lemma lem:ncss-maximum (Moving one space to another) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $\mathfrak{a}$ and $\mathfrak{b}$ be maximal abelian subspaces of $\mathfrak{p}$, and let $Z \in \mathfrak{a} \cap \mathfrak{b}$. There is a $k \in K$ with $\operatorname{Ad}(k)Z = Z$ and $\operatorname{Ad}(k)\mathfrak{b} = \mathfrak{a}$.
:::

::: proof
Let $H \in \mathfrak{a}$ and $B \in \mathfrak{b}$ be regular. The group $L = \{l \in \operatorname{Ad}(K) : lZ = Z\}$ is compact, since $\operatorname{Ad}(K) = K_1$ is. Let $l$ be a point where $l \mapsto \kappa(lB, H)$ has its maximum on $L$, and $Y = lB \in \mathfrak{p}$. For $U \in \mathfrak{k}$ with $[U, Z] = 0$ the derivative of $\kappa(e^{t\operatorname{ad} U}Y, H)$ at $t = 0$ is $\kappa([U, Y], H) = \kappa(U, [Y, H]) = 0$. Now $[Y, H]$ lies in $\mathfrak{k}$. It commutes with $Z$, because $Y$ and $H$ do. So we can take $U = [Y, H]$, and $U = 0$ since $\kappa$ is negative definite on $\mathfrak{k}$. By @lem:ncss-root-spaces $Y \in \mathfrak{a}$. The elements of $\mathfrak{p}$ that commute with $Y$ are those of $l\mathfrak{b}$, so $\mathfrak{a} \subseteq l\mathfrak{b}$. As $\mathfrak{a}$ is maximal, $\mathfrak{a} = l\mathfrak{b}$.
:::

::: theorem thm:ncss-a-conjugate (Maximal abelian subspaces are conjugate) {lean="none: the proof needs the adjoint representation of a Lie group, which Mathlib does not have"}
1. If $\mathfrak{a}$ and $\mathfrak{b}$ are maximal abelian subspaces of $\mathfrak{p}$, then $\mathfrak{a} = \operatorname{Ad}(k)\mathfrak{b}$ for some $k \in K$.
2. For each $X \in \mathfrak{p}$ there is a $k \in K$ with $\operatorname{Ad}(k)X \in \mathfrak{a}$.
:::

::: proof
For part 1 take $Z = 0$ in @lem:ncss-maximum. For part 2 choose a maximal abelian subspace $\mathfrak{b}$ that contains $X$.
:::

::: definition def:ncss-real-rank (Real rank)
The **real rank** of $\mathfrak{g}$, and of $G$, is $\dim\mathfrak{a}$.
:::

::: lean def:ncss-real-rank
:::

It depends only on $\mathfrak{g}$, by @thm:ncss-a-conjugate and @thm:ncss-conjugate. It is $0$ exactly if $\mathfrak{p} = 0$, so exactly if $\mathfrak{g}$ is compact.

## A root system {#sec:ncss-root-system}

The form $\kappa$ is an inner product on $\mathfrak{a}$. For $\alpha \in \mathfrak{a}^*$ let $H_\alpha \in \mathfrak{a}$ be the vector with $\kappa(H, H_\alpha) = \alpha(H)$, and let $(\alpha, \beta) = \kappa(H_\alpha, H_\beta)$. The reflection $s_\alpha$ is $s_\alpha(H) = H - \alpha(H)\frac{2H_\alpha}{(\alpha, \alpha)}$ on $\mathfrak{a}$, and it acts on $\mathfrak{a}^*$ in the same way. Let $W$ be the group that the $s_\alpha$ with $\alpha \in \Phi$ generate. Let $N_K(\mathfrak{a})$ and $Z_K(\mathfrak{a})$ be the groups of the $k \in K$ for which $\operatorname{Ad}(k)$ keeps the space $\mathfrak{a}$, and keeps each of its points.

::: theorem thm:ncss-restricted-system (The restricted root system) {lean="none: Mathlib has root systems, but not the restricted root system of a real semisimple Lie algebra"}
Let $\mathfrak{a} \ne 0$.

1. For $\alpha, \beta \in \Phi$ the number $2(\beta, \alpha)/(\alpha, \alpha)$ is an integer, $s_\alpha\Phi = \Phi$, and $m_{s_\alpha\beta} = m_\beta$. If $c\alpha \in \Phi$ for a number $c$, then $c \in \{\pm\frac12, \pm1, \pm2\}$.
2. The set $\Phi_0 = \{\alpha \in \Phi : \frac12\alpha \notin \Phi\}$ is a root system in the sense of @def:rsys-root-system, with the same group $W$.
3. The action on $\mathfrak{a}$ gives an isomorphism $N_K(\mathfrak{a})/Z_K(\mathfrak{a}) \cong W$.
:::

*Plan:* each restricted root gives a copy of $\mathfrak{sl}(2, \mathbb{R})$. It contains a rotation by $90^\circ$ that acts on $\mathfrak{a}$ as $s_\alpha$. For part 3 we use a torus in a compact group.

::: proof
*A copy of $\mathfrak{sl}(2, \mathbb{R})$.* Let $E \in \mathfrak{g}_\alpha$ with $E \ne 0$. The element $[E, \theta E]$ lies in $\mathfrak{g}_0$, and $\theta$ takes it to its negative, so it lies in $\mathfrak{a}$. For $H \in \mathfrak{a}$ we have $[\theta E, H] = \alpha(H)\theta E$, so $\kappa([E, \theta E], H) = \kappa(E, [\theta E, H]) = -\alpha(H)\kappa_\theta(E, E)$. Hence $[E, \theta E] = -\kappa_\theta(E, E)H_\alpha$. Scale $E$ so that $\kappa_\theta(E, E) = 2/(\alpha, \alpha)$, and let $F = -\theta E$ and $h = 2H_\alpha/(\alpha, \alpha)$. Then $[E, F] = h$, $[h, E] = 2E$ and $[h, F] = -2F$. These are the brackets of $\mathfrak{sl}(2, \mathbb{R})$.

*Part 1.* On $\mathfrak{g}_\beta$ the map $\operatorname{ad} h$ is the number $\beta(h) = 2(\beta, \alpha)/(\alpha, \alpha)$. It is an integer by @cor:ssla-integer-eigenvalues, applied to $\mathfrak{g}_{\mathbb{C}}$. For $\beta = c\alpha$ the numbers $2c$ and $2/c$ are integers, so $|2c|$ divides $4$. Let $k_\alpha = \exp(\frac\pi2(E - F)) = \exp(\frac\pi2(E + \theta E)) \in K$. If $\alpha(H) = 0$, then $E - F$ commutes with $H$, and $\operatorname{Ad}(k_\alpha)H = H$. The vector $\operatorname{Ad}(k_\alpha)h$ depends only on these brackets, so we can compute it with matrices. There $k_\alpha$ becomes $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $JhJ^{-1} = -h$ for $h = \operatorname{diag}(1, -1)$. So $\operatorname{Ad}(k_\alpha) = s_\alpha$ on $\mathfrak{a}$. Each $k \in N_K(\mathfrak{a})$ takes $\mathfrak{g}_\beta$ to $\mathfrak{g}_{\beta'}$ with $\beta' = \beta \circ \operatorname{Ad}(k)^{-1}$. For $k = k_\alpha$ this gives $s_\alpha\Phi = \Phi$ and the equal multiplicities.

*Part 2.* If $\alpha \in \Phi$ is not in $\Phi_0$, then $\frac12\alpha \in \Phi$, and $\frac14\alpha \notin \Phi$ by part 1. So $\frac12\alpha \in \Phi_0$, and it has the same reflection. Hence $\Phi_0$ spans $\mathfrak{a}^*$ and gives the same $W$. By part 1 it is finite, $s_\alpha$ keeps it, and the integers are there. If $\alpha$ and $c\alpha$ are in $\Phi_0$, then $c = \pm1$.

*Part 3, the image is $W$.* The kernel of the action of $N_K(\mathfrak{a})$ is $Z_K(\mathfrak{a})$, and the image contains all $s_\alpha$. We must show that the image $w$ of each $k \in N_K(\mathfrak{a})$ lies in $W$. It permutes $\Phi$, so it permutes the chambers of $\Phi_0$ in $\mathfrak{a}$. The group $W$ acts transitively on the chambers (@thm:wgrp-regular). So we may multiply $k$ by elements $k_\alpha$ and assume that $w$ keeps a chamber $\mathfrak{a}^+$. We show that then $w = 1$. The set $\Phi$ is finite and spans $\mathfrak{a}^*$, so $w$ has a finite order $r$. Take a point $H$ of the convex cone $\mathfrak{a}^+$. Then $H_0 = \sum_{j = 1}^r w^jH$ lies in $\mathfrak{a}^+$ and $\operatorname{Ad}(k)H_0 = H_0$.

*The torus.* The space $\mathfrak{u} = \mathfrak{k} \oplus i\mathfrak{p}$ is a real Lie algebra in $\mathfrak{g}_{\mathbb{C}}$, and $\kappa$ is negative definite on it. Let $U$ be the identity component of $\operatorname{Aut}(\mathfrak{u})$. It is a closed subgroup of an orthogonal group, so it is compact, and its Lie algebra is $\operatorname{ad}\mathfrak{u}$. The connected group $\operatorname{Ad}(K)$ acts on $\mathfrak{g}_{\mathbb{C}}$ and keeps $\mathfrak{u}$, so it acts on $\mathfrak{u}$ by elements of $U$. The closure $S$ of the group $\{e^{t\operatorname{ad} iH_0}\}$ in $U$ is a torus, and $\operatorname{Ad}(k)$ commutes with it. By @thm:mtor-centralizer the centralizer $Z_U(S)$ is connected. Its Lie algebra is $\operatorname{ad}$ of the space of all $X \in \mathfrak{u}$ with $[H_0, X] = 0$. As $H_0$ is regular, this space is $\mathfrak{m} \oplus i\mathfrak{a}$, and it commutes with $\mathfrak{a}$. So each element of $Z_U(S)$ fixes each point of $i\mathfrak{a}$. In particular $w = 1$.
:::

::: corollary cor:ncss-orbits (Orbits in $\mathfrak{a}$) {lean="none: the statement uses the adjoint representation of a Lie group, which Mathlib does not have"}
If $H, H' \in \mathfrak{a}$ and $H' = \operatorname{Ad}(k)H$ with $k \in K$, then $H' = wH$ for some $w \in W$.
:::

::: proof
Use @lem:ncss-maximum with $\mathfrak{b} = \operatorname{Ad}(k)\mathfrak{a}$ and $Z = H'$. It gives an $l \in K$ with $\operatorname{Ad}(l)H' = H'$ and $\operatorname{Ad}(lk)\mathfrak{a} = \mathfrak{a}$. So $lk \in N_K(\mathfrak{a})$, and it takes $H$ to $H'$.
:::

::: example ex:ncss-su21 (A system that is not reduced)
Let $SU(2, 1)$ be the group of the matrices of determinant $1$ that keep the form $|z_1|^2 + |z_2|^2 - |z_3|^2$. Its Lie algebra has the dimension $8$, and $\theta X = -X^*$. The space $\mathfrak{a}$ is spanned by $H = E_{13} + E_{31}$. The restricted roots are $\pm\lambda$ and $\pm2\lambda$ with $\lambda(H) = 1$. The multiplicities are $m_\lambda = 2$ and $m_{2\lambda} = 1$, and $\mathfrak{m}$ is the line of the matrices $i\operatorname{diag}(s, -2s, s)$. The count is $8 = 1 + 1 + 2(2 + 1)$. The root vectors are in @exr:ncss-roots-su21. The real rank is $1$, and $W = \{1, -1\}$.
:::

::: example ex:ncss-lorentz (Lorentz groups)
Let $SO(1, n)_0$ be the identity component of the group of the form $x_0^2 - x_1^2 - \dots - x_n^2$, with $n \ge 2$ (@ex:gsub-lorentz). Here $\mathfrak{p}$ consists of the matrices $\begin{pmatrix} 0 & v^T \\ v & 0 \end{pmatrix}$ with $v \in \mathbb{R}^n$. Two of them commute only for parallel vectors, so the real rank is $1$. The rotations in $K = SO(n)$ act transitively on the lines $\mathfrak{a}$. There is one positive restricted root, with the multiplicity $n - 1$. For $SO(1, 3)_0$ the count is $6 = 1 + 1 + 2 \cdot 2$, with the rotations about the boost direction as $\mathfrak{m}$.
:::

From here on we choose a chamber $\mathfrak{a}^+$ in $\mathfrak{a}$ (@fig:ncss-restricted). Let $\Phi^+$ be the set of the roots that are positive on it, and let $\{\alpha_1, \dots, \alpha_r\}$ be the base of $\Phi_0$ for this chamber. Then $\overline{\mathfrak{a}^+} = \{H : \alpha_i(H) \ge 0 \text{ for all } i\}$. Let $\mathfrak{n} = \bigoplus_{\alpha \in \Phi^+} \mathfrak{g}_\alpha$ and $\rho = \frac12\sum_{\alpha \in \Phi^+} m_\alpha\alpha$. So $2\rho(H)$ is the trace of $\operatorname{ad} H$ on $\mathfrak{n}$. If $\mathfrak{a} = 0$, then $\Phi$ is empty, $W = 1$, $\mathfrak{n} = 0$ and $\mathfrak{a}^+ = \{0\}$.

::: figure fig:ncss-restricted {fig=g12-ncss-restricted width=1.0}
The restricted roots of $SL(3, \mathbb{R})$, $SU(2, 1)$ and $SU(3, 2)$, each with its multiplicity. One chamber $\mathfrak{a}^+$ is shaded. In the middle it is a half line.
:::

::: check chk:ncss-restricted
1. Find $\mathfrak{a}$, $W$ and $\rho$ for $SL(2, \mathbb{R})$ and for $SL(3, \mathbb{R})$.
2. Is there a Lie algebra of real rank $1$ with $m_\alpha = 5$ and $2\alpha \notin \Phi$?
:::
