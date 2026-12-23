---
title: The Laplace operator and the flag manifold
---

The matrix coefficients of $V(\lambda)$ are eigenfunctions of a differential operator on $G$, and some of them form a copy of $V(\lambda)$.

## The Casimir operator

Choose a scalar product on $\mathfrak{g}$ that $\operatorname{Ad}(G)$ keeps, and an orthonormal basis $X_1, \dots, X_d$. The translates of the scalar product give a Riemannian metric on $G$ that is invariant from both sides. A vector $X \in \mathfrak{g}$ acts on smooth functions as a left-invariant field, $(Xf)(g) = \frac{d}{ds}f(g\exp sX)$ at $s = 0$. The Casimir operator is
$$ \Omega f = \sum_{k=1}^d X_k(X_kf) . $$ {#eq:wint-omega}
It does not depend on the basis, because the matrix from one orthonormal basis to another is orthogonal. It is the [[laplace-beltrami|Laplace-Beltrami operator]] of the metric: the flow of $X_k$ consists of right translations, which keep the Haar measure, so $\operatorname{div} X_k = 0$, and the proof of @prop:sutw-casimir applies. With @eq:mtor-form the scalar product gives scalar products on $i\mathfrak{t}$ and on $i\mathfrak{t}^*$. We write $|\mu|^2 = (\mu, \mu)$ in this section.

::: proposition prop:wint-laplacian (Eigenvalues of the Laplace operator) {lean="none: the statement uses the Laplace operator of a compact Lie group, which Mathlib does not have"}
Each matrix coefficient $\varphi$ of $V(\lambda)$ satisfies
$$ -\Omega\varphi = c_\lambda\varphi , \qquad c_\lambda = |\lambda + \rho|^2 - |\rho|^2 = |\lambda|^2 + 2(\lambda, \rho) . $$ {#eq:wint-casimir}
Moreover $c_\lambda > 0$ for $\lambda \ne 0$.
:::

::: proof
For $\varphi(g) = \langle v, gw \rangle$ we have $X\varphi(g) = \langle v, gXw \rangle$. So $\Omega\varphi$ is the coefficient of $v$ and $Cw$ with $C = \sum_k X_k^2$ on $V(\lambda)$. For $g \in G$ the elements $\operatorname{Ad}(g)X_k$ are an orthonormal basis too, so $gCg^{-1} = C$. By Schur's lemma $C$ is a number. We compute it on a vector $v_\lambda \ne 0$ of the weight $\lambda$.

*The torus.* Let $H_1, \dots, H_r$ be an orthonormal basis of $i\mathfrak{t}$. The $iH_j$ are an orthonormal basis of $\mathfrak{t}$, and $\sum_j (iH_j)^2v_\lambda = -\sum_j \lambda(H_j)^2v_\lambda = -|\lambda|^2v_\lambda$.

*The roots.* The orthogonal complement of $\mathfrak{t}$ is the orthogonal sum of the planes $\mathfrak{g} \cap (\mathfrak{g}_\alpha \oplus \mathfrak{g}_{-\alpha})$ with $\alpha \in \Phi^+$. Take $E = Y + iZ$ and $F = -\sigma E = -Y + iZ$ as in @thm:mtor-su2-root. For the bilinear extension $B$ of the scalar product, $B(E, E) = 0$, because $\operatorname{Ad}(T)$ keeps $B$ and $2\alpha \ne 0$. So $Y \perp Z$ and $|Y| = |Z|$. The proof of the theorem gives $|Y|^2 + |Z|^2 = 2/(\alpha, \alpha)$. Hence $\sqrt{(\alpha, \alpha)}\,Y$ and $\sqrt{(\alpha, \alpha)}\,Z$ are an orthonormal basis of the plane. With $Y = \frac12(E - F)$ and $Z = \frac1{2i}(E + F)$ we get $Y^2 + Z^2 = -\frac12(EF + FE)$. Now $Ev_\lambda = 0$, because $\lambda + \alpha$ is not a weight. So $EFv_\lambda = [E, F]v_\lambda = \lambda(\alpha^\vee)v_\lambda$, and the plane contributes
$$ (\alpha, \alpha)(Y^2 + Z^2)v_\lambda = -\tfrac12(\alpha, \alpha)\lambda(\alpha^\vee)v_\lambda = -(\lambda, \alpha)v_\lambda . $$
The sum over all planes is $-2(\lambda, \rho)v_\lambda$. This gives $c_\lambda$. As $\lambda$ is dominant, $(\lambda, \rho) \ge 0$. So $c_\lambda \ge |\lambda|^2$.
:::

By @thm:pewe-peter-weyl the coefficients span a dense subspace of $L^2(G)$. So the numbers $c_\lambda$ are all the eigenvalues of $-\Omega$, and $V(\lambda)$ contributes $d_{V(\lambda)}^2$ to the multiplicity of $c_\lambda$.

::: example ex:wint-casimir ($SU(2)$ and $SU(3)$)
Take $\langle X, Y \rangle = -2\operatorname{tr}(XY)$. Then $(\alpha, \alpha) = 1$ for each root. For $SU(2)$ and $\lambda = m\frac\alpha2$ we get $c_\lambda = \frac14(m + 1)^2 - \frac14 = \frac14m(m + 2)$, as in @prop:sutw-casimir. For $SU(3)$ and $\lambda = a\omega_1 + b\omega_2$
$$ c_\lambda = \tfrac13(a^2 + ab + b^2) + a + b . $$ {#eq:wint-casimir-su3}
For the representations of dimension $3$, $8$, $6$, $10$ and $27$ the number $c_\lambda$ is $\frac43$, $3$, $\frac{10}3$, $6$ and $8$. The smallest eigenvalue other than $0$ is $\frac43$, with the multiplicity $9 + 9 = 18$ from $V(1, 0)$ and $V(0, 1)$.
:::

## The representation as a space of functions

For $\lambda \in X^*(T)$ let $\Gamma(\lambda)$ be the space of the smooth functions $f \colon G \to \mathbb{C}$ with
$$ f(gt) = e^{-\lambda}(t)f(g) \;\; (t \in T) , \qquad Zf = 0 \;\; (Z \in \mathfrak{g}_{-\alpha}, \; \alpha \in \Phi^+) . $$ {#eq:wint-sections}
Here $(X + iY)f = Xf + i(Yf)$. The group acts by $(af)(g) = f(a^{-1}g)$.

::: theorem thm:wint-borel-weil (Theorem of Borel and Weil) {lean="none: the statement uses holomorphic sections of line bundles on the flag manifold, which Mathlib does not have"}
If $\lambda$ is dominant, then $\Gamma(\lambda) \cong V(\lambda)$. If $\lambda$ is not dominant, then $\Gamma(\lambda) = 0$.
:::

::: proof
Let $V = V(\mu)$. By @thm:pewe-frobenius each $G$-map from $V$ to the functions with the first condition has the form $u \mapsto f_u$, $f_u(g) = \langle w, g^{-1}u \rangle$, with $w \in V$. The condition on $T$ says $tw = e^\lambda(t)w$. For $X \in \mathfrak{g}$ we get $Xf_u(g) = \langle w, -Xg^{-1}u \rangle = \langle Xw, g^{-1}u \rangle$. So $Zf_u(g) = \langle (\sigma Z)w, g^{-1}u \rangle$, since the scalar product is antilinear in the first place. The $g^{-1}u$ span $V$, and $\sigma\mathfrak{g}_{-\alpha} = \mathfrak{g}_\alpha$. Hence all $f_u$ are in $\Gamma(\lambda)$ exactly if $w$ has the weight $\lambda$ and $\mathfrak{g}_\alpha w = 0$ for all $\alpha \in \Phi^+$.

Let $w \ne 0$ be such a vector. In the proof of @prop:wint-laplacian we may take $w$ for $v_\lambda$, so $C$ acts on $w$ by $-(|\lambda + \rho|^2 - |\rho|^2)$. But $C$ is the number $-(|\mu + \rho|^2 - |\rho|^2)$. So $|\lambda + \rho| = |\mu + \rho|$. The vector $w$ is killed by $E$, so in the representation of $SU(2)$ that belongs to $\alpha$ it has a weight $\lambda(\alpha^\vee) \ge 0$. So $\lambda$ is dominant. Let $\kappa = \mu - \lambda$. Then $\kappa \ge 0$, and $|\mu + \rho|^2 = |\lambda + \rho|^2 + 2(\lambda + \rho, \kappa) + |\kappa|^2$. The last two terms are $\ge 0$, so $\kappa = 0$. Hence $\Gamma(\lambda)$ contains $V(\lambda)$ once if $\lambda$ is dominant, and no other $V(\mu)$.

It remains to show that $\Gamma(\lambda)$ has no other elements. Let $f \in \Gamma(\lambda)$. For $V = V(\mu)$ the function $f_V = d_V\int_G \overline{\chi_V(a)}\,(af) \, da$ is in $\Gamma(\lambda)$ too, because both conditions are linear and commute with the action. It is the part of $f$ in $\mathcal{M}(\overline V)$, a sum of copies of $V$ under the action of $G$ (@thm:pewe-plancherel). So $f_V = 0$ for $\mu \ne \lambda$, and $f$ is in the copy of $V(\lambda)$, or is $0$.
:::

::: example ex:wint-borel-weil (Polynomials)
Let $G = SU(2)$ and $\lambda = m\frac\alpha2$, so $e^\lambda(d(t)) = e^{imt}$. The first column of $g$ is determined by the second column $z \in S^3$, so a function on $G$ is a function $h(z)$ on $S^3$. The first condition is $h(e^{-it}z) = e^{-imt}h(z)$. The space $\mathfrak{g}_{-\alpha}$ is spanned by $F$. A polynomial $h$ in $z_1, z_2$, without $\bar z_1, \bar z_2$, is a holomorphic function of the matrix $g$, also on $SL(2, \mathbb{C})$. So $Ff(g)$ is the derivative of $h$ along $g\exp(sF)$ at $s = 0$. This matrix has the same second column as $g$, so $Ff = 0$. The homogeneous polynomials of degree $m$ satisfy both conditions, and they have the dimension $m + 1$. By the theorem they are all of $\Gamma(\lambda)$. The action $h(a^{-1}z)$ is the one of @eq:sutw-action. So $\Gamma(\lambda)$ is the space $V_m$ of Chapter 6. For $m < 0$ there are no such polynomials, and $\Gamma(\lambda) = 0$.
:::

The first condition says that $f$ is a section of a line bundle over $G/T$, as in Section 7.8. The manifold $G/T$ is called the flag manifold, because for $U(n)$ its points are the chains $L_1 \subset \dots \subset L_n = \mathbb{C}^n$ of subspaces with $\dim L_k = k$. We state without proof how the usual form of the theorem reads (Knapp [@knapp2023], Bröcker and tom Dieck [@broeckertomdieck1985]). The manifold $G/T$ and the line bundle have complex structures, and the second condition says that the section is holomorphic. So $V(\lambda)$ is the space of the holomorphic sections.

::: check chk:wint-laplacian
1. Find $c_\lambda$ for $SO(3)$ and the scalar product $-\frac12\operatorname{tr}(XY)$ of $3 \times 3$ matrices, for which $(\alpha, \alpha) = 1$. Also find the multiplicity of each eigenvalue on $L^2(SO(3))$.
2. What is $\Gamma(0)$?
3. What changes in @prop:wint-laplacian if the scalar product on $\mathfrak{g}$ is multiplied by $s > 0$?
:::
