---
title: Unitary representations
---

$L^2(G)$ is a sum of representations of finite dimension. The same is true for every separable Hilbert space on which a compact group acts by unitary maps.

::: definition def:pewe-unitary (Unitary representation)
A [unitary representation]{.idx} of $G$ on a Hilbert space $H$ is a homomorphism from $G$ to the group of the unitary operators of $H$ such that $g \mapsto gv$ is continuous for each $v \in H$.
:::

::: lean def:pewe-unitary
:::

Continuity in the operator norm would be too much to ask. In the regular representation of the circle let $a = e^{i\pi/m}$. Then $R_a$ takes $e^{imt}$ to its negative, so $\lVert R_a - I \rVert = 2$, although $a \to 1$ as $m \to \infty$.

$H$ is the orthogonal sum of closed subspaces $H_1, H_2, \dots$ if these are pairwise orthogonal and the finite sums of their elements are dense in $H$. Then each $v \in H$ is a convergent sum $\sum_j v_j$, where $v_j$ is the orthogonal projection of $v$ onto $H_j$.

::: lemma lem:pewe-subspace (Finite-dimensional subspaces) {lean="none: the proof needs the spectral theorem for compact self-adjoint operators, which Mathlib does not have"}
Let $H \ne \{0\}$ be a unitary representation of a compact group $G$. Then $H$ has an invariant subspace of finite dimension other than $\{0\}$.
:::

::: proof
For $k \in C(G)$ and $v \in H$ let $\pi(k)v \in H$ be the vector with
$$ \langle u, \pi(k)v \rangle = \int_G k(g)\,\langle u, gv \rangle \, dg \qquad \text{for all } u \in H . $$ {#eq:pewe-integrated}
It exists by @thm:hilb-riesz-frechet, since the integral is linear in $u$ after conjugation and at most $\lVert k \rVert_\infty\lVert u \rVert\,\lVert v \rVert$ in absolute value. So $\lVert \pi(k)v \rVert \le \lVert k \rVert_\infty\lVert v \rVert$. The substitution $g \to a^{-1}g$ gives $a\,\pi(k)v = \pi(L_ak)v$.

Fix $v$ with $\lVert v \rVert = 1$. There is a neighborhood of $e$ on which $\operatorname{Re}\langle v, gv \rangle > \frac12$. Take a continuous $k \ge 0$ of integral $1$ that vanishes outside. Then $\operatorname{Re}\langle v, \pi(k)v \rangle \ge \frac12$, so $\pi(k)v \ne 0$. By @thm:pewe-peter-weyl there is $\varphi \in \mathcal{R}(G)$ with $\lVert k - \varphi \rVert_\infty < \frac12$. Then $\lVert \pi(k)v - \pi(\varphi)v \rVert < \frac12$, and $\pi(\varphi)v \ne 0$.

Write $\varphi(g) = \langle p, gq \rangle$ with $p, q$ in a representation $U$. Then $L_a\varphi$ is $g \mapsto \langle ap, gq \rangle$. So the vectors $\pi(\psi)v$, where $\psi(g) = \langle p', gq \rangle$ with $p' \in U$, are an invariant subspace of $H$. Its dimension is at most $\dim U$, and it contains $\pi(\varphi)v \ne 0$.
:::

::: theorem thm:pewe-unitary (Unitary representations of compact groups) {lean="none: the proof needs the Peter-Weyl theorem, which this library has not stated yet"}
Let $H$ be a unitary representation of a compact group $G$ on a separable Hilbert space.

1. $H$ is the orthogonal sum of finitely or countably many irreducible invariant subspaces of finite dimension.
2. For $V \in \widehat G$ the number of these subspaces that are isomorphic to $V$ is the dimension of the space $\operatorname{Hom}_G(V, H)$ of the $G$-maps $V \to H$. So it does not depend on the choice of the sum.
:::

::: proof
1\. Let $S$ be the sum of all finite-dimensional invariant subspaces of $H$. The closure of $S$ is invariant, and so is its orthogonal complement. If this complement were not $\{0\}$, it would contain a finite-dimensional invariant subspace $\ne \{0\}$ by @lem:pewe-subspace. This is a contradiction, so $S$ is dense.

$H$ is separable, so there is a sequence $s_1, s_2, \dots$ in $S$ that is dense in $H$. Each $s_n$ lies in a finite-dimensional invariant subspace $F_n$. Let $E_0 = \{0\}$ and $E_n = F_1 + \dots + F_n$. The orthogonal complement of $E_{n-1}$ in $E_n$ is an invariant subspace of finite dimension, so it is an orthogonal sum of irreducible subspaces (@sec:pewe-orthogonality). All these subspaces for $n = 1, 2, \dots$ are pairwise orthogonal, and their finite sums contain each $s_n$.

2\. Let $H_1, H_2, \dots$ be the subspaces, and let $T \colon V \to H$ be a $G$-map. Its composite with the projection onto $H_j$ is a $G$-map. By Schur's lemma it is $0$ if $H_j \not\cong V$, and a multiple $c_jS_j$ of a fixed isometry $S_j \colon V \to H_j$ if $H_j \cong V$. So $\lVert Tv \rVert^2 = \sum_j |c_j|^2\lVert v \rVert^2$. If there are finitely many such $j$, the numbers $c_j$ are arbitrary, and the dimension is their number. If there are infinitely many, then the $S_j$ are independent, and the dimension is infinite.
:::

We call this number the multiplicity of $V$ in $H$.

::: example ex:pewe-regular (The regular representation)
Fix $V \in \widehat G$ and $v \in V$. The function $\varphi_{v,w}$ satisfies $R_a\varphi_{v,w} = \varphi_{v,aw}$. So $w \mapsto \varphi_{v,w}$ is a $G$-map from $V$ to $L^2(G)$. For an orthonormal basis $e_1, \dots, e_d$ of $V$ the images for $v = e_1, \dots, e_d$ are the rows of the block of $V$ in @fig:pewe-blocks. They are orthogonal, and each is isomorphic to $V$. So $V$ has the multiplicity $d_V$ in the regular representation.
:::

For groups that are not compact the theorem is false. The group $\mathbb{R}$ acts on $L^2(\mathbb{R})$ by $(R_ah)(x) = h(x + a)$. A finite-dimensional invariant subspace $\ne \{0\}$ would contain a common eigenvector $h$ of the $R_a$, because these operators commute. The eigenvalues of a unitary operator have absolute value $1$, so $|h|$ would be constant almost everywhere. But a constant other than $0$ is not in $L^2(\mathbb{R})$.

::: check chk:pewe-unitary
1. How often does the trivial representation occur in $L^2(G)$, and where is it?
2. Let $U(1)$ act on $L^2(\mathbb{R}^2)$ by rotation. Describe the space of all $f$ with $f(R_t^{-1}x) = e^{imt}f(x)$, where $R_t$ is the turn by $t$.
3. Where does the proof of @lem:pewe-subspace use that $G$ is compact?
:::
