---
title: The theorem of Peter and Weyl
---

So far we do not know if a compact group has any irreducible representation besides the trivial one. The eigenspaces of the operators $T_k$ will give enough of them. First we show that each function in such an eigenspace is a matrix coefficient.

::: lemma lem:pewe-finite (Finite-dimensional spaces of functions) {lean="none: this library has not stated it yet"}
Let $F$ be a finite-dimensional space of continuous functions on $G$ with $R_aF \subseteq F$ for all $a \in G$. Then each $f \in F$ is a matrix coefficient of a representation of $G$ on $F$.
:::

::: proof
The map $a \mapsto R_ah$ is continuous for the maximum norm, so $a \mapsto R_a|_F$ is a representation. It is unitary for the scalar product of $L^2(G)$, which is positive definite on continuous functions. The linear form $h \mapsto h(e)$ on $F$ is $h(e) = \langle v, h \rangle$ with some $v \in F$. Hence
$$ f(g) = (R_gf)(e) = \langle v, R_gf \rangle . $$ {#eq:pewe-evaluation}
:::

For a compact group the **Peter-Weyl theorem** has three parts.

::: theorem thm:pewe-peter-weyl (Peter and Weyl) {lean="none: the proof needs the spectral theorem for compact self-adjoint operators, which Mathlib does not have"}
Let $G$ be a compact group.

1. $\mathcal{R}(G)$ is dense in $C(G)$ for the maximum norm.
2. $\mathcal{R}(G)$ is dense in $L^2(G)$.
3. For each $g \ne e$ in $G$ there is an irreducible representation of $G$ on which $g$ does not act as the identity.
:::

::: proof
1\. Let $f \in C(G)$ and $\varepsilon > 0$. By @lem:pewe-narrow there is a continuous real $k$ with $k(g^{-1}) = k(g)$ and $\lVert k * f - f \rVert_\infty \le \varepsilon$. The operator $T_k$ is compact and self-adjoint (@lem:pewe-compact). Let $\lambda_1, \lambda_2, \dots$ be its different eigenvalues other than $0$, finitely or infinitely many, with the eigenspaces $E_1, E_2, \dots$. By @thm:cst-spectral each $E_j$ has finite dimension, and
$$ f = f_0 + \sum_j f_j , \qquad T_kf_0 = 0 , \quad f_j \in E_j , $$ {#eq:pewe-expansion}
where the series converges in $L^2(G)$.

The space $E_j$ consists of continuous functions, because $f_j = \lambda_j^{-1}\,k * f_j$. It is invariant under each $R_a$, because $T_k$ commutes with $R_a$. So $E_j \subseteq \mathcal{R}(G)$ by @lem:pewe-finite.

Let $s_n = f_0 + f_1 + \dots + f_n$. Then $T_ks_n = \lambda_1f_1 + \dots + \lambda_nf_n$ is in $\mathcal{R}(G)$. We do not claim that $s_n$ converges uniformly. But part 1 of @prop:pewe-convolution gives
$$ \lVert k * f - T_ks_n \rVert_\infty = \lVert k * (f - s_n) \rVert_\infty \le \lVert k \rVert\,\lVert f - s_n \rVert \to 0 . $$
So $\lVert f - T_ks_n \rVert_\infty \le 2\varepsilon$ for large $n$. If there are only finitely many eigenvalues, take the last $s_n$.

2\. $C(G)$ is dense in $L^2(G)$ by @thm:rmk-cc-dense, and $\lVert \cdot \rVert \le \lVert \cdot \rVert_\infty$.

3\. Suppose that $g$ acts as the identity on each irreducible representation. Then it does so on each representation, and $\varphi(g) = \varphi(e)$ for all $\varphi \in \mathcal{R}(G)$. By part 1 we get $f(g) = f(e)$ for all $f \in C(G)$. The distance from $e$ is a continuous function, so $g = e$.
:::

Each representative function is a sum of coefficients of irreducible representations. So $\mathcal{R}(G)$ is the sum of the spaces $\mathcal{M}(V)$ over $V \in \widehat G$. By @thm:pewe-orthogonality these spaces are pairwise orthogonal. Part 2 says that their sum is dense in $L^2(G)$ (@fig:pewe-blocks).

::: figure fig:pewe-blocks {fig=g12-pewe-blocks width=0.95}
The space $L^2(G)$ as a sequence of square blocks, one block for each $V \in \widehat G$, with the side $d_V$. The small squares of a block are the functions $\sqrt{d_V} \, \langle e_i, ge_j \rangle$. Top: $G = U(1)$. Bottom: $G = SU(2)$ with $V_0, V_1, V_2, V_3, \dots$.
:::

::: example ex:pewe-circle-theorem (The circle)
For $G = U(1)$ the representative functions are the trigonometric polynomials (@ex:pewe-circle-coefficients). So the theorem says that these are dense in the continuous functions of period $2\pi$, and in $L^2$. This is the theorem of Weierstrass (@cor:sw-trigonometric), and it is the reason for the completeness of the functions $e^{imt}$ (@thm:hilb-trig-complete).
:::

::: example ex:pewe-p-adic (The $p$-adic integers)
For $a \in \mathbb{Z}$ and $n \ge 0$ the map $x \mapsto e^{2\pi iax/p^n}$ is a homomorphism $\mathbb{Z}_p \to U(1)$, where $x$ counts modulo $p^n$. These functions span the functions that are constant on the cosets of the subgroups $p^n\mathbb{Z}_p$. These are all the irreducible representations, because an additional one would be orthogonal to a dense subspace. Each representation of $\mathbb{Z}_p$ is trivial on some $p^n\mathbb{Z}_p$.
:::

::: remark rem:pewe-matrix-groups (Groups of matrices)
Let $G$ be a closed subgroup of $U(n)$. The entries of the matrix $g$ are coefficients of $\mathbb{C}^n$, and they separate the points of $G$. By @prop:pewe-algebra $\mathcal{R}(G)$ is an algebra with constants and conjugates. So @thm:sw-complex gives part 1 at once. Our proof does not need given matrices.
:::

::: check chk:pewe-theorem
1. Where does the proof use that the eigenvalue $0$ is left out?
2. Let $G$ be infinite. Show that $G$ has infinitely many irreducible representations that are pairwise not isomorphic.
3. Let $f \in C(G)$ be orthogonal to all matrix coefficients. What is $f$?
:::
