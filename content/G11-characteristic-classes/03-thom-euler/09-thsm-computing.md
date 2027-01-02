---
title: Computing with the Euler class
---

This section computes Euler numbers and cohomology groups in examples. Over a surface we count the zeros of a section, also zeros that are not transverse. For a sphere bundle we split the Gysin sequence into short pieces. The code is the Go package `examples/G11/gysin`, with tests, and the command `gysin/cmd/gysintable` prints the table below.

## Isolated zeros

Let $M$ be a closed oriented smooth manifold of dimension $n \geq 2$, and let $E$ be an oriented bundle of rank $n$ over $M$. Let $s$ be a continuous section of $E$, and let $z$ be an isolated zero of $s$. Take a positive chart $\phi$ at $z$ and an oriented trivialization $h$ of $E$ near $z$, and let $F(x) = \mathrm{pr}_2 \, h(s(\phi^{-1}(x)))$. Let $B$ be a closed ball with the centre $\phi(z)$ in which $F$ has no other zero. The *index* of $s$ at $z$ is
$$ \operatorname{ind}_z(s) = \deg \Bigl( \frac{F}{|F|} \colon \partial B \to S^{n-1} \Bigr) , $$ {#eq:thsm-index}
with $\partial B$ oriented as the boundary of $B$. For $E = TM$, with the coordinate frame of $\phi$ as $h$, this is the index of @def:oint-index.

The number does not depend on the radius of $B$, by the homotopy that shrinks the radius. It does not depend on $h$ either. Another oriented trivialization gives $F'(x) = g(x) F(x)$, where $g$ takes values in the group $\mathrm{GL}_n^+(\mathbb{R})$ of the matrices with positive determinant. On $\partial B$ the maps $g(\phi(z) + t(x - \phi(z))) F(x)$ for $t \in I$ join $g(\phi(z)) F$ to $F'$, and they have no zeros. By part 2 of @lem:clsp-groups a path in $\mathrm{GL}_n^+(\mathbb{R})$ joins $g(\phi(z))$ to $I$, so it joins $g(\phi(z)) F$ to $F$. Homotopic maps $\partial B \to S^{n-1}$ have the same degree, by part 2 of @thm:oint-hopf-degree.

::: proposition prop:thsm-index (Isolated zeros) {lean="none: Mathlib has no singular cohomology and no degree of maps between spheres"}
Let $M$ be a closed oriented smooth manifold of dimension $n \geq 2$, and let $E$ be an oriented bundle of rank $n$ over $M$. Let $s$ be a continuous section of $E$ with finitely many zeros. Then
$$ \langle e(E), [M] \rangle = \sum_{s(z) = 0} \operatorname{ind}_z(s) . $$ {#eq:thsm-index-sum}
:::

::: proof
*A smooth bundle.* By part 2 of @prop:clsp-smooth there is an isomorphism $\psi$ from $E$ onto a smooth bundle $E'$, and we orient $E'$ by $\psi$. Then $e(E') = e(E)$ by part 1 of @prop:thsm-euler. The section $\psi s$ has the same zeros as $s$, and in the trivializations $h \psi^{-1}$ it has the same maps $F$. So we can assume that $E$ is smooth. By @prop:clsp-metric it has a metric. At each zero we take a smooth trivialization over a connected neighbourhood, and we change the sign of its first vector if it is not oriented.

*A smooth section.* Let $z_1, \dots, z_r$ be the zeros, with the charts $\phi_i$, the maps $F_i$ and the balls $B_i$ as above, such that the preimages of the balls are disjoint. By @lem:tgt-bump, applied to the interior of $B_i$, there is a smooth function $\rho_i$ on $B_i$ with $0 \leq \rho_i \leq 1$. It is $1$ on an open set $V_i$ that contains $\phi_i(z_i)$, and $0$ outside a compact subset of the interior of $B_i$. Let $K$ be the complement in $M$ of the sets $\phi_i^{-1}(V_i)$. It is compact, and $s$ has no zero on $K$, so $|s| \geq c$ on $K$ for a number $c > 0$.

Each point $x$ of $M$ has a neighbourhood with a smooth frame of $E$. The section $t_x$ with constant coefficients in this frame and with $t_x(x) = s(x)$ is smooth. The function $|t_x - s|$ is continuous and $0$ at $x$, so it is less than $c/2$ on an open neighbourhood $W_x$ of $x$. By @thm:pou-partition-exists there is a smooth partition of unity $(\psi_x)$ subordinate to the cover $(W_x)$. Then $t = \sum_x \psi_x t_x$ is a smooth section, and at each point
$$ |t - s| \leq \sum_x \psi_x \, |t_x - s| < c/2 . $$
So for $u \in I$ the sections $(1 - u) s + u t$ have no zero on $K$.

*A transverse section.* Let $T_i$ be the map of $t$ on $B_i$ in the trivialization at $z_i$. It has no zero on the compact set $B_i \setminus V_i$, so $|T_i| \geq c_i$ there for a number $c_i > 0$. By @cor:msrd-dense there is a regular value $y_i$ of $T_i$ on the interior of $B_i$ with $|y_i| < c_i$. Let $s'$ be the section with the map $T_i - \rho_i y_i$ on $B_i$ for each $i$, and equal to $t$ outside these balls. It is smooth, since $\rho_i = 0$ near $\partial B_i$. On $B_i \setminus V_i$ we have $|T_i - \rho_i y_i| \geq c_i - |y_i| > 0$, and $t$ has no zero on $K$. So the zeros of $s'$ lie in the sets $\phi_i^{-1}(V_i)$. There they are the points with $T_i = y_i$, and the derivative of $s'$ is $d T_i$, which is invertible there. So $s'$ is transverse to the zero section. Its zeros are isolated points of the compact set $M$, so they are finitely many.

*The count.* The chart and the trivialization at $z_i$ preserve the orientations. So the sign of a zero $p$ of $s'$ in @eq:thsm-zeros is the sign of $\det d(T_i)_{p}$. Apply @lem:oint-direction to the map $T_i - \rho_i y_i$ on $W = B_i$. Its part 2 gives these signs, and its part 1 shows that their sum is the degree of $(T_i - \rho_i y_i) / |T_i - \rho_i y_i|$ on $\partial B_i$. There $\rho_i = 0$, and the maps $(1 - u) F_i + u T_i$ join $F_i$ to $T_i$ without zeros, since $\partial B_i$ lies in $K$. By part 2 of @thm:oint-hopf-degree this degree is $\operatorname{ind}_{z_i}(s)$. So part 4 of @thm:thsm-zeros gives @eq:thsm-index-sum.
:::

The proof works with each choice of charts and trivializations at the zeros. Change the choice at one zero $z$ only. Both sums are $\langle e(E), [M] \rangle$, so the index at $z$ does not depend on the chart either. If $s$ is smooth and transverse to the zero section, part 2 of @lem:oint-direction gives $\operatorname{ind}_z(s) = \operatorname{sign} \det ds_z$, and the proposition is part 4 of @thm:thsm-zeros.

## Fields on the sphere

Let $S^2$ have the orientation as the boundary of the ball. We use two charts,
$$ z(x) = \frac{x_1 + i x_2}{1 + x_3} \ \text{ on } S^2 \setminus \{ -\mathbf{e}_3 \} , \qquad w(x) = \frac{x_1 - i x_2}{1 - x_3} \ \text{ on } S^2 \setminus \{ \mathbf{e}_3 \} . $$
On the overlap $z w = (x_1^2 + x_2^2)/(1 - x_3^2) = 1$. At $\mathbf{e}_3$ the chart $z$ maps the basis $\mathbf{e}_1, \mathbf{e}_2$ to $\tfrac12, \tfrac{i}{2}$, a positive basis of $\mathbb{C}$, and the outward normal $\mathbf{e}_3$ followed by $\mathbf{e}_1, \mathbf{e}_2$ is a positive basis of $\mathbb{R}^3$. So $z$ is positive at $\mathbf{e}_3$, and on its connected domain. At $-\mathbf{e}_3$ the basis $\mathbf{e}_1, \mathbf{e}_2$ is negative, and $w$ maps it to $\tfrac12, -\tfrac{i}{2}$, which is a negative basis of $\mathbb{C}$. So $w$ is also positive.

Let $p(z) = a_0 + a_1 z + a_2 z^2$ with complex coefficients, not all $0$. Let $V$ be the field that is $p(z)$ in the chart $z$. The derivative of $w = 1/z$ is the multiplication by $-1/z^2 = -w^2$. So in the chart $w$ the field is
$$ q(w) = -w^2 \, p(1/w) = -a_0 w^2 - a_1 w - a_2 . $$ {#eq:thsm-riemann}
This is a polynomial in $w$, so $V$ is a smooth field on $S^2$. Its zeros are the roots of $p$, and also the point $w = 0$ if $a_2 = 0$.

Let $z_0$ be a root of multiplicity $m$, so that $p(z) = (z - z_0)^m p_1(z)$ with $p_1(z_0) \neq 0$. Take a circle about $z_0$ so small that $p_1$ has no zero in its disc. On the circle the maps $(z - z_0)^m p_1(z_0 + u(z - z_0))$ for $u \in I$ join $p$ to $c (z - z_0)^m$, with $c = p_1(z_0)$. A path from $c$ to $1$ in $\mathbb{C} \setminus 0$ joins this to $(z - z_0)^m$, and $z \mapsto z^m$ has degree $m$, as in the proof of part 3 of @lem:clsp-groups. So the index at $z_0$ is $m$. The same holds for $q$ at $w = 0$.

The roots of $p$ have the multiplicities $\deg p$ in all. The root $w = 0$ of $q$ has the multiplicity $2 - \deg p$. So the indices add up to $2$, in agreement with $\chi(S^2) = 2$ and @thm:oint-poincare-hopf. As both charts are positive, @prop:thsm-index gives $\langle e(TS^2), [S^2] \rangle = 2$ again. Three cases show the pattern.

1. $p = z^2 - 1$ has two zeros $\pm 1$ of index $1$, and no zero at $w = 0$.
2. $p = z$ has a zero of index $1$ at $z = 0$, and $q = -w$ has a zero of index $1$ at $w = 0$.
3. $p = 1$ has no zero in the chart $z$, and $q = -w^2$ has a zero of index $2$ at $w = 0$.

For $p = z^2 - \varepsilon$ with small $\varepsilon > 0$ the two zeros $\pm \sqrt{\varepsilon}$ have the index $1$. As $\varepsilon \to 0$ they move together into one zero of index $2$. The index of a zero that is not transverse thus counts the transverse zeros that it hides.

## Plane bundles over surfaces

*Clutching.* Let $m \in \mathbb{Z}$, and let $f \colon S^1 \to SO(2)$ send $x = (\cos \theta, \sin \theta, 0)$ to the rotation by the angle $m \theta$. As in Section 1.6, the bundle $E_f$ over $S^2$ has the trivializations $h_\pm$ over the halves $D_\pm$, with $(x, v)_- \sim (x, f(x) v)_+$ on the equator. We orient $E_f$ by the frames $h_\pm$, as in part 2 of @thm:clsp-clutching. We identify $\mathbb{R}^2$ with $\mathbb{C}$, so that $f(x) v = \zeta^m v$ with $\zeta = x_1 + i x_2$.

The section $s$ that is $(x, 1)_-$ on $D_-$ equals $(x, \zeta^m)_+$ on the equator. Over $D_+$ we extend it by $(x, \zeta^m)_+$ if $m \geq 0$, and by $(x, \bar{\zeta}^{|m|})_+$ if $m < 0$. The map $x \mapsto \zeta$ is a chart of the open upper half, and it is positive, as the chart $z$ at $\mathbf{e}_3$ above. For $m \neq 0$ the only zero of $s$ is $\mathbf{e}_3$. Its map is $\zeta^m$ or $\bar{\zeta}^{|m|}$, and in both cases its degree on a circle is $m$: the value $1$ has $|m|$ preimages, all with the sign of $m$. So @prop:thsm-index gives
$$ \langle e(E_f), [S^2] \rangle = m . $$ {#eq:thsm-clutching}
For $m = 0$ the section has no zero, and the number is $0$.

By part 2 of @prop:clsp-over-s2 each oriented plane bundle over $S^2$ is isomorphic to one of the bundles $E_f$, and $m$ is the degree of $f$. So the integer of that proposition is the Euler number $\langle e(E), [S^2] \rangle$. By @thm:thsm-obstruction the bundle has a section without zeros exactly if $m = 0$. G9 finds the same number for its Euler number in @ex:oint-clutching. For $TS^2$ the number is $2$, by part 4 of @prop:clsp-over-s2 and by @thm:thsm-tangent.

*Pullbacks.* Let $\Sigma$ be a closed connected oriented surface, and let $g \colon \Sigma \to S^2$ be a map of degree $d$. By part 1 of @prop:thsm-euler and part 2 of @lem:oint-degree-homology,
$$ \langle e(g^* E), [\Sigma] \rangle = \langle e(E), g_* [\Sigma] \rangle = d \, \langle e(E), [S^2] \rangle . $$ {#eq:thsm-pullback-number}
By part 3 of @thm:oint-hopf-degree there are maps of each degree $d$. With $m = 1$ above, the bundle $g^* E_f$ has the Euler number $d$. So each integer is the Euler number of an oriented plane bundle over $\Sigma$. The tangent bundle of the surface $M_g$ of genus $g$ has the Euler number $\chi(M_g) = 2 - 2g$, by @thm:thsm-tangent and @prop:cell-surfaces.

## Sphere bundles

Let $E$ be an oriented bundle of rank $k \geq 1$ over a base $B$, with a metric. In the Gysin sequence @eq:thsm-gysin, let $C^i$ be the cokernel of $\cup e(E) \colon H^{i-k}(B) \to H^i(B)$, and let $K^i$ be the kernel of $\cup e(E) \colon H^{i-k+1}(B) \to H^{i+1}(B)$. The image of $p^*$ in $H^i(S(E))$ is $C^i$, and the image of $p_!$ is $K^i$. So we get the short exact sequence
$$ 0 \to C^i \xrightarrow{\ p^*\ } H^{i}(S(E)) \xrightarrow{\ p_!\ } K^i \to 0 . $$ {#eq:thsm-sphere-split}
Let each group $H^j(B)$ be free abelian of finite rank. Then $K^i$ is a subgroup of a free abelian group of finite rank, so it is free. Choose preimages of a basis. They define a homomorphism back into $H^i(S(E))$, so the sequence splits. Thus $H^i(S(E)) \cong C^i \oplus K^i$. The map $p^*$ is a homomorphism of rings, so the products of classes from $B$ are computed in $H^*(B)$.

*Circle bundles over the projective plane.* Let $k \in \mathbb{Z}$. First we show that there is an oriented plane bundle over $\mathbb{C}P^2$ with the Euler class $k h$. For $l \geq 1$ the map $g_l [z_0 : z_1 : z_2] = [z_0^l : z_1^l : z_2^l]$ is continuous, and it maps $\mathbb{C}P^1 = \{ z_2 = 0 \}$ to itself. In the chart $u = z_1 / z_0$ it is $u \mapsto u^l$. The value $1$ has $l$ preimages, and there the derivative $l u^{l-1}$ is a nonzero complex number, so its determinant is positive. So $g_l$ has degree $l$ on $\mathbb{C}P^1$, and $\langle g_l^* h, [\mathbb{C}P^1] \rangle = l$ by part 2 of @lem:oint-degree-homology. Since $H^2(\mathbb{C}P^2) \to H^2(\mathbb{C}P^1)$ is an isomorphism by @thm:cup-projective, $g_l^* h = l h$.

By Section 3.6, $e(\gamma) = -h$, and $e(\gamma^*) = h$. So for $k \geq 1$ the bundle $g_k^* \gamma^*$ has the Euler class $k h$, by part 1 of @prop:thsm-euler. For $k \leq -1$ the bundle $g_{|k|}^* \gamma$ has the class $k h$, and for $k = 0$ the trivial bundle has the class $0$.

Let $E$ be such a bundle, with $k \neq 0$, and let $S = S(E)$. The groups of $\mathbb{C}P^2$ are $\mathbb{Z}$ in the degrees $0, 2, 4$, with the bases $1, h, h^2$, and $0$ in the other degrees. The map $\cup e$ is the multiplication by $k$ from $H^0$ to $H^2$ and from $H^2$ to $H^4$. So @eq:thsm-sphere-split gives
$$ H^*(S) = \bigl( \mathbb{Z}, \ 0, \ \mathbb{Z}/k, \ 0, \ \mathbb{Z}/k, \ \mathbb{Z} \bigr) \quad \text{in the degrees } 0 \text{ to } 5 . $$
The class $x = p^* h$ generates $H^2(S)$, and $x^2 = p^*(h^2)$ generates $H^4(S)$. So $k x = 0$ and $x^3 = 0$. For $k = \pm 1$ the space $S$ has the cohomology of $S^5$, and for $\gamma$ it is the sphere $S^5$, by Section 3.5. For $k = 0$ each group is $\mathbb{Z}$, as for $\mathbb{C}P^2 \times S^1$. So the cohomology of $S$ determines $|k|$.

*Unit tangent bundles of surfaces.* Let $g \geq 0$, and let $S = S(TM_g)$. By @prop:cell-surfaces and @thm:coh-uct, $H^*(M_g) = (\mathbb{Z}, \mathbb{Z}^{2g}, \mathbb{Z})$, and $H^2(M_g)$ has the generator $\sigma$ with $\langle \sigma, [M_g] \rangle = 1$. So $e(TM_g) = (2 - 2g) \sigma$, and $\cup e$ is the multiplication by $2 - 2g$ from $H^0$ to $H^2$. It is $0$ on $H^1$ and on $H^2$, since $H^3(M_g) = H^4(M_g) = 0$. For $g \neq 1$, @eq:thsm-sphere-split gives
$$ H^*(S) = \bigl( \mathbb{Z}, \ \mathbb{Z}^{2g}, \ \mathbb{Z}^{2g} \oplus \mathbb{Z}/(2g - 2), \ \mathbb{Z} \bigr) \quad \text{in the degrees } 0 \text{ to } 3 . $$
In degree $2$ the cokernel is $\mathbb{Z}/(2g - 2)$, and the kernel is all of $H^1(M_g)$. For $g = 0$ we get $(\mathbb{Z}, 0, \mathbb{Z}/2, \mathbb{Z})$, the groups of $\mathbb{R}P^3$ by @prop:coh-rpn, as in Section 3.5. For $g = 1$ the Euler class is $0$, and the groups are $(\mathbb{Z}, \mathbb{Z}^3, \mathbb{Z}^3, \mathbb{Z})$. Indeed $TM_1$ is trivial, since the torus $M_1 = S^1 \times S^1$ has the two tangent fields $\partial_{\theta_1}$ and $\partial_{\theta_2}$, which are independent at each point. So $S \cong M_1 \times S^1$ is the torus of dimension $3$.

## A program

The program computes @eq:thsm-sphere-split from the ranks of the groups $H^j(B)$ and the integer matrices of $\cup e$. A cokernel needs the Smith normal form. Row and column operations over $\mathbb{Z}$ bring a matrix to a diagonal $d_1, \dots, d_r$ with $d_1 \mid d_2 \mid \cdots \mid d_r$. The cokernel of a map $\mathbb{Z}^n \to \mathbb{Z}^m$ is then $\mathbb{Z}^{m - r} \oplus \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_r$, and the kernel is free of rank $n - r$.

```go file=examples/G11/gysin/gysin.go region=smith
// Smith returns the nonzero diagonal entries d_1 | d_2 | ... | d_r of the
// Smith normal form of the integer matrix a. Only invertible integer
// operations on the rows and the columns are used, so r is the rank of a,
// and the cokernel of a: Z^n -> Z^m is Z^(m-r) + Z/d_1 + ... + Z/d_r.
func Smith(a [][]int) []int {
    m := len(a)
    if m == 0 {
        return nil
    }
    n := len(a[0])
    b := make([][]int, m)
    for i := range a {
        b[i] = slices.Clone(a[i])
    }
    var d []int
    for t := 0; t < m && t < n; t++ {
        for {
            // Move an entry of least absolute value to the place (t, t).
            pi, pj := -1, -1
            for i := t; i < m; i++ {
                for j := t; j < n; j++ {
                    x := abs(b[i][j])
                    if x != 0 && (pi < 0 || x < abs(b[pi][pj])) {
                        pi, pj = i, j
                    }
                }
            }
            if pi < 0 {
                return d // the rest of the matrix is zero
            }
            b[t], b[pi] = b[pi], b[t]
            for i := range b {
                b[i][t], b[i][pj] = b[i][pj], b[i][t]
            }
            p := b[t][t]
            // Divide with remainder in column t and in row t.
            clean := true
            for i := t + 1; i < m; i++ {
                q := b[i][t] / p
                for j := t; j < n; j++ {
                    b[i][j] -= q * b[t][j]
                }
                clean = clean && b[i][t] == 0
            }
            for j := t + 1; j < n; j++ {
                q := b[t][j] / p
                for i := t; i < m; i++ {
                    b[i][j] -= q * b[i][t]
                }
                clean = clean && b[t][j] == 0
            }
            if !clean {
                continue // a smaller remainder is left
            }
            // The pivot must divide the rest. If not, add a bad row to row t.
            bad := -1
            for i := t + 1; i < m && bad < 0; i++ {
                for j := t + 1; j < n; j++ {
                    if b[i][j]%p != 0 {
                        bad = i
                        break
                    }
                }
            }
            if bad < 0 {
                break
            }
            for j := t; j < n; j++ {
                b[t][j] += b[bad][j]
            }
        }
        d = append(d, abs(b[t][t]))
    }
    return d
}
```

A bundle is the list of the ranks of $H^j(B)$ and the matrices of $\cup e$. A missing matrix is $0$.

```go file=examples/G11/gysin/gysin.go region=sphere
// Bundle is an oriented bundle E of rank K over a base B with free
// cohomology. Ranks[i] is the rank of H^i(B), and Cup[i] is the matrix of
// x -> x e(E) from H^i(B) to H^(i+K)(B), with Ranks[i+K] rows and Ranks[i]
// columns. A missing matrix is zero.
type Bundle struct {
    Ranks []int
    K     int
    Cup   map[int][][]int
}

func (b Bundle) rank(i int) int {
    if i < 0 || i >= len(b.Ranks) {
        return 0
    }
    return b.Ranks[i]
}

func (b Bundle) matrix(i int) [][]int {
    if a, ok := b.Cup[i]; ok {
        return a
    }
    a := make([][]int, b.rank(i+b.K))
    for r := range a {
        a[r] = make([]int, b.rank(i))
    }
    return a
}

// SphereBundle returns H^i(S(E)) for i = 0, ..., dim B + K - 1, by the
// Gysin sequence: H^i(S(E)) = coker(e on H^(i-K)) + ker(e on H^(i-K+1)).
func (b Bundle) SphereBundle() []Group {
    out := make([]Group, len(b.Ranks)+b.K-1)
    for i := range out {
        g := Coker(b.matrix(i-b.K), b.rank(i))
        if j := i - b.K + 1; b.rank(j) > 0 {
            g.Rank += KerRank(b.matrix(j), b.rank(j))
        }
        out[i] = g
    }
    return out
}
```

The command prints these groups.

| bundle | $H^0$ | $H^1$ | $H^2$ | $H^3$ | $H^4$ | $H^5$ |
|---|---|---|---|---|---|---|
| $\mathbb{C}P^2$, $k = 0$ | $\mathbb{Z}$ | $\mathbb{Z}$ | $\mathbb{Z}$ | $\mathbb{Z}$ | $\mathbb{Z}$ | $\mathbb{Z}$ |
| $\mathbb{C}P^2$, $k = 1$ | $\mathbb{Z}$ | $0$ | $0$ | $0$ | $0$ | $\mathbb{Z}$ |
| $\mathbb{C}P^2$, $k = 2$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/2$ | $\mathbb{Z}$ |
| $\mathbb{C}P^2$, $k = 6$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}/6$ | $0$ | $\mathbb{Z}/6$ | $\mathbb{Z}$ |
| $S(TM_0)$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}/2$ | $\mathbb{Z}$ | | |
| $S(TM_1)$ | $\mathbb{Z}$ | $\mathbb{Z}^3$ | $\mathbb{Z}^3$ | $\mathbb{Z}$ | | |
| $S(TM_2)$ | $\mathbb{Z}$ | $\mathbb{Z}^4$ | $\mathbb{Z}^4 \oplus \mathbb{Z}/2$ | $\mathbb{Z}$ | | |
| $S(TM_5)$ | $\mathbb{Z}$ | $\mathbb{Z}^{10}$ | $\mathbb{Z}^{10} \oplus \mathbb{Z}/8$ | $\mathbb{Z}$ | | |

The tests also check the Smith normal form on $2000$ random square matrices. The product of the diagonal is $|\det|$, and each entry divides the next.

The package also counts indices. The function below adds up the changes of the angle of a plane field along a circle. It gives the index @eq:thsm-index when the circle is small.

```go file=examples/G11/gysin/gysin.go region=winding
// Winding returns the degree of v/|v| on the circle of radius r about
// (x0, y0), run once in the positive sense. It adds the changes of the angle
// of v over n steps, so v must have no zero on the circle, and each change
// must be less than pi.
func Winding(v Field, x0, y0, r float64, n int) int {
    px, py := v(x0+r, y0)
    total := 0.0
    for i := 1; i <= n; i++ {
        t := 2 * math.Pi * float64(i) / float64(n)
        qx, qy := v(x0+r*math.Cos(t), y0+r*math.Sin(t))
        total += math.Atan2(px*qy-py*qx, px*qx+py*qy)
        px, py = qx, qy
    }
    return int(math.Round(total / (2 * math.Pi)))
}
```

The tests find the index $2$ for $z^2$, $-1$ for $\bar{z}$, and $2$ for $q(w) = -w^2$ at $w = 0$. For $p = z^2 - 1$ they find $1$ at each root, and $2$ on a circle of radius $3$ that encloses both roots, as part 1 of @lem:oint-direction says.

::: check chk:thsm-computing

1. A section of an oriented plane bundle $E$ over $S^2$ has one zero, and its index is $-3$. Which bundle is $E$?
2. Let $E$ be an oriented plane bundle over $\mathbb{C}P^2$ with $e(E) = 0$. Compute $H^*(S(E))$ by @eq:thsm-sphere-split.
3. Where does the computation for $S(TM_g)$ use that the groups $H^j(M_g)$ are free?
:::
