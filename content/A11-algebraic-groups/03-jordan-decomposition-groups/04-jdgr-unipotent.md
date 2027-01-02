---
title: Unipotent groups
---

A group whose elements are all unipotent can be put into upper triangular form with $1$ on the diagonal. The proof uses only traces and a theorem on matrix algebras, and it works for abstract groups of matrices. As a consequence, such a group is nilpotent.

::: definition def:jdgr-unipotent-group (Unipotent group) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
An algebraic group $G$ is a **unipotent group** when each element of $G$ is unipotent, that is, $G = G_u$.
:::

By @thm:jdgr-jordan, part 3, a closed subgroup of $\mathrm{GL}_n$ is unipotent exactly when its elements are unipotent matrices. So $U_n$ is unipotent, and so is each closed subgroup of a unipotent group. The group $\mathbb{G}_a$ is unipotent, since $a \mapsto 1 + aE_{12}$ is an isomorphism onto $U_2$. The group $\mathbb{G}_m = \mathrm{GL}_1$ is not unipotent, since a unipotent $1 \times 1$ matrix is $1$.

## Burnside's theorem

Let $V$ be a finite-dimensional vector space, and let $A \subseteq \operatorname{End}(V)$ be a subalgebra with $1 \in A$. Then $V$ is an $A$-module. It is a [[simple-module|simple module]] when $V \neq 0$ and the only $A$-stable subspaces are $0$ and $V$.

::: lemma lem:jdgr-burnside (Burnside's theorem on matrix algebras) {lean="none: Mathlib has the Jacobson density theorem jacobson_density, but not this corollary for subalgebras of End(V)"}
Let $k$ be algebraically closed, let $V$ be a finite-dimensional space over $k$, and let $A \subseteq \operatorname{End}(V)$ be a subalgebra with $1 \in A$. If $V$ is a simple $A$-module, then $A = \operatorname{End}(V)$.
:::

This is **Burnside's theorem on matrix algebras**. The field must be algebraically closed: the rotations of $\mathbb{R}^2$ span a proper subalgebra of $\operatorname{End}(\mathbb{R}^2)$, and they fix no line (@exr:jdgr-burnside-real).

::: proof
Let $v_1, \dots, v_n$ be a basis of $V$, and let $M = V^n$, an $A$-module by $a(m_1, \dots, m_n) = (am_1, \dots, am_n)$. It is a sum of simple modules, so it is a [[semisimple-module|semisimple module]], and each submodule of $M$ has a complement (@thm:ssm-equivalent). By Schur's lemma over an algebraically closed field (@prop:ssm-schur-closed), each $A$-linear map $V \to V$ is a scalar. An $A$-linear map $M \to M$ is a matrix of $A$-linear maps $V \to V$, so each element of $\operatorname{End}_A(M)$ has the form

$$(m_1, \dots, m_n) \mapsto \Big(\sum_j c_{1j}m_j, \dots, \sum_j c_{nj}m_j\Big) \quad \text{with } c_{ij} \in k.$$

Let $\varphi \in \operatorname{End}(V)$, and let $\Phi(m_1, \dots, m_n) = (\varphi m_1, \dots, \varphi m_n)$. Since $\varphi$ is linear, $\Phi$ commutes with each element of $\operatorname{End}_A(M)$.

Let $m = (v_1, \dots, v_n)$, and let $N = Am = \{ (av_1, \dots, av_n) : a \in A \}$. It is a submodule, and $m \in N$ since $1 \in A$. Let $N'$ be a complement of $N$, and let $\pi \colon M \to M$ be the projection onto $N$ along $N'$. It is $A$-linear, so $\Phi\pi = \pi\Phi$. Hence $\Phi(m) = \Phi(\pi m) = \pi\Phi(m) \in N$. So there is an $a \in A$ with $\varphi v_i = av_i$ for $i = 1, \dots, n$. Since the $v_i$ form a basis, $\varphi = a \in A$.
:::

## Kolchin's theorem

::: theorem thm:jdgr-kolchin (Kolchin's theorem) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
1. Let $V \neq 0$ be a finite-dimensional space, and let $\Gamma \subseteq \mathrm{GL}(V)$ be a subgroup of unipotent operators. Then there is a $v \neq 0$ in $V$ with $\gamma v = v$ for all $\gamma \in \Gamma$.
2. Under the same hypothesis there is a basis of $V$ in which each element of $\Gamma$ has an upper triangular matrix with $1$ on the diagonal. So, after we choose a basis of $V$ with $n = \dim V$, $\Gamma$ is conjugate to a subgroup of $U_n$.
3. Let $G$ be a unipotent group, and let $V \neq 0$ be a comodule of $k[G]$, of any dimension. Then $V$ has a nonzero vector fixed by $G$.
:::

This is **Kolchin's theorem**. In part 1 the group $\Gamma$ is an abstract group: it need not be closed.

::: proof
1. Let $W \neq 0$ be a $\Gamma$-stable subspace of least dimension $d$. Let $A$ be the span of the restrictions $\gamma|_W$ in $\operatorname{End}(W)$, for $\gamma \in \Gamma$. It is a subalgebra with $1 \in A$, since $\Gamma$ is a group. A subspace of $W$ is $A$-stable exactly when it is $\Gamma$-stable, so $W$ is a simple $A$-module. By @lem:jdgr-burnside, $A = \operatorname{End}(W)$.

   The characteristic polynomial of a unipotent operator on $W$ is $(t - 1)^d$, so its trace is $d \cdot 1$. For $\gamma, \delta \in \Gamma$ the product $\gamma\delta$ lies in $\Gamma$, so

   $$\operatorname{tr}\big((\gamma - 1)\delta|_W\big) = \operatorname{tr}(\gamma\delta|_W) - \operatorname{tr}(\delta|_W) = d - d = 0.$$

   The left side is linear in $\delta|_W$, so $\operatorname{tr}((\gamma - 1)|_W\,a) = 0$ for all $a \in A = \operatorname{End}(W)$. Let $Y$ be the matrix of $(\gamma - 1)|_W$ in a basis of $W$. Then $\operatorname{tr}(YE_{ji}) = Y_{ij}$, so $Y = 0$ and $\gamma|_W = 1$. So each element of $\Gamma$ acts on $W$ as the identity. Then each line in $W$ is $\Gamma$-stable, and the minimality of $d$ gives $d = 1$. Each nonzero $v \in W$ is fixed by $\Gamma$.
2. We use induction on $n = \dim V$. For $n = 1$ part 1 gives the claim. For $n > 1$ let $v_1 \neq 0$ be fixed by $\Gamma$. Each $\gamma \in \Gamma$ induces an operator $\bar{\gamma}$ on $V/kv_1$, and $(\bar{\gamma} - 1)^n = 0$, since $(\gamma - 1)^n = 0$. By induction there are $v_2, \dots, v_n \in V$ whose classes form a basis of $V/kv_1$ in which each $\bar{\gamma}$ is upper triangular with $1$ on the diagonal. Then $\gamma v_j \in v_j + kv_1 + \dots + kv_{j - 1}$ for all $j$, so $v_1, \dots, v_n$ is the required basis.
3. Let $v \neq 0$ in $V$. By @thm:rphf-finiteness, $v$ lies in a finite-dimensional subcomodule $W$. By @sec:lnag-definition, $W$ is a rational module $(W, \rho)$. Each $\rho(g)$ is unipotent, since $\rho(g) = \rho(g_u) = \rho(g)_u$ by @thm:jdgr-jordan. Part 1 for $\Gamma = \rho(G)$ gives a nonzero fixed vector in $W$.
:::

Milne proves part 1 with the double centralizer theorem and the ideal spanned by the operators $\gamma - 1$ [@milne2015a, Proposition 15.1]. Our proof replaces the double centralizer theorem by @lem:jdgr-burnside.

::: example ex:jdgr-u3-flag (The flag of $U_3$)
Let $\Gamma = U_3$ and $u = 1 + aE_{12} + bE_{23} + cE_{13}$. For $v = (v_1, v_2, v_3)$ we get $(u - 1)v = (av_2 + cv_3, bv_3, 0)$. This is $0$ for all $a, b, c$ exactly when $v_2 = v_3 = 0$. So the fixed vectors form the line $ke_1$. On $k^3/ke_1$, with the basis $\bar{e}_2, \bar{e}_3$, the element $u$ has the rows $(1, b)$ and $(0, 1)$, and the fixed line is $k\bar{e}_2$. The proof of part 2 thus gives the flag $ke_1 \subset ke_1 + ke_2 \subset k^3$ (@fig:jdgr-kolchin).

This flag is the only complete flag of $U_3$-stable subspaces. A stable line $kv$ has $uv = \chi(u)v$, and $\chi(u) = 1$ since $u$ is unipotent, so $v \in ke_1$. A stable plane $P$ contains a fixed line by part 1, so $e_1 \in P$, and $P/ke_1$ is a stable line in $k^3/ke_1$, so $P = ke_1 + ke_2$.
:::

::: figure fig:jdgr-kolchin {fig=a11-jdgr-kolchin width=0.6}
The flag $V_1 = ke_1 \subset V_2 = ke_1 + ke_2 \subset k^3$ fixed by $U_3$. The element $u = 1 + aE_{12} + bE_{23} + cE_{13}$ fixes $e_1$, moves $e_2$ by a vector in $V_1$, and moves $e_3$ by a vector in $V_2$. Here $a = 0.6$, $b = 0.7$ and $c = 0.5$.
:::

::: example ex:jdgr-one-element (One unipotent matrix)
Let $u$ be the matrix with the rows $(2, 1)$ and $(-1, 0)$. Its trace is $2$ and its determinant is $1$, so its characteristic polynomial is $(t - 1)^2$, and $u$ is unipotent. The matrix $u - 1$ has the rows $(1, 1)$ and $(-1, -1)$, and its kernel is spanned by $v = (1, -1)$. Then $ue_1 = (2, -1) = v + e_1$. In the basis $v, e_1$ the matrix of $u$ has the rows $(1, 1)$ and $(0, 1)$. So for the group $\Gamma = \{u^m : m \in \mathbb{Z}\}$ the basis $v, e_1$ is one of part 2.
:::

## Unipotent groups are nilpotent

::: corollary cor:jdgr-unipotent-nilpotent (Unipotent groups are nilpotent) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
A unipotent group is a [[nilpotent-group|nilpotent group]]. More generally, each group of unipotent operators on a finite-dimensional space is nilpotent.
:::

::: proof
A unipotent group $G$ is isomorphic to a group $r(G)$ of unipotent operators, by @prop:lnag-embedding and @thm:jdgr-jordan. By @thm:jdgr-kolchin, a group of unipotent operators is conjugate to a subgroup $H$ of $U_n$. We show that $H$ is nilpotent in the sense of A3 (@def:solv-nilpotent): it has a central series (@def:solv-central-series).

For $m \ge 1$ let $\mathfrak{n}^{(m)}$ be the space of the $n \times n$ matrices $N$ with $N_{ij} = 0$ whenever $j - i < m$, and let $U^{(m)} = 1 + \mathfrak{n}^{(m)}$. So $U^{(1)} = U_n$ and $U^{(n)} = \{1\}$. If $N \in \mathfrak{n}^{(a)}$ and $M \in \mathfrak{n}^{(b)}$, then $(NM)_{ij} = \sum_l N_{il}M_{lj}$ has a nonzero term only if $l - i \ge a$ and $j - l \ge b$, so $NM \in \mathfrak{n}^{(a + b)}$.

Let $x = 1 + N$ with $N \in \mathfrak{n}^{(1)}$, and $y = 1 + M$ with $M \in \mathfrak{n}^{(m)}$.

- $U^{(m)}$ is a subgroup: $(1 + N')(1 + M) = 1 + N' + M + N'M$ for $N' \in \mathfrak{n}^{(m)}$, and $y^{-1} = \sum_{i \ge 0} (-M)^i$ is a finite sum in $1 + \mathfrak{n}^{(m)}$.
- $U^{(m)}$ is normal in $U_n$: $xyx^{-1} = 1 + xMx^{-1}$, and $xMx^{-1} \in \mathfrak{n}^{(m)}$ since $x$ and $x^{-1}$ lie in $1 + \mathfrak{n}^{(1)}$.
- The commutator lies one step lower: $xy - yx = NM - MN \in \mathfrak{n}^{(m + 1)}$, so

  $$(x, y) = \big(yx + (xy - yx)\big)x^{-1}y^{-1} = 1 + (xy - yx)x^{-1}y^{-1} \in U^{(m + 1)}.$$

So $U_n = U^{(1)} \supseteq U^{(2)} \supseteq \dots \supseteq U^{(n)} = \{1\}$ is a central series of $U_n$. For the subgroup $H$ the groups $H \cap U^{(m)}$ are normal in $H$, and $(H, H \cap U^{(m)}) \subseteq H \cap U^{(m + 1)}$. So they form a central series of $H$, and $H$ is nilpotent.
:::

The converse is false: $\mathbb{G}_m$ and $D_n$ are commutative, so nilpotent, but they are not unipotent. Section 3.5 splits each commutative group into a unipotent part and a part of semisimple elements.

::: check chk:jdgr-unipotent
1. Find a basis of $k^2$ in which each matrix with the rows $(1, 0)$ and $(c, 1)$ is upper triangular with $1$ on the diagonal.
2. Show that each homomorphism from a unipotent group to $\mathbb{G}_m$ is trivial.
3. Find a nonzero vector fixed by the matrix with the rows $(0, 1)$ and $(-1, 2)$.
:::
