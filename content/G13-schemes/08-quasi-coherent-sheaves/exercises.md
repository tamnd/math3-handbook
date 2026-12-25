---
title: Exercises
---

::: exercise exr:qcoh-z60 {level=1}
Find the rank of the sheaf of $\mathbb{Z}/60$ at all points of $\operatorname{Spec}\mathbb{Z}$. Then find all abelian groups with $60$ elements whose sheaf has the rank $2$ at $(2)$. Is a finite abelian group determined by its number of elements and by the ranks of its sheaf?
:::

::: exercise exr:qcoh-cubics {level=1}
Give a basis of the sections of $\mathcal{O}(3)$ on $\mathbb{P}^2_{\mathbb{Z}}$. For a field $k$ find the dimension of the space of the sections of $\mathcal{O}(3)$ on $\mathbb{P}^2_k$ that vanish at $(1 : 0 : 0)$.
:::

::: exercise exr:qcoh-cross-support {level=1}
Let $A = k[x, y]$, $M = A/(xy)$ and $N = A/(x) \oplus A/(y)$. Find the supports and the annihilators of $\widetilde{M}$ and $\widetilde{N}$, and the ranks at all points. Are the two sheaves isomorphic?
:::

::: exercise exr:qcoh-pullback-z12 {level=1}
Let $\mathcal{F}$ be the sheaf of $\mathbb{Z}/12$ on $\operatorname{Spec}\mathbb{Z}$. Find its pullbacks to $\operatorname{Spec}\mathbb{F}_2$, $\operatorname{Spec}\mathbb{Z}/4$, $\operatorname{Spec}\mathbb{Z}[1/2]$ and $\operatorname{Spec}\mathbb{Q}$.
:::

::: exercise exr:qcoh-zero-fibres {level=2}
1. Let $M$ be a finitely generated $A$-module. Show that $\widetilde{M} = 0$ exactly when all fibres of $\widetilde{M}$ are $0$.
2. Show that all fibres of the sheaf of the $\mathbb{Z}$-module $\mathbb{Q}/\mathbb{Z}$ are $0$.
:::

::: exercise exr:qcoh-twists {level=2}
Let $A \ne 0$ be a ring, and let $\mathcal{O}(d)$ and $\mathcal{O}(e)$ be sheaves on $\mathbb{P}^n_A$ with $n \ge 1$.

1. Show that $\mathcal{H}om(\mathcal{O}(d), \mathcal{O}(e)) \cong \mathcal{O}(e - d)$.
2. Show that $\mathcal{O}(d) \cong \mathcal{O}(e)$ only for $d = e$.
3. For which $d$ and $e$ is the map $\Gamma(\mathcal{O}(d)) \otimes_A \Gamma(\mathcal{O}(e)) \to \Gamma(\mathcal{O}(d + e))$ onto?
:::

::: exercise exr:qcoh-square-map {level=2}
Let $k$ be a field and $f : \mathbb{A}^1_k \to \mathbb{A}^1_k$ the morphism $x \mapsto x^2$. Let $t$ be the coordinate of the target.

1. Show that $f_\ast\mathcal{O}$ is free of rank $2$. Find the matrix of the multiplication by $x$ on it.
2. Find the direct images of the skyscraper sheaves at the points $x = 0$ and $x = 1$.
3. Let $\mathcal{F}$ be locally free of rank $r$ on the source. Show that $f_\ast\mathcal{F}$ is locally free of rank $2r$.
:::

::: exercise exr:qcoh-extension-by-zero {level=2}
Let $X = \mathbb{A}^1_k$ and let $U$ be an open set of $X$ with $U \ne \varnothing$ and $U \ne X$. For open $V$ put $\mathcal{J}(V) = \mathcal{O}_X(V)$ if $V \subseteq U$, and $\mathcal{J}(V) = 0$ otherwise.

1. Show that $\mathcal{J}$ is a sheaf of ideals, and find its stalks.
2. Show that $\mathcal{J}$ is not quasi-coherent.
3. Show that $\mathcal{J} \subseteq \mathcal{I}_Z$ for each closed subscheme $Z$ with the points $X \setminus U$.
:::

::: exercise exr:qcoh-onto-iso {level=2}
1. Let $\varphi : \mathcal{E} \to \mathcal{F}$ be an onto morphism of locally free sheaves of the same finite rank $r$ on a scheme. Show that $\varphi$ is an isomorphism.
2. Show that this is false with "injective" in place of "onto", and also for free sheaves of infinite rank.
:::

::: exercise exr:qcoh-lean {level=2 lean=true}
State and prove in Lean that the sheaf of a direct sum $M \oplus N$ of two $R$-modules is the direct sum of the two sheaves.
:::

::: lean exr:qcoh-lean
:::

::: exercise exr:qcoh-random-strata {level=2 compute=true}
Take a matrix with $n$ rows and $m$ columns whose entries are $a + bx + cy$ with $a, b, c \in \mathbb{F}_p$.

1. Consider all $p^{3mn}$ such matrices. Show that the average number of points in $\mathbb{F}_p^2$ at which the cokernel has the rank $r$ is $p^2 N_{n - r}/p^{mn}$. Here $N_s$ is the number of matrices of rank $s$ over $\mathbb{F}_p$ with $n$ rows and $m$ columns.
2. Compute the averages for $n = m = 2$ and $p = 3, 5, 7$.
3. Write a program that takes $2000$ random matrices of this kind, finds the strata with @alg:qcoh-rank, and compares the averages.
:::

::: exercise exr:qcoh-hom {level=3}
Let $\mathcal{F}$ and $\mathcal{G}$ be quasi-coherent sheaves on a scheme $X$.

1. Let $\mathcal{F}$ be of finite presentation. Show that $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ is quasi-coherent.
2. Let $X$ be locally Noetherian, and $\mathcal{F}$ and $\mathcal{G}$ coherent. Show that $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ is coherent.
3. Let $X = \operatorname{Spec}\mathbb{Z}$ and $\mathcal{F} = \mathcal{O}_X^{(\mathbb{N})}$. Show that $\mathcal{H}om(\mathcal{F}, \mathcal{O}_X)$ is not quasi-coherent.
:::

::: exercise exr:qcoh-projection-formula {level=3}
Let $f : X \to Y$ be a morphism of ringed spaces, $\mathcal{F}$ an $\mathcal{O}_X$-module, and $\mathcal{E}$ a locally free sheaf of finite rank on $Y$.

1. Construct a morphism $f_\ast\mathcal{F} \otimes \mathcal{E} \to f_\ast(\mathcal{F} \otimes f^\ast\mathcal{E})$, and show that it is an isomorphism.
2. Let $f : \mathbb{P}^n_A \to \operatorname{Spec} A$. Find $\Gamma(\mathbb{P}^n_A, f^\ast\widetilde{P})$ for a finitely generated free $A$-module $P$.
3. Let $f$ be the inclusion of the punctured plane in the plane. Show that part 1 fails for $\mathcal{F} = \mathcal{O}$ and the skyscraper sheaf $\mathcal{E} = \kappa(0)$ of the origin.
:::

::: exercise exr:qcoh-infinite-union {level=3}
Let $X$ be the disjoint union of the schemes $X_n = \operatorname{Spec}\mathbb{Z}$ for $n \in \mathbb{N}$, and $f : X \to \operatorname{Spec}\mathbb{Z}$ the morphism that is the identity on each $X_n$.

1. Show that $f_\ast\mathcal{O}_X$ is not quasi-coherent.
2. Which hypothesis of @thm:qcoh-direct-image fails, and which one holds?
3. Let $\mathcal{F}$ be the sheaf on $X$ that is associated with $\mathbb{Z}/2$ on each $X_n$. Is $f_\ast\mathcal{F}$ quasi-coherent?
:::

::: exercise exr:qcoh-large-degrees {level=3}
Let $A$ be a ring, $S = A[x_0, \dots, x_n]$, and $M$ a graded $S$-module. For $e \in \mathbb{Z}$ let $M_{\ge e} = \bigoplus_{d \ge e} M_d$.

1. Show that $M_{\ge e}$ is a submodule, and that it gives the same sheaf on $\mathbb{P}^n_A$ as $M$.
2. Let $M$ be finitely generated. Show that $\widetilde{M} = 0$ exactly when $M_d = 0$ for all large $d$.
3. Find two different homogeneous ideals of $k[x_0, x_1]$ that give the same closed subscheme with one point. Show also that part 2 fails without "finitely generated".
:::

::: exercise exr:qcoh-many-extensions {level=3}
Let $X = \mathbb{A}^2_k$ and $U$ the plane without the origin.

1. Show that the sheaf $\mathcal{O}_U$ has infinitely many extensions to coherent sheaves on $X$, no two of them isomorphic.
2. Let $\mathcal{E}$ be locally free of finite rank on $X$, with the inclusion $j : U \to X$. Show that $\mathcal{E} \cong j_\ast(\mathcal{E}|_U)$. Deduce that a sheaf on $U$ has at most one extension to a locally free sheaf of finite rank.
:::

::: exercise exr:qcoh-curve-splitting {level=3}
Let $X$ be an integral normal Noetherian scheme of dimension $1$, and $\mathcal{F}$ a coherent sheaf on $X$.

1. Show that the torsion elements of the modules $\Gamma(U, \mathcal{F})$, for $U$ affine, form a coherent submodule $\mathcal{T}$, and that $\mathcal{F}/\mathcal{T}$ is locally free.
2. Show that $\mathcal{T}$ is a finite direct sum of sheaves $i_{z\ast}T_z$ at closed points $z$. Here $T_z = \mathcal{T}_z$, and $i_z : \{z\} \to X$ is the inclusion.
3. Show that $\mathcal{F} \cong \mathcal{T} \oplus \mathcal{F}/\mathcal{T}$.
4. Show that the last claim of part 1 fails for the cusp $\operatorname{Spec} k[t^2, t^3]$.
:::

::: exercise exr:qcoh-line-bundles-sum {level=4 source=hazewinkelmartin1982}
Let $k$ be a field and $\mathcal{E}$ locally free of rank $r$ on $\mathbb{P}^1_k$. Show that $\mathcal{E} \cong \mathcal{O}(m_1) \oplus \dots \oplus \mathcal{O}(m_r)$, and that the $m_i$ are unique up to their order. Let $t = x_1/x_0$, $s = 1/t$, $M_0 = \Gamma(U_0, \mathcal{E})$ and $M_1 = \Gamma(U_1, \mathcal{E})$. Both are submodules of $L = \Gamma(U_0 \cap U_1, \mathcal{E})$.

1. Show that $M_0$ is free over $k[t]$ and $M_1$ is free over $k[s]$, both of rank $r$.
2. For $e \in M_0$, $e \ne 0$, show that there is a least integer $\delta(e)$ with $s^{\delta(e)}e \in M_1$.
3. Show that there is a basis $e_1, \dots, e_r$ of $M_0$ for which the sum of the $d_i = \delta(e_i)$ is as small as possible. Use the determinant of the matrix that writes the $e_i$ in a basis of $M_1$.
4. Show that for such a basis the elements $s^{d_i}e_i$ are linearly independent in $M_1/sM_1$. Deduce that they are a basis of $M_1$.
5. Finish the proof. For the uniqueness use the dimensions of $\Gamma(\mathbb{P}^1_k, \mathcal{E}(j))$ for all $j$.
:::

## Talk about it

1. "A module is a family of vector spaces over a space." What is right in this sentence, and what does the family of the fibres forget? Use $\mathbb{Z}/4$ and $k[\varepsilon]/(\varepsilon)$.
2. On an affine scheme the global sections know the sheaf. On $\mathbb{P}^n$ they do not. Explain to a friend how the twists repair this.
3. Which proofs of this chapter use that a finite number of open sets is enough? What goes wrong with infinitely many?

Project: take the matrix of @ex:qcoh-strata over $\mathbb{F}_p$ for all primes $p < 50$. Count the points in each stratum, guess formulas that depend on $p$ modulo $3$, and prove them. Then choose your own matrix of linear forms, and compare the picture with the curve $\det\Phi = 0$.
