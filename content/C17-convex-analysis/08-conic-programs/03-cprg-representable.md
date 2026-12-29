---
title: Which sets can be written
---

A conic program has a linear cost and one cone. Many convex problems have neither at first sight, but extra variables can bring them to this form. For instance, $x^2 \le t$ if and only if $\lVert (2 x, t - 1) \rVert \le t + 1$ (@exr:cprg-abs-square), because $(t + 1)^2 - (t - 1)^2 = 4 t$. So the epigraph of $x^2$ is the preimage of $\mathbb{L}^3$ under an affine map.

## Representable sets

A *family* $\mathfrak{F}$ is a set of closed convex cones that contains $\mathbb{R}_+$ and is closed under finite products. The products of copies of $\mathbb{R}_+$ form the family of linear programs. The products of copies of $\mathbb{R}_+$ and of Lorentz cones $\mathbb{L}^{m}$ form the family of second-order programs. The products of copies of $\mathbb{S}^m_+$ form the semidefinite family, since $\mathbb{R}_+ = \mathbb{S}^1_+$. Here an orthonormal basis for the trace product identifies $\mathbb{S}^m$ with $\mathbb{R}^{m (m + 1)/2}$, so dual cones correspond. Adding $K_{\exp}$ or the cones $K_\alpha$ gives further families.

::: definition def:cprg-representable (Representable set) {lean="none: Mathlib has no conic programs"}
Let $\mathfrak{F}$ be a family. A set $S \subseteq \mathbb{R}^n$ is *$\mathfrak{F}$-representable* when there are $K \in \mathfrak{F}$ in some $\mathbb{R}^N$, matrices $A$ and $B$, and $c \in \mathbb{R}^N$ with
$$ S = \{ x \in \mathbb{R}^n : A x + B u + c \in K \text{ for some } u \in \mathbb{R}^p \} . $$ {#eq:cprg-representation}
The data $(K, A, B, c)$ form a **conic representation** of $S$. A function $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is $\mathfrak{F}$-representable when its [[epigraph|epigraph]] is.
:::

To minimize $\langle q, x \rangle$ over $S$, minimize over the pairs $(x, u)$ with $A x + B u + c \in K$. Since $K = (K^*)^*$, this is the second program of @eq:cprg-pair with $K$ in the place of $K^*$, up to the sign of the cost. To minimize a representable $f$ over $S$, minimize $t$ over the pairs $(x, t)$ with $x \in S$ and $(x, t)$ in the epigraph.

A representable set need not be closed, even when $K$ is. Let $S$ be the set of $x \in \mathbb{R}$ with $\lVert (2, x - u) \rVert \le x + u$ for some $u$. As for $x^2 \le t$, this says $4 \le 4 x u$ and $x + u \ge 0$, so $x > 0$ and $u \ge 1/x$. Hence $S = (0, \infty)$. So a representable function need not be lower semicontinuous. Here $S$ is the shadow of a closed set, that is, its image under a projection, and the infimum of a linear cost may not be attained: $\inf_S x = 0$.

::: proposition prop:cprg-calculus (Rules for representable sets) {lean="none: Mathlib has no conic programs"}
Let $\mathfrak{F}$ be a family, and let $S, T$ be $\mathfrak{F}$-representable.

1. $S \cap T$, $S \times T$ and $S + T$ are $\mathfrak{F}$-representable.
2. For a matrix $M$ and a vector $a$, the image $\{ M x + a : x \in S \}$ and the preimage $\{ z : M z + a \in S \}$ are $\mathfrak{F}$-representable.
3. Let $\mathfrak{F}$ contain, with each cone $K$, a cone $L K^*$ with $L$ a linear bijection. Let $S$ have the representation @eq:cprg-representation with a point $(\bar x, \bar u)$ such that $A \bar x + B \bar u + c \in \operatorname{int} K$. Then the polar of $S$ (@def:csep-polar) is
$$ S^\circ = \{ y : A^{\mathsf T} \lambda = -y , \ B^{\mathsf T} \lambda = 0 , \ \langle c, \lambda \rangle \le 1 \text{ for some } \lambda \in K^* \} , $$ {#eq:cprg-polar}
and it is $\mathfrak{F}$-representable.
:::

::: proof
An equation $v = 0$ is the condition $(v, -v) \in \mathbb{R}_+^{2m}$, and $\mathbb{R}_+^{2m} \in \mathfrak{F}$. Let $S$ have the data $(K, A, B, c)$ with the variable $u$, and $T$ the data $(K', A', B', c')$ with the variable $u'$.

Part 1. $x \in S \cap T$ means $(A x + B u + c, A' x + B' u' + c') \in K \times K'$ for some $(u, u')$. A point $(x, x')$ lies in $S \times T$ when $(A x + B u + c, A' x' + B' u' + c') \in K \times K'$. A point $z$ lies in $S + T$ when there are $x, x', u, u'$ with $z - x - x' = 0$, $A x + B u + c \in K$ and $A' x' + B' u' + c' \in K'$; here $(x, x', u, u')$ is the new extra variable.

Part 2. $z$ lies in the image when $z - M x - a = 0$ and $A x + B u + c \in K$ for some $(x, u)$. The preimage has the data $(K, A M, B, A a + c)$.

Part 3. Let $\lambda \in K^*$ satisfy the three conditions with $y$, and let $x \in S$ with the extra variable $u$. Then
$$ \langle x, y \rangle = -\langle A x, \lambda \rangle = \langle c, \lambda \rangle - \langle A x + B u + c, \lambda \rangle \le \langle c, \lambda \rangle \le 1 , $$
since $\langle B u, \lambda \rangle = \langle u, B^{\mathsf T} \lambda \rangle = 0$. So $y \in S^\circ$.

Conversely, let $y \in S^\circ$. The affine set $C_1 = \{ (A x + B u + c, \langle x, y \rangle) \}$ of $\mathbb{R}^N \times \mathbb{R}$ and the convex set $C_2 = \operatorname{int} K \times (1, \infty)$ are disjoint: if $A x + B u + c \in K$, then $x \in S$ and $\langle x, y \rangle \le 1$. By @prop:cvxs-disjoint-separation there is $(\mu, \sigma) \ne 0$ with
$$ \langle \mu, A x + B u + c \rangle + \sigma \langle x, y \rangle \le \langle \mu, k \rangle + \sigma r \quad \text{for all } x, u , \ k \in \operatorname{int} K , \ r > 1 . $$
The left side is affine in $(x, u)$ and bounded above, so its linear part is $0$: $A^{\mathsf T} \mu + \sigma y = 0$ and $B^{\mathsf T} \mu = 0$. The right side is bounded below for $k$ in the cone $\operatorname{int} K$ and $r \to \infty$, so $\mu \in K^*$, because $\operatorname{int} K$ is dense in $K$, and $\sigma \ge 0$. Let $k \to 0$ and $r \to 1$: then $\langle \mu, c \rangle \le \sigma$.

Suppose $\sigma = 0$. Then $\mu \ne 0$, and the strict point $\bar k = A \bar x + B \bar u + c$ gives $\langle \mu, \bar k \rangle = \langle \mu, c \rangle \le 0$. But $\bar k - \delta \mu \in K$ for a small $\delta > 0$, so $\langle \mu, \bar k \rangle \ge \delta \lVert \mu \rVert^2 > 0$. This is false. So $\sigma > 0$, and $\lambda = \mu / \sigma$ satisfies the conditions of @eq:cprg-polar.

Finally, $\lambda \in K^*$ means $L^{-1} \lambda' \in K^*$ for $\lambda' = L \lambda \in L K^*$. So @eq:cprg-polar is a representation with the cone $L K^* \times \mathbb{R}_+^{2(n + p) + 1}$, the variable $\lambda'$ and linear equations.
:::

## What Lorentz cones give

The first case extends. For $z \in \mathbb{R}^n$ and $u, v \in \mathbb{R}$,
$$ \lVert z \rVert^2 \le u v , \ u \ge 0 , \ v \ge 0 \iff \lVert (2 z, u - v) \rVert \le u + v , $$ {#eq:cprg-hyperbolic}
because $(u + v)^2 - (u - v)^2 = 4 u v$, and $u v \ge 0$ with $u + v \ge 0$ forces $u, v \ge 0$. Let $F$ be an $m \times n$ matrix. With $z = F x$, $u = t - q^{\mathsf T} x$ and $v = 1$, the set of $(x, t)$ with $x^{\mathsf T} F^{\mathsf T} F x + q^{\mathsf T} x \le t$ is a preimage of $\mathbb{L}^{m+2}$. Each $Q \succeq 0$ is $F^{\mathsf T} F$, so every convex quadratic inequality is second-order representable.

Products of two variables give the geometric mean. For $x \in \mathbb{R}^4_+$ and $t \in \mathbb{R}$,
$$ t \le (x_1 x_2 x_3 x_4)^{1/4} \iff \text{there are } w_1, w_2, s \ge 0 \text{ with } w_1^2 \le x_1 x_2 , \ w_2^2 \le x_3 x_4 , \ s^2 \le w_1 w_2 , \ t \le s . $$
If the right side holds, then $s \le (w_1 w_2)^{1/2} \le (x_1 x_2 x_3 x_4)^{1/4}$. Conversely, take $w_1 = (x_1 x_2)^{1/2}$, $w_2 = (x_3 x_4)^{1/2}$ and $s = (w_1 w_2)^{1/2}$. Each of the three products is one cone $\mathbb{L}^3$ by @eq:cprg-hyperbolic. For $x = (1, 4, 2, 8)$ you get $w_1 = 2$, $w_2 = 4$ and $s = 2 \sqrt2 = 64^{1/4}$.

When $n$ is not a power of $2$, fill the missing places with $s$. For $n = 3$ and $s > 0$, the condition $s \le (x_1 x_2 x_3 s)^{1/4}$ means $s^4 \le x_1 x_2 x_3 s$, that is $s^3 \le x_1 x_2 x_3$. For $s = 0$ both conditions hold. So $t \le (x_1 x_2 x_3)^{1/3}$ if and only if $t \le s$ for some $s \ge 0$ with $s \le (x_1 x_2 x_3 s)^{1/4}$, and this uses three cones. In general, with $2^k \ge n$, put $2^k - n$ copies of $s$ in the free places. The tree of products then has $2^k - 1$ cones $\mathbb{L}^3$.

Rational powers follow. For integers $0 < p < q$ the condition $\lvert z \rvert \le x^{p/q} y^{1 - p/q}$ says that $\lvert z \rvert$ is at most the geometric mean of $p$ copies of $x$ and $q - p$ copies of $y$. So $K_{p/q}$ is second-order representable. For $r = q/p > 1$ we have $\lvert x \rvert^r \le t$ if and only if $t \ge 0$ and $\lvert x \rvert \le t^{p/q}$, that is $(t, 1, x) \in K_{p/q}$.

## What semidefinite cones give

Write $\lambda_1(X) \ge \dots \ge \lambda_n(X)$ for the [[eigenvalue|eigenvalues]] of $X \in \mathbb{S}^n$, and $s_k(X) = \lambda_1(X) + \dots + \lambda_k(X)$. We use the Schur complement: for $C \succ 0$,
$$ \begin{pmatrix} P & B \\ B^{\mathsf T} & C \end{pmatrix} \succeq 0 \iff P - B C^{-1} B^{\mathsf T} \succeq 0 . $$ {#eq:cprg-schur}
To see it, multiply the block matrix on the left by $\begin{pmatrix} I & -B C^{-1} \\ 0 & I \end{pmatrix}$ and on the right by its transpose. The product is $\operatorname{diag}(P - B C^{-1} B^{\mathsf T}, C)$, and a congruence by an invertible matrix keeps $\succeq 0$. We also use: if $M \succeq 0$ and $M_{ii} = 0$, then row $i$ of $M$ is $0$, since $M_{ii} M_{jj} \ge M_{ij}^2$.

::: proposition prop:cprg-eigenvalue-sums (Spectral functions from semidefinite cones) {lean="none: Mathlib has no conic representations"}
Let $X \in \mathbb{S}^n$ and $t \in \mathbb{R}$.

1. $\lambda_1(X) \le t$ if and only if $t I - X \succeq 0$.
2. For $1 \le k \le n$,
$$ s_k(X) = \min \{ k s + \operatorname{tr} Z : s \in \mathbb{R} , \ Z \in \mathbb{S}^n , \ Z \succeq 0 , \ Z - X + s I \succeq 0 \} . $$ {#eq:cprg-sk}
3. For a real $m \times n$ matrix $Y$, the largest singular value satisfies $\sigma_1(Y) \le t$ if and only if $\begin{pmatrix} t I_m & Y \\ Y^{\mathsf T} & t I_n \end{pmatrix} \succeq 0$.
4. Let $X \succeq 0$. Then $t \le (\det X)^{1/n}$ if and only if there is a lower triangular $\Delta$ with
$$ \begin{pmatrix} X & \Delta \\ \Delta^{\mathsf T} & \operatorname{Diag} \Delta \end{pmatrix} \succeq 0 \quad \text{and} \quad t \le (\Delta_{11} \Delta_{22} \cdots \Delta_{nn})^{1/n} , $$ {#eq:cprg-det}
where $\operatorname{Diag} \Delta$ is the diagonal matrix with the diagonal of $\Delta$.
:::

::: proof
Part 1. The eigenvalues of $t I - X$ are $t - \lambda_i(X)$.

Part 2. Let $Z \succeq 0$ and $Z - X + s I \succeq 0$. Let $v_1, \dots, v_k$ be orthonormal eigenvectors for $\lambda_1(X), \dots, \lambda_k(X)$, and $V = (v_1, \dots, v_k)$. Then $\operatorname{tr}(V^{\mathsf T} X V) = s_k(X)$, and
$$ s_k(X) \le \operatorname{tr}(V^{\mathsf T} (Z + s I) V) = k s + \operatorname{tr}(Z V V^{\mathsf T}) \le k s + \operatorname{tr} Z . $$
The last step holds because $\Pi = I - V V^{\mathsf T}$ is an orthogonal projection, so $\operatorname{tr}(Z \Pi) = \operatorname{tr}(\Pi Z \Pi) \ge 0$. For equality, write $X = \sum_i \lambda_i v_i v_i^{\mathsf T}$ with an orthonormal basis of eigenvectors (@thm:spectral-real), with $\lambda_i = \lambda_i(X)$. Put $s = \lambda_k$ and $Z = \sum_i (\lambda_i - \lambda_k)_+ v_i v_i^{\mathsf T} \succeq 0$. The matrix $Z - X + s I$ has the eigenvalues $(\lambda_i - \lambda_k)_+ - (\lambda_i - \lambda_k) \ge 0$, and $k s + \operatorname{tr} Z = k \lambda_k + \sum_{i \le k} (\lambda_i - \lambda_k) = s_k(X)$.

Part 3. Call the block matrix $M$. If $t > 0$, then by @eq:cprg-schur $M \succeq 0$ if and only if $t I_m - Y Y^{\mathsf T} / t \succeq 0$, that is $\lambda_1(Y Y^{\mathsf T}) \le t^2$, and $\lambda_1(Y Y^{\mathsf T}) = \sigma_1(Y)^2$. If $t = 0$, then $M \succeq 0$ forces $Y = 0$ by the zero diagonal. If $t < 0$, then $M \not\succeq 0$.

Part 4. Let $\Delta$ satisfy @eq:cprg-det. The block $\operatorname{Diag} \Delta$ is $\succeq 0$, so $\Delta_{ii} \ge 0$. If some $\Delta_{ii} = 0$, then $t \le 0 \le (\det X)^{1/n}$. Otherwise $D = \operatorname{Diag} \Delta \succ 0$, and @eq:cprg-schur gives $X \succeq Q = \Delta D^{-1} \Delta^{\mathsf T}$. Here $Q \succ 0$ and $\det Q = (\prod_i \Delta_{ii})^2 / \prod_i \Delta_{ii} = \prod_i \Delta_{ii}$. With the square root of @thm:spec-square-root, $Q^{-1/2} X Q^{-1/2} \succeq I$ has all eigenvalues $\ge 1$, so $\det X \ge \det Q$. Hence $(\det X)^{1/n} \ge (\prod_i \Delta_{ii})^{1/n} \ge t$.

Conversely, let $t \le (\det X)^{1/n}$. If $X$ is singular, then $t \le 0$, and $\Delta = 0$ works. If $X \succ 0$, take the [[cholesky-factorization|Cholesky factorization]] $X = L L^{\mathsf T}$ with $L$ lower triangular and $L_{ii} > 0$ (@thm:cholesky). Put $\Delta = L \operatorname{Diag} L$. It is lower triangular with $\Delta_{ii} = L_{ii}^2$, so $D = (\operatorname{Diag} L)^2$ and $\Delta D^{-1} \Delta^{\mathsf T} = L L^{\mathsf T} = X$. By @eq:cprg-schur the block matrix is $\succeq 0$, and $\prod_i \Delta_{ii} = (\det L)^2 = \det X$.
:::

So the epigraphs of $\lambda_1$, $s_k$ and $\sigma_1$ are semidefinite representable, with $Z$ and $s$ as extra variables for $s_k$. Part 3 with $m = 1$ gives $\lVert y \rVert \le t$, so each $\mathbb{L}^{n+1}$ is semidefinite representable, and so is the hypograph of each geometric mean. With part 4, the hypograph of $\det^{1/n}$ on $\mathbb{S}^n_+$ is semidefinite representable, with $\Delta$ and the variables of the geometric mean as extra variables.

Part 4 needs the triangular shape. Take the full matrix $\Delta = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, so $\operatorname{Diag} \Delta = I$, and $X = \Delta \Delta^{\mathsf T} = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$. The block matrix is $\succeq 0$ by @eq:cprg-schur, and $\Delta_{11} \Delta_{22} = 1$, but $\det X = 0$.

## What the exponential cone gives

The definition of $K_{\exp}$ makes these short. For $x \ge 0$ and $t \in \mathbb{R}$, $(t, x, 1) \in K_{\exp}$ means $x e^{t/x} \le 1$, that is $t \le -x \log x$, if $x > 0$, and $t \le 0$ if $x = 0$. So the entropy $-x \log x$, with $0 \log 0 = 0$, has a representable hypograph. For $x \in \mathbb{R}^n$,
$$ \log \sum_{i=1}^n e^{x_i} \le t \iff \text{there is } u \in \mathbb{R}^n \text{ with } \sum_i u_i \le 1 \text{ and } (x_i - t, 1, u_i) \in K_{\exp} \text{ for each } i , $$
because $(x_i - t, 1, u_i) \in K_{\exp}$ means $e^{x_i - t} \le u_i$. For $X \succ 0$, the proof of part 4 shows that $\log \det X$ is the largest value of $\sum_i \log \Delta_{ii}$ over the lower triangular $\Delta$ that satisfy the matrix inequality of @eq:cprg-det. So $t \le \log \det X$ if and only if there are such a $\Delta$ and $t_1, \dots, t_n$ with $t \le \sum_i t_i$ and $(t_i, 1, \Delta_{ii}) \in K_{\exp}$. This uses the family of products of semidefinite cones and copies of $K_{\exp}$.

::: check chk:cprg-representable
(a) Write the set of $(x, t) \in \mathbb{R}^2$ with $x \ge 0$ and $t \le \sqrt x$ with one cone $\mathbb{L}^3$, one linear inequality and one extra variable. (b) Let $S = \{ x \in \mathbb{R} : (x, 1) \in \mathbb{L}^2 \}$. Compute $S^\circ$ by @eq:cprg-polar, and compare with $S$. (c) Find $s$ and $Z$ that give the minimum in @eq:cprg-sk for $k = 1$.
:::
