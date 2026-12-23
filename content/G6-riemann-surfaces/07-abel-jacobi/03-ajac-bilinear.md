---
title: The bilinear relations
---

This section computes $\int_X \theta \wedge \eta$ from the periods of $\theta$ and $\eta$. For holomorphic differentials the result is an equation and an inequality between periods, and they lead to the period matrix.

## The formula

Let $X$ be a compact Riemann surface of genus $g$ with a canonical homology basis $a_1, b_1, \dots, a_g, b_g$. For a closed $1$-form $\theta$ write $A_i(\theta) = \int_{a_i} \theta$ and $B_i(\theta) = \int_{b_i} \theta$. These are the *A-periods* and the *B-periods* of $\theta$.

::: theorem thm:ajac-bilinear (Riemann's bilinear relations) {lean="none: the proof integrates differentials over a canonical basis and uses the theorem of Stokes on the cut surface, and Mathlib has no differential forms on a manifold"}
1. For closed complex $1$-forms $\theta$ and $\eta$ on $X$,
$$ \int_X \theta \wedge \eta = \sum_{i=1}^g \big( A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta) \big) . $$ {#eq:ajac-bilinear}
2. For $\omega, \omega' \in \Omega(X)$ the sum $\sum_i \big( A_i(\omega) B_i(\omega') - B_i(\omega) A_i(\omega') \big)$ is $0$.
3. For $\omega \in \Omega(X)$ with $\omega \neq 0$,
$$ \operatorname{Im} \sum_{i=1}^g \overline{A_i(\omega)} \, B_i(\omega) = \frac{i}{2} \int_X \omega \wedge \bar\omega > 0 . $$ {#eq:ajac-positivity}
:::

::: proof
1. Let $\eta_c$ be the forms of @eq:ajac-dual-form, and put $\theta' = \sum_j \big( A_j(\theta) \, \eta_{b_j} - B_j(\theta) \, \eta_{a_j} \big)$. The period of $\eta_c$ along $a$ is $a \cdot c$. So @eq:ajac-canonical-table gives $\int_{a_i} \theta' = A_i(\theta)$ and $\int_{b_i} \theta' = - B_i(\theta) \, (b_i \cdot a_i) = B_i(\theta)$. The forms $\theta$ and $\theta'$ have the same periods, so $\theta - \theta' = dF$ with a smooth function $F$ (@thm:sdf-period-map). By Stokes's theorem $\int_X dF \wedge \eta = \int_X d(F \eta) = 0$. Hence
$$ \int_X \theta \wedge \eta = \sum_j \Big( A_j(\theta) \int_X \eta_{b_j} \wedge \eta - B_j(\theta) \int_X \eta_{a_j} \wedge \eta \Big) , $$
and by @eq:ajac-dual-form the two integrals on the right are $B_j(\eta)$ and $A_j(\eta)$.

2. In a chart $\omega \wedge \omega' = f f' \, dz \wedge dz = 0$.

3. The periods of $\bar\omega$ are the conjugates of those of $\omega$. So part 1 gives $\int_X \omega \wedge \bar\omega = \sum_i (A_i \bar B_i - B_i \bar A_i) = - 2i \operatorname{Im} \sum_i \bar A_i B_i$, with $A_i = A_i(\omega)$ and $B_i = B_i(\omega)$. Multiply by $\frac{i}{2}$. The result is positive by @thm:sdf-positivity.
:::

Parts 2 and 3 are the **Riemann bilinear relations**. On the torus $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$ with the cycles $a$ and $b$ of Section 7.2, take $\theta = dx$ and $\eta = dy$. Then $\int_X dx \wedge dy = 1$, $A(\theta) = B(\eta) = 1$ and $B(\theta) = A(\eta) = 0$, which confirms the sign in @eq:ajac-bilinear.

## The picture of the cut surface

Riemann found the formula by cutting the surface open. Suppose that the cycles $a_i, b_i$ are piecewise smooth curves on $X$ that cut it into a polygon $P$ with $4g$ sides, as in @fig:ajac-cut-open. It is simply connected, so $\theta = dF$ on $P$, and $\int_X \theta \wedge \eta = \int_{\partial P} F \eta$ by Stokes's theorem.

The values of $F$ at glued points of $a_i$ and $a_i^{-1}$ differ by $B_i(\theta)$, and at glued points of $b_i$ and $b_i^{-1}$ by $- A_i(\theta)$. So these four sides give $A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta)$, and the sum over $i$ is @eq:ajac-bilinear. @exr:ajac-cut-open works out the details.

This argument needs smooth curves, and the homeomorphism of $X$ with the polygon is only continuous. Our proof uses only the classes of the cycles.

::: figure fig:ajac-cut-open {fig=g6-ajac-cut-open width=0.62}
A part of the boundary of the cut surface $P$, with the sides $a_i$, $b_i$, $a_i^{-1}$, $b_i^{-1}$. The points $x$ and $x'$ are the same point of $X$, and so are $y$ and $y'$. The function $F$ with $dF = \theta$ grows by $B_i(\theta)$ from $x$ to $x'$ and by $- A_i(\theta)$ from $y$ to $y'$.
:::

## The period matrix

::: proposition prop:ajac-normalized (The normalized basis) {lean="none: the proof uses the bilinear relations of Riemann, which Mathlib does not have"}
The map $\Omega(X) \to \mathbb{C}^g$, $\omega \mapsto (A_1(\omega), \dots, A_g(\omega))$, is an isomorphism. So $\Omega(X)$ has exactly one basis $\omega_1, \dots, \omega_g$ with
$$ A_k(\omega_j) = \int_{a_k} \omega_j = \delta_{kj} . $$ {#eq:ajac-normalized}
:::

::: proof
If all $A_i(\omega)$ are $0$, the left side of @eq:ajac-positivity is $0$, so $\omega = 0$. Hence the map is injective, and both spaces have the dimension $g$ (@thm:hodg-dimension).
:::

::: definition def:ajac-period-matrix (Period matrix) {lean="none: the definition uses the periods of holomorphic differentials over a canonical basis, which Mathlib does not have"}
Let $\omega_1, \dots, \omega_g$ be the normalized basis @eq:ajac-normalized for a canonical homology basis of $X$. The **period matrix** of $X$ for this homology basis is the $g \times g$ matrix $Z$ with the entries $Z_{kj} = B_k(\omega_j) = \int_{b_k} \omega_j$.
:::

The first index is the cycle, and the second is the differential. In practice we start with any basis $\omega'_1, \dots, \omega'_g$ of $\Omega(X)$ and compute the matrices $\mathcal{A} = (A_k(\omega'_j))$ and $\mathcal{B} = (B_k(\omega'_j))$. If $\omega_j = \sum_i \omega'_i M_{ij}$ is the normalized basis, then $\mathcal{A} M = I$, so $M = \mathcal{A}^{-1}$ and $Z = \mathcal{B} \mathcal{A}^{-1}$.

::: proposition prop:ajac-symmetric (Symmetry) {lean="none: the proof uses the bilinear relations of Riemann, which Mathlib does not have"}
The period matrix is symmetric, $Z_{kj} = Z_{jk}$.
:::

::: proof
Part 2 of @thm:ajac-bilinear for $\omega_k$ and $\omega_j$ says $0 = \sum_i (\delta_{ik} Z_{ij} - Z_{ik} \delta_{ij}) = Z_{kj} - Z_{jk}$.
:::

::: proposition prop:ajac-positive (Positive imaginary part) {lean="none: the proof uses the bilinear relations of Riemann, which Mathlib does not have"}
The real symmetric matrix $\operatorname{Im} Z$ is positive definite.
:::

::: proof
Let $t \in \mathbb{R}^g$ with $t \neq 0$, and $\omega = \sum_j t_j \omega_j \neq 0$. Then $A_k(\omega) = t_k$ and $B_k(\omega) = \sum_j Z_{kj} t_j$. By @eq:ajac-positivity, $0 < \operatorname{Im} \sum_{k, j} t_k Z_{kj} t_j = t^{\mathsf T} (\operatorname{Im} Z) \, t$.
:::

For $g = 1$ the matrix is a number $\tau$ with $\operatorname{Im} \tau > 0$. It depends on the homology basis. If $a' = pa + qb$ and $b' = ra + sb$ with $ps - qr = 1$, then the periods of $\omega_1$ along $a'$ and $b'$ are $p + q\tau$ and $r + s\tau$, so
$$ \tau' = \frac{s \tau + r}{q \tau + p} . $$ {#eq:ajac-change}
This is the action of $\operatorname{SL}_2(\mathbb{Z})$ on the upper half-plane.

::: example ex:ajac-fifth-periods (The period matrix of $y^2 = x^5 - 1$)
Let $\zeta = e^{2\pi i/5}$, and take $\omega'_1 = dx/y$, $\omega'_2 = x \, dx/y$ and the curves $c_1, \dots, c_4$ of @fig:ajac-hyperelliptic-basis. The automorphism $\rho(x, y) = (\zeta x, y)$ has $\rho^* \omega'_j = \zeta^j \omega'_j$. It takes $c_k$ to a curve over the next segment, so to $\pm c_{k+1}$. It preserves intersection numbers. Let $\varepsilon = c_1 \cdot \rho(c_1) = \pm 1$. Then $c_{k+1} = \varepsilon \rho(c_k)$ for $k = 1, 2, 3$ is a choice with $c_k \cdot c_{k+1} = 1$. With $P_j = \int_{c_1} \omega'_j$ and $t_j = \varepsilon \zeta^j$ we get $\int_{c_k} \omega'_j = t_j^{k-1} P_j$, so for $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$ and $b_2 = c_4$
$$ \mathcal{A} = \begin{pmatrix} P_1 & P_2 \\ (1 + t_1^2) P_1 & (1 + t_2^2) P_2 \end{pmatrix} , \qquad \mathcal{B} = \begin{pmatrix} t_1 P_1 & t_2 P_2 \\ t_1^3 P_1 & t_2^3 P_2 \end{pmatrix} . $$ {#eq:ajac-fifth-ab}
The positivity @eq:ajac-positivity for $\omega'_1$ is $|P_1|^2 \operatorname{Im}(2 t_1 + t_1^3) > 0$, and $\operatorname{Im}(2\zeta + \zeta^3) = 2 \sin 72^\circ - \sin 36^\circ > 0$. So $P_1 \neq 0$ and $\varepsilon = 1$. Also $P_2 \neq 0$, since $\mathcal{A}$ is invertible by @prop:ajac-normalized. In $Z = \mathcal{B} \mathcal{A}^{-1}$ the numbers $P_j$ cancel, and
$$ Z = \begin{pmatrix} 2i \sin 36^\circ & \dfrac{1}{\zeta + \zeta^2} \\[2ex] \dfrac{1}{\zeta + \zeta^2} & - \zeta^4 \end{pmatrix} \approx \begin{pmatrix} 1.17557 \, i & -0.19098 - 0.58779 \, i \\ -0.19098 - 0.58779 \, i & -0.30902 + 0.95106 \, i \end{pmatrix} . $$ {#eq:ajac-fifth-matrix}
It is symmetric. The imaginary part has the positive trace $2.12663$ and the determinant $0.77254$, so it is positive definite.
:::

## Computing the periods

On the curve $c_k$ of @eq:ajac-circle we have $dx = - r_k \sin \varphi \, d\varphi$, so the factor $\sin \varphi$ cancels and
$$ \int_{c_k} \frac{x^{j-1} \, dx}{y} = i \int_0^{2\pi} \frac{x^{j-1}}{s_k(x)} \, d\varphi , \qquad x = m_k + r_k \cos \varphi . $$ {#eq:ajac-circle-period}
The integrand is a holomorphic function of $w = e^{i \varphi}$ in a ring around the unit circle. For such functions the trapezoidal rule with $n$ equal steps has an error that falls geometrically in $n$.

::: algorithm alg:ajac-periods (Period matrix of $y^2 = h(x)$) {lean="none: the proof that the method is correct needs error bounds for the quadrature along the cycles, which Mathlib does not have"}
Input: the distinct roots $e_1, \dots, e_N$ of $h$, with $N = 2g + 1$ or $2g + 2$, numbered as in Section 7.2, and an even number $n$ of nodes. It is so large that the choice in step 1 follows the continuous root $s_k$.

Output: the matrices $\mathcal{A}$ and $\mathcal{B}$ for the differentials $x^{j-1} dx/y$, and $Z$.

1. For $k = 1, \dots, 2g$ compute $x_\nu = m_k + r_k \cos(2\pi\nu/n)$ for $0 \leq \nu < n$, and square roots $s_\nu$ of $q_k(x_\nu)$. Take for $s_\nu$ with $\nu \geq 1$ the root that is nearer to $s_{\nu - 1}$.
2. If $k \geq 2$, compute $u$ from the curve $c_{k-1}$ and $v$ from $c_k$ by @eq:ajac-directions. If $\operatorname{Im}(\bar u v) < 0$, change the sign of all $s_\nu$.
3. Set $C_{kj} = \frac{2 \pi i}{n} \sum_\nu x_\nu^{j-1}/s_\nu$ for $1 \leq j \leq g$.
4. Row $i$ of $\mathcal{A}$ is the sum of the rows $1, 3, \dots, 2i - 1$ of $C$, and row $i$ of $\mathcal{B}$ is the row $2i$ of $C$.
5. Return $\mathcal{A}$, $\mathcal{B}$ and $Z = \mathcal{B} \mathcal{A}^{-1}$.
:::

The function `Circles` of the package `periodmatrix` carries out steps 1 to 3, with $s_0$ at the root $e_{k+1}$ and $s_{n/2}$ at the root $e_k$.

```go file=examples/G6/periodmatrix/periodmatrix.go region=circles
// Circles carries out steps 1 to 3 of the algorithm for y^2 = h(x). The
// slice e holds the 2g+1 or 2g+2 distinct roots of h, in the order of the
// text. Row k of the result holds the integrals of x^j dx/y, 0 <= j < g,
// along the curve over the segment from e[k] to e[k+1]. The signs are such
// that neighbours have the intersection number +1. The number n is even.
func Circles(e []complex128, n int) [][]complex128 {
    g := (len(e) - 1) / 2
    c := make([][]complex128, 2*g)
    var u complex128 // direction of the last curve at its end e[k]
    for k := range c {
        m, r := (e[k]+e[k+1])/2, (e[k+1]-e[k])/2
        x, s := make([]complex128, n), make([]complex128, n)
        for i := range x {
            x[i] = m + r*complex(math.Cos(2*math.Pi*float64(i)/float64(n)), 0)
            q := complex(1, 0)
            for l, root := range e {
                if l != k && l != k+1 {
                    q *= x[i] - root
                }
            }
            s[i] = cmplx.Sqrt(q)
            if i > 0 && cmplx.Abs(s[i]-s[i-1]) > cmplx.Abs(s[i]+s[i-1]) {
                s[i] = -s[i]
            }
        }
        sign := complex(1, 0)
        v := -1i * r * s[n/2]
        if k > 0 && imag(cmplx.Conj(u)*v) < 0 {
            sign = -1
        }
        u = sign * 1i * r * s[0]
        c[k] = make([]complex128, g)
        for i := range x {
            term := sign * complex(0, 2*math.Pi/float64(n)) / s[i]
            for j := range c[k] {
                c[k][j] += term
                term *= x[i]
            }
        }
    }
    return c
}
```

For $y^2 = x^3 - x$ with the roots $-1, 0, 1$ the program finds the periods $5.24411510\ldots$ and $5.24411510\ldots \, i$ of @eq:sdf-agm-period, so $Z = i$. For $y^2 = x^5 - 1$ it agrees with @eq:ajac-fifth-matrix to $10^{-12}$.

::: check chk:ajac-bilinear
1. Check @eq:ajac-bilinear on $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ for $\theta = dz$ and $\eta = d\bar z$, with the cycles $a = [0, 1]$ and $b = [0, \tau]$.
2. Can a nonzero $\omega \in \Omega(X)$ have only real periods? Can all its A-periods be real?
3. A program returns $Z = \left( \begin{smallmatrix} i & 2 \\ 2 & -i \end{smallmatrix} \right)$. Show that this is not a period matrix.
:::
