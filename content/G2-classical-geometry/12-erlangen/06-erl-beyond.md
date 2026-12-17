---
title: Beyond the plane
---

The proof of @thm:erl-three-reflections used two facts about the form: each vector $w \ne e_3$ with $B(w, w) = B(e_3, e_3)$ gives an anisotropic $w - e_3$, and $B$ is definite on $e_3^{\perp}$. Both fail for general forms. The form $x_1 y_1 + x_2 y_2 - x_3 y_3 - x_4 y_4$ has isotropic planes, and a vector $w$ can have $w - e_4$ isotropic. The **theorem of Cartan and Dieudonné** holds for all nondegenerate forms all the same.

::: theorem thm:erl-cartan-dieudonne (Cartan and Dieudonné)
Let $B$ be a nondegenerate symmetric bilinear form on a real vector space $V$ of dimension $n$. Each element of $\mathrm{O}(B)$ is a product of at most $n$ reflections of $B$.
:::

::: proof
We use induction on $n$. For $n = 1$, $\mathrm{O}(B) = \{1, -1\}$, the identity is the empty product, and $-1 = r_v$ for each $v \ne 0$. Let $n \ge 2$ and let $f$ lie in $\mathrm{O}(B)$. There are three cases.

(a) $f$ fixes an anisotropic vector $x$. Then $V = \mathbb{R} x \oplus x^{\perp}$, and $B$ is nondegenerate on $x^{\perp}$. The map $f$ keeps $x^{\perp}$, since $B(f y, x) = B(f y, f x) = B(y, x)$. By induction its restriction to $x^{\perp}$ is a product of at most $n - 1$ reflections $r_u$ with $u$ in $x^{\perp}$. Each $r_u$ fixes $x$, so the same product equals $f$ on all of $V$.

(b) Some anisotropic $x$ has $f(x) - x$ anisotropic. By @lem:erl-reflection-moves-vector, $g = r_{f(x) - x} f$ fixes $x$. By (a), $g$ is a product of at most $n - 1$ reflections, and $f = r_{f(x) - x} g$ of at most $n$.

(c) Neither (a) nor (b). Then $q(x) = B(f x - x, f x - x)$ is zero for each anisotropic $x$. The anisotropic vectors are the complement of the zero set of the nonzero polynomial $B(x, x)$, so they are dense in $V$. The polynomial $q$ is zero on a dense set, so it is zero on $V$. Let $W$ be the image of $f - 1$. Then $B(w, w) = 0$ for each $w$ in $W$, and by polarization $B$ is zero on $W \times W$. For all $x$ and $y$,
$$B(f x - x, y) = B(f x, y) - B(f x, f y) = -B(f x, f y - y).$$
Since $f$ is onto and $B$ is nondegenerate, $y$ lies in $W^{\perp}$ exactly when $f y = y$. So $W^{\perp}$ is the set of the fixed vectors of $f$. It contains $W$, so $(f - 1)^2 = 0$, and $\det f = 1$. By the hypothesis of (c), $W^{\perp}$ contains no anisotropic vector, so $B$ is zero on $W^{\perp}$ and $W^{\perp} \subseteq W$. So $W = W^{\perp}$, and $n = \dim W + \dim W^{\perp}$ is even. Choose an anisotropic $v$ and let $g = r_v f$. Then $\det g = -1$, so $g$ is not in case (c), and $g$ is a product of at most $n$ reflections. Each reflection has the determinant $-1$, so the number is odd, and since $n$ is even it is at most $n - 1$. So $f = r_v g$ is a product of at most $n$ reflections.
:::

The bound $n$ is sharp. A product of $k$ reflections fixes each vector of the intersection of $k$ hyperplanes $v_i^{\perp}$, a subspace of dimension at least $n - k$. The map $-1$ fixes only $0$, so it needs $n$ reflections. On $S^2$ this is the antipodal map, the product of the reflections in the three coordinate planes. In $\mathbb{R}^2$ and $\mathbf{H}^2$ a glide reflection needs three reflections too. The matrices are $3 \times 3$, although the planes have dimension $2$.

Nondegeneracy is necessary. Let $B(x, y) = x_1 y_1$ on $\mathbb{R}^2$. Each anisotropic $v$ has $v_1 \ne 0$, and $r_v$ fixes $e_2$, since $B(e_2, v) = 0$. So each product of reflections fixes $e_2$. But $(x_1, x_2) \mapsto (x_1, 2 x_2)$ keeps $B$ and does not fix $e_2$.

For the signatures $(n, 0)$ and $(n - 1, 1)$ the steps of @sec:erl-three-reflections give a shorter proof. Write $B = \operatorname{diag}(1, \ldots, 1, \varepsilon)$. One reflection moves $f(e_n)$ back to $e_n$, as in step 1, with the Cauchy-Schwarz inequality or @thm:hyb-reverse-cauchy-schwarz. The rest keeps $e_n^{\perp}$, where $B$ is the dot product and each nonzero vector is anisotropic. There a reflection moves the image of $e_{n-1}$ back, then the image of $e_{n-2}$, and so on, at most $n$ reflections in all. So each isometry of the sphere $S^{n-1}$ or of the hyperbolic space $\mathbf{H}^{n-1}$ is a product of at most $n$ reflections in great spheres or in hyperplanes. Through the chart the same holds for $\mathrm{E}(n-1)$. In each case the matrices have the size $n \times n$, one more than the dimension of the space, and the stabilizer of the base point is $\mathrm{O}(n-1)$, as in @thm:erl-homogeneous.

## Klein geometries in dimension three

A model geometry in the sense of Thurston is a simply connected manifold $X$ with a Lie group $G$ of diffeomorphisms that acts transitively, with compact stabilizers. The group $G$ must be maximal among such groups, and at least one compact manifold must be modelled on $X$. In dimension $2$ there are three: $S^2$, $\mathrm{E}^2$ and $\mathbf{H}^2$, the three geometries of this chapter. In dimension $3$ Thurston found eight [@thurston1982]:
$$S^3, \quad \mathrm{E}^3, \quad \mathbf{H}^3, \quad S^2 \times \mathbb{R}, \quad \mathbf{H}^2 \times \mathbb{R}, \quad \mathrm{Nil}, \quad \mathrm{Sol}, \quad \widetilde{\mathrm{SL}_2(\mathbb{R})}.$$
The first three are the constant curvature spaces, and their isometry groups are $\mathrm{O}(4)$, $\mathrm{E}(3)$ and $\mathrm{O}^+(3,1)$. The next two are products. The last three are Lie groups that act on themselves, with extra rotations. Thurston's geometrization conjecture, proved by Perelman in 2003, says that each compact $3$-manifold can be cut into pieces along spheres and tori, and that each piece carries one of the eight geometries. So Klein's list of homogeneous spaces became a tool for the topology of manifolds.

A surface of variable curvature has no transitive group of isometries, and it is not a Klein geometry. Élie Cartan joined the two views. A Cartan geometry looks like $G / H$ to first order at each point, and its curvature measures how far it is from $G / H$. The Klein geometries are the flat Cartan geometries, and a Riemannian surface is a Cartan geometry modelled on $\mathrm{E}^2$.

::: check chk:erl-beyond
1. How many reflections does $-1$ need in $\mathrm{O}(5)$? And the identity?
2. For the form $x_1 y_1 - x_2 y_2$ on $\mathbb{R}^2$, write the reflection $r_v$ for $v = (1, 0)$, and check that it keeps $B$.
3. Which of Thurston's eight geometries have the isometry group of constant curvature?
:::
