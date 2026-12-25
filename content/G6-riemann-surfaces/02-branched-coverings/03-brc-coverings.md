---
title: Branched coverings and monodromy
---

Away from its branch points, a nonconstant holomorphic map of compact surfaces is a covering map in the sense of G5. So a loop that avoids the branch points permutes the points of a fibre. This section shows that these permutations decide how the sheets meet over each branch point.

## Coverings off the branch points

::: definition def:brc-branched-covering (Branched covering)
Let $X$ and $Y$ be compact Riemann surfaces. A **branched covering** of $Y$ is a nonconstant holomorphic map $f \colon X \to Y$. Its number of sheets is $\deg f$, and its branch locus is the finite set $B \subset Y$ of its branch points.
:::

::: lean def:brc-branched-covering
:::

Since $B$ is finite and $X$ and $Y$ are connected surfaces, the sets $Y \setminus B$ and $X \setminus f^{-1}(B)$ are connected and open.

::: proposition prop:brc-covering-off-branch (A covering off the branch points) {lean="none: the proof uses the degree of a holomorphic map between compact surfaces, which Mathlib does not have"}
Let $f \colon X \to Y$ be a branched covering of degree $n$ with branch locus $B$. Then $f$ restricts to a covering map $X \setminus f^{-1}(B) \to Y \setminus B$ with $n$ sheets, in the sense of @def:covr-covering.
:::

::: proof
Let $q \in Y \setminus B$, with fibre $\{ p_1, \dots, p_r \}$. Each $e_{p_i}$ is $1$, so $r = n$. Take the sets $U_i$ and $V$ of the proof of @thm:brc-degree, with $V$ an open disc in the chart $w$ that contains no point of $B$. Each $k_i$ is $1$, so $f$ maps $U_i \cap f^{-1}(V)$ homeomorphically onto $V$. These $n$ sets are disjoint, and their union is $f^{-1}(V)$. So $V$ is evenly covered.
:::

Over a small disc round a branch point the picture is the one of @fig:brc-opening, repeated. Let $b \in B$, with a chart $w$ at $b$, $w(b) = 0$, and let $D$ be the disc $|w| < \delta$, with no other point of $B$. If $\delta$ is small, the proof of @thm:brc-degree gives
$$ f^{-1}(D) = U_1 \sqcup \dots \sqcup U_r , $$ {#eq:brc-over-disc}
where $U_i$ is a disc round the point $p_i$ over $b$ with a chart $z_i$, and $f$ is $z_i \mapsto z_i^{k_i}$ on $U_i$, with $k_i = e_{p_i}$.

## Monodromy

Fix a basepoint $y_0 \in Y \setminus B$, and number the points of its fibre $F = f^{-1}(y_0)$ as $1, \dots, n$. For a loop $\gamma$ in $Y \setminus B$ at $y_0$ and a point $x \in F$, let $x \cdot [\gamma]$ be the end of the lift of $\gamma$ that starts at $x$ (@cor:covr-path-lifting). By @eq:covr-fiber-action this is a right action of $\pi_1(Y \setminus B, y_0)$ on $F$. We let permutations act on the right too, and write $x^\sigma$ for the image of $x$ under $\sigma$. A product $\sigma \tau$ means $\sigma$ first, then $\tau$.

::: definition def:brc-monodromy (Monodromy)
The **monodromy representation** of $f$ is the homomorphism
$$ \rho \colon \pi_1(Y \setminus B, y_0) \to S_n , \qquad x^{\rho [\gamma]} = x \cdot [\gamma] . $$ {#eq:brc-monodromy}
Its image is the **monodromy group** of $f$.
:::

::: lean def:brc-monodromy
:::

Since a product of loops lifts to the product of the lifts, $\rho([\gamma][\delta]) = \rho[\gamma] \, \rho[\delta]$. Another numbering of $F$ conjugates $\rho$ by one permutation. So does a path to another basepoint, by lifting. The monodromy group is transitive, since $X \setminus f^{-1}(B)$ is path-connected, as in the proof of @prop:covr-sheets.

Now let $Y = \mathbb{P}^1$ and $B = \{ b_1, \dots, b_m \}$. Choose disjoint closed discs $D_i$ round the $b_i$, and arcs $c_i$ from $y_0$ to a point of the circle $\partial D_i$. The arcs meet only at $y_0$, they leave $y_0$ in the order $c_1, \dots, c_m$ counterclockwise, and they meet the discs only at their ends. Let $\gamma_i$ be the loop that runs along $c_i$, once round $\partial D_i$ counterclockwise, and back along $c_i$. These are standard loops for $B$ (@fig:brc-monodromy). The local monodromy at $b_i$ is $\sigma_i = \rho[\gamma_i]$.

::: proposition prop:brc-monodromy-product (Local monodromy) {lean="none: Mathlib does not make the Riemann sphere a complex manifold and has no generators of the fundamental group of a punctured sphere"}
Let $f \colon X \to \mathbb{P}^1$ be a branched covering of degree $n$ with branch locus in $B = \{ b_1, \dots, b_m \}$, and let $\sigma_1, \dots, \sigma_m$ be its local monodromies.

1. The permutation $\sigma_i$ has one cycle for each point $p$ over $b_i$, of length $e_p$.
2. $\sigma_1 \sigma_2 \cdots \sigma_m = 1$.
3. The permutations $\sigma_1, \dots, \sigma_m$ generate the monodromy group, so they generate a transitive subgroup of $S_n$.
:::

::: proof
1. Take $D_i$ inside a disc $D$ as in @eq:brc-over-disc, and let $y_1$ be the end of $c_i$, with $w(y_1) = c \ne 0$. In $U_j$ the points over $y_1$ are the $k_j$ roots of $z_j^{k_j} = c$. As $w$ runs round the circle $|w| = |c|$, the lift from the root $a$ runs to $a e^{2 \pi i / k_j}$. So the loop round $\partial D_i$ permutes the fibre over $y_1$ with one cycle of length $k_j$ for each $j$. Lifting $c_i$ carries the fibre over $y_0$ to the fibre over $y_1$, so $\sigma_i$ is conjugate to this permutation and has the same cycle lengths.

2. Let $E$ be a closed disc in $\mathbb{P}^1$ that contains the $D_i$ and the arcs, with $y_0$ on its boundary circle. The loop $\gamma_1 \cdots \gamma_m$ is homotopic in $E \setminus B$ to the boundary of $E$, run once from $y_0$: push it outward across the regions of $E$ between consecutive arcs. The boundary of $E$ is also the boundary of the closed disc $\mathbb{P}^1 \setminus \operatorname{int} E$, which contains no point of $B$. So it is nullhomotopic in $\mathbb{P}^1 \setminus B$, and $\sigma_1 \cdots \sigma_m = \rho(1) = 1$.

3. The set $\mathbb{P}^1 \setminus B$ is homeomorphic to the plane minus $m - 1$ points, by a Möbius map that sends $b_m$ to $\infty$. As in @ex:svk-figure-eight, the plane minus $m - 1$ points has a free fundamental group, generated by loops round the points one at a time (@prop:svk-wedge). Up to homotopy these loops are $\gamma_1, \dots, \gamma_{m-1}$, so the $\sigma_i$ generate the image of $\rho$.
:::

The proof shows more: $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ is free on $\gamma_1, \dots, \gamma_{m-1}$, and $\gamma_m = (\gamma_1 \cdots \gamma_{m-1})^{-1}$. Part 1 holds for any $Y$: the cycle type of the local monodromy at $b$ lists the multiplicities over $b$.

::: figure fig:brc-monodromy {fig=g6-brc-monodromy width=0.62}
The six branch points of $x$ on the surface of $y^2 = x^5 - 1$, seen in the plane of $x$: the fifth roots of unity, and $\infty$ outside the drawing. The standard loops $\gamma_1, \dots, \gamma_5$ from $y_0 = 0$ go round the roots, and $\gamma_6$ goes round $\infty$. Each swaps the two values of $y$.
:::

::: example ex:brc-monodromy-examples (Monodromy of the four maps)
For $z \mapsto z^n$, with $B = \{ 0, \infty \}$ and the fibre over $1$ numbered by $\zeta^j \mapsto j + 1$, the loop round $0$ gives the $n$-cycle $\sigma_0 = (1 \, 2 \, \cdots \, n)$, as in Section 2.1. Part 2 gives $\sigma_\infty = \sigma_0^{-1}$.

For $x$ on the surface of $y^2 = x^5 - 1$, the fibre over $y_0 = 0$ is $\{ (0, i), (0, -i) \}$. Over each of the six branch points there is one point with $e = 2$, so each $\sigma_i$ is the transposition $(1 \, 2)$, and indeed $(1 \, 2)^6 = 1$. The function $\wp$ also has $\sigma_i = (1 \, 2)$, at four branch points.

For the Fermat curve $C_d$, the fibre over $x = 0$ is $\{ (0 : \omega^j : 1) \}$ with $\omega = e^{2 \pi i / d}$. Near $x = \zeta$ with $\zeta^d = 1$, the function $1 - x^d$ has a simple zero. So along $\gamma_k$ round $\zeta^k$ the value $y = (1 - x^d)^{1/d}$ is multiplied by $\omega$. Each $\sigma_k$ is the shift $j \mapsto j + 1$ modulo $d$, a $d$-cycle, and the product of the $d$ shifts is $1$.
:::

The Go package `monodromy` computes these permutations by following the roots $y$ of $F(x, y) = 0$ along the loops $\gamma_i$, with the continuation of @alg:rsurf-continue.

::: algorithm alg:brc-monodromy (Monodromy by continuation) {lean="none: the proof that the method is correct needs bounds on the distance between the roots along the path, which Mathlib does not have"}
Input: a polynomial $F(x, y)$ of degree $n$ in $y$, a basepoint $x_0$, and a polygonal loop $\gamma$ at $x_0$ that avoids the branch values.

1. Compute the $n$ roots $y_1, \dots, y_n$ of $F(x_0, y) = 0$, and set $Y_j = y_j$.
2. Walk along $\gamma$ in steps from $x$ to $x'$, short enough that the roots move less than half their least distance. At each step replace each $Y_j$ by the root of $F(x', y) = 0$ nearest to it, refined by Newton's method.
3. At the end, $Y_j$ is a root $y_{\sigma(j)}$ of $F(x_0, y) = 0$. Output the permutation $j \mapsto \sigma(j)$.
:::

```go file=examples/G6/monodromy/monodromy.go region=loop
// Monodromy follows the roots of F(x, y) = 0 along the closed polygon
// loop[0], loop[1], ..., loop[0] and returns the permutation sigma with
// sigma[j] = k when the root roots[j] at loop[0] ends at roots[k].
func Monodromy(F Curve, loop []complex128) (sigma []int, roots []complex128, err error) {
    roots, err = Roots(F(loop[0]))
    if err != nil {
        return nil, nil, err
    }
    Y := append([]complex128(nil), roots...)
    for s := range loop {
        p, q := loop[s], loop[(s+1)%len(loop)]
        for t, h := 0.0, 1.0/16; t < 1; {
            h = math.Min(h, 1-t)
            a := F(p + complex(t+h, 0)*(q-p))
            Z, ok := make([]complex128, len(Y)), true
            for j := range Y {
                Z[j], ok = newton(a, Y[j])
                if !ok || cmplx.Abs(Z[j]-Y[j]) >= minDist(Y)/2 {
                    ok = false
                    break
                }
            }
            if !ok {
                if h /= 2; h < 1e-12 {
                    x := p + complex(t, 0)*(q-p)
                    return nil, nil, fmt.Errorf("monodromy: the loop meets a branch value near %v", x)
                }
                continue
            }
            Y, t, h = Z, t+h, 2*h
        }
    }
    return match(Y, roots)
}
```

::: check chk:brc-coverings
1. Over which points is $z \mapsto z^2 + 1/z^2$ of @chk:brc-degree a covering map? What are the cycle types of its local monodromies?
2. A branched covering of degree $3$ of $\mathbb{P}^1$ has local monodromies $(1 \, 2)$, $(2 \, 3)$ and $\sigma_3$. Find $\sigma_3$ and the multiplicities over the third branch point.
3. Why is the monodromy group of a branched covering of degree $n$ with $m = 2$ branch points cyclic?
:::
