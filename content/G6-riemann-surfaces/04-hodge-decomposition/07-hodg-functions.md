---
title: Functions exist
---

A meromorphic differential is $df$ for a meromorphic function $f$ when all its periods are $0$. On a compact surface of genus $g$ these are $2g$ linear conditions. The last section gives as many parameters as we like.

## Counting parameters

::: theorem thm:hodg-functions-exist (Existence of meromorphic functions) {lean="none: the proof needs differentials with given singularities and the count of harmonic differentials by the genus, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g$, let $p_1, \dots, p_k$ be distinct points of $X$, and let $n_1, \dots, n_k \ge 1$. Let $V$ be the space of the meromorphic functions on $X$ that are holomorphic off $p_1, \dots, p_k$ and have at each $p_i$ a pole of order at most $n_i$ or no pole. Then

$$ \dim_{\mathbb{C}} V \ge n_1 + \dots + n_k + 1 - g . $$ {#eq:hodg-riemann-inequality}

In particular, for each $p \in X$ there is a nonconstant meromorphic function on $X$ whose only pole is $p$, of order at most $g + 1$.
:::

::: proof
Let $N = n_1 + \dots + n_k$, and let $z_i$ be a chart at $p_i$ with $z_i(p_i) = 0$. By @thm:hodg-singularities there is for $1 \le m \le n_i$ a meromorphic differential $\sigma_{i, m}$ whose only pole is $p_i$, with the principal part $dz_i / z_i^{m+1}$. Let $W$ be the space spanned by $\Omega(X)$ and all $\sigma_{i, m}$. In a sum $\alpha + \sum c_{i, m} \sigma_{i, m}$ with $\alpha \in \Omega(X)$ the numbers $c_{i, m}$ are the coefficients of the principal parts. So the sum is $0$ only if all $c_{i, m} = 0$ and $\alpha = 0$. By @thm:hodg-dimension, $\dim W = N + g$.

*Closed forms on all of $X$.* Let $D_i$ be disjoint chart discs at the points $p_i$, and let $\chi_i \in C^\infty_c(D_i)$ be $1$ near $p_i$. Each $\sigma \in W$ has residue $0$ at $p_i$. So on $D_i$ its Laurent series has a primitive $G_i$, a meromorphic function on $D_i$ whose only pole is $p_i$. The form
$$ \tilde\sigma = \sigma - \sum_i d(\chi_i G_i) $$ {#eq:hodg-smooth-representative}
is $0$ near each $p_i$. So it is a smooth closed $1$-form on $X$. A different choice of $G_i$ adds a constant $c$ to it and $- d(c \chi_i)$ to $\tilde\sigma$, so the class $[\tilde\sigma] \in H^1(X; \mathbb{C})$ depends only on $\sigma$. The map $\sigma \mapsto [\tilde\sigma]$ is linear from a space of dimension $N + g$ to a space of dimension $2g$. Let $W_0$ be its kernel. Then $\dim W_0 \ge N - g$.

*Back to functions.* Let $\sigma \in W_0$. Then $\tilde\sigma = dS$ with $S$ smooth on $X$, and $\sigma = df$ for $f = S + \sum_i \chi_i G_i$ off the points $p_i$. Since $\sigma$ has type $(1, 0)$, $\bar\partial f = 0$, so $f$ is holomorphic off the $p_i$. Near $p_i$, $f - G_i$ is constant, so $f$ is meromorphic at $p_i$. Since $\sigma$ has a pole of order at most $n_i + 1$, or no pole, $f \in V$. So the image of the linear map $d$ on $V$ contains $W_0$. Its kernel is the space of constants, so $\dim V \ge (N - g) + 1$.

For the last statement take $k = 1$, $p_1 = p$ and $n_1 = g + 1$. Then $\dim V \ge 2$, so $V$ contains a function that is not constant. It is not holomorphic on $X$ by @thm:rsurf-compact-constant, so it has a pole at $p$.
:::

The inequality @eq:hodg-riemann-inequality is Riemann's half of the Riemann-Roch theorem. Chapter 6 computes the difference of its two sides.

For $g = 0$ the function has one simple pole, so it is a biholomorphic map $X \to \mathbb{P}^1$ (@cor:brc-simple-pole). Every compact Riemann surface of genus $0$ is $\mathbb{P}^1$. For $g = 1$ the order is $2$, as for $\wp$. Order $1$ is not possible for $g \ge 1$, by the same corollary. On the surface of $y^2 = x^5 - 1$ of genus $2$, the function $x$ has a pole of order $2$ at $\infty$, below the bound $3$. For most points of this surface the order $3$ is needed, as Chapter 6 shows.

Several results of Chapters 2 and 3, such as @thm:sdf-degree, were stated for compact surfaces with a nonconstant meromorphic function. They now hold for all compact Riemann surfaces.

## Points and charts

::: proposition prop:hodg-separate (Functions separate points and give charts) {lean="none: the proof needs differentials with given singularities on a surface, which Mathlib does not have"}
Let $X$ be a compact Riemann surface.

1. For $p \ne q$ in $X$ there is a meromorphic function $f$ on $X$ with $f(p) \ne f(q)$ in $\mathbb{P}^1$.
2. For each $p \in X$ there is a meromorphic function on $X$ with a simple zero at $p$. It is a chart near $p$.
:::

::: proof
1. A nonconstant function whose only pole is $p$ has $f(p) = \infty \ne f(q)$.
2. Let $V_n$ be the space of the meromorphic functions whose only pole is $p$, of order at most $n$, together with the constants. If $f_1, f_2 \in V_n$ have a pole of order $n$, then $f_1 - c f_2 \in V_{n-1}$ for some $c$. So $\dim V_n - \dim V_{n-1}$ is $1$ if some function has a pole of order exactly $n$ at $p$ and no other pole, and else $0$. Now $\dim V_0 = 1$ and $\dim V_{2g + 2} \ge g + 3$ by @eq:hodg-riemann-inequality. So at least $g + 2$ of the orders $1, \dots, 2g + 2$ occur. These numbers form the $g + 1$ pairs $(1, 2), (3, 4), \dots, (2g + 1, 2g + 2)$. So both numbers $m$ and $m + 1$ of some pair occur, with functions $f_m$ and $f_{m+1}$. The quotient $f_m / f_{m+1}$ has a zero of order $(m + 1) - m = 1$ at $p$.
:::

So a compact Riemann surface has as many meromorphic functions as a curve given by equations. Chapter 8 uses this to show that every compact Riemann surface is an algebraic curve.

## Dirichlet's principle

::: definition def:hodg-energy (Dirichlet energy)
Let $u$ be a smooth real function on $\bar{\mathbb{D}}$, that is, the restriction of a smooth function on a larger disc. Its *energy* is $E(u) = \int_{\mathbb{D}} (u_x^2 + u_y^2) \, dx \, dy = \int_{\mathbb{D}} du \wedge \star du$.
:::

::: lean def:hodg-energy
:::

The energy does not change under a biholomorphic change of coordinates, since $\star$ does not. The number $E(u)$ is not to be confused with the space $E$.

::: proposition prop:hodg-dirichlet-principle (Dirichlet's principle in the disc) {lean="none: the proof needs the formula of Green on the disc, and Mathlib has the divergence theorem only on rectangular boxes"}
Let $g$ be a smooth real function on the unit circle, and let $u$ be the solution of the Dirichlet problem in $\mathbb{D}$ with the boundary values $g$. If $u$ is smooth on $\bar{\mathbb{D}}$ in the sense of @def:hodg-energy, then for each smooth real $v$ on $\bar{\mathbb{D}}$ with $v = g$ on the circle

$$ E(v) = E(u) + E(v - u) \ge E(u) , $$ {#eq:hodg-dirichlet-principle}

with equality only for $v = u$.
:::

::: proof
Let $w = v - u$, so $w = 0$ on the circle. Then $dw \wedge \star du = d(w \star du) - w \, d \star du = d(w \star du)$, since $u$ is harmonic. By Stokes's theorem on the closed disc, $\int_{\mathbb{D}} dw \wedge \star du = \int_{\partial \mathbb{D}} w \star du = 0$. So the mixed terms in $E(u + w)$ vanish, and $E(v) = E(u) + E(w)$. If $E(w) = 0$, then $dw = 0$, and $w$ is constant and $0$ on the circle.
:::

This is **Dirichlet's principle** for the disc: among the functions with given boundary values, the harmonic one has the least energy. For a trigonometric polynomial $g(\theta) = \sum_{|n| \le N} c_n e^{in\theta}$ the solution is the polynomial $u = \sum_{|n| \le N} c_n r^{|n|} e^{in\theta}$ in $x$ and $y$, so the proposition applies. For a merely continuous $g$ the harmonic function $u$ still exists (@thm:harm-dirichlet-disc), but its energy can be infinite. For $g(\theta) = \sum_{k \ge 1} 2^{-k} \cos(4^k \theta)$ the energy of $u$ on $|z| < r$ is $\pi \sum_k 4^k \cdot 4^{-k} r^{2 \cdot 4^k}$, which tends to $\infty$ as $r \to 1$. So the least energy is not a definition of $u$ for all continuous $g$.

::: example ex:hodg-energy (Energies of two families)
Let $u = x^2 - y^2 = r^2 \cos 2 \theta$. Then $|\nabla u|^2 = 4 r^2$ and $E(u) = 2 \pi \int_0^1 4 r^3 \, dr = 2 \pi$. The functions $v_t = u + t (1 - r^2)$ have the same boundary values, and $E(v_t) = 2 \pi + t^2 \cdot 2 \pi \int_0^1 4 r^3 \, dr = 2 \pi (1 + t^2)$. For real $k > 0$ the function $r^k \cos 2 \theta$ is smooth away from $0$, and its energy integral is

$$ \pi \int_0^1 (k^2 + 4) \, r^{2k - 1} \, dr = \pi \, \frac{k^2 + 4}{2k} . $$

For $k \ne 2$ it is larger than $2 \pi$, since $(k - 2)^2 > 0$. For $k = 2$ it is $E(u)$ (@fig:hodg-energy).
:::

::: figure fig:hodg-energy {fig=g6-hodg-energy width=0.9}
The energy of functions on the disc with the boundary values $\cos 2 \theta$. (a) $E(v_t)$ for $v_t = u + t (1 - r^2)$. (b) The energy of $r^k \cos 2 \theta$ as a function of $k$. Both curves have the least value $2 \pi$, at the harmonic function $u = r^2 \cos 2 \theta$.
:::

The projection theorem is the same principle on a surface: $h$ in @thm:hodg-decomposition is $\omega - df$ of least norm when $\omega$ is closed. On a grid the least energy is attained for an easy reason, since only finitely many numbers are unknown.

::: algorithm alg:hodg-relax (The discrete Dirichlet problem by averaging) {lean="none: the proof that the averaging converges needs a discrete maximum principle and a contraction bound, which Mathlib does not have"}
Input: values at the boundary points of a grid of squares, and a tolerance. Output: a function on the grid whose value at each inner point is close to the mean of its four neighbours.

1. Start with the value $0$ at each inner point.
2. Visit the inner points in order. Replace each value by the mean of the four neighbouring values.
3. Repeat step 2 until no value changes by more than the tolerance.
:::

```go file=examples/G6/harmonic/harmonic.go region=relax
// Relax changes the values u[i][j] at the inner points of a rectangular grid
// until no value moves by more than tol in a sweep. The values at the
// boundary stay. It returns the number of sweeps.
func Relax(u [][]float64, tol float64) int {
    for sweep := 1; ; sweep++ {
        move := 0.0
        for i := 1; i < len(u)-1; i++ {
            for j := 1; j < len(u[i])-1; j++ {
                m := (u[i-1][j] + u[i+1][j] + u[i][j-1] + u[i][j+1]) / 4
                move = max(move, math.Abs(m-u[i][j]))
                u[i][j] = m
            }
        }
        if move <= tol {
            return sweep
        }
    }
}
```

The discrete energy is the sum of the squares of the differences along the edges. Replacing one value by the mean of its neighbours minimizes the energy in this one variable. So the energy never increases. For boundary values from $u = x$ the result is $x$ at every point, up to the tolerance.

::: check chk:hodg-functions
1. For $g = 1$ and $n = 3$, find $V$ of @thm:hodg-functions-exist for one point $p = 0$ on a torus $\mathbb{C}/\Lambda$, and its dimension.
2. On $y^2 = x^5 - 1$ the functions $x$ and $y$ have poles of the orders $2$ and $5$ at $\infty$ and no others. Find a quotient of two monomials $x^i y^j$ with a simple zero at $\infty$.
3. Compute the energy of $u = \operatorname{Re} z^n$ on $\mathbb{D}$.
:::
