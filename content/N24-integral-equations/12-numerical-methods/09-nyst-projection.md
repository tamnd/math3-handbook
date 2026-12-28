---
title: Projections and iteration
---

Nyström's method replaces the integral. The other large family of methods keeps the operator $K$ and replaces the space: we look for a solution in a space of finite dimension. The convergence proof is shorter, because here the error does tend to 0 in the operator norm. The second part of the section solves the systems. It uses the space spanned by $g, Kg, K^2g, \dots$, and it needs only a few products with the matrix.

## Projection methods

Let $X$ be a Banach space. A *projection* is an operator $P \in B(X)$ with $P^2 = P$. Let $P_n$ be projections whose ranges $X_n$ have finite dimension. The **projection method** for $u - Ku = g$ is the equation
$$ u_n - P_n K u_n = P_n g . $$ {#eq:nyst-projection}
Each solution lies in $X_n$, since $u_n = P_n(g + Ku_n)$. In a basis of $X_n$ it is a system with as many equations as unknowns.

- *Collocation.* Let $X = C(D)$, and let $P_n v$ be the function in $X_n$ with the values of $v$ at some fixed points $x_1, \dots, x_m$. For this, each set of values at the points must belong to exactly one function in $X_n$. Then @eq:nyst-projection says that $u_n \in X_n$ satisfies the integral equation at the points $x_i$. Linear interpolation between the points is an example. The entries of the matrix are single integrals.
- *Galerkin's method.* Let $X$ be a Hilbert space such as $L^2(D)$, and let $P_n$ be the orthogonal projection onto $X_n$. Then @eq:nyst-projection says that $u_n - Ku_n - g$ is orthogonal to $X_n$. The entries are the double integrals $\langle K e_j, e_i \rangle$ for a basis $e_1, \dots, e_m$ of $X_n$.

::: theorem thm:nyst-projection (Projection methods converge) {lean="none: the library has no projection methods for operator equations"}
Let $K \in B(X)$ be compact, let $I - K$ be injective, and let $P_n v \to v$ for each $v \in X$.

1. $\lVert (I - P_n) K \rVert \to 0$.
2. There are numbers $n_0$ and $C$ with these properties for $n \ge n_0$. For each $g \in X$ the equation @eq:nyst-projection has exactly one solution $u_n$, and for the solution $u$ of $u - Ku = g$
$$ \frac1C \lVert u - P_n u \rVert \le \lVert u - u_n \rVert \le C \lVert u - P_n u \rVert . $$ {#eq:nyst-projection-error}
:::

::: proof
1. By @thm:omap-banach-steinhaus there is a $b$ with $\lVert P_n \rVert \le b$ for all $n$. Let $\varepsilon > 0$. The image of the unit ball under $K$ has a compact closure. So there are finitely many elements $v_1, \dots, v_m$ such that each $Kw$ with $\lVert w \rVert \le 1$ has a distance of at most $\varepsilon$ from one of them. Then
$$ \lVert (I - P_n) K w \rVert \le (1 + b) \varepsilon + \max_i \lVert (I - P_n) v_i \rVert . $$
The maximum tends to 0. So the norm is at most $(2 + b) \varepsilon$ for large $n$.

2. The operator $I - K$ is invertible by @thm:fred-alternative. Let $L$ be the norm of its inverse. We have $I - P_n K = (I - K) + (I - P_n)K$. Choose $n_0$ with $L \, \lVert (I - P_n)K \rVert \le \frac12$ for $n \ge n_0$. By @prop:cmap-neumann $I - P_n K$ is invertible, and its inverse has a norm of at most $2L$. From $P_n u - P_n K u = P_n g$ and @eq:nyst-projection we get
$$ (I - P_n K)(u_n - u) = P_n g - u + P_n K u = P_n u - u . $$
So $\lVert u_n - u \rVert \le 2L \lVert u - P_n u \rVert$. The same equation gives $\lVert u - P_n u \rVert \le (1 + b \lVert K \rVert) \lVert u - u_n \rVert$.
:::

The error of the method is the error of $P_n$ for the one function $u$, up to a constant. For Galerkin's method $\lVert u - P_n u \rVert$ is the distance of $u$ from $X_n$, so no other element of $X_n$ is better by more than a constant factor. In @prop:hilb-galerkin the same was true for each $n$, because the form there was coercive. Here $I - K$ is only injective, and a small $n$ can give a singular system.

The proof also works if $P_n v \to v$ holds only for all $v$ in a closed subspace $Y$ that contains $Ku$ for all $u \in X$, if $\lVert P_n \rVert \le b$ for all $n$ and if $g \in Y$. This includes step functions, which are not continuous: $X$ is the space of bounded measurable functions on $[0, 1]$ with the supremum norm, and $Y = C[0, 1]$. The theorem is about operators $I - K$ with compact $K$. For an operator $T$ with a nonzero index no method of this kind can converge for all $g$. Suppose that $P_n T u_n = P_n g$ has exactly one solution $u_n = B_n g$ in $X_n$ for each $g$, and that $B_n g \to Bg$. By @thm:omap-banach-steinhaus the norms $\lVert B_n \rVert$ have a common bound. The limit of $P_n T B_n g = P_n g$ is $TBg = g$. Since $B_n T P_n v = P_n v$, the limit is also $BTv = v$. So $T$ is bijective, and its index is 0. For Toeplitz operators with the winding number 0 the finite sections converge, but the proof needs more than a small norm (@exr:gkrn-finite-section).

::: pitfall pit:nyst-runge (Polynomials at equally spaced points)
The assumption $P_n v \to v$ is a real condition. Let $P_n v$ be the polynomial of degree $n$ with the values of $v$ at $n + 1$ equally spaced points of $[-1, 1]$. For $v(x) = \frac{1}{1 + 25x^2}$ the largest error grows without bound with $n$, as C. Runge found [@runge1901]. So $P_n v \to v$ fails for this continuous function, and @thm:nyst-projection says nothing about collocation with these polynomials. Piecewise linear functions have $\lVert P_n \rVert = 1$ and no such problem.
:::

::: example ex:nyst-step (Step functions, and one more integral)
We solve $u(t) = 1 + \int_0^t u(s) \, ds$ with the solution $e^t$ on $[0, 1]$. Let $u_m$ be constant on each of $m$ equal intervals, and let it satisfy the equation at their midpoints. The table has the largest error on $[0, 1]$, the largest error at the midpoints, and the largest error at the ends of the intervals of the new function $\hat u_m(t) = 1 + \int_0^t u_m(s) \, ds$.

| $m$ | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- |
| $u_m$, all points | $.31$ | $.16$ | $.083$ | $.042$ | $.021$ |
| $u_m$, midpoints | $3.0 \cdot 10^{-2}$ | $8.1 \cdot 10^{-3}$ | $2.1 \cdot 10^{-3}$ | $5.4 \cdot 10^{-4}$ | $1.4 \cdot 10^{-4}$ |
| $\hat u_m$, ends | $1.4 \cdot 10^{-2}$ | $3.6 \cdot 10^{-3}$ | $8.9 \cdot 10^{-4}$ | $2.2 \cdot 10^{-4}$ | $5.5 \cdot 10^{-5}$ |

A step function has at best an error of the order $h = \frac1m$ for $e^t$, and $u - u_m$ has this order. But an integral of the solution is more exact, and so are the values at the midpoints. Their errors have the order $h^2$ (@exr:nyst-step-collocation).
:::

In general the function $\hat u_n = g + Ku_n$ is called the *iterated* solution. It satisfies $\hat u_n - u = K(u_n - u)$. The operator $K$ takes means, and the error $u_n - u$ often changes its sign many times, so $K(u_n - u)$ can be much smaller. This does not depend on luck: $P_n \hat u_n = u_n$, so $\hat u_n = g + KP_n \hat u_n$ is an equation of Nyström's type, whose error is governed by $K(P_n u - u)$.

If the integrals in a projection method are computed by a rule, then its error adds to that of the projection. For a smooth kernel on a curve or on an interval, Nyström's method needs no integrals and has the rate of the best rules. Projection methods are used where good global rules are missing, as for surfaces with corners and edges.

## Iteration in the space of the powers

A direct solution of a full system with $N$ unknowns takes $\frac{2N^3}{3}$ operations. The Neumann series $\sum_m K^m g$ takes only products, but it converges only if the spectral radius of $K$ is below 1. We now keep the same vectors $g, Kg, K^2g, \dots$ and choose better coefficients. The space
$$ \mathcal{K}_m = \operatorname{span} \{ g, Kg, \dots, K^{m-1}g \} $$ {#eq:nyst-krylov-space}
is called a [[krylov-subspace|Krylov space]]. It is the same for $K$ and for $I - K$. For $v \in \mathcal{K}_m$ the *residual* is $g - (I - K)v$. If $v = q(K)g$ with a polynomial $q$ of degree at most $m - 1$, then the residual is $p(K)g$ with
$$ p(z) = 1 - (1 - z) q(z) , \qquad \deg p \le m , \quad p(1) = 1 . $$ {#eq:nyst-residual-polynomial}
Each polynomial $p$ with these two properties occurs, since $1 - p(z)$ is then divisible by $1 - z$.

In a Hilbert space the method GMRES takes the $v_m \in \mathcal{K}_m$ for which the norm of the residual is the smallest [@saad1986]. The name stands for generalized minimal residual. In each step it multiplies one vector by the matrix, makes the result orthogonal to the earlier vectors, and solves a small least squares problem. After $m$ steps with a matrix of size $N$ it has used $m$ products and about $2m^2 N$ further operations. The function `GMRES` in `examples/N24/nystrom/gmres.go` is a program for it.

::: theorem thm:nyst-krylov (Krylov spaces for a compact operator) {lean="none: the library has no Krylov spaces and no Riesz theory for generalized eigenspaces"}
Let $X$ be a complex Banach space, let $K \in B(X)$ be compact, and let $I - K$ be injective.

1. For each $\varepsilon > 0$ there is a $C_\varepsilon$ such that for all $m \ge 0$ and all $g \in X$ there is a $v_m \in \mathcal{K}_m$ with
$$ \lVert g - (I - K)v_m \rVert \le C_\varepsilon \, \varepsilon^m \, \lVert g \rVert . $$ {#eq:nyst-superlinear}
In a Hilbert space the iterates of GMRES have this property.
2. Let $K_n$ be collectively compact operators with $K_n v \to Kv$ for each $v \in X$. For each $\eta > 0$ there are numbers $m$ and $n_0$ and one polynomial $p$ with $\deg p \le m$ and $p(1) = 1$ such that $\lVert p(K_n) \rVert \le \eta$ for all $n \ge n_0$.
:::

::: proof
*The plan for part 1.* Only finitely many eigenvalues of $K$ are larger than $\frac\varepsilon2$ in absolute value. A fixed polynomial removes them. On what remains, the powers of $K$ decrease like the powers of $\varepsilon$.

*Part 1.* By @thm:fred-spectrum the spectrum of $K$ has only finitely many points $\mu_1, \dots, \mu_s$ with $|\mu_i| \ge \frac\varepsilon2$. They are eigenvalues, and none of them is 1. By @thm:fred-riesz and @exr:fred-riesz1918, applied to $\mu_i^{-1} K$, there are integers $\nu_i \ge 1$ with
$$ X = \ker (K - \mu_i I)^{\nu_i} \oplus (K - \mu_i I)^{\nu_i} X , $$
and the second space is closed. Put $p_0(z) = \prod_i (z - \mu_i)^{\nu_i}$ with the degree $d = \sum_i \nu_i$, and let $Y$ be the intersection of the closed spaces $(K - \mu_i I)^{\nu_i} X$ (and $Y = X$ for $s = 0$). It is invariant under $K$, because $K$ commutes with $K - \mu_i I$. Since all factors commute, $p_0(K)$ maps $X$ into $Y$. The restriction $K_Y$ of $K$ to $Y$ is compact. Suppose that it has a point $\mu$ in its spectrum with $|\mu| \ge \frac\varepsilon2$. Then $\mu$ is an eigenvalue of $K_Y$ with an eigenvector $v \in Y$, so $\mu$ is some $\mu_i$. But then $v$ lies in the kernel and in the range of $(K - \mu_i I)^{\nu_i}$, and these spaces have only 0 in common. So the spectral radius of $K_Y$ is at most $\frac\varepsilon2$. (For $Y = \{0\}$ there is nothing to prove.) By @thm:sptr-gelfand there is a $C$ with $\lVert K_Y^k \rVert \le C \varepsilon^k$ for all $k \ge 0$. For $m \ge d$ the polynomial
$$ p(z) = z^{m-d} \, \frac{p_0(z)}{p_0(1)} $$ {#eq:nyst-krylov-polynomial}
has the degree $m$ and $p(1) = 1$, and
$$ \lVert p(K) g \rVert \le \lVert K_Y^{m-d} \rVert \, \frac{\lVert p_0(K) \rVert}{|p_0(1)|} \, \lVert g \rVert \le \frac{C \varepsilon^{-d} \, \lVert p_0(K) \rVert}{|p_0(1)|} \, \varepsilon^m \lVert g \rVert . $$
For $m < d$ we take $v_m = 0$ and a constant $C_\varepsilon \ge \max(1, \varepsilon^{-d})$. In a Hilbert space GMRES has the smallest residual in $\mathcal{K}_m$, so its residual has the same bound.

*Part 2.* By @lem:nyst-product the operator $K$ is compact and $S = \sup_n \lVert K_n \rVert$ is finite. Part 1 with $\varepsilon = \frac12$, applied to each $g$ with the same polynomial @eq:nyst-krylov-polynomial, gives a polynomial $p_1$ with $p_1(1) = 1$ and $S \, \lVert p_1(K) \rVert \le \frac\eta2$. Let $p(z) = z \, p_1(z)$. Then $p(1) = 1$ and
$$ p(K_n) = p_1(K) K_n + \big( p_1(K_n) - p_1(K) \big) K_n . $$
The first term has a norm of at most $\frac\eta2$. For the second one we write
$$ (K_n^j - K^j) K_n = \sum_{i=0}^{j-1} K^i \, (K_n - K) \, K_n^{j-1-i} \, K_n . $$
Each term contains the factor $(K_n - K)K_n$, whose norm tends to 0 by @lem:nyst-product, and the other factors are bounded. So the second term has a norm below $\frac\eta2$ for large $n$.
:::

The rate @eq:nyst-superlinear is faster than each geometric sequence. This does not mean that a few steps are always enough: the constant $C_\varepsilon$ is large if $K$ has many eigenvalues above $\varepsilon$ or an eigenvalue near 1. The theorem holds for all compact operators and not only for symmetric ones. For a real kernel and real data we can replace the coefficients of $p$ by their real parts. Then $p(1) = 1$ still holds, the bound stays, and the computation needs only real numbers.

Part 2 says that the number of steps does not grow with the size of the matrix. We make this precise for Nyström's method. Let $A = (w_j k(x_i, x_j))$ be the matrix with $N$ nodes. The values of $K_n u$ at the nodes are $A$ times the values of $u$ at the nodes. So for $b = (g(x_1), \dots, g(x_N))$ the entries of $p(A)b$ are the values of $p(K_n)g$, and they are at most $\eta \lVert g \rVert$. GMRES makes the Euclidean norm of the residual as small as possible. So its residual $r_m$ satisfies
$$ \Big( \frac1N \sum_{i=1}^N |r_{m,i}|^2 \Big)^{1/2} \le \eta \, \max |g| \qquad \text{for all } n \ge n_0 , $$ {#eq:nyst-steps}
with the same $m$ for all sizes.

A small residual means a small error. By @thm:nyst-anselone the inverses of $I - A$ are bounded in the maximum norm by a number $C$ for $n \ge n_0$, if $n_0$ is large enough. Let $|w_j| \le \frac\kappa N$ and $|k| \le M$. The error that belongs to the residual $r$ is $e = (I - A)^{-1} r = r + (I - A)^{-1} A r$. Each entry of $Ar$ is at most
$$ \frac{\kappa M}{N} \sum_j |r_j| \le \kappa M \Big( \frac1N \sum_j |r_j|^2 \Big)^{1/2} . $$
So the root mean square of the entries of $e$ is at most $1 + C \kappa M$ times the one of $r$.

::: example ex:nyst-steps (Second kind and first kind)
We count the steps of GMRES until the residual is at most $10^{-10}$ times the right side, for the ellipse with the half axes 2 and 1. The first operator is the one of the Dirichlet problem, $K - \frac12 I$. The second one is the matrix of @alg:nyst-symm for Symm's equation. The right side is either $f = e^{x_1} \cos x_2$ or a vector of $N$ random numbers.

| operator | right side | $N = 16$ | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- | --- |
| $K - \frac12 I$ | $f$ | 6 | 6 | 6 | 6 | 6 |
| $K - \frac12 I$ | random | 9 | 9 | 9 | 9 | 9 |
| Symm | $f$ | 9 | 11 | 11 | 11 | 11 |
| Symm | random | 16 | 23 | 31 | 40 | 51 |

For $N = 32$ and $f$ the relative residuals of the first operator are $.23$, $.027$, $1.1 \cdot 10^{-3}$, $1.4 \cdot 10^{-5}$, $5 \cdot 10^{-8}$ and $5 \cdot 10^{-11}$. Each step gains more than the one before it. The eigenvalues of $2K$ are $-1$ and $\pm 3^{-m}$ for $m \ge 1$ (@chk:nyst-projection), and one polynomial of low degree is small at all of them.

Symm's operator is compact, and it is not of the form $I - K$. Its eigenvalue for the frequency $m$ is about $\frac{1}{2m}$. The function $f$ has almost no high frequencies, so the small eigenvalues play no part, and the steps stay at 11. A random vector has all frequencies, and then the steps grow with $N$.
:::

This is one more reason for equations of the second kind. For the other ones we multiply by an approximate inverse, a *preconditioner*, so that the product has the form $I - K$ with a compact $K$. For Symm's equation the inverse of $\Lambda_1$ from the proof of @thm:nyst-log-convergence does this, and it is a multiplication in Fourier coefficients. For Toeplitz systems circulant matrices play the same part, and the volume C6 Signal Processing treats them.

With the fast multipole method for the products, the solution of the Dirichlet problem with $N$ nodes takes $O(Np)$ operations for each of a bounded number of steps. For $N = 10000$ on the ellipse and $p = 30$ the program needs 7 steps for the relative residual $10^{-12}$ and about half a second, and the error of the potential at $(.5, .3)$ is $6 \cdot 10^{-15}$ (@exr:nyst-fast-ellipse). The full matrix would have $10^8$ entries.

::: check chk:nyst-projection
1. The kernel of @eq:layr-opening-equation is $-\frac{1}{\pi(5 - 3\cos(t + \tau))}$. Use the series of @ex:nyst-strip to find $2K \cos mt$ and $2K \sin mt$.
2. Let $K$ have rank 1. How many steps does GMRES need for the exact solution of $u - Ku = g$?
3. Let $K = \frac12 I$ on a space of infinite dimension, and let $P_n v \to v$ for all $v$. Which hypothesis of @thm:nyst-projection fails? Does the method still converge?
:::
