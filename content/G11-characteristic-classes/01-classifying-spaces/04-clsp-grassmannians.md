---
title: Grassmannians and Schubert cells
---

In this section $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $d = 1$ or $d = 2$ is its dimension over $\mathbb{R}$. The product on $\mathbb{F}^N$ is $\langle x, y \rangle = \sum_i x_i \bar{y}_i$, as in Section 1.2. We view $\mathbb{F}^j$ as the vectors of $\mathbb{F}^N$ whose coordinates after the $j$-th are $0$, and $e_1, \dots, e_N$ is the standard basis.

## The finite Grassmannians

A *frame* of $k$ vectors in $\mathbb{F}^N$ is a list $x = (x_1, \dots, x_k)$ of orthonormal vectors. The frames form the *Stiefel manifold* $V_k(\mathbb{F}^N)$, a closed and bounded subset of $(\mathbb{F}^N)^k$, so it is compact. The set $\operatorname{Gr}_k(\mathbb{F}^N)$ of the $k$-dimensional subspaces of $\mathbb{F}^N$ gets the quotient topology of the map $q \colon V_k(\mathbb{F}^N) \to \operatorname{Gr}_k(\mathbb{F}^N)$, $q(x) = \operatorname{span}(x_1, \dots, x_k)$. For $k = 1$ this is $\mathbb{R}P^{N-1}$ or $\mathbb{C}P^{N-1}$, with the topology of G5. For a frame $x$, the matrix
$$ P(x) = \sum_{i=1}^k x_i x_i^* , \qquad P(x) v = \sum_{i=1}^k \langle v, x_i \rangle x_i , $$
is the orthogonal projection onto $q(x)$. Here $x_i$ is a column and $x_i^*$ is its conjugate transpose.

The *tautological bundle* is $\gamma_k(\mathbb{F}^N) = \{ (Q, v) \in \operatorname{Gr}_k(\mathbb{F}^N) \times \mathbb{F}^N : v \in Q \}$, with the map $(Q, v) \mapsto Q$, as in @def:vbd-tautological. The fibre over the point $Q$ is the plane $Q$ itself.

The inclusion $\mathbb{F}^N \subseteq \mathbb{F}^{N+1}$ gives inclusions $\operatorname{Gr}_k(\mathbb{F}^N) \subseteq \operatorname{Gr}_k(\mathbb{F}^{N+1})$. Let $\mathbb{F}^\infty$ be the union of the $\mathbb{F}^N$, and let $\operatorname{Gr}_k(\mathbb{F}^\infty)$ be the union of the $\operatorname{Gr}_k(\mathbb{F}^N)$, the set of the $k$-dimensional subspaces of $\mathbb{F}^\infty$. When the field is clear we write $\operatorname{Gr}_k$. Each union gets the final topology: a set is closed exactly when it meets each stage in a closed set (@def:tmap-final). The bundle $\gamma_k$ is the union of the $\gamma_k(\mathbb{F}^N)$, also with the final topology. The next lemma compares products with these unions. Sections 1.5 and 1.8 use it again.

::: lemma lem:clsp-union-products (Products of unions) {lean="none: Mathlib has TopCat colimits and LocallyCompactSpace, but not this statement"}
Let $X_1 \subseteq X_2 \subseteq \cdots$ and $Y_1 \subseteq Y_2 \subseteq \cdots$ be locally compact Hausdorff spaces, each a subspace of the next. Give $X = \bigcup_n X_n$ and $Y = \bigcup_n Y_n$ the final topology.

1. If each $X_n$ is closed in $X_{n+1}$, then each $X_n$ is a closed subspace of $X$.
2. The product topology on $X \times Y$ is the final topology of the subspaces $X_n \times Y_n$.

A constant sequence $Y_n = Y$ is allowed.
:::

::: proof
*Part 1.* Let $C$ be closed in $X_n$. For $m \geq n$ the set $C$ is closed in $X_m$, since $X_n$ is closed in $X_m$. For $m < n$ the set $C \cap X_m$ is closed in the subspace $X_m$ of $X_n$. So $C$ is closed in $X$. The inclusion of $X_n$ in $X$ is continuous, so $X_n$ has the subspace topology. It is closed, by the same argument for $C = X_n$.

*Part 2.* The inclusions $X_n \times Y_n \to X \times Y$ are continuous, so each open set of the product meets each $X_n \times Y_n$ in an open set. For the converse, let $W \subseteq X \times Y$ meet each $X_n \times Y_n$ in an open set $W_n$, and let $(x, y) \in W \cap (X_m \times Y_m)$. In a locally compact Hausdorff space $Z$, each compact set $K$ in an open set $O$ has a compact set $K'$ with $K \subseteq \operatorname{int} K' \subseteq K' \subseteq O$. Indeed, $K$ and $Z^* \setminus O$ are disjoint closed sets in the compact Hausdorff space $Z^*$ of @thm:tcpt-one-point. By @thm:sax-compact-normal they have disjoint open neighbourhoods $V$ and $V'$, and the closure $K'$ of $V$ in $Z^*$ is compact and lies in $Z^* \setminus V' \subseteq O$. So there are compact sets $K_m \subseteq X_m$ and $L_m \subseteq Y_m$ that are neighbourhoods of $x$ and $y$, with $K_m \times L_m \subseteq W_m$. Let $n > m$, and suppose that $K_{n-1} \times L_{n-1} \subseteq W_{n-1}$ is constructed. Since $W_{n-1} \subseteq W_n$, the compact set $K_{n-1} \times L_{n-1}$ lies in the open set $W_n$ of $X_n \times Y_n$. Each point of it has a product of open sets about it inside $W_n$. For a fixed $a \in K_{n-1}$, finitely many of these products cover $\{ a \} \times L_{n-1}$. The intersection $A_a$ of their first factors and the union $B_a$ of their second factors satisfy $\{ a \} \times L_{n-1} \subseteq A_a \times B_a \subseteq W_n$. Finitely many sets $A_a$ cover $K_{n-1}$. Their union $A$ and the intersection $B$ of the corresponding sets $B_a$ are open, with $K_{n-1} \subseteq A$, $L_{n-1} \subseteq B$ and $A \times B \subseteq W_n$. Take compact sets $K_n$ and $L_n$ with $K_{n-1} \subseteq \operatorname{int}_{X_n} K_n \subseteq K_n \subseteq A$ and the same for $L_n$. Let $A_\infty$ be the union of the sets $\operatorname{int}_{X_n} K_n$, and $B_\infty$ the union of the sets $\operatorname{int}_{Y_n} L_n$. For $j < n$ we have $\operatorname{int}_{X_j} K_j \subseteq K_j \subseteq \operatorname{int}_{X_n} K_n$. So $A_\infty \cap X_n$ is the union of the open sets $X_n \cap \operatorname{int}_{X_j} K_j$ of $X_n$ for $j \geq n$, and $A_\infty$ is open in $X$. In the same way $B_\infty$ is open in $Y$. The sets $K_n \times L_n$ increase with $n$, so $A_\infty \times B_\infty \subseteq \bigcup_n K_n \times L_n \subseteq W$, and $(x, y) \in A_\infty \times B_\infty$. So $W$ is open.
:::

::: proposition prop:clsp-tautological (The tautological bundles) {lean="none: Mathlib has Bundle.Trivialization, but no Grassmannian with its tautological bundle"}

1. $\operatorname{Gr}_k(\mathbb{F}^N)$ is compact and Hausdorff. The map $q(x) \mapsto P(x)$ is a homeomorphism onto a closed set of matrices.
2. $\gamma_k(\mathbb{F}^N)$ is a vector bundle of rank $k$ over $\operatorname{Gr}_k(\mathbb{F}^N)$.
3. Each $\operatorname{Gr}_k(\mathbb{F}^N)$ is a closed subspace of $\operatorname{Gr}_k(\mathbb{F}^\infty)$. The total space of $\gamma_k$ is a closed subspace of $\operatorname{Gr}_k(\mathbb{F}^\infty) \times \mathbb{F}^\infty$, and $\gamma_k$ is a vector bundle of rank $k$ over $\operatorname{Gr}_k(\mathbb{F}^\infty)$.
:::

::: proof
*Part 1.* The space $\operatorname{Gr}_k(\mathbb{F}^N)$ is the image of the compact space $V_k(\mathbb{F}^N)$, so it is compact. The matrix $P(x)$ depends only on the plane $q(x)$, and the plane is the image of $P(x)$. So $q(x) \mapsto P(x)$ is well defined and injective, and it is continuous by @thm:spq-quotient-universal. Two different planes have different projections, and the preimages of disjoint neighbourhoods of these matrices are disjoint open sets. So $\operatorname{Gr}_k(\mathbb{F}^N)$ is Hausdorff, and @thm:tcpt-homeomorphism gives the rest. From now on we identify a plane $Q$ with its projection, a matrix that depends continuously on $Q$.

*Part 2.* Fix a plane $Q_0$, with the projection $\pi_0$. For a plane $Q$ let
$$ L_Q = Q \pi_0 + (I - Q)(I - \pi_0) . $$
This matrix depends continuously on $Q$, and $L_{Q_0} = I$. Let $U = \{ Q : \det L_Q \neq 0 \}$, an open set that contains $Q_0$. The matrix $L_Q$ maps $Q_0$ into $Q$ and $Q_0^\perp$ into $Q^\perp$. For $Q \in U$ it is injective, so it maps $Q_0$ onto $Q$, as the dimensions agree. The map $h(Q, w) = (Q, L_Q w)$ from $U \times Q_0$ to the part of $\gamma_k(\mathbb{F}^N)$ over $U$ is continuous and bijective, and linear on each fibre. Its inverse $(Q, v) \mapsto (Q, L_Q^{-1} v)$ is continuous, since the inverse of a matrix depends continuously on it. A basis of $Q_0$ turns $h$ into a local trivialization.

*Part 3.* The inclusion $\operatorname{Gr}_k(\mathbb{F}^N) \to \operatorname{Gr}_k(\mathbb{F}^{N+1})$ is continuous and injective. Its domain is compact and its target is Hausdorff, so it is a homeomorphism onto a closed set. Part 1 of @lem:clsp-union-products gives the first claim. The set $\gamma_k$ meets $\operatorname{Gr}_k(\mathbb{F}^N) \times \mathbb{F}^N$ in $\gamma_k(\mathbb{F}^N)$, which is the closed set where $Q v = v$. By part 2 of the lemma, $\gamma_k$ is closed in the product. A set $C \subseteq \gamma_k$ that meets each $\gamma_k(\mathbb{F}^N)$ in a closed set is then closed in the product, so the final topology of $\gamma_k$ is the subspace topology.

For local triviality, fix $Q_0 \in \operatorname{Gr}_k(\mathbb{F}^{N_0})$. For $N \geq N_0$ let $U_N$ be the set $U$ of part 2 in $\operatorname{Gr}_k(\mathbb{F}^N)$. If $Q \subseteq \mathbb{F}^N$, the matrix $L_Q$ in $\mathbb{F}^{N+1}$ is $L_Q$ in $\mathbb{F}^N$ with an extra $1$ on the diagonal. So $U_N = U_{N+1} \cap \operatorname{Gr}_k(\mathbb{F}^N)$, and the union $U$ of the $U_N$ is open. A set $W \subseteq U$ that meets each $U_N$ in an open set of $U_N$ is open in $\operatorname{Gr}_k(\mathbb{F}^\infty)$, so $U$ has the final topology of the $U_N$. Each $U_N$ is open in a compact Hausdorff space, so it is locally compact and Hausdorff. By part 2 of @lem:clsp-union-products, $U \times Q_0$ has the final topology of the sets $U_N \times Q_0$. The maps $h$ of part 2 for all $N$ form one map $h \colon U \times Q_0 \to \gamma_k$, which is continuous on each $U_N \times Q_0$, so it is continuous. The part of $\gamma_k$ over $U$ is open, so in the same way it has the final topology of its parts over the sets $U_N$. The inverse of $h$ is continuous on each of these parts, so it is continuous too.
:::

## Schubert cells

For a plane $P \in \operatorname{Gr}_k(\mathbb{F}^N)$ the dimension of $P \cap \mathbb{F}^j$ goes from $0$ at $j = 0$ to $k$ at $j = N$. It grows by at most $1$ at each step, since $P \cap \mathbb{F}^{j-1}$ is the kernel of the $j$-th coordinate on $P \cap \mathbb{F}^j$.

::: definition def:clsp-schubert-symbol (Schubert symbol) {lean="none: Mathlib has Nat.Partition, but no Schubert symbols"}
The **Schubert symbol** of a plane $P \in \operatorname{Gr}_k(\mathbb{F}^N)$ is the list $\sigma = (\sigma_1, \dots, \sigma_k)$ with
$$ \sigma_i = \min \{ j : \dim (P \cap \mathbb{F}^j) \geq i \} , \qquad 1 \leq \sigma_1 < \sigma_2 < \cdots < \sigma_k \leq N . $$
For each such list $\sigma$, the *Schubert cell* $e(\sigma)$ is the set of the planes with the symbol $\sigma$, and $n(\sigma) = d \sum_i (\sigma_i - i)$. We write $\tau \leq \sigma$ if $\tau_i \leq \sigma_i$ for all $i$.
:::

The symbol does not depend on $N$: a plane in $\mathbb{F}^N$ has the same symbol in $\mathbb{F}^{N+1}$. Each plane has exactly one symbol, so the cells $e(\sigma)$ are disjoint and cover the Grassmannian.

::: lemma lem:clsp-rotation (Rotation from one unit vector to another) {lean="none: Mathlib has Matrix.unitaryGroup, but not this map"}
Let $u, v \in \mathbb{F}^N$ be unit vectors with $\langle u, v \rangle$ real and $\langle u, v \rangle \neq -1$. Define
$$ R(u, v) x = x - \frac{\langle x, u + v \rangle}{1 + \langle u, v \rangle} (u + v) + 2 \langle x, u \rangle v . $$
Then $R(u, v)$ is linear, it keeps the product, it maps $u$ to $v$, and it fixes each vector orthogonal to $u$ and $v$. It depends continuously on $(u, v)$, and $R(u, u) = I$.
:::

::: proof
Let $c = \langle u, v \rangle$. The map is linear in $x$, and continuous in $(u, v, x)$ where $1 + c \neq 0$. A vector $x$ orthogonal to $u$ and $v$ is fixed. Since $\langle u, u + v \rangle = 1 + c$, we get $R u = u - (u + v) + 2 v = v$. If $u = v$, then $R x = x - \langle x, u \rangle 2u + 2 \langle x, u \rangle u = x$. The vectors $u$ and $v$ are dependent only if $v = \lambda u$, and then $c = \bar{\lambda}$ is real, so $\lambda = \pm 1$, and $\lambda = 1$ since $c \neq -1$. So let $u$ and $v$ be independent. We have $\langle v, u + v \rangle = 1 + c$, so $R v = 2 c v - u$. Then $\langle R u, R u \rangle = 1$, $\langle R u, R v \rangle = 2c - c = c$ and $\langle R v, R v \rangle = 4 c^2 - 4 c^2 + 1 = 1$, with $c$ real. So $R$ keeps the product on $\operatorname{span}(u, v)$. It maps this span into itself and fixes its orthogonal complement, so it keeps the product on $\mathbb{F}^N$.
:::

So $R(u, v)$ is orthogonal or unitary, and its inverse is its adjoint. Now let $H_m$ be the closed hemisphere of the unit vectors $x \in \mathbb{F}^m$ with $x_m$ real and $x_m \geq 0$. The map $x \mapsto (x_1, \dots, x_{m-1})$ is a homeomorphism from $H_m$ onto the closed unit ball of $\mathbb{F}^{m-1} = \mathbb{R}^{d(m-1)}$, with the inverse $y \mapsto (y, \sqrt{1 - |y|^2})$. The interior of the ball corresponds to the points with $x_m > 0$. For a symbol $\sigma$ let
$$ E(\sigma) = \{ x \in V_k(\mathbb{F}^N) : x_i \in H_{\sigma_i} \text{ for } i = 1, \dots, k \} , $$
the *echelon frames*, and let $E^\circ(\sigma)$ be its subset where each coordinate $(x_i)_{\sigma_i}$ is positive.

::: theorem thm:clsp-schubert (Schubert cells) {lean="none: Mathlib has Topology.CWComplex, but no Grassmannian and no Schubert cells"}

1. For each symbol $\sigma$ there is a homeomorphism from the closed ball $D^{n(\sigma)}$ onto $E(\sigma)$ that maps the open ball onto $E^\circ(\sigma)$. The map $q$ sends $E^\circ(\sigma)$ bijectively onto $e(\sigma)$, and it sends $E(\sigma) \setminus E^\circ(\sigma)$ into the union of the cells $e(\tau)$ with $\tau \leq \sigma$ and $\tau \neq \sigma$.
2. With these characteristic maps, $\operatorname{Gr}_k(\mathbb{F}^N)$ is a finite CW complex with the cells $e(\sigma)$, of dimensions $n(\sigma)$. Its dimension is $d k (N - k)$. It is a subcomplex of $\operatorname{Gr}_k(\mathbb{F}^{N+1})$.
3. $\operatorname{Gr}_k(\mathbb{F}^\infty)$ is a CW complex with the cells $e(\sigma)$ for all symbols, and its topology is the final topology of the stages. Each compact subset lies in some $\operatorname{Gr}_k(\mathbb{F}^N)$. It is paracompact and Hausdorff.
:::

::: proof
*Plan.* Part 1 goes by induction on $k$: the rotation $R$ moves $x_1$ to $e_{\sigma_1}$, and the rest of the frame becomes an echelon frame in $\mathbb{F}^{N-1}$. Part 2 attaches the cells one dimension at a time with @lem:cw-recognize. Part 3 compares the skeletons with the stages.

*A product of balls.* Let $a, b \geq 0$. For $p = (y, z) \in \mathbb{R}^a \times \mathbb{R}^b$ let $\mu(p) = \max(|y|, |z|)$, so $|p| / \sqrt{2} \leq \mu(p) \leq |p|$. The map $h(p) = (\mu(p) / |p|) p$, with $h(0) = 0$, is a bijection from $D^a \times D^b$ onto $D^{a + b}$, with the inverse $p \mapsto (|p| / \mu(p)) p$. Both maps are continuous away from $0$, and at $0$ since $|h(p)| \leq |p|$ and $|h^{-1}(p)| \leq \sqrt{2} |p|$. The set $\{ \mu < 1 \}$, the product of the open balls, goes onto the open ball.

*Part 1, the ball.* For $k = 1$ we have $E(\sigma) = H_{\sigma_1}$, and $n(\sigma) = d (\sigma_1 - 1)$. Let $k \geq 2$, let $s = \sigma_1$, and let $\sigma' = (\sigma_2 - 1, \dots, \sigma_k - 1)$, a symbol for $(k-1)$-planes in $\mathbb{F}^{N-1}$. For $x \in E(\sigma)$ the number $\langle x_1, e_s \rangle = (x_1)_s$ is real and not negative, so $\rho = R(x_1, e_s)$ is defined. The vectors $x_1$ and $e_s$ lie in $\mathbb{F}^s$. So $\rho$ maps $\mathbb{F}^j$ into itself for $j \geq s$, and it does not change the coordinates after the $s$-th. For $i \geq 2$ let $y_i = \rho x_i$. These vectors are orthonormal and orthogonal to $\rho x_1 = e_s$, so their $s$-th coordinate is $0$. Also $y_i \in \mathbb{F}^{\sigma_i}$, and $(y_i)_{\sigma_i} = (x_i)_{\sigma_i}$, since $\sigma_i > s$. Delete the $s$-th coordinate of $y_i$, and call the result $z_i \in \mathbb{F}^{N-1}$. Then $z = (z_2, \dots, z_k) \in E(\sigma')$, with $(z_i)_{\sigma_i - 1} = (x_i)_{\sigma_i}$. The map $\Theta(x) = (x_1, z)$ from $E(\sigma)$ to $H_s \times E(\sigma')$ is continuous. Its inverse puts a $0$ back at the place $s$ in each $z_i$ and applies $R(x_1, e_s)^{-1}$, which is continuous in $x_1$. The same facts on $R$ show that the result lies in $E(\sigma)$. So $\Theta$ is a homeomorphism, and it maps $E^\circ(\sigma)$ onto the product of the interior of $H_s$ and $E^\circ(\sigma')$. Since $n(\sigma) = d (s - 1) + n(\sigma')$, induction on $k$ and the product of balls give the homeomorphism.

*Part 1, the cell.* Let $x \in E^\circ(\sigma)$ and $P = q(x)$. A vector $w = \sum_j a_j x_j$ with $a_j \neq 0$ for the largest $j$ has $w_{\sigma_j} = a_j (x_j)_{\sigma_j} \neq 0$, since $x_l \in \mathbb{F}^{\sigma_l}$ and $\sigma_l < \sigma_j$ for $l < j$. So $P \cap \mathbb{F}^{\sigma_i - 1}$ lies in $\operatorname{span}(x_1, \dots, x_{i-1})$, while $P \cap \mathbb{F}^{\sigma_i}$ contains $x_1, \dots, x_i$. So $P$ has the symbol $\sigma$. Conversely let $P \in e(\sigma)$. Then $P \cap \mathbb{F}^{\sigma_i - 1}$ has dimension $i - 1$ in $P \cap \mathbb{F}^{\sigma_i}$ of dimension $i$. The unit vectors of $P \cap \mathbb{F}^{\sigma_i}$ orthogonal to $P \cap \mathbb{F}^{\sigma_i - 1}$ are the multiples $\lambda x_i$ of one of them with $|\lambda| = 1$. Their $\sigma_i$-th coordinate is not $0$, since otherwise they would lie in $P \cap \mathbb{F}^{\sigma_i - 1}$. So exactly one of them, $x_i$, has it positive. For $j < i$ the vector $x_j$ lies in $P \cap \mathbb{F}^{\sigma_i - 1}$, so $x_1, \dots, x_k$ are orthonormal. They form a frame in $E^\circ(\sigma)$ with $q(x) = P$. Each frame in $E^\circ(\sigma)$ over $P$ is of this kind, since $x_1, \dots, x_{i-1}$ span $P \cap \mathbb{F}^{\sigma_i - 1}$ by the first argument. So $q$ is a bijection from $E^\circ(\sigma)$ onto $e(\sigma)$.

*Part 1, the boundary.* Let $x \in E(\sigma)$ with $(x_i)_{\sigma_i} = 0$ for some $i$, and let $\tau$ be the symbol of $q(x)$. For each $j$ the vectors $x_1, \dots, x_j$ lie in $\mathbb{F}^{\sigma_j}$, so $\tau_j \leq \sigma_j$. For $j = i$ they lie in $\mathbb{F}^{\sigma_i - 1}$, so $\tau_i < \sigma_i$.

*Part 2.* Let $Z^n$ be the union of the cells $e(\sigma)$ with $n(\sigma) \leq n$. By part 1 it is the union of the finitely many compact sets $q(E(\sigma))$ with $n(\sigma) \leq n$, so it is closed. Let $\Phi_\sigma \colon D^{n(\sigma)} \to Z^n$ be $q$ after the homeomorphism of part 1. Define $g$ on $Z^{n-1} \sqcup \bigsqcup_{n(\sigma) = n} D^n$ by the inclusion and the maps $\Phi_\sigma$. It is continuous and onto $Z^n$. It is injective on the open balls, with images that are disjoint from each other and from $Z^{n-1}$. It maps the boundary spheres into $Z^{n-1}$. So $g(x) = g(y)$ holds exactly when $x$ and $y$ are glued by the attaching maps $\Phi_\sigma$ on $S^{n-1}$. By @lem:cw-recognize, $Z^n$ comes from $Z^{n-1}$ by attaching the $n$-cells. In particular $q$ maps $E^\circ(\sigma)$ homeomorphically onto $e(\sigma)$, by @lem:cw-attach. The largest symbol is $(N - k + 1, \dots, N)$, with $n(\sigma) = d k (N - k)$. A symbol for $\mathbb{F}^N$ is a symbol for $\mathbb{F}^{N+1}$, with the same set $E(\sigma)$, so $\operatorname{Gr}_k(\mathbb{F}^N)$ is a subcomplex.

*Part 3.* A cell $e(\sigma)$ of dimension at most $n$ has $\sigma_k - k \leq \sum_i (\sigma_i - i) \leq n$, so it lies in $\operatorname{Gr}_k(\mathbb{F}^{k+n})$. So the $n$-skeleton of the union is the $n$-skeleton of the finite complex $\operatorname{Gr}_k(\mathbb{F}^{k+n})$, a closed subspace of the union by @prop:clsp-tautological. Conversely $\operatorname{Gr}_k(\mathbb{F}^N)$ lies in the skeleton of dimension $m = d k (N - k)$, as a closed set. So a set meets each skeleton in a closed set exactly when it meets each stage in a closed set. This gives conditions 1 to 3 of @def:cw-complex. By @thm:cw-compact-finite a compact set meets finitely many cells, so it lies in $\operatorname{Gr}_k(\mathbb{F}^N)$ for $N$ the largest $\sigma_k$ of these cells. The last claim is @prop:clsp-cw-paracompact.
:::

Row reduction of the echelon frame gives a direct description of the open cell. Each plane $P \in e(\sigma)$ has exactly one basis $w_1, \dots, w_k$ with $w_i \in \mathbb{F}^{\sigma_i}$, $(w_i)_{\sigma_i} = 1$ and $(w_i)_{\sigma_j} = 0$ for $j \neq i$. The free coordinates of the rows $w_i$ are the entries $(w_i)_l$ with $l < \sigma_i$ and $l \neq \sigma_j$ for all $j$, and there are $\sum_i (\sigma_i - i)$ of them. This is the reduced echelon form of a matrix of rank $k$, and the Go package `examples/G11/schubert` computes it.

::: example ex:clsp-gr24 (The cells of the planes in four-space)
For $\operatorname{Gr}_2(\mathbb{R}^4)$ there are $\binom{4}{2} = 6$ symbols. In the order of this chapter they are
$$ (1, 2), \ (1, 3), \ (2, 3), \ (1, 4), \ (2, 4), \ (3, 4) , $$
with the dimensions $0, 1, 2, 2, 3, 4$. @fig:clsp-cells shows them. The cell $(1, 2)$ is the point $\mathbb{R}^2$, and $(3, 4)$ is the open cell of the planes $P$ with $P \cap \mathbb{R}^2 = 0$. A plane in the cell $(2, 4)$ meets $\mathbb{R}^1$ in $0$, meets $\mathbb{R}^2$ in a line, and meets $\mathbb{R}^3$ in this line only. Its reduced echelon basis is the pair of rows of
$$ \begin{pmatrix} s & 1 & 0 & 0 \\ t & 0 & w & 1 \end{pmatrix} , \qquad (s, t, w) \in \mathbb{R}^3 , $$
so the points of the cell correspond to the points of $\mathbb{R}^3$. Gram and Schmidt turn the two rows into the echelon frame of the cell. The boundary of $E(2, 4)$ goes into the cells of the symbols below $(2, 4)$, which are $(1, 2)$, $(1, 3)$, $(2, 3)$ and $(1, 4)$.
:::

::: figure fig:clsp-cells {fig=g11-clsp-cells width=0.97}
The six Schubert cells of $\operatorname{Gr}_2(\mathbb{R}^4)$, in the order $(1, 2)$, $(1, 3)$, $(2, 3)$, $(1, 4)$, $(2, 4)$, $(3, 4)$ from left to right. Each cell shows the pattern of its reduced echelon matrix, with $1$ at the places $\sigma_i$ and a star at each free entry, and its dimension below. A line joins $\tau$ to $\sigma$ when $\tau \leq \sigma$ and the dimensions differ by $1$, so the boundary of each cell lies in the cells below it.
:::

::: corollary cor:clsp-cell-count (Counting the cells) {lean="none: Mathlib has Nat.Partition, but no Schubert cells"}
Let $r \geq 0$. The number of cells of dimension $d r$ in $\operatorname{Gr}_k(\mathbb{F}^N)$ is the number of partitions of $r$ into at most $k$ parts, each part at most $N - k$. In $\operatorname{Gr}_k(\mathbb{F}^\infty)$ it is the number of partitions of $r$ into at most $k$ parts. There are no cells in the other dimensions, and $\operatorname{Gr}_k(\mathbb{F}^N)$ has $\binom{N}{k}$ cells in all.
:::

::: proof
To the symbol $\sigma$ assign the list $\lambda = (\sigma_k - k, \sigma_{k-1} - (k-1), \dots, \sigma_1 - 1)$. Since $\sigma_{i+1} \geq \sigma_i + 1$, the list does not increase. Its entries lie between $0$ and $N - k$, and their sum is $r = n(\sigma) / d$. The nonzero entries form a partition of $r$ into at most $k$ parts, each at most $N - k$. Conversely such a partition, filled up with zeros to $k$ entries, gives back $\sigma_i = \lambda_{k+1-i} + i$. A symbol is a subset of $\{ 1, \dots, N \}$ with $k$ elements, so there are $\binom{N}{k}$ of them. In the union, $N$ has no bound.
:::

For $\operatorname{Gr}_2(\mathbb{R}^4)$, in the order of the symbols, the partitions are $\emptyset$, $1$, $1 + 1$, $2$, $2 + 1$ and $2 + 2$. Their parts are the numbers of stars in the rows of the matrices of @fig:clsp-cells. For $k = 1$ there is one cell in each dimension $d r$, as in @prop:cw-projective.

## Oriented planes

The *oriented Grassmannian* $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ is the set of the planes in $\operatorname{Gr}_k(\mathbb{R}^N)$ with an orientation. It has the quotient topology of the map $\tilde{q}$ that sends a frame to its span with the orientation of the frame. Let $\rho$ forget the orientation, and for a frame $x$ let $x'$ be the frame $(-x_1, x_2, \dots, x_k)$, with the other orientation.

The space $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ is compact, and $\rho$ is a double cover. Indeed, let $s$ be a continuous map from an open set $U \subseteq \operatorname{Gr}_k(\mathbb{R}^N)$ to the frames with $q s = \mathrm{id}$. A local trivialization of $\gamma_k$ and Gram and Schmidt give such maps near each point. The map $U \times \{ \pm 1 \} \to \rho^{-1}(U)$ that sends $(Q, 1)$ to $\tilde{q} s(Q)$ and $(Q, -1)$ to $\tilde{q} s(Q)'$ is continuous and bijective. Its inverse sends $\tilde{q}(x)$ to $q(x)$ and the sign of $\det ( \langle x_i, s_j(q(x)) \rangle )$. It is continuous, since its composition with $\tilde{q}$ is continuous on the open set $\tilde{q}^{-1} \rho^{-1}(U)$. Two points with different images under $\rho$ have disjoint neighbourhoods from $\operatorname{Gr}_k(\mathbb{R}^N)$, and the two points over one plane lie on different sheets. So the space is Hausdorff.

The maps $\tilde{q}$ and $x \mapsto \tilde{q}(x')$ on $E(\sigma)$ give two cells over each Schubert cell. Their open cells are disjoint, together they form $\rho^{-1}(e(\sigma))$, and their boundaries go into $\rho^{-1}$ of the smaller cells. So the proof of @thm:clsp-schubert makes $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ a finite CW complex with $2 \binom{N}{k}$ cells, and the union $\widetilde{\operatorname{Gr}}_k$ over all $N$ a CW complex. The bundle $\tilde{\gamma}_k = \rho^* \gamma_k$ has the fibre $P$ over an oriented plane $P$, with its orientation. The frame $s$ over one sheet and the frame $s'$ over the other give local trivializations that preserve the orientations. So $\tilde{\gamma}_k$ is an oriented bundle. For $k = 1$ the space $\widetilde{\operatorname{Gr}}_1(\mathbb{R}^N)$ is the sphere $S^{N-1}$, the double cover of $\mathbb{R}P^{N-1}$.

::: check chk:clsp-grassmannians

1. Find the Schubert symbol of the plane in $\mathbb{R}^4$ spanned by $(1, 1, 0, 0)$ and $(0, 0, 1, 1)$, and its reduced echelon basis.
2. Why does the proof of @thm:clsp-schubert need $\langle x_1, e_s \rangle \neq -1$, and why does it hold on $E(\sigma)$?
3. How many cells of dimension $4$ does $\operatorname{Gr}_2(\mathbb{C}^\infty)$ have, and which symbols give them?
:::
