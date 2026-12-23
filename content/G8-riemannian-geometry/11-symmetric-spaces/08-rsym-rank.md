---
title: Rank and maximal flats
---

On $S^2$ two geodesics from a point meet again, and on $\mathbb{H}^2$ they go apart fast. In $\mathcal{P}_n$ the diagonal matrices behave like $\mathbb{R}^n$: $\operatorname{diag}(e^{x_1}, \dots, e^{x_n})$ and $\operatorname{diag}(e^{y_1}, \dots, e^{y_n})$ have the distance $|x - y|$. How large can such a flat part be?

::: definition def:rsym-rank (Flats and rank)
Let $M$ be a symmetric space. A *flat* of dimension $k$ is an isometric immersion $f \colon \mathbb{R}^k \to M$ that takes lines to geodesics. We also call its image a flat. It is a **maximal flat** if there is no flat $f' \colon \mathbb{R}^m \to M$ with $m > k$ and $f = f'|_{\mathbb{R}^k}$. The **rank of a symmetric space** is the largest dimension of a flat.
:::

Each geodesic is a flat, so the rank is at least $1$ if $\dim M \ge 1$. We write $M = G/K$ with an effective symmetric pair, which is always possible by @prop:rsym-converse. A subspace $\mathfrak{a} \subseteq \mathfrak{p}$ is *abelian* if $[X, Y] = 0$ for all $X, Y \in \mathfrak{a}$.

::: lemma lem:rsym-flats (Flats are abelian subspaces)
For each abelian $\mathfrak{a} \subseteq \mathfrak{p}$ the map $\mathfrak{a} \to M$, $X \mapsto \exp(X)o$, is a flat. Each flat $f$ with $f(0) = o$ has this form, with $\mathfrak{a} = df_0(\mathbb{R}^k)$.
:::

::: proof
Let $\mathfrak{a}$ be abelian and $X, Y \in \mathfrak{a}$. Then $\exp(X + tY)o = \exp(X)\exp(tY)o$. This is a geodesic with the velocity $d(\exp X)Y$ at $t = 0$. So lines go to geodesics, and the derivative of the map at $X$ is the isometric map $d(\exp X)$ on $\mathfrak{a}$.

Conversely let $f$ be a flat with $f(0) = o$ and $\mathfrak{a} = df_0(\mathbb{R}^k)$. The lines through $0$ go to the geodesics $\exp(tX)o$ with $X \in \mathfrak{a}$, so $f$ is $X \mapsto \exp(X)o$ after the identification $df_0$. Near $0$ the image is a totally geodesic submanifold with curvature $0$. By @thm:rcur-gauss-codazzi $R(X, Y)Z = 0$ for $X, Y, Z \in \mathfrak{a}$. Let $U = [X, Y]$. Then $[Y, U] = -[U, Y] = R(X, Y)Y = 0$, and $B(U, U) = B(X, [Y, U]) = 0$. So $U = 0$ by @lem:rsym-killing.
:::

So the rank is the largest dimension of an abelian subspace of $\mathfrak{p}$, and maximal flats through $o$ belong to maximal abelian subspaces.

::: pitfall pit:rsym-zero-curvature (One plane with curvature zero)
In $S^2 \times \mathbb{H}^2$ let $X = X_1 + X_2$ and $Y = Y_1 + Y_2$, where $X_1, Y_1$ and $X_2, Y_2$ are orthonormal in the factors. The curvatures $1$ and $-1$ cancel, and $K(X, Y) = 0$. But $[X, Y] \ne 0$, and no flat has this tangent plane. For the compact and the noncompact type $K(X, Y) = 0$ is enough (@thm:rsym-types).
:::

## All maximal flats are alike

::: lemma lem:rsym-regular (Regular elements)
Let $\mathfrak{a}$ be a maximal abelian subspace of $\mathfrak{p}$. There is an $H \in \mathfrak{a}$ such that each $X \in \mathfrak{p}$ with $[H, X] = 0$ lies in $\mathfrak{a}$.
:::

::: proof
For $A \in \mathfrak{a}$ the map $(\operatorname{ad} A)^2 X = -R(X, A)A$ on $\mathfrak{p}$ is symmetric, by the symmetries of $R$. These maps commute with each other, because $\mathfrak{a}$ is abelian. So $\mathfrak{p}$ has a basis $e_1, \dots, e_m$ with $(\operatorname{ad} A)^2 e_j = q_j(A)e_j$ for all $A \in \mathfrak{a}$, where $q_j$ is a quadratic form on $\mathfrak{a}$.

If $q_j = 0$, then $e_j \in \mathfrak{a}$. Indeed let $A \in \mathfrak{a}$ and $U = [e_j, A] \in \mathfrak{k}$. Then $[A, U] = -(\operatorname{ad} A)^2 e_j = 0$ and $B(U, U) = B(e_j, [A, U]) = 0$, so $U = 0$. Hence $\mathfrak{a} + \mathbb{R}e_j$ is abelian, and it is $\mathfrak{a}$ by maximality.

The zeros of the other forms $q_j$ do not cover $\mathfrak{a}$. Choose $H$ with $q_j(H) \ne 0$ whenever $q_j \ne 0$. If $X = \sum x_j e_j$ and $[H, X] = 0$, then $q_j(H)x_j = 0$ for all $j$. So $X$ is a combination of the $e_j$ with $q_j = 0$.
:::

::: theorem thm:rsym-maximal-flats (Maximal flats)
Let $M = G/K$ with an effective symmetric pair, and let $K_0$ be the component of $e$ in $K$.

1. If $\mathfrak{a}$ and $\mathfrak{a}'$ are maximal abelian subspaces of $\mathfrak{p}$, there is a $k \in K_0$ with $\mathrm{Ad}(k)\mathfrak{a} = \mathfrak{a}'$.
2. Each geodesic of $M$ lies in a maximal flat, and each maximal flat has the dimension of the rank. For two maximal flats and a point on each there is an element of $G$ that takes the one flat and point to the other.
:::

*Plan:* we follow Hunt [@hunt1956b] and turn $\mathfrak{a}$ until a regular element comes as close as possible to a regular element of $\mathfrak{a}'$.

::: proof
*Part 1.* Let $H \in \mathfrak{a}$ and $H' \in \mathfrak{a}'$ be regular as in @lem:rsym-regular. The function $\varphi(k) = B(\mathrm{Ad}(k)H, H')$ on the compact group $K_0$ has a maximum at some $k$. Let $X = \mathrm{Ad}(k)H$. For $U \in \mathfrak{k}$ the derivative of $t \mapsto \varphi(\exp(tU)k)$ at $0$ vanishes:
$$ 0 = B([U, X], H') = B(U, [X, H']) . $$ {#eq:rsym-hunt}
Here $[X, H'] \in \mathfrak{k}$, and $B$ is negative definite on $\mathfrak{k}$. So $[X, H'] = 0$, and $X \in \mathfrak{a}'$ because $H'$ is regular. Now $\mathfrak{a}'$ is abelian, so all its elements commute with $X = \mathrm{Ad}(k)H$. The elements of $\mathfrak{p}$ that commute with $\mathrm{Ad}(k)H$ lie in $\mathrm{Ad}(k)\mathfrak{a}$. So $\mathfrak{a}' \subseteq \mathrm{Ad}(k)\mathfrak{a}$, and both are maximal. Hence they are equal.

*Part 2.* A geodesic is $g\exp(tX)o$ for some $g \in G$ and $X \in \mathfrak{p}$. A maximal abelian subspace that contains $X$ gives the flat. By part 1 all maximal abelian subspaces have one dimension. Move the two points to $o$ by elements of $G$, and then the flats by an element of $K_0$.
:::

So each $X \in \mathfrak{p}$ lies in some $\mathrm{Ad}(k)\mathfrak{a}$, for a fixed $\mathfrak{a}$. For matrices this is a known theorem.

::: example ex:rsym-spectral (Two theorems on matrices)
For $\mathcal{P}_n^1$ let $\mathfrak{a}$ be the diagonal matrices of trace $0$. A matrix that commutes with a diagonal matrix with $n$ different entries is diagonal. So $\mathfrak{a}$ is maximal abelian, and the rank is $n - 1$. The theorem says that each symmetric matrix is $kDk^{\mathsf{T}}$ with $k \in \mathrm{SO}(n)$ and a diagonal $D$: the spectral theorem.

For the Grassmannian of oriented $p$-planes with $p \le q$ the space $\mathfrak{p}$ consists of the matrices $\begin{pmatrix} 0 & -C^{\mathsf{T}} \\ C & 0 \end{pmatrix}$ with a $q \times p$ matrix $C$. Those with $C_{ij} = 0$ for $i \ne j$ form an abelian subspace $\mathfrak{a}$ of dimension $p$. Let $C \in \mathfrak{a}$ have the entries $c_1 > \dots > c_p > 0$, and let $D$ belong to an element that commutes with it. This means that $C^{\mathsf{T}}D$ and $CD^{\mathsf{T}}$ are symmetric. So $c_iD_{ij} = c_jD_{ji}$ and $c_iD_{ji} = c_jD_{ij}$ for $i, j \le p$, and $D_{ij} = 0$ for $i > p$. If $i \ne j$, then $(c_i^2 - c_j^2)D_{ij} = 0$, so $D_{ij} = 0$. Hence $D \in \mathfrak{a}$, and the rank is $\min(p, q)$. The theorem says that each $C$ is $lDm^{\mathsf{T}}$ with rotations $l$, $m$ and a diagonal $D$: the singular value decomposition.
:::

::: figure fig:rsym-flats {fig=g8-rsym-flats width=0.85}
Two maximal flats of $\mathcal{P}_3^1$ through $1$, in the space of the matrices $V = \log A$. The three axes are $\operatorname{diag}(1, -1, 0)/\sqrt{2}$, $\operatorname{diag}(1, 1, -2)/\sqrt{6}$ and the unit matrix $S$ with the entries $\frac{1}{\sqrt{2}}$ at the places $(1, 2)$ and $(2, 1)$. One plane is $\mathfrak{a}$, the diagonal matrices. The other is $\mathrm{Ad}(k)\mathfrak{a}$ for the rotation $k$ by $30°$ in the first two coordinates. They meet in a line at the angle $60°$. On the thick lines two eigenvalues are equal, and they cut each plane into six sectors.
:::

The element $H$ of the lemma is one off the thick lines. Two flats can meet in such a line, or in the point $1$ only.

## Compact groups

Let $U$ be a compact connected group of matrices with a bi-invariant metric, and $M = (U \times U)/U$ as in @ex:rsym-group-pair. The abelian subspaces of $\mathfrak{p} = \{(X, -X)\}$ belong to the abelian subspaces $\mathfrak{t}$ of the Lie algebra $\mathfrak{u}$. If $\mathfrak{t}$ is maximal, let $T$ be the closure of $\exp \mathfrak{t}$. It is a compact connected abelian group, and a Lie group by @thm:lgp-closed-subgroup. Its Lie algebra is abelian and contains $\mathfrak{t}$, so it is $\mathfrak{t}$. A connected abelian Lie group is the image of its exponential map, so $T = \exp\mathfrak{t}$ is a torus. No larger torus of $U$ contains it. So the rank of the symmetric space $U$ is the dimension of a maximal torus, and the maximal flats through $1$ are the maximal tori. By @thm:rsym-maximal-flats all of them are conjugate. The pair here need not be effective. For this case @exr:rsym-tori repeats the proof with the metric in place of $B$. For $\mathrm{SU}(n)$ the diagonal matrices give the rank $n - 1$.

::: figure fig:rsym-table {fig=g8-rsym-table width=0.95}
Rank and dimension of the symmetric spaces of the table in Section 11.7 up to dimension $24$. Points with the same rank are moved apart a little in the vertical direction. The dual space has the same rank and dimension.
:::

::: check chk:rsym-rank
1. What is the rank of $S^2 \times \mathbb{H}^2$, and of the flat torus $T^2$?
2. Which $H$ in the diagonal $\mathfrak{a}$ for $\mathcal{P}_3^1$ are not regular?
3. The rank of $\mathcal{P}_n$ is $n$. Which factor of @prop:rsym-spd-one makes the difference to $\mathcal{P}_n^1$?
:::
