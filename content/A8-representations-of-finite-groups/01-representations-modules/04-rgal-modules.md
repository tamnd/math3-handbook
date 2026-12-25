---
title: Representations are modules
---

A6 showed that a module over the group algebra $k[G]$ is a vector space with a linear action of $G$ (A6, @prop:lmod-group-action). So each notion of the last section has a name in the language of modules, and the theorems of A6 apply to representations.

::: theorem thm:rgal-modules (Representations and modules)
Let $G$ be a finite group and $k$ a field.

1. A representation $(V, \rho)$ of $G$ over $k$ is the same as a left $k[G]$-module $V$, with $\bigl(\sum_g a_g g\bigr)v = \sum_g a_g \rho(g)v$.
2. The intertwining maps $V \to W$ are the homomorphisms of $k[G]$-modules, and equivalent representations are isomorphic modules.
3. The subrepresentations of $V$ are the submodules, and the irreducible representations are the simple modules.
4. The regular representation is the module $k[G]$ itself.
:::

::: proof
Part 1 is A6, @prop:lmod-group-action. For part 2, a module homomorphism $f$ satisfies $f(av) = af(v)$ for $a \in k$, so it is linear, and $f(gv) = gf(v)$, so it is an intertwining map. Conversely, a linear $f$ with $f\rho(g) = \sigma(g)f$ satisfies $f\bigl(\sum a_g \rho(g)v\bigr) = \sum a_g \sigma(g)f(v)$. An isomorphism of modules is a bijective homomorphism, which is an equivalence. For part 3, a subspace is closed under all of $k[G]$ exactly when it is closed under each $\rho(g)$, since an element of $k[G]$ is a linear combination of the $g$. A simple module is a nonzero module with no submodules other than $0$ and itself, which is the definition of an irreducible representation. Part 4 holds since $\rho_{\mathrm{reg}}(g)$ is the left multiplication by $g$ in $k[G]$.
:::

::: lean thm:rgal-modules
:::

@fig:rgal-dictionary puts the two languages side by side. Direct sums also match: $\rho \oplus \sigma$ acts on $V \oplus W$ by block diagonal matrices, which is the direct sum of modules.

::: figure fig:rgal-dictionary {fig=a8-rgal-dictionary width=0.95}
The dictionary of @thm:rgal-modules. The left column lists the words for representations: representation, intertwining map, equivalence, subrepresentation, irreducible representation, direct sum, regular representation. The right column lists the words for $k[G]$-modules: module, homomorphism, isomorphism, submodule, simple module, direct sum, the module $k[G]$.
:::

## Schur's lemma

A6 proved Schur's lemma for modules (A6, @thm:ssm-schur). By the dictionary it says that an intertwining map between two irreducible representations is either $0$ or an equivalence. Over $\mathbb{C}$ it says more (A6, @prop:ssm-schur-closed): if $V$ is irreducible, then every intertwining map $f: V \to V$ is a scalar $\lambda I$. Here is the short proof. The map $f$ has an eigenvalue $\lambda$, since $\mathbb{C}$ is algebraically closed. Then $f - \lambda I$ is an intertwining map with a nonzero kernel, which is a subrepresentation, so the kernel is $V$ and $f = \lambda I$.

::: theorem thm:rgal-abelian-degree-one (Abelian groups)
Let $G$ be a finite abelian group. Every irreducible representation of $G$ over $\mathbb{C}$ has degree $1$.
:::

::: proof
Let $V$ be irreducible and $h \in G$. Since $hg = gh$ for all $g$, the map $\rho(h)$ satisfies $\rho(h)\rho(g) = \rho(g)\rho(h)$, so it is an intertwining map $V \to V$. By Schur's lemma $\rho(h)$ is a scalar. So every subspace of $V$ is a subrepresentation, and since $V$ is irreducible, $\dim V = 1$.
:::

::: lean thm:rgal-abelian-degree-one
:::

The same argument applied to the center $Z(G)$ gives a fact for every group.

::: corollary cor:rgal-center-scalar (The center acts by scalars)
Let $V$ be an irreducible representation of $G$ over $\mathbb{C}$. Each element $z$ of the center $Z(G)$ acts on $V$ as a scalar.
:::

::: proof
Since $z$ commutes with every $g$, the map $\rho(z)$ is an intertwining map $V \to V$, and Schur's lemma makes it a scalar.
:::

::: lean cor:rgal-center-scalar
:::

In $Q_8$ the element $-1$ is central, and it acts as $-I$ in the representation of degree $2$. In $D_4$ the element $r^2$ is central, and it acts as $-I$ on the square. Both representations are irreducible over $\mathbb{C}$ (@exr:rgal-q8-check and @sec:rgal-small).

The field matters. The rotation through $120^\circ$ gives a representation of $C_3$ on $\mathbb{R}^2$. It is irreducible over $\mathbb{R}$, since the rotation has no real eigenvector, and it has degree $2$. The rotation commutes with the whole group, but it is not a scalar. Over $\mathbb{R}$ there is no eigenvalue to start the proof of Schur's lemma. Over $\mathbb{C}$ the plane splits into two lines, on which the generator acts by $\omega$ and by $\omega^2$.

::: check chk:rgal-modules
1. Let $V$ be a $k[G]$-module. Show that $v \mapsto (\sum_g g)v$ is an intertwining map $V \to V$.
2. Does $Z(S_3)$ act by scalars on the plane of the triangle? What is $Z(S_3)$?
3. Find a basis of $\mathbb{C}^2$ in which the rotation through $90^\circ$ is diagonal.
:::
