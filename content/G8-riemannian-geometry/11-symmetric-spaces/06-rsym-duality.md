---
title: Types and duality
---

The spaces $S^2$ and $\mathbb{H}^2$ have the same algebra with one sign changed. This is a general pattern. We first find the Ricci curvature, and then the sign of $K$.

For a Lie algebra $\mathfrak{g}$ let $B(X, Y) = \operatorname{tr}(\operatorname{ad} X \operatorname{ad} Y)$ be its [[killing-form|Killing form]]. It is symmetric. Each automorphism $\alpha$ of $\mathfrak{g}$ keeps it, since $\operatorname{ad}(\alpha X) = \alpha \operatorname{ad} X \, \alpha^{-1}$. Moreover
$$ B([X, Y], Z) = B(X, [Y, Z]) . $$ {#eq:rsym-invariant}

Call the pair $(G, K)$ *effective* if $U \in \mathfrak{k}$ and $[U, \mathfrak{p}] = 0$ give $U = 0$. The pair of @prop:rsym-converse is effective: if $[U, \mathfrak{p}] = 0$, then $\exp(tU)$ fixes $o$ with the derivative $\mathrm{Ad}(\exp tU) = 1$ on $\mathfrak{p}$, so it is the identity of $M$, and $U = 0$.

::: lemma lem:rsym-killing (The Killing form of a pair)
Let $(G, K)$ be an effective symmetric pair. Then $B(\mathfrak{k}, \mathfrak{p}) = 0$, and $B(U, U) < 0$ for $U \in \mathfrak{k}$, $U \ne 0$. For each metric on $M = G/K$ that $G$ keeps,
$$ \operatorname{Ric}(X, Y) = -\tfrac{1}{2} B(X, Y) \qquad (X, Y \in \mathfrak{p}) . $$ {#eq:rsym-ricci}
:::

::: proof
The map $\theta$ keeps $B$, so $B(U, X) = B(U, -X) = 0$ for $U \in \mathfrak{k}$ and $X \in \mathfrak{p}$. By a mean over the compact group $K$ there is an inner product on $\mathfrak{g}$ that $\mathrm{Ad}(K)$ keeps. For $U \in \mathfrak{k}$ the map $\operatorname{ad} U$ is skew for it. So $B(U, U) = \operatorname{tr}(\operatorname{ad} U)^2 = -|\operatorname{ad} U|^2 \le 0$. If this is $0$, then $\operatorname{ad} U = 0$ and $U = 0$.

By @eq:rsym-curvature $R(X, Y)Y = -[[X, Y], Y] = -(\operatorname{ad} Y)^2 X$. So $\operatorname{Ric}(Y, Y) = -\operatorname{tr} \big( (\operatorname{ad} Y)^2|_{\mathfrak{p}} \big)$. The map $\operatorname{ad} Y$ exchanges $\mathfrak{k}$ and $\mathfrak{p}$. Since $\operatorname{tr}(ST) = \operatorname{tr}(TS)$, the square has the same trace on $\mathfrak{k}$ and on $\mathfrak{p}$. So $B(Y, Y) = -2\operatorname{Ric}(Y, Y)$. Both forms are symmetric.
:::

::: definition def:rsym-types (Types)
A symmetric space is of *compact type* if $\operatorname{Ric}$ is positive definite, of *noncompact type* if $\operatorname{Ric}$ is negative definite, and of *flat type* if $R = 0$.
:::

::: theorem thm:rsym-types (The sign of the curvature)
Let $(G, K)$ be an effective symmetric pair, and let $M = G/K$ have a metric that $G$ keeps.

1. If $M$ is of compact type, then $K \ge 0$, $M$ is compact, and $\pi_1(M)$ is finite.
2. If $M$ is of noncompact type, then $K \le 0$, and $\exp_o \colon T_oM \to M$ is a diffeomorphism. So $M$ is a Hadamard manifold.

In both cases the plane of $X, Y \in \mathfrak{p}$ has $K = 0$ exactly if $[X, Y] = 0$.
:::

*Plan:* the metric need not be a multiple of $B$. We split $\mathfrak{p}$ into the parts on which it is one, and show that these parts commute.

::: proof
*The sign of $K$.* Let $B(X, Y) = \langle AX, Y \rangle$ on $\mathfrak{p}$ with a symmetric map $A$. By @eq:rsym-ricci the eigenvalues $\lambda_1, \lambda_2, \dots$ of $A$ are all negative for the compact type and all positive for the noncompact type. Let $\mathfrak{p}_i$ be the eigenspaces. For $U \in \mathfrak{k}$ the map $\operatorname{ad} U$ on $\mathfrak{p}$ is skew for the metric and for $B$. So it commutes with $A$ and keeps each $\mathfrak{p}_i$. Let $X \in \mathfrak{p}_i$ and $Y \in \mathfrak{p}_j$ with $i \ne j$, and $U = [X, Y]$. Then
$$ B(U, U) = B(X, [Y, U]) = 0 , $$ {#eq:rsym-commute}
because $[Y, U] \in \mathfrak{p}_j$ is orthogonal to $\mathfrak{p}_i$. So $U = 0$ by @lem:rsym-killing.

Now let $X = \sum X_i$ and $Y = \sum Y_i$ with $X_i, Y_i \in \mathfrak{p}_i$, and $U_i = [X_i, Y_i]$. Then $[X, Y] = \sum U_i$, and $[U_i, Y_j] = 0$ for $i \ne j$ by the identity of Jacobi. So
$$ \langle R(X, Y)Y, X \rangle = -\sum_i \langle [U_i, Y_i], X_i \rangle = -\sum_i \frac{B([U_i, Y_i], X_i)}{\lambda_i} = \sum_i \frac{B(U_i, U_i)}{\lambda_i} . $$ {#eq:rsym-norm}
Since $B(U_i, U_i) \le 0$, this is $\ge 0$ for the compact type and $\le 0$ for the noncompact type. It is $0$ only if all $U_i$ are $0$. For $i \ne j$ we have $B(U_i, U_j) = B(X_i, [Y_i, U_j]) = 0$. So $\sum U_i = 0$ also gives $U_i = 0$ for all $i$.

*Part 1.* The space is homogeneous, so $\operatorname{Ric} \ge c > 0$ with one constant $c$. By @thm:svar-bonnet-myers $M$ is compact, and by @cor:svar-finite-group $\pi_1(M)$ is finite.

*Part 2.* By @thm:chad-cartan-hadamard $\exp_o$ is a covering. So it is enough that $\exp_o(X) = o$ gives $X = 0$. We have $\exp_o(X) = \exp(X)o$, so $k = \exp X \in K$ and $\sigma(k) = k$. This means $\exp(-X) = \exp(X)$, so $\exp(2X) = e$ and $e^{2\operatorname{ad} X} = 1$. The form $-B(U, \theta V)$ is an inner product on $\mathfrak{g}$, since $B$ is negative on $\mathfrak{k}$ and positive on $\mathfrak{p}$. For it $\operatorname{ad} X$ is symmetric: by @eq:rsym-invariant
$$ -B([X, U], \theta V) = B(U, [X, \theta V]) = -B(U, \theta[X, V]) . $$
A symmetric map with $e^{2\operatorname{ad} X} = 1$ is $0$. So $B(X, X) = 0$ and $X = 0$.
:::

If the metric is $\langle \, , \rangle = \mp B$ on $\mathfrak{p}$, @eq:rsym-norm says that $K = \pm |[X, Y]|^2$ for orthonormal $X, Y$, with the norm of $-B$ on $\mathfrak{k}$.

## The dual pair

Inside the complex Lie algebra $\mathfrak{g} \otimes \mathbb{C}$ consider the real subspace
$$ \mathfrak{g}^* = \mathfrak{k} \oplus i\mathfrak{p} . $$ {#eq:rsym-dual}
By @eq:rsym-brackets it is closed under the bracket. In particular $[iX, iY] = -[X, Y] \in \mathfrak{k}$ for $X, Y \in \mathfrak{p}$.

::: definition def:rsym-dual (Dual pairs)
Symmetric pairs $(G, K)$ and $(G^*, K^*)$ are *dual* if there is an isomorphism from $\mathfrak{g}^*$ onto the Lie algebra of $G^*$ that takes $\mathfrak{k}$ to $\mathfrak{k}^*$ and $i\mathfrak{p}$ to $\mathfrak{p}^*$. This relation is the **duality of symmetric spaces**.
:::

::: proposition prop:rsym-dual (Curvature of the dual)
Let $(G, K)$ and $(G^*, K^*)$ be dual with $K^*$ connected. Carry the inner product of $\mathfrak{p}$ to $\mathfrak{p}^* = i\mathfrak{p}$ by $X \mapsto iX$. This gives a metric on $G^*/K^*$ that $G^*$ keeps, and
$$ R^*(iX, iY)iZ = -i \, R(X, Y)Z , \qquad K^*(iX, iY) = -K(X, Y) . $$
So duality exchanges the compact and the noncompact type.
:::

::: proof
For $U \in \mathfrak{k}$ the map $\operatorname{ad} U$ is skew on $\mathfrak{p}$, so it is skew on $i\mathfrak{p}$. Hence $\mathrm{Ad}(\exp U)$ keeps the inner product, and these elements generate the connected group $K^*$ (@lem:lgp-generated). By @eq:rsym-curvature $R^*(iX, iY)iZ = -[[iX, iY], iZ] = i[[X, Y], Z] = -iR(X, Y)Z$.
:::

::: example ex:rsym-sphere-dual (Sphere and hyperbolic space)
For $S^n = \mathrm{SO}(n + 1)/\mathrm{SO}(n)$ the elements of $\mathfrak{p}$ are $X = \begin{pmatrix} 0 & -v^{\mathsf{T}} \\ v & 0 \end{pmatrix}$ with $v \in \mathbb{R}^n$. Conjugation by $\operatorname{diag}(i, 1, \dots, 1)$ takes $iX$ to $\begin{pmatrix} 0 & v^{\mathsf{T}} \\ v & 0 \end{pmatrix}$ and keeps $\mathfrak{k}$. These matrices span the Lie algebra $\mathfrak{so}(1, n)$ of the group that keeps $-x_0^2 + x_1^2 + \dots + x_n^2$. So the dual of $S^n$ is $\mathbb{H}^n$. In @fig:rsym-duality the curves $\exp(tX)o$ are $(\cos t, v\sin t)$ on the sphere and $(\cosh t, v\sinh t)$ on the hyperboloid.
:::

::: figure fig:rsym-duality {fig=g8-rsym-duality width=1.0}
Dual spaces as orbits of the point $o$: (a) the sphere under $\mathrm{SO}(3)$, (b) the hyperboloid under the component of $\mathrm{SO}(1, 2)$. The blue curves are geodesics $\exp(tX)o$, with a point after each $0.5$ units of length. The circles are orbits of the common group $K = \mathrm{SO}(2)$, with the radii $\sin r$ and $\sinh r$.
:::

::: pitfall pit:rsym-dual-spaces (Dual pairs are not dual spaces)
The pairs of $S^n$ and of $\mathbb{RP}^n$ have the same Lie algebras, so $\mathbb{H}^n$ is dual to both. The Lie algebra fixes a space only up to coverings. If the symmetric space is simply connected, it is known from $\mathfrak{p}$ with its metric and $R$ at one point, by @thm:rsym-global. That a group with the Lie algebra $\mathfrak{g}^*$ exists is clear in the examples of this chapter, where it is a group of matrices. In general it is a theorem of Lie, which this book does not need.
:::

## Splitting

::: proposition prop:rsym-splitting (Three factors)
Each simply connected symmetric space $M$ is isometric to a product $M_0 \times M_+ \times M_-$. Here $M_0$ is some $\mathbb{R}^k$ with $k \ge 0$. The factor $M_+$ is a simply connected symmetric space of compact type or a point, and $M_-$ is one of noncompact type or a point.
:::

::: proof
Let $\dim M \ge 1$, and write $M = G/K$ with the effective pair of @prop:rsym-converse. Let $T_oM = V_0 \oplus V_+ \oplus V_-$ be the sum of the eigenspaces of $\operatorname{Ric}$ with zero, positive and negative eigenvalues. The argument for @eq:rsym-commute needs only that $B$ is negative definite on $\mathfrak{k}$. It shows that these three spaces commute with each other, and that $\operatorname{ad} \mathfrak{k}$ keeps each of them. For $X, Y \in V_0$ and $U = [X, Y]$ we get $B(U, U) = B(X, [Y, U]) = 0$ from $\operatorname{Ric}(X, \cdot) = 0$, so $U = 0$. Hence for vectors with the parts $X_a, Y_a, Z_a \in V_a$
$$ R(X, Y)Z = R(X_+, Y_+)Z_+ + R(X_-, Y_-)Z_- , $$ {#eq:rsym-split}
with values in $V_+$ and $V_-$.

*The factors.* Let $a \in \{0, +, -\}$, and let $\iota_a$ be $1$ on $V_a$ and $-1$ on the other two. By @eq:rsym-split it keeps the curvature. By @thm:rsym-global there is an isometry $\Phi_a$ of $M$ with $\Phi_a(o) = o$ and derivative $\iota_a$. Let $N_a$ be the component of $o$ in the set of its fixed points. By @prop:rgeo-fixed-set $N_a$ is a closed totally geodesic submanifold with $T_oN_a = V_a$. So $N_a$ is complete, and its curvature tensor is the restriction of $R$. This tensor is parallel, so $N_a$ is locally symmetric.

*The product.* Let $M_a$ be the universal cover of $N_a$ with the metric that makes it a local isometry. The product $M_0 \times M_+ \times M_-$ is complete, simply connected and locally symmetric. At the point over $o$ its curvature is @eq:rsym-split. So by @thm:rsym-global it is isometric to $M$. The same theorem shows that each $M_a$ is a symmetric space and that the flat $M_0$ is $\mathbb{R}^k$. The Ricci curvature of $M_\pm$ is definite at one point, and by homogeneity everywhere.
:::

The theorem of de Rham splits complete simply connected manifolds further, into factors that are not products [@kobayashinomizu1963]. We state this without a proof and do not use it.

::: check chk:rsym-duality
1. Which type is $S^2 \times \mathbb{H}^2$? What are its factors in @prop:rsym-splitting?
2. What is the dual of a flat space?
3. Why is the pair $(\mathrm{U}(n + 1), \mathrm{U}(1) \times \mathrm{U}(n))$ of $\mathbb{CP}^n$ not effective?
:::
