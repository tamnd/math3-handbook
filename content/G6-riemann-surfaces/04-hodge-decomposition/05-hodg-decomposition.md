---
title: The Hodge decomposition
---

By @prop:hodg-smooth-parts the three parts of a smooth form of finite norm in @eq:hodg-three-spaces are smooth forms. One step is left: a smooth element of the closure $E$ is $df$ for a function $f$ on all of $X$.

## Exact forms

::: lemma lem:hodg-exact (Smooth elements of E are exact) {lean="none: the proof needs the square integrable forms and the periods of closed forms on a surface, which Mathlib does not have"}
Let $X$ be a Riemann surface, compact or not, and let $e \in E$ be a smooth form on $X$. Then $e = dF$ for a smooth function $F$ on $X$.
:::

::: proof
Choose $f_n \in C^\infty_c(X)$ with $\| df_n - e \| \to 0$. The form $e$ is closed by @prop:hodg-smooth-parts. Cover $X$ by chart squares $S_i$, and let $F_i$ be a smooth function on $S_i$ with $dF_i = e$, by the Poincaré lemma (@thm:drc-poincare-lemma). We may take each $S_i$ inside a larger chart square on which $F_i$ is defined.

*A bound on a square.* Let $S$ be a square of side $s$ in the plane, and let $g$ be smooth on $\bar S$ with the mean value $c$. Then
$$ \int_S |g - c|^2 \, dA \le s^2 \int_S (|g_x|^2 + |g_y|^2) \, dA . $$ {#eq:hodg-poincare}
For $(x, y)$ and $(x', y')$ in $S$ go from the first point to the second along $(t, y)$ and then along $(x', t)$. By Cauchy-Schwarz for integrals
$$ |g(x, y) - g(x', y')|^2 \le 2 s \int |g_x(t, y)|^2 \, dt + 2 s \int |g_y(x', t)|^2 \, dt . $$
Integrate over both points. On the right the two integrals appear with the factor $2 s \cdot s^3$. On the left the integral is $2 s^2 \int_S |g - c|^2 \, dA$, since the cross terms of $g - c$ integrate to $0$. This is @eq:hodg-poincare.

*Constants.* Apply @eq:hodg-poincare to $g = f_n - F_i$ on $S_i$. The right side tends to $0$, since $\int_{S_i} (df_n - e) \wedge \star \overline{(df_n - e)} \le \| df_n - e \|^2$ by Step 5 of the proof of @thm:hodg-weyl. So there are constants $c_{n, i}$ with
$$ \int_{S_i} |f_n - F_i - c_{n, i}|^2 \, dA \to 0 \qquad (n \to \infty) . $$ {#eq:hodg-local-constants}
Let $W$ be a small disc with closure in $S_i \cap S_j$. There the areas of the two charts differ by a bounded factor. On $W$, $F_i - F_j$ is a constant $k_W$, since $d(F_i - F_j) = 0$. By @eq:hodg-local-constants for $i$ and $j$, the constants $F_i + c_{n, i} - F_j - c_{n, j} = k_W + c_{n, i} - c_{n, j}$ tend to $0$. So $c_{n, i} - c_{n, j} \to - k_W$. The left side does not depend on $W$, so $F_i - F_j$ is one constant on all of $S_i \cap S_j$.

*Gluing.* Fix an index $0$. Since $X$ is connected, each $S_i$ is joined to $S_0$ by a chain of squares in which neighbours meet. So $c_{n, i} - c_{n, 0}$ converges to a number $c_i$. On $S_i \cap S_j$ we get $F_i + c_i - F_j - c_j = \lim (F_i + c_{n, i} - F_j - c_{n, j}) = 0$. So the functions $F_i + c_i$ fit together to a smooth function $F$ on $X$ with $dF = e$.
:::

## The theorem

::: theorem thm:hodg-decomposition (Hodge decomposition) {lean="none: the proof needs the lemma of Weyl and the square integrable forms on a surface, which Mathlib does not have"}
Let $X$ be a Riemann surface, and let $\mathcal{H}(X)$ be the space of the harmonic differentials of finite norm on $X$.

1. $L^2(X) = E \oplus E^\star \oplus \mathcal{H}(X)$, with three orthogonal closed subspaces.
2. For each smooth $1$-form $\omega$ on $X$ with $\| \omega \| < \infty$ there are smooth functions $f$ and $g$ on $X$ and an $h \in \mathcal{H}(X)$ with
$$ \omega = h + df + \star dg , \qquad df \in E , \quad \star dg \in E^\star . $$ {#eq:hodg-decomposition}
The forms $h$, $df$ and $\star dg$ are unique, and $\| \omega \|^2 = \| h \|^2 + \| df \|^2 + \| \star dg \|^2$.
3. In part 2, $\omega$ is closed if and only if $\star dg = 0$, and $\star \omega$ is closed if and only if $df = 0$.
:::

::: proof
1. This is @eq:hodg-three-spaces with @thm:hodg-weyl.
2. Let $e$, $e^\star$ and $h$ be the parts of $\omega$. By @prop:hodg-smooth-parts with $U = X$, $e$ and $e^\star$ are smooth. By @lem:hodg-exact, $e = df$. The form $\star e^\star$ is a smooth element of $E$, so $\star e^\star = - dg$ for a smooth $g$, and $e^\star = - \star \star e^\star = \star dg$. The parts are unique and orthogonal.
3. If $\star dg = 0$, then $\omega = h + df$ is closed. If $\omega$ is closed, it is orthogonal to $E^\star$ by @eq:hodg-by-parts, so its part $\star dg$ is $0$. For the second statement apply this to $\star \omega = \star h - dg + \star df$.
:::

On a compact surface every smooth form has finite norm, and $C^\infty_c(X)$ is the space of all smooth functions. The splitting @eq:hodg-decomposition of all smooth $1$-forms is then the **Hodge decomposition on a compact surface**.

::: proposition prop:hodg-closed-split (Closed forms) {lean="none: the proof uses the Hodge decomposition on a surface, which Mathlib does not have"}
Let $X$ be a compact Riemann surface and $\omega$ a closed $1$-form on $X$. There is exactly one harmonic differential $h$ for which $\omega - h$ is exact. Among all forms $\omega + df$ with $f$ smooth, $h$ has the least norm.
:::

::: proof
*Existence.* By @thm:hodg-decomposition, $\omega = h + df$.

*Uniqueness.* If $\omega - h$ and $\omega - h'$ are exact, then the harmonic differential $h - h'$ is $dF$ for a smooth $F$. Then $d \star dF = 0$, so $F$ is harmonic on the compact surface $X$, and it is constant by @lem:hodg-harmonic-constant. So $h = h'$.

*Norm.* Each $\omega + df_1$ is $h + df_2$ with $df_2 \in E$, so its norm squared is $\| h \|^2 + \| df_2 \|^2 \ge \| h \|^2$.
:::

Compactness is needed for the uniqueness. On the unit disc $\mathbb{D}$ the form $dz$ is harmonic, it has the norm $\sqrt{2 \pi}$, and it is exact. So an exact harmonic form need not be $0$, and $dz$ is not in the space $E$ of $\mathbb{D}$.

## The dimension

::: theorem thm:hodg-dimension (Harmonic differentials and genus) {lean="none: the proof needs the Hodge decomposition and the genus of a surface, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g$.

1. Each class in $H^1(X; \mathbb{C})$ contains exactly one harmonic differential, and $\dim_{\mathbb{C}} \mathcal{H}(X) = 2g$.
2. $\mathcal{H}(X) = \Omega(X) \oplus \overline{\Omega(X)}$, an orthogonal sum, and $\dim_{\mathbb{C}} \Omega(X) = g$.
3. Each homomorphism $H_1(X, \mathbb{Z}) \to \mathbb{C}$ gives the periods of exactly one form $\alpha + \bar\beta$ with $\alpha, \beta \in \Omega(X)$.
:::

::: proof
1. The first statement is @prop:hodg-closed-split. So $\mathcal{H}(X) \to H^1(X; \mathbb{C})$ is an isomorphism. The complex dimension of the right side is the real dimension of $H^1(X)$. By de Rham's theorem (@thm:drc-de-rham) this is the rank of $H_1(X, \mathbb{Z})$, which is $2g$ by @eq:rsurf-euler-genus.
2. By @prop:hodg-harmonic-split each harmonic differential is $\alpha + \bar\beta$ in exactly one way. The two parts are orthogonal by @prop:sdf-orthogonal. Conjugation maps $\Omega(X)$ to $\overline{\Omega(X)}$ and takes a basis to a basis. So both spaces have the same dimension $d$, and $2d = 2g$.
3. By de Rham's theorem each homomorphism is the period map of a closed form, whose class is unique by @thm:sdf-period-map. By part 1 the class contains exactly one harmonic differential, and part 2 gives $\alpha$ and $\beta$.
:::

G4 states de Rham's theorem without proof. We use it for the dimension of $H^1(X)$ and for the existence of a closed form with given periods, and nowhere else in the existence proofs.

So the topology of $X$ fixes the number of holomorphic differentials. The genus $0$ gives $\Omega(\mathbb{P}^1) = 0$, and a torus has $\Omega = \mathbb{C} \, dz$. The surface $X_{a, b}$ of @ex:hodg-l-shape has a holomorphic differential that is not a multiple of $dz$. On a hyperelliptic surface the $g$ differentials $x^k \, dx/y$, $0 \le k \le g - 1$, are a basis, since they are independent (@prop:sdf-hyperelliptic-differentials). For $y^2 = x^5 - 1$ they are $dx/y$ and $x \, dx/y$.

::: corollary cor:hodg-dbar (When a form is ∂̄f) {lean="none: the proof needs the Hodge decomposition and the Dolbeault operators on a surface, which Mathlib does not have"}
Let $X$ be a compact Riemann surface and $\eta$ a smooth form of type $(0, 1)$ on $X$. Then $\eta = \bar\partial f$ for a smooth function $f$ on $X$ if and only if $\int_X \eta \wedge \omega = 0$ for all $\omega \in \Omega(X)$.
:::

::: proof
For $\omega \in \Omega(X)$ and smooth $f$, $\bar\partial f \wedge \omega = df \wedge \omega = d(f \omega)$, since $\partial f \wedge \omega = 0$ and $d\omega = 0$. So $\int_X \bar\partial f \wedge \omega = 0$ by Stokes's theorem.

Conversely, take the parts of type $(0, 1)$ in $\eta = h + df_1 + \star df_2$. The part of $h$ is $\bar\theta$ with $\theta \in \Omega(X)$, and $\star$ multiplies the part $\bar\partial f_2$ of $df_2$ by $i$. So $\eta = \bar\theta + \bar\partial (f_1 + i f_2)$. If $\int_X \eta \wedge \theta = 0$, then $\int_X \bar\theta \wedge \theta = 0$ by the first part. But $i \int_X \theta \wedge \bar\theta = \| \theta \|^2$ by @thm:sdf-positivity, so $\theta = 0$.
:::

So the forms of type $(0, 1)$ modulo the $\bar\partial f$ form a space of dimension $g$. Chapter 6 uses this count for the Riemann-Roch theorem.

## A discrete model

The same algebra works on a surface that is glued from squares. Let $N_0$, $N_1$ and $N_2$ be the numbers of vertices, edges and squares, with a direction for each edge. A discrete function has a value at each vertex and a discrete $1$-form a value on each edge. Let $d_0$ take a function $f$ to its differences $f(\text{end}) - f(\text{start})$ along the edges, and let $d_1$ take a $1$-form to its signed sums round the squares. Then $d_1 d_0 = 0$. With the usual inner product of $\mathbb{R}^{N_1}$, the subspaces $\operatorname{im} d_0$ and $\operatorname{im} d_1^{\mathsf T}$ are orthogonal, and what is orthogonal to both is $\ker d_1 \cap \ker d_0^{\mathsf T}$, the discrete harmonic forms. So

$$ \mathbb{R}^{N_1} = \operatorname{im} d_0 \oplus \operatorname{im} d_1^{\mathsf T} \oplus (\ker d_1 \cap \ker d_0^{\mathsf T}) . $$ {#eq:hodg-discrete}

On a compact connected oriented surface, $\ker d_0$ and $\ker d_1^{\mathsf T}$ are the constants. So the ranks are $N_0 - 1$ and $N_2 - 1$, and the harmonic forms have dimension $N_1 - (N_0 - 1) - (N_2 - 1) = 2 - \chi = 2g$.

::: algorithm alg:hodg-discrete-hodge (Discrete harmonic 1-forms)
Input: a surface glued from squares, given by the four directed sides of each square and the two ends of each edge. Output: the dimension of the space of discrete harmonic $1$-forms.

1. Build the matrices $d_0$ of size $N_1 \times N_0$ and $d_1$ of size $N_2 \times N_1$, and check that $d_1 d_0 = 0$.
2. Stack $d_1$ on $d_0^{\mathsf T}$ to a matrix $M$ with $N_1$ columns.
3. Compute the rank $r$ of $M$ by elimination with exact fractions. Return $N_1 - r$.
:::

::: lean alg:hodg-discrete-hodge
:::

```go file=examples/G6/harmonic/harmonic.go region=hodge
// HarmonicDim returns the dimension of the space of the discrete harmonic
// 1-forms: the number of edges minus the rank of d_1 stacked on the
// transpose of d_0.
func HarmonicDim(s Surface) (int, error) {
    m := make([][]*big.Rat, len(s.Squares)+s.Vertices)
    for i := range m {
        m[i] = make([]*big.Rat, len(s.Edges))
        for e := range m[i] {
            m[i][e] = new(big.Rat)
        }
    }
    add := func(row, e int, v int64) {
        m[row][e].Add(m[row][e], big.NewRat(v, 1))
    }
    for i, sq := range s.Squares {
        sum := make([]int, s.Vertices) // d_0^T applied to row i of d_1
        for _, k := range sq {
            e, sign := k, 1
            if k < 0 {
                e, sign = ^k, -1
            }
            add(i, e, int64(sign))
            sum[s.Edges[e][1]] += sign
            sum[s.Edges[e][0]] -= sign
        }
        for _, v := range sum {
            if v != 0 {
                return 0, fmt.Errorf("harmonic: the sides of square %d do not close up", i)
            }
        }
    }
    for e, ends := range s.Edges {
        add(len(s.Squares)+ends[1], e, 1)
        add(len(s.Squares)+ends[0], e, -1)
    }
    return len(s.Edges) - rank(m), nil
}
```

On the $n \times n$ grid of the torus, $N_0 = N_2 = n^2$ and $N_1 = 2n^2$, so the dimension is $2n^2 - 2(n^2 - 1) = 2$. On the surface $X_{1, 1}$ of @ex:hodg-l-shape, with each unit square cut into $k^2$ squares, $N_1 = 6k^2$, $N_2 = 3k^2$ and $N_0 = 3k^2 - 2$. The dimension is $6k^2 - (3k^2 - 3) - (3k^2 - 1) = 4$. The tests of the package confirm both.

::: check chk:hodg-decomposition
1. Find the harmonic differential in the class of $\omega = (1 + \cos 2 \pi x) \, dx + 2 \, dy$ on the square torus, and its norm.
2. Show with $dz$ that part 1 of @thm:hodg-dimension fails for the noncompact surface $\mathbb{D}$. What do the three parts say for $\mathbb{P}^1$?
3. On the sphere glued from the six squares of a cube, compute the dimension of the discrete harmonic $1$-forms.
:::
