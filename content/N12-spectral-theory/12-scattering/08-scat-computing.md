---
title: Computing scattering
---

For a potential that vanishes outside $[-L, L]$ the coefficients come from solving @eq:scat-ode on $[-L, L]$ once. On a piece where $V$ is constant, with $\kappa = \sqrt{k^2 - V}$ (complex if $V > k^2$), the solution is known exactly:
$$ \begin{pmatrix} u \\ u' \end{pmatrix}(x + h) = \begin{pmatrix} \cos \kappa h & \frac{\sin \kappa h}{\kappa} \\ -\kappa \sin \kappa h & \cos \kappa h \end{pmatrix} \begin{pmatrix} u \\ u' \end{pmatrix}(x) . $$
This transfer matrix has determinant $1$. A point interaction $\alpha\delta$ at $x_0$ keeps $u$ and adds $\alpha u(x_0)$ to $u'$. A smooth potential is replaced by its values at the midpoints of many short pieces.

::: algorithm alg:scat-transfer (Coefficients by transfer matrices)
1. input: $k > 0$, pieces $[x_{j-1}, x_j)$ with values $V_j$, and point interactions; let $x_L$ and $x_R$ be the outermost points
2. start at $x_R$ with $(u, u') = (e^{ikx_R}, ik e^{ikx_R})$, the solution $f_+$
3. move left across each piece by the inverse of its transfer matrix, and across each point interaction by $u' \mapsto u' - \alpha u$
4. at $x_L$ write $u = A e^{ikx} + B e^{-ikx}$, so $A = e^{-ikx_L} \frac{iku + u'}{2ik}$ and $B = e^{ikx_L} \frac{iku - u'}{2ik}$
5. return $t = 1/A$ and $r = B/A$
:::

By @def:scat-coefficients, $f_+ = A e^{ikx} + B e^{-ikx}$ left of $x_L$, where $f_- = e^{-ikx}$, so $a = A$ and $b = B$.

```go file=examples/N12/scattering/scattering.go region=transfer
for j := n - 1; j >= 0; j-- {
    x := nodes[j]
    if j < n-1 && nodes[j+1] > x {
        h := nodes[j+1] - x
        kap := cmplx.Sqrt(complex(k*k-value(x+h/2), 0))
        c := cmplx.Cos(kap * complex(h, 0))
        s := sinc(kap * complex(h, 0))
        hs := complex(h, 0) * s // sin(kap h)/kap
        u, du = c*u-hs*du, kap*kap*hs*u+c*du
    }
    if a, ok := alpha[x]; ok && (j == 0 || nodes[j-1] < x) {
        du -= complex(a, 0) * u
    }
}
xl := complex(nodes[0], 0)
A := cmplx.Exp(-ik*xl) * (ik*u + du) / (2 * ik)
B := cmplx.Exp(ik*xl) * (ik*u - du) / (2 * ik)
```

The tests of `examples/N12/scattering` check $|r|^2 + |t|^2 = 1$ to $10^{-12}$ at $300$ values of $k$ for wells, barriers and point interactions, the formula of @prop:scat-delta to $10^{-12}$, the square well of @ex:scat-square-well to $10^{-10}$, and @eq:scat-two-barriers. For $-2 \operatorname{sech}^2 x$ cut to $[-20, 20]$ and sampled on $4000$ pieces, $|r|^2$ stays below $10^{-7}$ (about $5 \cdot 10^{-8}$); the error comes from the midpoint rule, of order $h^2$, and from the tails beyond $\pm 20$, of order $e^{-40}$. The same code drew @fig:scat-reflectionless.

A resonance shows as a peak of $|t|^2$, and @eq:scat-breit-wigner says that $1/|t|^2$ is close to a parabola in $E$ near it, with its vertex at $E_r$.

::: algorithm alg:scat-breit-wigner (Breit-Wigner fit)
1. input: energies $E_1 < \cdots < E_m$ and values $T_i = |t|^2$ around a peak
2. take the largest $T_j$ and the samples from the last one at or below $T_j/2$ on the left to the first one at or below $T_j/2$ on the right
3. fit $1/T_i \approx c_0 + c_1 s_i + c_2 s_i^2$ with $s_i = E_i - E_j$ by least squares
4. return $E_r = E_j - \frac{c_1}{2c_2}$, the vertex value $v = c_0 - \frac{c_1^2}{4c_2}$, the height $P = 1/v$ and the width $\Gamma = 2\sqrt{v/c_2}$
:::

```go file=examples/N12/scattering/scattering.go region=fit
m := 0
for i := range T {
    if T[i] > T[m] {
        m = i
    }
}
lo, hi := m, m
for lo > 0 && T[lo] > T[m]/2 {
    lo--
}
for hi < len(T)-1 && T[hi] > T[m]/2 {
    hi++
}
if T[lo] > T[m]/2 || T[hi] > T[m]/2 || hi-lo < 2 {
    return 0, 0, 0, ErrInput
}
var g [3][4]float64
for i := lo; i <= hi; i++ {
    s := E[i] - E[m]
    phi := [3]float64{1, s, s * s}
    for a := 0; a < 3; a++ {
        for b := 0; b < 3; b++ {
            g[a][b] += phi[a] * phi[b]
        }
        g[a][3] += phi[a] / T[i]
    }
}
c, ok := solve3(g)
if !ok || !(c[2] > 0) {
    return 0, 0, 0, ErrInput
}
Er = E[m] - c[1]/(2*c[2])
low := c[0] - c[1]*c[1]/(4*c[2])
if !(low > 0) {
    return 0, 0, 0, ErrInput
}
```

For the first peak of @fig:scat-resonance the fit gives $E_r = 8.199$, $\Gamma = 0.414$ and $P = 0.9995$, against $E_r = 8.189$ and $\Gamma = 0.412$ from the pole $k_1$ of @ex:scat-two-barriers. The fit is that good because the pole is close to the axis; for wide peaks the parabola is only a first guess.

::: example ex:scat-packet (The packet against the coefficients)
The packet of @fig:scat-opening is $\psi_0(x) = c \, e^{-(x + 48)^2/256 + 0.4 i x}$, and its wave numbers have the density $\propto e^{-128 (k - 0.4)^2}$, with mean $0.4$ and spread $\frac{1}{16}$. Each plane wave $e^{ikx}$ is transmitted with the probability $|t(k)|^2$, so the transmitted mass should be $\int |\hat\psi_0|^2 |t|^2 = 0.7376$, where $|t|^2$ is that of @fig:scat-reflectionless for $a = 1$; at $k = 0.4$ itself $|t|^2 = 0.7500$. The split step method of @alg:ston-split-step with the step $0.01$ on $4096$ points of $[-200, 200)$ gives $0.7365$ at $t = 120$, when the slowest part of the packet has not yet passed the well. With $8192$ points of $[-400, 400)$ it gives $0.73758$ at $t = 200$, and the prediction to five digits is $0.73758$ too.
:::

::: check chk:scat-computing
1. Check that the transfer matrix of a piece has determinant $1$, also when $\kappa$ is imaginary.
2. Why does @alg:scat-breit-wigner fit $1/|t|^2$ and not $|t|^2$?
:::
