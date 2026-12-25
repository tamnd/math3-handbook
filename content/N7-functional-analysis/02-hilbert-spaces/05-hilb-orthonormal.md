---
title: Orthonormal bases
---

In $\ell^2$ the unit vectors $e_1, e_2, \ldots$ are orthonormal, and each $x \in \ell^2$ is the sum $\sum_k x_k e_k$, with $x_k = \langle e_k, x \rangle$. For $x = (2^{-k})_{k \ge 1}$ the partial sum $S_N = \sum_{k \le N} 2^{-k} e_k$ has the error
$$ \lVert x - S_N \rVert^2 = \sum_{k > N} 4^{-k} = \frac{4^{-N}}{3} , $$
which tends to $0$. Without $e_1$ the system is still orthonormal, but the sum of the squares of the coefficients of $x$ drops to $\frac{1}{12} < \lVert x \rVert^2$. This section shows which orthonormal systems expand each vector, and that each Hilbert space has one.

## Bessel's inequality and series

A family $(e_i)_{i \in I}$ in an inner product space is [[orthonormal|orthonormal]] if $\langle e_i, e_j \rangle$ is $1$ for $i = j$ and $0$ for $i \ne j$. For numbers $t_i \ge 0$, the sum $\sum_{i \in I} t_i$ is the supremum of the sums over the finite subsets of $I$. If this sum is finite, then at most countably many $t_i$ are nonzero, since for each $n$ only finitely many $t_i$ exceed $\frac1n$.

::: proposition prop:hilb-bessel (Bessel's inequality for families)
Let $(e_i)_{i \in I}$ be an orthonormal family in an inner product space $H$. For each $x \in H$,
$$ \sum_{i \in I} |\langle e_i, x \rangle|^2 \le \lVert x \rVert^2 . $$
So at most countably many of the numbers $\langle e_i, x \rangle$ are nonzero.
:::

::: proof
For each finite set $F \subseteq I$, the list $(e_i)_{i \in F}$ is orthonormal, and @prop:cip-bessel gives $\sum_{i \in F} |\langle e_i, x \rangle|^2 \le \lVert x \rVert^2$. The proof of @prop:cip-bessel works for real scalars too. Take the supremum over $F$.
:::

::: lean prop:hilb-bessel
:::

Next we sum the series $\sum c_k e_k$ in a Hilbert space.

::: lemma lem:hilb-series (Orthogonal series)
Let $(e_k)_{k \ge 1}$ be an orthonormal sequence in a Hilbert space $H$, and $(c_k)$ a sequence of scalars. The series $\sum_k c_k e_k$ converges in $H$ if and only if $\sum_k |c_k|^2 < \infty$. Then $\lVert \sum_k c_k e_k \rVert^2 = \sum_k |c_k|^2$, and the sum does not change if the terms are put in another order.
:::

::: proof
Let $S_n = \sum_{k \le n} c_k e_k$. By Pythagoras, $\lVert S_n - S_m \rVert^2 = \sum_{m < k \le n} |c_k|^2$ for $m < n$. So $(S_n)$ is a Cauchy sequence if and only if $\sum |c_k|^2 < \infty$. Since $H$ is complete, a Cauchy sequence converges. The square of the norm of the sum is the limit of $\lVert S_n \rVert^2 = \sum_{k \le n} |c_k|^2$.

Let $s$ and $s'$ be the sums of the series in two orders. For each $j$, $\langle e_j, s \rangle = c_j = \langle e_j, s' \rangle$, by the continuity of the inner product. So $s - s' \perp e_j$ for each $j$. Both $s$ and $s'$ are limits of finite combinations of the $e_k$, so by continuity $\langle s - s', s \rangle = \langle s - s', s' \rangle = 0$. Thus $\lVert s - s' \rVert^2 = \langle s - s', s \rangle - \langle s - s', s' \rangle = 0$.
:::

::: lean lem:hilb-series
:::

So for a family $(e_i)_{i \in I}$ and $\sum_{i \in I} |c_i|^2 < \infty$, the sum $\sum_{i \in I} c_i e_i$ over the countably many nonzero $c_i$ has a meaning.

## Complete orthonormal systems

::: definition def:hilb-complete-system (Complete orthonormal system)
An orthonormal family $(e_i)_{i \in I}$ in a Hilbert space $H$ is a **complete orthonormal system** if the only vector orthogonal to each $e_i$ is $0$.
:::

::: lean def:hilb-complete-system
:::

By @prop:hilb-perp-perp, the family is complete if and only if the finite combinations of the $e_i$ are dense in $H$. Other names are orthonormal basis and Hilbert basis, although most vectors are infinite sums of the $e_i$. In $\ell^2$, the unit vectors form a complete orthonormal system: if $\langle e_k, x \rangle = x_k = 0$ for all $k$, then $x = 0$. The family $e_2, e_3, \ldots$ is not complete, since $e_1$ is orthogonal to it.

::: theorem thm:hilb-parseval (Parseval's identity)
Let $(e_i)_{i \in I}$ be an orthonormal family in a Hilbert space $H$. The following are equivalent.

1. The family is complete.
2. Each $x \in H$ is the sum $x = \sum_{i \in I} \langle e_i, x \rangle e_i$.
3. Each $x \in H$ has $\lVert x \rVert^2 = \sum_{i \in I} |\langle e_i, x \rangle|^2$.
4. Each $x, y \in H$ have $\langle x, y \rangle = \sum_{i \in I} \overline{\langle e_i, x \rangle} \, \langle e_i, y \rangle$.
:::

::: proof
Suppose 1, and let $x \in H$. By @prop:hilb-bessel and @lem:hilb-series, the sum $y = \sum_i \langle e_i, x \rangle e_i$ exists. For each $j$, the continuity of the inner product gives $\langle e_j, y \rangle = \langle e_j, x \rangle$. So $x - y$ is orthogonal to each $e_j$, and $x = y$. This is 2.

Suppose 2. Let $S_n$ and $T_n$ be partial sums of the series of $x$ and $y$, over the same growing finite sets of indices that contain the nonzero coefficients of both. Then $\langle S_n, T_n \rangle$ is a finite sum of the products $\overline{\langle e_i, x \rangle} \langle e_i, y \rangle$, and it tends to $\langle x, y \rangle$. This is 4. Statement 3 is 4 with $y = x$. Last, suppose 3, and let $x$ be orthogonal to each $e_i$. Then $\lVert x \rVert^2 = 0$, so the family is complete.
:::

::: lean thm:hilb-parseval
:::

The equality in part 3, and its form in part 4, is **Parseval's identity**. Part 2 is the expansion of $x$, with the Fourier coefficients $\langle e_i, x \rangle$ of A1.

For a complete family, the theorem and @lem:hilb-series together say that the map $x \mapsto (\langle e_i, x \rangle)_{i \in I}$ is a linear bijection from $H$ onto $\ell^2(I)$, the space of the families $(c_i)_{i \in I}$ with $\sum |c_i|^2 < \infty$. It keeps inner products, by part 4. Such a map is unitary, as in A2.

## Each Hilbert space has a complete system

::: proposition prop:hilb-zorn (Existence of complete systems)
Each orthonormal family in a Hilbert space $H$ is part of a complete orthonormal system. In particular, each Hilbert space $H \ne \{0\}$ has a complete orthonormal system.
:::

::: proof
Let $\mathcal{E}$ be an orthonormal set in $H$. Order the orthonormal sets that contain $\mathcal{E}$ by inclusion. The union of a chain of such sets is orthonormal, since any two of its vectors lie in one set of the chain. By Zorn's lemma (@thm:fld-zorn) there is a maximal orthonormal set $\mathcal{B} \supseteq \mathcal{E}$. If $x \ne 0$ were orthogonal to all of $\mathcal{B}$, then $\mathcal{B} \cup \{ x / \lVert x \rVert \}$ would be a larger orthonormal set. So $\mathcal{B}$ is complete. For $H \ne \{0\}$, start with $\mathcal{E} = \{ x / \lVert x \rVert \}$ for some $x \ne 0$.
:::

::: lean prop:hilb-zorn
:::

The proof gives no formula. In practice a complete system comes from the Gram-Schmidt process. Let $x_1, x_2, \ldots$ be linearly independent vectors whose finite combinations are dense in $H$. The Gram-Schmidt process (@alg:cip-gram-schmidt) gives an orthonormal sequence $(e_n)$ with $\operatorname{span}\{e_1, \dots, e_n\} = \operatorname{span}\{x_1, \dots, x_n\}$ for each $n$. So the finite combinations of the $e_n$ are dense, and $(e_n)$ is complete.

## The Legendre polynomials

Take $x^0, x^1, x^2, \ldots$ in $L^2[-1, 1]$. The Gram-Schmidt process without division gives orthogonal polynomials $v_0, v_1, v_2, \ldots$, where $v_n$ is $x^n$ plus terms of lower degree. The polynomials of degree less than $n$ are the span of $v_0, \dots, v_{n-1}$, so $v_n$ is orthogonal to each of them. This property fixes $v_n$ up to a scalar. Let $w$ have degree at most $n$ and be orthogonal to the polynomials of degree less than $n$, and let $c$ be its coefficient of $x^n$. Then $w - c v_n$ has degree less than $n$ and is orthogonal to itself, so $w = c v_n$.

The polynomial $v_n$ changes sign at $n$ points of $(-1, 1)$. If it changed sign only at $t_1, \dots, t_k$ with $k < n$, then $v_n (x - t_1) \cdots (x - t_k)$ would have one sign and a nonzero integral, against $v_n \perp (x - t_1) \cdots (x - t_k)$. So all the roots of $v_n$ lie in $(-1, 1)$, and $v_n(1) > 0$. The Legendre polynomial $P_n$ is $v_n / v_n(1)$. The left panel of @fig:hilb-legendre shows $P_0, \dots, P_5$. For example, $v_2 = x^2 - \frac13$ gives $P_2 = \frac12 (3 x^2 - 1)$, and the Go function below gives $P_4 = \frac18 (35 x^4 - 30 x^2 + 3)$. The norms are $\lVert P_n \rVert^2 = \frac{2}{2n + 1}$. See also N4 and C1, where Rodrigues's formula gives these norms and a recurrence (@thm:frob-legendre-orthogonal, @eq:frob-legendre-norm, @eq:bap-legendre).

::: algorithm alg:hilb-gram-schmidt (Gram-Schmidt on the monomials)
1. given $n$
2. for $k = 0, \dots, n$
3. | let $w = x^k$
4. | for $j = 0, \dots, k - 1$
5. | | let $w = w - \frac{\langle v_j, w \rangle}{\langle v_j, v_j \rangle} v_j$
6. | let $v_k = w$
7. return $v_0, \dots, v_n$
:::

The inner products $\langle x^i, x^j \rangle$ are fractions, so the Go function works with exact fractions. A polynomial is the list of its coefficients from the constant term up.

```go file=examples/N7/hilbert/hilbert.go region=gram-schmidt
for k := 0; k <= n; k++ {
    w := make([]*big.Rat, k+1) // w = x^k
    for i := range w {
        w[i] = new(big.Rat)
    }
    w[k].SetInt64(1)
    for _, u := range v {
        c := new(big.Rat).Quo(Inner(u, w), Inner(u, u))
        for i := range u { // w = w - c u
            w[i].Sub(w[i], new(big.Rat).Mul(c, u[i]))
        }
    }
    v = append(v, w)
}
```

::: proposition prop:hilb-legendre (The Legendre system is complete)
The functions $q_n = v_n / \lVert v_n \rVert$, $n \ge 0$, form a complete orthonormal system of $L^2[-1, 1]$.
:::

::: proof
The $v_n$ are orthogonal, so the $q_n$ are orthonormal. The span of $q_0, \dots, q_n$ is the span of $1, x, \dots, x^n$, so the finite combinations of the $q_n$ are the polynomials. Let $f \in L^2[-1, 1]$ and $\varepsilon > 0$. By @thm:lsp-dense there is a continuous $g$ on $[-1, 1]$ with $\lVert f - g \rVert_2 < \varepsilon$. Take $g$ with compact support in $\mathbb{R}$ and cut it down to $[-1, 1]$. By Weierstrass's theorem (@thm:sw-weierstrass) there is a polynomial $p$ with $|g - p| < \varepsilon$ on $[-1, 1]$, so $\lVert g - p \rVert_2 \le \sqrt2 \, \varepsilon$. So the polynomials are dense, and the system is complete.
:::

::: lean prop:hilb-legendre
:::

By the norms of the $P_n$, $q_n = \sqrt{(2n + 1)/2} \, P_n$.

::: example ex:hilb-legendre-abs (The Legendre series of $|x|$)
Let $f(x) = |x|$. Its coefficient on $P_n$ is $a_n = \langle P_n, f \rangle / \lVert P_n \rVert^2 = \frac{2n + 1}{2} \int_{-1}^{1} P_n f$. Since $f$ is even, $a_n = 0$ for odd $n$. For example
$$ a_0 = \frac12 \int_{-1}^{1} |x| \, dx = \frac12 , \qquad a_2 = \frac52 \cdot 2 \int_0^1 \frac{3 x^3 - x}{2} \, dx = \frac58 . $$
So the projection on the polynomials of degree at most $2$ is $\frac12 + \frac58 \cdot \frac12 (3 x^2 - 1) = \frac{3}{16} + \frac{15}{16} x^2$, the $p$ of @ex:hilb-best-quadratic, with no linear system. The next coefficients are $a_4 = -\frac{3}{16}$, $a_6 = \frac{13}{128}$, $a_8 = -\frac{17}{256}$ and $a_{10} = \frac{49}{1024}$.

The projection $p_n$ on the polynomials of degree at most $n$ has $\lVert f - p_n \rVert^2 = \frac23 - \sum_{k \le n} a_k^2 \lVert P_k \rVert^2$, by @thm:hilb-decomposition. So
$$ \lVert f - p_0 \rVert^2 = \frac23 - \frac14 \cdot 2 = \frac16 , \qquad \lVert f - p_2 \rVert^2 = \frac16 - \frac{25}{64} \cdot \frac25 = \frac{1}{96} . $$
The same steps give $\frac{1}{384}$ for $n = 4$ and $\frac{147}{524288}$ for $n = 10$, so $\lVert f - p_{10} \rVert \approx 0.0167$. By @thm:hilb-parseval, the errors tend to $0$.
:::

The other two panels of @fig:hilb-legendre show the projections $p_2$, $p_4$ and $p_{10}$, and the errors for $n = 0, 2, \dots, 10$. The error is largest near the corner of $|x|$ at $0$.

::: figure fig:hilb-legendre {fig=n7-hilb-legendre width=0.95}
Left: the Legendre polynomials $P_0, \dots, P_5$ on $[-1, 1]$. The polynomial $P_n$ has $n$ roots in $(-1, 1)$, and $P_n(1) = 1$. Middle: the function $|x|$ (black) and its projections $p_2$, $p_4$ and $p_{10}$ on the polynomials of degree at most $2$, $4$ and $10$. Right: the error $\lVert |x| - p_n \rVert_2$ for $n = 0, 2, \dots, 10$, from $\frac{1}{\sqrt 6} \approx 0.408$ down to $0.0167$.
:::

## Separable Hilbert spaces

A Hilbert space with a countable dense subset (@def:mtop-separable) is a **separable Hilbert space**. The spaces $\mathbb{K}^n$, $\ell^2$ and $L^2[-1, 1]$ are separable.

::: theorem thm:hilb-separable (Separable Hilbert spaces)
Let $H$ be a Hilbert space. Then $H$ is separable if and only if it has a countable complete orthonormal system. In this case there is a unitary map from $H$ onto $\mathbb{K}^n$ for some $n$, or onto $\ell^2$.
:::

::: lean thm:hilb-separable
:::

@exr:hilb-separable gives the proof. One direction applies the Gram-Schmidt process to a dense sequence. The other uses the finite combinations of the $e_k$ with rational coefficients.

So up to a unitary map there is only one separable Hilbert space of infinite dimension, $\ell^2$. The spaces $L^2[-1, 1]$, $L^2[0, 1]$ and $H_0^1$ are all copies of $\ell^2$. For $H_0^1$, the map $f \mapsto f'$ is an isometry into $L^2[0, 1]$, so $H_0^1$ is separable.

::: check chk:hilb-orthonormal
1. Does the series $\sum_k \frac1k e_k$ converge in $\ell^2$? Does $\sum_k \frac{1}{\sqrt k} e_k$ converge?
2. Find the coefficient of $P_1$ in the Legendre series of $e^x$ on $[-1, 1]$.
3. Let $(e_k)$ be a complete orthonormal system, and $x = \sum_k c_k e_k$, $y = \sum_k d_k e_k$. Give a formula for $\lVert x - y \rVert^2$ in terms of the $c_k$ and the $d_k$.
:::
