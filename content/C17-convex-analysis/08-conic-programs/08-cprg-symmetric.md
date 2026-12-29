---
title: Symmetric cones
---

Take two interior points $(a, b)$ and $(c, d)$ of $\mathbb{R}^2_+$, so $a, b, c, d > 0$. The diagonal map $g = \operatorname{diag}(c/a, d/b)$ sends $(a, b)$ to $(c, d)$, and it maps $\mathbb{R}^2_+$ onto itself. So from inside the cone, all interior points look the same. The same holds for $\mathbb{S}^n_+$: for $X \succ 0$, the map $Y \mapsto X^{1/2} Y X^{1/2}$ sends $I$ to $X$ and maps $\mathbb{S}^n_+$ onto itself. The three cones $\mathbb{R}^n_+$, $\mathbb{L}^{n+1}$ and $\mathbb{S}^n_+$ of the interior point methods of C4 have this property, and all three are self-dual. This section shows the reason: each is the cone of the squares of an algebra.

## Homogeneous and symmetric cones

::: definition def:cprg-symmetric-cone (Symmetric cone) {lean="none: Mathlib has no homogeneous cones"}
Let $K \subseteq E$ be a proper cone. Its automorphism group $\operatorname{Aut}(K)$ is the set of linear bijections $g \colon E \to E$ with $g K = K$. The cone $K$ is *homogeneous* when for all $x, y \in \operatorname{int} K$ some $g \in \operatorname{Aut}(K)$ has $g x = y$. It is a **symmetric cone** when it is homogeneous and self-dual, $K^* = K$.
:::

A $g \in \operatorname{Aut}(K)$ is a homeomorphism, so it maps $\operatorname{int} K$ onto $\operatorname{int} K$. Homogeneity does not use the inner product, but self-duality does.

Not every proper cone is homogeneous. A ray $R \subseteq K$ is *extreme* when $v, w \in K$ and $v + w \in R$ imply $v, w \in R$. An automorphism maps extreme rays to extreme rays, and @exr:cprg-polyhedral-symmetric uses this to show that a polyhedral proper cone is homogeneous only if it has exactly $n$ extreme rays in $\mathbb{R}^n$. So the cone over a square, $\{ (u, t) \in \mathbb{R}^2 \times \mathbb{R} : \lvert u_1 \rvert \le t, \ \lvert u_2 \rvert \le t \}$, with its four extreme rays, is not homogeneous, and no inner product makes it symmetric.

## Euclidean Jordan algebras

::: definition def:cprg-jordan-algebra (Euclidean Jordan algebra) {lean="none: Mathlib has commutative Jordan rings (IsCommJordan), but no inner product on them and no spectral theorem"}
A **Euclidean Jordan algebra** is a real vector space $J \ne \{0\}$ of finite dimension, with an inner product and a bilinear product $x \circ y$ with a unit $e$ ($e \circ x = x$), such that for all $x, y, z \in J$:

1. $x \circ y = y \circ x$;
2. $x^2 \circ (x \circ y) = x \circ (x^2 \circ y)$, where $x^2 = x \circ x$;
3. $\langle x \circ y, z \rangle = \langle y, x \circ z \rangle$.

Its *cone of squares* is $K = \{ x^2 : x \in J \}$.
:::

Write $L(x)$ for the linear map $y \mapsto x \circ y$. Rule 3 says that $L(x)$ is self-adjoint, and rule 2 says that $L(x)$ and $L(x^2)$ commute. Powers are $x^0 = e$ and $x^{k+1} = x \circ x^k$, so $x^k = L(x)^k e$. For a real polynomial $p$ put $p(x) = p(L(x)) e$. The product need not be associative; see the third example below.

- $J = \mathbb{R}^n$ with $(x \circ y)_i = x_i y_i$, the unit $(1, \dots, 1)$ and the usual inner product. All three rules hold entry by entry, and $K = \mathbb{R}^n_+$.
- $J = \mathbb{R}^n \times \mathbb{R}$ with $(u, s) \circ (v, t) = (t u + s v, \langle u, v \rangle + s t)$, the unit $(0, 1)$ and the usual inner product. Both sides of rule 3 equal $t \langle u, w \rangle + s \langle v, w \rangle + r \langle u, v \rangle + s t r$ for $z = (w, r)$. For rule 2, $x = (u, s)$ has $x^2 = (2 s u, \lVert u \rVert^2 + s^2) = 2 s x - (s^2 - \lVert u \rVert^2) e$. So $L(x^2) = 2 s L(x) - (s^2 - \lVert u \rVert^2) I$ commutes with $L(x)$. This algebra is the *spin factor*.
- $J = \mathbb{S}^n$ with $X \circ Y = \frac12 (X Y + Y X)$, the unit $I$ and the trace product. Here $X^2$ is the matrix square. Rule 3 follows from $\operatorname{tr}(X Y Z) = \operatorname{tr}(Y Z X)$. For rule 2, write $L(X) = \frac12 (\ell_X + r_X)$ with $\ell_X Y = X Y$ and $r_X Y = Y X$. These two maps commute, and $L(X^2) = \frac12 (\ell_X^2 + r_X^2)$, so $L(X)$ and $L(X^2)$ commute. The cone of squares is $\mathbb{S}^n_+$ by @thm:spec-square-root. With $S = E_{12} + E_{21}$ we get $(E_{11} \circ E_{11}) \circ S = \frac12 S$ but $E_{11} \circ (E_{11} \circ S) = \frac14 S$.

::: lemma lem:cprg-powers (Powers) {lean="none: Mathlib has no Euclidean Jordan algebras"}
Let $J$ be a Euclidean Jordan algebra and $x \in J$. Then the maps $L(x^k)$, $k \ge 0$, commute with each other, $x^p \circ x^q = x^{p+q}$ for all $p, q \ge 0$, and $p(x) \circ q(x) = (p q)(x)$ for all real polynomials $p, q$.
:::

::: proof
Rule 2 for $x + \tau z$ is an identity of polynomials in $\tau$, so the coefficients of $\tau$ agree. Since $(x + \tau z)^2 = x^2 + 2 \tau \, x \circ z + \tau^2 z^2$, this gives for all $z, w$:
$$ x^2 \circ (z \circ w) + 2 (x \circ z) \circ (x \circ w) = z \circ (x^2 \circ w) + 2 x \circ ((x \circ z) \circ w) . $$
Read each term as a linear map of $z$, with $w$ fixed. Then
$$ L(x^2 \circ w) = L(x^2) L(w) + 2 \bigl( L(x \circ w) - L(x) L(w) \bigr) L(x) . $$ {#eq:cprg-linearized}
Let $\mathcal A$ be the set of polynomials in the two commuting maps $L(x)$ and $L(x^2)$. All elements of $\mathcal A$ commute. We show $L(x^k) \in \mathcal A$ by induction on $k$. This holds for $k = 0, 1, 2$. Let it hold up to $n \ge 2$. Since $L(x^2)$ commutes with $L(x)$,
$$ x^2 \circ x^{n-1} = L(x^2) L(x)^{n-1} e = L(x)^{n-1} L(x^2) e = L(x)^{n-1} x^2 = x^{n+1} . $$
So @eq:cprg-linearized with $w = x^{n-1}$ gives $L(x^{n+1}) = L(x^2) L(x^{n-1}) + 2 (L(x^n) - L(x) L(x^{n-1})) L(x)$, which lies in $\mathcal A$.

So $L(x^p)$ commutes with $L(x)$, and $x^p \circ x^q = L(x^p) L(x)^q e = L(x)^q L(x^p) e = L(x)^q x^p = x^{p+q}$. In the same way $L(p(x)) = \sum_k a_k L(x^k)$ commutes with $L(x)$ when $p = \sum_k a_k t^k$, so $p(x) \circ q(x) = q(L(x)) p(L(x)) e = (p q)(x)$.
:::

## The spectral theorem

A nonzero $c \in J$ with $c^2 = c$ is an *idempotent*. Idempotents $c_1, \dots, c_k$ are *orthogonal* when $c_i \circ c_j = 0$ for $i \ne j$, and they form a *complete system* when also $c_1 + \dots + c_k = e$. Orthogonal idempotents are orthogonal vectors, since rule 3 gives $\langle c_i, c_j \rangle = \langle c_i \circ c_i, c_j \rangle = \langle c_i, c_i \circ c_j \rangle = 0$. So they are linearly independent, and $k \le \dim J$.

::: theorem thm:cprg-jordan-spectral (Spectral theorem for Euclidean Jordan algebras) {lean="none: Mathlib has no Euclidean Jordan algebras"}
Let $J$ be a Euclidean Jordan algebra and $x \in J$. There are unique real numbers $\lambda_1 < \dots < \lambda_k$ and a unique complete system of orthogonal idempotents $c_1, \dots, c_k$ with
$$ x = \lambda_1 c_1 + \dots + \lambda_k c_k . $$ {#eq:cprg-jordan-spectral}
The $\lambda_j$ are the roots of the monic polynomial $\mu_x$ of least degree with $\mu_x(x) = 0$. We call them the eigenvalues of $x$.
:::

::: proof
By rule 3 the map $L(x)$ is self-adjoint. In an orthonormal basis of $J$ its matrix is symmetric, so by @thm:spectral-real it is $Q \Lambda Q^{\mathsf T}$ with real $\Lambda$. Let $m$ be the product of the factors $t - \alpha$ over the distinct eigenvalues $\alpha$ of $L(x)$. Then $m(L(x)) = 0$, so $m(x) = 0$.

The polynomials $p$ with $p(x) = 0$ form an ideal, since $(q p)(x) = q(L(x)) p(L(x)) e$. So $\mu_x$ divides $m$, and $\mu_x$ has distinct real roots $\lambda_1 < \dots < \lambda_k$. Here $k \ge 1$, since the polynomial $1$ gives $e \ne 0$. Let $\ell_j(t) = \prod_{i \ne j} (t - \lambda_i)/(\lambda_j - \lambda_i)$ be the Lagrange polynomials, and put $c_j = \ell_j(x)$.

- $\ell_i \ell_j - \delta_{ij} \ell_j$ vanishes at all $\lambda_l$, so $\mu_x$ divides it. By @lem:cprg-powers, $c_i \circ c_j = (\ell_i \ell_j)(x) = \delta_{ij} c_j$.
- $\sum_j \ell_j = 1$ and $\sum_j \lambda_j \ell_j = t$, since both sides have degree less than $k$ and agree at the $k$ points $\lambda_l$. So $\sum_j c_j = e$ and $\sum_j \lambda_j c_j = x$.
- $c_j \ne 0$, since $\ell_j \ne 0$ has degree $k - 1 < \deg \mu_x$.

For uniqueness, let $x = \sum_{j=1}^l \nu_j d_j$ with distinct $\nu_j$ and a complete system $d_1, \dots, d_l$. By induction $x^n = \sum_j \nu_j^n d_j$, so $p(x) = \sum_j p(\nu_j) d_j$ for every polynomial $p$. The $d_j$ are linearly independent, so $p(x) = 0$ exactly when $p(\nu_j) = 0$ for all $j$. Hence $\mu_x = \prod_j (t - \nu_j)$, the $\nu_j$ are the $\lambda_j$, and $d_j = \ell_j(x) = c_j$.
:::

To compare squares with the dual cone we need the idempotents more closely. Call a self-adjoint map $P$ positive semidefinite when $\langle y, P y \rangle \ge 0$ for all $y$. In an orthonormal basis of eigenvectors $q_i$ with eigenvalues $\pi_i \ge 0$, $\langle y, P y \rangle = \sum_i \pi_i \langle q_i, y \rangle^2$. So $\langle y, P y \rangle = 0$ forces $P y = 0$.

::: lemma lem:cprg-squares (Squares and idempotents) {lean="none: Mathlib has no Euclidean Jordan algebras"}
Let $J$ be a Euclidean Jordan algebra with the cone of squares $K$.

1. For an idempotent $c$, $L(c)$ has its eigenvalues in $\{ 0, \frac12, 1 \}$.
2. For $y \in K$, $L(y)$ is positive semidefinite, and $K \subseteq K^*$.
3. If $c$ is an idempotent, $y \in K$ and $\langle c, y \rangle = 0$, then $c \circ y = 0$.
:::

::: proof
1. Put $x = w = c$ in @eq:cprg-linearized. It gives $L(c) = L(c)^2 + 2 (L(c) - L(c)^2) L(c)$, that is $L(c) (2 L(c) - I)(L(c) - I) = 0$. An eigenvalue of the self-adjoint map $L(c)$ is a root of $t (2t - 1)(t - 1)$.
2. Let $y = z^2$ and $z = \sum_j \nu_j d_j$ by @thm:cprg-jordan-spectral. Then $y = \sum_j \nu_j^2 d_j$ by @lem:cprg-powers, so $L(y) = \sum_j \nu_j^2 L(d_j)$, which is positive semidefinite by part 1. For $u \in J$, rule 3 gives $\langle y, u^2 \rangle = \langle y \circ u, u \rangle = \langle u, L(y) u \rangle \ge 0$.
3. By rule 3, $\langle c, y \rangle = \langle c \circ c, y \rangle = \langle c, L(y) c \rangle$. This is $0$, and $L(y)$ is positive semidefinite, so $L(y) c = c \circ y = 0$.
:::

For the three examples the decomposition is explicit. Write $x = \sum_{i=1}^m \alpha_i d_i$ with orthogonal idempotents $d_i$ whose sum is $e$: the unit vectors $e_i$ in $\mathbb{R}^n$, the two elements $c_\pm$ below in the spin factor, and the matrices $q_i q_i^{\mathsf T}$ of orthonormal eigenvectors $q_i$ in $\mathbb{S}^n$. Adding the $d_i$ with equal $\alpha_i$ gives @eq:cprg-jordan-spectral, so the $\alpha_i$ are the eigenvalues. The determinant in the table is $\alpha_1 \cdots \alpha_m$; we define it only for these three algebras.

| Algebra | Product | Eigenvalues | Determinant | Squares |
|---|---|---|---|---|
| $\mathbb{R}^n$ | $(x_i y_i)_i$ | $x_1, \dots, x_n$ | $x_1 \cdots x_n$ | $\mathbb{R}^n_+$ |
| $\mathbb{R}^n \times \mathbb{R}$ | $(t u + s v, \langle u, v \rangle + s t)$ | $s \pm \lVert u \rVert$ | $s^2 - \lVert u \rVert^2$ | $\mathbb{L}^{n+1}$ |
| $\mathbb{S}^n$ | $\frac12 (X Y + Y X)$ | $\lambda_i(X)$ | $\det X$ | $\mathbb{S}^n_+$ |

In the spin factor let $\bar u = u / \lVert u \rVert$, or any unit vector when $u = 0$, and $c_\pm = (\pm \frac12 \bar u, \frac12)$. Then $c_\pm^2 = (\pm \frac12 \bar u, \frac14 + \frac14) = c_\pm$, $c_+ \circ c_- = (0, -\frac14 + \frac14) = 0$, $c_+ + c_- = e$ and $(s + \lVert u \rVert) c_+ + (s - \lVert u \rVert) c_- = (u, s)$. By @thm:cprg-cone-of-squares below, the cone of squares is the set with $s - \lVert u \rVert \ge 0$, which is $\mathbb{L}^{n+1}$.

Take $x = (3, 4, 6)$ in the spin factor on $\mathbb{R}^2 \times \mathbb{R}$, so $u = (3, 4)$ and $s = 6$. Then $\lVert u \rVert = 5$, the eigenvalues are $11$ and $1$, and $c_\pm = (\pm 0.3, \pm 0.4, 0.5)$. Indeed $11 c_+ + c_- = (3, 4, 6)$, and the determinant is $36 - 25 = 11 = 11 \cdot 1$. The minimal polynomial is $t^2 - 12 t + 11$: $x^2 = (36, 48, 61)$ and $x^2 - 12 x = (0, 0, -11) = -11 e$. Both eigenvalues are positive, so $x$ is a square: $y = \sqrt{11} \, c_+ + c_-$ has $y^2 = 11 c_+ + c_- = x$.

## The cone of squares is symmetric

The proof that $K$ is homogeneous builds automorphisms as exponentials $e^{L(a)}$. We take $e^{T}$ for a linear map $T$ of $E$ as the matrix exponential (@def:matrix-exponential) in an orthonormal basis, and $\lVert T \rVert$ as its operator norm.

::: lemma lem:cprg-cross-positive (Exponentials that keep a cone) {lean="none: Mathlib has no cross-positive maps"}
Let $K \subseteq E$ be a closed convex cone and $T \colon E \to E$ linear. Assume $\langle T x, y \rangle \ge 0$ for all $x \in K$ and $y \in K^*$ with $\langle x, y \rangle = 0$. Then $e^{t T} K \subseteq K$ for all $t \ge 0$.
:::

::: proof
First let $s > \lVert T \rVert$. If $(s I - T) x = 0$, then $s \lVert x \rVert = \lVert T x \rVert \le \lVert T \rVert \lVert x \rVert$, so $x = 0$, and $s I - T$ is invertible. We show $(s I - T)^{-1} K \subseteq K$. Let $(s I - T) x = v \in K$, and suppose $x \notin K$. Let $p$ be the projection of $x$ onto $K$ (@thm:cvxs-projection), and $w = p - x \ne 0$. By @lem:cvxs-cone-projection, $\langle w, p \rangle = 0$ and $\langle w, z \rangle \ge 0$ for all $z \in K$, so $w \in K^*$. The hypothesis gives $\langle T p, w \rangle \ge 0$. With $x = p - w$,
$$ 0 \le \langle v, w \rangle = s \langle p, w \rangle - s \lVert w \rVert^2 - \langle T p, w \rangle + \langle T w, w \rangle \le - (s - \lVert T \rVert) \lVert w \rVert^2 < 0 , $$
a contradiction. So $x \in K$.

Now fix $t > 0$, put $A = t T$ and $\alpha = \lVert A \rVert$, and let $n > 2 \alpha$. Put $B = A/n$, $P = (I - B)^{-1}$ and $Q = e^{B}$. Since $P = \frac{n}{t} (\frac{n}{t} I - T)^{-1}$ and $\frac{n}{t} > \lVert T \rVert$, the first step gives $P K \subseteq K$, so $P^n K \subseteq K$. We show $P^n \to e^A$.

- From $\lVert (I - B) z \rVert \ge (1 - \lVert B \rVert) \lVert z \rVert$ we get $\lVert P \rVert \le 1/(1 - \alpha/n) \le 2$. The series gives $\lVert Q \rVert \le e^{\alpha/n}$.
- The series gives $I - (I - B) Q = \sum_{k \ge 2} \frac{k - 1}{k!} B^k$. Since $\frac{k - 1}{k!} \le \frac{1}{2 (k - 2)!}$, its norm is at most $\frac12 (\alpha/n)^2 e^{1/2} \le (\alpha/n)^2$. So $\lVert P - Q \rVert = \lVert P (I - (I - B) Q) \rVert \le 2 \alpha^2/n^2$.
- $1 - r \ge e^{-2 r}$ for $0 \le r \le \frac12$, since $\log(1 - r)$ is concave and the bound holds at both ends. So $\lVert P \rVert^{n-1}$ and $\lVert Q \rVert^{n-1}$ are at most $e^{2 \alpha}$.

From $P^n - Q^n = \sum_{k=0}^{n-1} P^k (P - Q) Q^{n-1-k}$ we get $\lVert P^n - Q^n \rVert \le n e^{2 \alpha} \cdot 2 \alpha^2/n^2 \to 0$. Since $B$ commutes with itself, $Q^n = e^{n B} = e^{A}$ (@pit:dyn-exp-sum). Hence $P^n z \to e^{A} z$ for $z \in K$, and $e^{A} z \in K$ because $K$ is closed.
:::

::: theorem thm:cprg-cone-of-squares (The cone of squares) {lean="none: Mathlib has no Euclidean Jordan algebras"}
Let $J$ be a Euclidean Jordan algebra with the cone of squares $K$.

1. $K$ is the set of the $x$ whose eigenvalues are all $\ge 0$, and $K^* = K$. So $K$ is a closed convex cone.
2. $K$ is proper, and $\operatorname{int} K$ is the set of the $x$ whose eigenvalues are all $> 0$.
3. Each $e^{L(a)}$, $a \in J$, lies in $\operatorname{Aut}(K)$, and $\operatorname{Aut}(K)$ acts transitively on $\operatorname{int} K$.

So $K$ is a symmetric cone.
:::

::: proof
1. If $x = \sum_j \lambda_j c_j$ with all $\lambda_j \ge 0$, then $x = (\sum_j \sqrt{\lambda_j} c_j)^2$, since $c_i \circ c_j = \delta_{ij} c_j$. Conversely, let $x = z^2$ with $z = \sum_j \nu_j d_j$. Then $x = \sum_j \nu_j^2 d_j$. Add the $d_j$ with equal $\nu_j^2$; the sums again form a complete system. By uniqueness in @thm:cprg-jordan-spectral, the eigenvalues of $x$ are among the $\nu_j^2 \ge 0$. @lem:cprg-squares gives $K \subseteq K^*$. If $y = \sum_j \lambda_j c_j \in K^*$, then $0 \le \langle y, c_j \rangle = \lambda_j \lVert c_j \rVert^2$, since $c_j = c_j^2 \in K$. So $y \in K$. A dual cone is closed and convex.
2. If $x$ and $-x$ lie in $K = K^*$, then $\langle x, -x \rangle \ge 0$, so $x = 0$. Let $h = \sum_j \lambda_j c_j$. Then $L(h) c_j = \lambda_j c_j$, so $\lvert \lambda_j \rvert \le \lVert L(h) \rVert$. If $\lVert L(h) \rVert < 1$, then $e + h = \sum_j (1 + \lambda_j) c_j$ has positive eigenvalues. So $e \in \operatorname{int} K$, and $K$ is proper. Let $x = \sum_j \lambda_j c_j \in K$ have $\lambda_j = 0$. For $\varepsilon > 0$ the coefficients of $x - \varepsilon c_j = \sum_{i \ne j} \lambda_i c_i - \varepsilon c_j$ are distinct. So $x - \varepsilon c_j$ has the eigenvalue $-\varepsilon$, it lies outside $K$, and $x \notin \operatorname{int} K$. The converse follows from part 3.
3. Let $x, y \in K$ with $\langle x, y \rangle = 0$, and $y = \sum_j \lambda_j c_j$ with $\lambda_j \ge 0$. The terms of $0 = \sum_j \lambda_j \langle x, c_j \rangle$ are $\ge 0$. So $\langle x, c_j \rangle = 0$ when $\lambda_j > 0$, and then $x \circ c_j = 0$ by @lem:cprg-squares. Hence $x \circ y = 0$. For $a \in J$ this gives $\langle a \circ x, y \rangle = \langle a, x \circ y \rangle = 0$. So $T = L(a)$ meets the hypothesis of @lem:cprg-cross-positive, and $e^{L(a)} K \subseteq K$. The same holds for $-a$, and $e^{L(-a)}$ is the inverse of $e^{L(a)}$ (@pit:dyn-exp-sum). So $e^{L(a)} \in \operatorname{Aut}(K)$.

For $a = \sum_j \nu_j c_j$, $L(a)^n e = a^n = \sum_j \nu_j^n c_j$, so $e^{L(a)} e = \sum_j e^{\nu_j} c_j$. Let $x = \sum_j \lambda_j c_j$ with all $\lambda_j > 0$, and put $\log x = \sum_j (\log \lambda_j) c_j$. Then $g_x = e^{L(\log x)}$ maps $e$ to $x$. Since $e \in \operatorname{int} K$, also $x \in \operatorname{int} K$, which ends part 2. For $x, y \in \operatorname{int} K$, the map $g_y g_x^{-1} \in \operatorname{Aut}(K)$ sends $x$ to $y$.
:::

For the spin factor, part 1 shows again that $\mathbb{L}^{n+1}$ is self-dual, and part 3 shows that it is homogeneous. For $x = (3, 4, 6)$, the map $e^{L(a)}$ with $a = (\log 11) c_+$ sends $e = (0, 0, 1)$ to $11 c_+ + c_- = x$.

## The classification

Products of symmetric cones are symmetric, with the sum of the inner products. Different algebras can give the same cone up to a linear bijection. For example, $\begin{pmatrix} a & b \\ b & c \end{pmatrix} \mapsto (\frac{a - c}{2}, b, \frac{a + c}{2})$ maps $\mathbb{S}^2_+$ onto $\mathbb{L}^3$. Indeed $X \succeq 0$ means $a + c \ge 0$ and $a c - b^2 \ge 0$, and $a c = (\frac{a + c}{2})^2 - (\frac{a - c}{2})^2$. A convex cone is *irreducible* when it is no direct sum of two nontrivial convex cones.

::: theorem thm:cprg-classification (Classification of symmetric cones) {lean="none: Mathlib has no symmetric cones"}
Every symmetric cone is the unique (up to order) orthogonal direct sum of nontrivial irreducible symmetric cones. Every nontrivial irreducible symmetric cone is Jordan-isomorphic to a member of one of five families:

1. the Lorentz cones $\mathbb{L}^m$ for $m = 1$ and $m \ge 3$;
2. the cones of positive semidefinite real symmetric $n \times n$ matrices, $n \ge 3$;
3. the cones of positive semidefinite complex Hermitian $n \times n$ matrices, $n \ge 3$;
4. the cones of positive semidefinite quaternion Hermitian $n \times n$ matrices, $n \ge 3$;
5. the cone of squares of the Albert algebra of $3 \times 3$ Hermitian octonion matrices.
:::

This is stated from [@orlitzkybarbarino2025, Theorem 1], which restates Chapter V and Proposition III.4.5 of [@farautkoranyi1994], and not proved here. The case $\mathbb{L}^2$ is left out because $\mathbb{L}^2$ is $\mathbb{R}^2_+$ after a rotation, a product. For $n = 1$ each matrix cone is $\mathbb{R}_+ = \mathbb{L}^1$, and $\mathbb{S}^2_+$ is $\mathbb{L}^3$, as shown above. The same reference states that every symmetric cone is the cone of squares of a Euclidean Jordan algebra, so @thm:cprg-cone-of-squares has a converse. The exponential and the power cone are not self-dual for the usual inner product (@sec:cprg-cones), and they need other methods.

::: check chk:cprg-symmetric
(a) In the spin factor on $\mathbb{R}^2 \times \mathbb{R}$, find the eigenvalues and the frame of $x = (0, 5, 3)$. Is $x$ in $\mathbb{L}^3$? (b) In $\mathbb{S}^2$, find the spectral decomposition @eq:cprg-jordan-spectral of $X = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. (c) Let $a_1, a_2, a_3 \in \mathbb{R}^3$ be linearly independent. Why is the cone over a triangle, $\{ s_1 a_1 + s_2 a_2 + s_3 a_3 : s_1, s_2, s_3 \ge 0 \}$, homogeneous?
:::
