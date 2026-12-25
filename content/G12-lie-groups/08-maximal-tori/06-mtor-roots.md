---
title: Roots
---

A maximal torus $T$ acts on the Lie algebra of $G$ by $\operatorname{Ad}$. The weights of this action are the roots. A9 finds them with algebra, and here they come from the group.

::: definition def:mtor-roots (Root) {lean="none: the definition uses the adjoint representation of a Lie group, which Mathlib does not have"}
Let $T$ be a maximal torus of a compact connected Lie group $G$. For $\lambda \in X^*(T)$ let $\mathfrak{g}_\lambda$ be the space of the $Z \in \mathfrak{g}_{\mathbb{C}}$ with $\operatorname{Ad}(t)Z = e^\lambda(t)Z$ for all $t \in T$. A **root of a compact Lie group** $G$ with respect to $T$ is a weight $\alpha \ne 0$ with $\mathfrak{g}_\alpha \ne 0$. The set of the roots is $\Phi$.
:::

The operators $\operatorname{Ad}(t)$ are unitary for a Hermitian scalar product on $\mathfrak{g}_{\mathbb{C}}$ (@thm:lhaa-averaging), and they commute. By @thm:spec-commuting there is a basis of common eigenvectors. For each of them the eigenvalue is a continuous homomorphism $T \to U(1)$, so it is some $e^\lambda$. The space for $\lambda = 0$ consists of the $Z$ with $[\mathfrak{t}, Z] = 0$. Its real and imaginary parts commute with $\mathfrak{t}$, and $\mathfrak{t}$ is maximal abelian. So this space is $\mathfrak{t}_{\mathbb{C}}$, and
$$ \mathfrak{g}_{\mathbb{C}} = \mathfrak{t}_{\mathbb{C}} \oplus \bigoplus_{\alpha \in \Phi} \mathfrak{g}_\alpha , \qquad [H, Z] = \alpha(H)Z \;\; \text{for } H \in \mathfrak{t}_{\mathbb{C}} , \; Z \in \mathfrak{g}_\alpha . $$ {#eq:mtor-root-spaces}
The roots have real values on $i\mathfrak{t}$. Let $\sigma(X + iY) = X - iY$ for $X, Y \in \mathfrak{g}$. The map $\operatorname{Ad}(t)$ commutes with $\sigma$, and $\overline{e^\alpha(t)} = e^{-\alpha}(t)$. So $\sigma\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$, and with $\alpha$ also $-\alpha$ is a root.

An element $t \in T$ is central exactly if $\operatorname{Ad}(t) = 1$ (@cor:gliea-center). As $Z(G) \subseteq T$ by @cor:mtor-center, the roots determine the center:
$$ Z(G) = \{ t \in T : e^\alpha(t) = 1 \text{ for all } \alpha \in \Phi \} . $$ {#eq:mtor-center-roots}

::: example ex:mtor-su3-roots (Unitary groups)
Let $G = U(n)$, so $\mathfrak{g}_{\mathbb{C}} = M(n, \mathbb{C})$ (@eq:gliea-skew-hermitian). Let $E_{jk}$ be the matrix with one entry $1$ at the place $(j, k)$ and zeros elsewhere. For $t = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$ we have $tE_{jk}t^{-1} = e^{i(\theta_j - \theta_k)}E_{jk}$. So the roots are the $\theta_j - \theta_k$ with $j \ne k$. There are $n(n - 1)$ of them. The same holds for $SU(n)$, where $\mathfrak{g}_{\mathbb{C}}$ consists of the matrices with trace $0$. For $SU(3)$ there are six roots (@fig:mtor-roots), and $\dim SU(3) = 2 + 6$.
:::

::: figure fig:mtor-roots {fig=g12-mtor-roots width=1.0}
The roots of $SU(3)$, $Sp(2)$ and $SO(4)$. Each pair $\pm\alpha$ belongs to one subgroup that is an image of $SU(2)$. So there are three, four and two such subgroups. The two pairs of $SO(4)$ are orthogonal, and their subgroups commute.
:::

## The roots of A9

A9 studies semisimple complex Lie algebras. A compact group can have a center of positive dimension, as $U(n)$ does. So we split it off. By @thm:lhaa-compact-algebra
$$ \mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s} , \qquad \mathfrak{s} = [\mathfrak{g}, \mathfrak{g}] , $$ {#eq:mtor-split}
where $\mathfrak{z}$ is the center of $\mathfrak{g}$, and the Killing form of the ideal $\mathfrak{s}$ is negative definite.

::: proposition prop:mtor-roots-a9 (Comparison with the roots of A9) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $G$ be a compact connected Lie group with $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$ as in @eq:mtor-split.

1. $G$ is a torus exactly if $\mathfrak{s} = 0$, and exactly if $\Phi$ is empty.
2. Let $\mathfrak{s} \ne 0$. Then $\mathfrak{s}_{\mathbb{C}}$ is semisimple, $\mathfrak{t} = \mathfrak{z} \oplus \mathfrak{t}_{\mathfrak{s}}$ with $\mathfrak{t}_{\mathfrak{s}} = \mathfrak{t} \cap \mathfrak{s}$, and $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ is a maximal [[toral-subalgebra|toral subalgebra]] of $\mathfrak{s}_{\mathbb{C}}$. Each root of $G$ is $0$ on $\mathfrak{z}$. Restriction to $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ is a bijection from $\Phi$ to the roots of $\mathfrak{s}_{\mathbb{C}}$ in the sense of @def:rtsp-root, and the root spaces are the same.
3. Each $\mathfrak{g}_\alpha$ has the dimension $1$, the only multiples of $\alpha$ in $\Phi$ are $\pm\alpha$, and $\dim G = \dim T + |\Phi|$.
:::

::: proof
*Part 1.* If $\mathfrak{s} = 0$, then $\mathfrak{g}$ is abelian, so $G$ is abelian by @cor:gliea-center and is a torus. If $G$ is a torus, then $T = G$ and $\Phi$ is empty by @eq:mtor-root-spaces. If $\Phi$ is empty, then $\mathfrak{g} = \mathfrak{t}$ is abelian and $\mathfrak{s} = 0$.

*Part 2.* The Killing form of $\mathfrak{s}_{\mathbb{C}}$ is the complex bilinear extension of the one of $\mathfrak{s}$, so it is nondegenerate. By @thm:kill-cartan-semisimple $\mathfrak{s}_{\mathbb{C}}$ is semisimple. The subalgebra $\mathfrak{t} + \mathfrak{z}$ is abelian, so $\mathfrak{z} \subseteq \mathfrak{t}$. If $H = Z + S \in \mathfrak{t}$ with $Z \in \mathfrak{z}$ and $S \in \mathfrak{s}$, then $S = H - Z \in \mathfrak{t}$. So $\mathfrak{t} = \mathfrak{z} \oplus \mathfrak{t}_{\mathfrak{s}}$.

By @eq:mtor-root-spaces the elements of $\mathfrak{t}_{\mathfrak{s}}$ act on $\mathfrak{s}_{\mathbb{C}}$ by diagonalizable operators, and they commute. So $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ is toral (@prop:rtsp-commuting-toral). A larger toral subalgebra is abelian (@prop:rtsp-toral-abelian), so it commutes with $\mathfrak{t}_{\mathfrak{s}}$, and also with $\mathfrak{z}$. By @eq:mtor-root-spaces it is contained in $\mathfrak{t}_{\mathbb{C}} \cap \mathfrak{s}_{\mathbb{C}} = (\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$. So this one is maximal.

Let $Z \in \mathfrak{g}_\alpha$ with $\alpha \in \Phi$. Since $[\mathfrak{z}, Z] = 0$, the root $\alpha$ is $0$ on $\mathfrak{z}$. So it is not $0$ on $\mathfrak{t}_{\mathfrak{s}}$, and different roots have different restrictions. Choose $H \in \mathfrak{t}$ with $\alpha(H) \ne 0$. Then $Z = \alpha(H)^{-1}[H, Z] \in \mathfrak{s}_{\mathbb{C}}$. So the decomposition @eq:mtor-root-spaces, restricted to $\mathfrak{s}_{\mathbb{C}}$, is the decomposition of @prop:rtsp-decomposition.

*Part 3.* This is @thm:rtsp-dim-one and the count of the dimensions in @eq:mtor-root-spaces.
:::

## The group $SU(2)$ of a root

Fix a scalar product on $\mathfrak{g}$ that $\operatorname{Ad}(G)$ keeps, and let $B$ be its complex bilinear extension to $\mathfrak{g}_{\mathbb{C}}$. So $B([X, Y], Z) = -B(Y, [X, Z])$. On $i\mathfrak{t}$ the form $B$ is negative definite. So we use there
$$ (H, H') = -B(H, H') , $$ {#eq:mtor-form}
which is a scalar product, and $W$ keeps it. For $\alpha \in \Phi$ let $H_\alpha \in i\mathfrak{t}$ be the element with $(H_\alpha, H) = \alpha(H)$ for all $H \in i\mathfrak{t}$. The [coroot]{.idx} of $\alpha$ and the reflection of $\alpha$ are
$$ \alpha^\vee = \frac{2H_\alpha}{(H_\alpha, H_\alpha)} , \qquad s_\alpha(H) = H - \alpha(H)\alpha^\vee . $$ {#eq:mtor-coroot}
So $\alpha(\alpha^\vee) = 2$, and $s_\alpha$ is the orthogonal reflection in the hyperplane $\alpha = 0$.

::: theorem thm:mtor-su2-root (The homomorphism $SU(2) \to G$ of a root) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $\alpha \in \Phi$.

1. There is an $E \in \mathfrak{g}_\alpha$ such that $F = -\sigma E$ satisfies $[E, F] = \alpha^\vee$. So $[\alpha^\vee, E] = 2E$ and $[\alpha^\vee, F] = -2F$.
2. There is a homomorphism of Lie groups $\varphi_\alpha \colon SU(2) \to G$ whose derivative, extended to $\mathfrak{sl}(2, \mathbb{C})$, takes the matrices $H, E, F$ of @eq:lgp-sl2-brackets to $\alpha^\vee, E, F$. It satisfies
$$ \varphi_\alpha(d(t)) = \exp(it\alpha^\vee) . $$ {#eq:mtor-phi-torus}
   So $\alpha^\vee \in X_*(T)$.
3. For $J$ as in @eq:mtor-j the element $n_\alpha = \varphi_\alpha(J)$ is in $N(T)$, and its class in $W$ acts on $i\mathfrak{t}$ as $s_\alpha$.
4. For $\beta \in \Phi$ the number $\beta(\alpha^\vee)$ is an integer, and $s_\alpha\beta = \beta - \beta(\alpha^\vee)\alpha$ is a root.
:::

::: proof
*Part 1.* Let $E = Y + iZ \ne 0$ be in $\mathfrak{g}_\alpha$ with $Y, Z \in \mathfrak{g}$. Then $\sigma E = Y - iZ \in \mathfrak{g}_{-\alpha}$, and $c = B(E, \sigma E) = \langle Y, Y \rangle + \langle Z, Z \rangle > 0$. The element $D = [E, \sigma E]$ commutes with $\mathfrak{t}$, so it is in $\mathfrak{t}_{\mathbb{C}}$. Also $\sigma D = [\sigma E, E] = -D$, so $D \in i\mathfrak{t}$. For $H \in i\mathfrak{t}$
$$ B(H, [E, \sigma E]) = -B([E, H], \sigma E) = \alpha(H)B(E, \sigma E) = c\,\alpha(H) . $$
So $(H, D) = -c\,\alpha(H)$, which means that $D = -cH_\alpha$. With $F = -\sigma E$ we get $[E, F] = cH_\alpha$ and $c > 0$. If we multiply $E$ by a real number $r$, then $c$ is multiplied by $r^2$. So we can reach $c = 2/(H_\alpha, H_\alpha)$. The other two brackets hold because $\pm\alpha(\alpha^\vee) = \pm2$.

*Part 2.* By part 1 there is a homomorphism $\psi \colon \mathfrak{sl}(2, \mathbb{C}) \to \mathfrak{g}_{\mathbb{C}}$ of complex Lie algebras with these values. A basis of $\mathfrak{su}(2)$ is $iH$, $E - F$, $i(E + F)$, with the standard matrices. Their images are
$$ i\alpha^\vee \in \mathfrak{t} , \qquad E + \sigma E = 2Y \in \mathfrak{g} , \qquad i(E - \sigma E) = -2Z \in \mathfrak{g} . $$
So $\psi$ maps $\mathfrak{su}(2)$ to $\mathfrak{g}$. As $SU(2) \cong S^3$ is simply connected, @thm:lcor-integrate gives $\varphi_\alpha$. Now $d(t) = \exp(itH)$ goes to $\exp(it\alpha^\vee)$. For $t = 2\pi$ this is $\varphi_\alpha(I) = e$, so $\alpha^\vee \in X_*(T)$.

*Part 3.* The powers of the matrix $J$ are $J^2 = -I$, $J^3 = -J$, so $\exp(sJ) = \cos s\,I + \sin s\,J$ and $J = \exp(\frac\pi2J)$. Also $J = E - F$. Hence $n_\alpha = \exp\big( \frac\pi2(E - F) \big)$ in $G$. Let $H \in i\mathfrak{t}$ with $\alpha(H) = 0$. Then $H$ commutes with $E$ and $F$, so $\operatorname{Ad}(n_\alpha)H = H$. In $SU(2)$ we have $J\operatorname{diag}(1, -1)J^{-1} = -\operatorname{diag}(1, -1)$, so $\operatorname{Ad}(n_\alpha)\alpha^\vee = -\alpha^\vee$. These $H$ and $\alpha^\vee$ span $i\mathfrak{t}$, and $s_\alpha$ has the same values on them. So $\operatorname{Ad}(n_\alpha) = s_\alpha$ on $i\mathfrak{t}$. In particular $\operatorname{Ad}(n_\alpha)\mathfrak{t} = \mathfrak{t}$ and $n_\alpha \in N(T)$.

*Part 4.* We have $\beta \in X^*(T)$ and $\alpha^\vee \in X_*(T)$, so $\beta(\alpha^\vee)$ is an integer. For $n \in N(T)$ with the class $w$, the map $\operatorname{Ad}(n)$ takes $\mathfrak{g}_\beta$ to $\mathfrak{g}_{w\beta}$. So $W$ permutes the roots. Finally $(s_\alpha\beta)(H) = \beta(s_\alpha H) = \beta(H) - \alpha(H)\beta(\alpha^\vee)$.
:::

The coroot does not depend on the scalar product: it lies in the line $[\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}]$, and $\alpha(\alpha^\vee) = 2$. So it is the element $h_\alpha$ of A9.

There is a second way to see part 4. The group $SU(2)$ acts on $\mathfrak{g}_{\mathbb{C}}$ by $\operatorname{Ad} \circ \varphi_\alpha$, and $d(t)$ acts on $\mathfrak{g}_\beta$ by $e^{i\beta(\alpha^\vee)t}$. So $\beta(\alpha^\vee)$ is a weight of some $V_m$ (@thm:sutw-irreducible). The weights of $V_m$ are integers, and they lie symmetric to $0$. This gives the strings of roots of A9.

::: example ex:mtor-coroots (Two tests of the factor)
*$U(n)$.* For $\alpha = \theta_j - \theta_k$ take $E = E_{jk}$. Then $\sigma E = -E_{kj}$, because $\sigma Z = -Z^*$. So $F = E_{kj}$ and $\alpha^\vee = E_{jj} - E_{kk}$. The map $\varphi_\alpha$ puts a matrix of $SU(2)$ into the rows and columns $j, k$. It is injective, and $n_\alpha$ exchanges the entries $j$ and $k$ of the elements of $T$.

*$SO(3)$.* Let $X_1, X_2, X_3$ be the basis of $\mathfrak{so}(3)$ with $[X_1, X_2] = X_3$ and its cyclic images, so $\exp(sX_3)$ is the turn by $s$ about the $z$-axis. Then $H_1 = -iX_3$ is a basis of $X_*(T)$, because $\exp(2\pi iH_1) = \exp(2\pi X_3) = e$. The element $E = X_1 - iX_2$ satisfies $[X_3, E] = X_2 + iX_1 = iE$, so $[H_1, E] = E$. Hence the root $\alpha$ has $\alpha(H_1) = 1$, and $\alpha^\vee = 2H_1$. So $\varphi_\alpha(d(t)) = \exp(2tX_3)$ is the turn by $2t$. The map $\varphi_\alpha$ is the double cover of @thm:lgp-su2-so3, with the kernel $\{\pm I\}$. The coroot is not a basis of $X_*(T)$, but twice a basis element.
:::

::: check chk:mtor-roots
1. Show that $\Phi$ spans $i\mathfrak{t}^*$ exactly if the center of $G$ is finite.
2. The groups $SU(2)$ and $SO(3)$ have the same Lie algebra. Compare the root $\alpha$ with a basis element of $X^*(T)$ for both.
3. Find $n_\alpha^2$ for $U(2)$ and for $SO(3)$.
:::
