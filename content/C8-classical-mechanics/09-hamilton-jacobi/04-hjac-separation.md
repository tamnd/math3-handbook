---
title: Separation of variables
---

For one degree of freedom one integral solves the Hamilton-Jacobi equation. For more there is no general method. But for some systems, in well chosen coordinates, the equation splits into $n$ problems of one variable [@landau1976, §48].

## The idea

We look for a solution $S(q, P) = S_1(q^1, P) + \dots + S_n(q^n, P)$. This is the method of **additive separation of variables**. Each $S_j$ depends on one of the positions, but it may depend on all the parameters $P$. Then $p_j = \partial S/\partial q^j$ is a function $w_j(q^j, P)$ of its own position and the parameters.

::: proposition prop:hjac-separation (Separation)
Let $I_1, \dots, I_n$ be open intervals and $V \subseteq \mathbb{R}^n$ open. Let $w_j(q^j, P)$ be smooth on $I_j \times V$ and $K$ smooth on $V$, with
$$ H\bigl( q, w_1(q^1, P), \dots, w_n(q^n, P) \bigr) = K(P) , \qquad \det\Bigl( \frac{\partial w_i}{\partial P_j} \Bigr) \ne 0 $$ {#eq:hjac-separated}
for all $q \in I_1 \times \dots \times I_n$ and $P \in V$. Choose $c_j \in I_j$. Then
$$ S(q, P) = \sum_{j = 1}^n\int_{c_j}^{q^j}w_j(s, P)\,ds $$ {#eq:hjac-quadratures}
is a complete integral of the stationary equation. Such functions $w_j$ exist, locally, in two cases.

1. $H$ is a chain: $H = H_1$ with $H_j = H_j(q^j, p_j, H_{j + 1})$ for $j < n$ and $H_n = H_n(q^n, p_n)$, and all the partial derivatives $\partial H_j/\partial p_j$ are not $0$ at the point considered. The parameters are the values $P_j$ of $H_j$, and $K = P_1$.
2. $n = 2$ and $H = (A_1 + A_2)/(B_1 + B_2)$ with functions $A_j(q^j, p_j)$ and $B_j(q^j)$, where $B_1 + B_2 \ne 0$ and $\partial A_j/\partial p_j \ne 0$ at the point considered. The parameters are $E$ and a constant $\beta$, and $w_1$, $w_2$ solve
$$ A_1(q^1, w_1) - E\,B_1(q^1) = \beta , \qquad A_2(q^2, w_2) - E\,B_2(q^2) = -\beta . $$ {#eq:hjac-quotient}
:::

::: proof
By the fundamental theorem of calculus $\partial S/\partial q^j = w_j$, and $S$ is smooth. So @eq:hjac-separated gives @eq:hjac-kp, and the matrix of the mixed derivatives of $S$ is $(\partial w_i/\partial P_j)$.

*Case 1.* By @thm:implicit-function the equation $H_n(q^n, w_n) = P_n$ has a smooth solution $w_n(q^n, P_n)$. In the same way $H_j(q^j, w_j, P_{j + 1}) = P_j$ gives $w_j(q^j, P_j, P_{j + 1})$. With $p_i = w_i$ for all $i$ we get $H_j = P_j$ for all $j$, and $H = P_1$. The matrix $(\partial w_i/\partial P_j)$ is triangular, with the diagonal entries $1/(\partial H_j/\partial p_j) \ne 0$.

*Case 2.* The functions $w_j$ exist by the same theorem. The sum of the equations @eq:hjac-quotient is $A_1 + A_2 = E(B_1 + B_2)$, so $H = E$. With $a_j = \partial A_j/\partial p_j$ the rows of the matrix are $(B_1/a_1, 1/a_1)$ and $(B_2/a_2, -1/a_2)$. Its determinant is $-(B_1 + B_2)/(a_1a_2) \ne 0$.
:::

::: lean prop:hjac-separation
:::

A coordinate $q^j$ that does not appear in $H$ separates at once: $w_j = P_j$ is constant. The proposition gives sufficient conditions, not a test. The free particle in $\mathbb{R}^n$ and a sum of oscillators separate in Cartesian coordinates.

## The central field

::: example ex:hjac-central (A central field in polar coordinates)
In the plane of the motion, a mass $m$ in the potential energy $U(r)$ has
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{p_\theta^2}{r^2} \Bigr) + U(r) , \qquad p_r = mr' , \quad p_\theta = mr^2\theta' . $$
This is a chain with $H_2 = p_\theta$. So $w_\theta = M$ is the angular momentum, and
$$ w_r = \pm\sqrt{2m(E - U(r)) - \frac{M^2}{r^2}} , \qquad S = M\theta + \int w_r\,dr . $$ {#eq:hjac-central}
Under the root is $2m(E - U_{\mathrm{eff}}(r))$ with the effective potential (@def:nwtn-effective-potential). While $r$ grows, $w_r > 0$, and @eq:hjac-jacobi-stationary gives with $P = (E, M)$ and $K = E$
$$ \int\frac{m\,dr}{w_r} = t + \text{const} , \qquad \theta - \int\frac{M\,dr}{r^2w_r} = \text{const} . $$ {#eq:hjac-central-motion}
:::

@fig:hjac-separation shows the two momenta for the running orbit of @ex:nwtn-running-elements, with $m = 1$, $U = -1/r$, $E = -0.28$ and $M = 1.2$.

::: figure fig:hjac-separation {fig=c8-hjac-separation width=0.95}
The separated momenta of the running orbit. (a) The curve $p_r^2 = 2(E + 1/r) - M^2/r^2$ between the turning points $r = 1$ and $r = 18/7$. (b) The momentum $p_\theta = 1.2$ does not depend on $\theta$.
:::

## Turning points

We want to start the integral of $w_r$ at a turning point. This point depends on the parameters, and $w_r = 0$ there. The next lemma says that this makes no trouble.

::: lemma lem:hjac-turning (Start at a turning point)
Let $g(r, P)$ be smooth and let $\rho(P)$ be smooth with $g(\rho(P), P) = 0$ and $\partial g/\partial r > 0$ at $r = \rho(P)$. Let $g > 0$ for $\rho(P) < r < R$. Then $F(r, P) = \int_{\rho(P)}^r\sqrt{g(s, P)}\,ds$ is smooth for $\rho(P) < r < R$, and
$$ \frac{\partial F}{\partial P_j} = \int_{\rho(P)}^r\frac{\partial g/\partial P_j}{2\sqrt g}\,ds . $$ {#eq:hjac-turning}
:::

::: lean lem:hjac-turning
:::

You prove this in @exr:hjac-turning. At an upper turning point the same holds, with the signs changed. Near $r = \rho$ the function $F$ behaves like $(r - \rho)^{3/2}$. The motion turns there and goes on with $-w_r$.

## The motion by quadrature

A computer can evaluate the integrals @eq:hjac-central-motion for any $U$. At the ends $1/w_r$ is infinite. The substitution
$$ r = \frac{r_{\min} + r_{\max}}2 - \frac{r_{\max} - r_{\min}}2\cos s , \qquad 0 \le s \le \pi , $$ {#eq:hjac-substitution}
removes this, because $dr/ds$ also vanishes at the ends, at the same rate as $w_r$.

::: algorithm alg:hjac-quadrature (Time and angle along a central orbit)
1. input: $m > 0$, $U$, $E$, $M > 0$, turning points $r_{\min} < r_{\max}$ with $U_{\mathrm{eff}} = E$ and $U_{\mathrm{eff}}' \ne 0$ at both and $U_{\mathrm{eff}} < E$ between them, an end $0 < s_1 \le \pi$, and a number $N$ of steps
2. put $t = 0$ and $\theta = 0$
3. divide $[0, s_1]$ into $N$ equal parts, and take the three Gauss points $s$ of each part with their weights $w$
4. for each of these points: compute $r$ by @eq:hjac-substitution, $\dfrac{dr}{ds} = \dfrac{r_{\max} - r_{\min}}2\sin s$ and $w_r = \sqrt{2m(E - U(r)) - M^2/r^2}$
5. add $w\,\dfrac{m}{w_r}\dfrac{dr}{ds}$ to $t$, and add $w\,\dfrac{M}{r^2w_r}\dfrac{dr}{ds}$ to $\theta$
6. return $t$ and $\theta$, the time and the angle from $r_{\min}$ to $r(s_1)$
:::

```go file=examples/C8/hamjac/hamjac.go region=quadrature

// Quadrature returns the time and the angle along a central orbit from the
// turning point rmin to the point r(s1), for the mass m, the potential energy
// u, the energy e and the angular momentum mm. It uses n equal steps with
// three Gauss points each.
func Quadrature(m float64, u func(float64) float64, e, mm, rmin, rmax, s1 float64, n int) (t, theta float64) {
    node := [3]float64{-math.Sqrt(0.6), 0, math.Sqrt(0.6)}
    weight := [3]float64{5.0 / 9, 8.0 / 9, 5.0 / 9}
    mid, half := (rmin+rmax)/2, (rmax-rmin)/2
    step := s1 / float64(n)
    for k := 0; k < n; k++ {
        for i, x := range node {
            s := step * (float64(k) + (1+x)/2)
            w := step / 2 * weight[i]
            r := mid - half*math.Cos(s)
            dr := half * math.Sin(s)
            wr := math.Sqrt(2*m*(e-u(r)) - mm*mm/(r*r))
            t += w * m / wr * dr
            theta += w * mm / (r * r * wr) * dr
        }
    }
    return t, theta
}

```

No Gauss point is an end of its part. So $w_r > 0$ at every point that we use. A circular orbit has $r_{\min} = r_{\max}$ and is not admitted. For $s_1 = \pi$ the results are half of the radial period and half of the angle in one radial period.

::: example ex:hjac-quadrature (Two orbits)
For the running orbit, $s_1 = \pi$ and $N = 20$ give $2t = 14.993321$, the period of @ex:nwtn-running-elements, and $2\theta = 2\pi$ up to $10^{-12}$. For the rosette of @fig:nwtn-rosette with $U = -1/r - 0.05/r^2$, $E = -0.33$ and $M = 1.2$, the turning points are $1$ and $67/33$. The results are $2t = 11.718283$ and $2\theta = 6.513414$. The angle is larger than $2\pi$ by $0.230229$, which is the turn of the nearest point in each radial period.
:::

::: check chk:hjac-separation
1. Write the parameters and the functions $w_j$ for two oscillators, $H = \frac12(p_1^2 + p_2^2) + \frac12(\nu_1^2(q^1)^2 + \nu_2^2(q^2)^2)$.
2. A point in the plane has $H = \frac12(p_x^2 + p_y^2) + by$. Separate the variables and find a complete integral.
3. In case 1 of @prop:hjac-separation, why must $\partial H_j/\partial p_j$ be different from $0$? What happens for the central field at a turning point?
:::
