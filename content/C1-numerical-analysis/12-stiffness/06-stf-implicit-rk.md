---
title: Implicit Runge-Kutta methods
---

The second barrier holds for linear multistep methods. Runge-Kutta methods with a full matrix $A$ escape it: they can be A-stable with any order. The simplest way to build them is collocation, which turns a choice of nodes into a method.

## Collocation

::: definition def:stf-collocation (Collocation method)
Let $c_1, \dots, c_s$ be distinct numbers in $[0, 1]$. The **collocation method** with these nodes takes the polynomial $u$ of degree at most $s$ with
$$ u(t_0) = y_0 , \qquad u'(t_0 + c_i h) = f\big( t_0 + c_i h, \, u(t_0 + c_i h) \big) \quad (i = 1, \dots, s) , $$ {#eq:stf-collocation}
and sets $y_1 = u(t_0 + h)$.
:::

::: lean def:stf-collocation
:::

The polynomial satisfies the differential equation at the $s$ nodes of the step. A collocation method is a Runge-Kutta method. Let $\ell_1, \dots, \ell_s$ be the Lagrange basis of the nodes, of degree $s - 1$. Since $u'$ has degree at most $s - 1$, it is its own interpolant: $u'(t_0 + \tau h) = \sum_j k_j \ell_j(\tau)$ with $k_j = u'(t_0 + c_j h)$. Integrate from 0 to $c_i$ and from 0 to 1:
$$ u(t_0 + c_i h) = y_0 + h \sum_{j = 1}^{s} a_{ij} k_j , \qquad y_1 = y_0 + h \sum_{j = 1}^{s} b_j k_j , \qquad a_{ij} = \int_0^{c_i} \ell_j(\tau) \, d\tau , \quad b_j = \int_0^{1} \ell_j(\tau) \, d\tau . $$ {#eq:stf-collocation-tableau}
Then the conditions @eq:stf-collocation are the stage equations of @eq:osm-runge-kutta with this tableau. The $b_j$ are the weights of the interpolatory quadrature rule with the nodes $c_j$ on $[0, 1]$. With $s = 1$ and $c_1 = 1$ we get implicit Euler. With $c_1 = \frac{1}{2}$ we get the implicit midpoint rule $y_1 = y_0 + h f(t_0 + \frac{1}{2} h, \frac{1}{2} (y_0 + y_1))$. With $s = 2$ and the nodes 0 and 1 we get the trapezoidal method.

On the test equation the stability function of a collocation method has a closed form. Let
$$ M(\tau) = \prod_{i = 1}^{s} (\tau - c_i) , \qquad D(z) = \sum_{j = 0}^{s} M^{(j)}(0) \, z^{s - j} , \qquad N(z) = \sum_{j = 0}^{s} M^{(j)}(1) \, z^{s - j} . $$ {#eq:stf-mnd}

::: theorem thm:stf-collocation-order (Stability function and order of a collocation method) {lean="none: the proof needs the stability function of a collocation method as a quotient of two polynomials, and it is long"}
The collocation method with the nodes $c_1, \dots, c_s$ has the stability function $R = N/D$, and
$$ R(z) - e^{z} = -\frac{z^{s + 1}}{D(z)} \int_0^{1} e^{z (1 - \tau)} M(\tau) \, d\tau . $$ {#eq:stf-collocation-error}
If $\int_0^{1} M(\tau) \tau^{m} \, d\tau = 0$ for $m = 0, \dots, r - 1$, then $R(z) = e^{z} + O(z^{s + r + 1})$, so the method has the order $s + r$ on the test equation.
:::

::: proof
Let $y_0 = 1$ and $v(\tau) = u(t_0 + \tau h)$, a polynomial of degree at most $s$ in $\tau$. On $y' = \lambda y$ the conditions @eq:stf-collocation read $v'(c_i) = z v(c_i)$. So $v' - z v$ has degree at most $s$ and vanishes at the $s$ nodes, hence $v' - z v = \kappa M$ for a constant $\kappa$. For $z \ne 0$ the polynomial solution of this equation is
$$ v = -\kappa \sum_{j = 0}^{s} \frac{M^{(j)}}{z^{j + 1}} , $$
as we check by applying $\frac{d}{d\tau} - z$: the sum telescopes to $\kappa M$, since $M^{(s + 1)} = 0$. Then $v(0) = -\kappa D(z)/z^{s + 1} = 1$ gives $\kappa = -z^{s + 1}/D(z)$, and $R(z) = v(1) = -\kappa N(z)/z^{s + 1} = N(z)/D(z)$. For the error, $d(\tau) = v(\tau) - e^{z \tau}$ solves $d' - z d = \kappa M$ with $d(0) = 0$, so $d(1) = \kappa \int_0^{1} e^{z (1 - \tau)} M(\tau) \, d\tau$, which is @eq:stf-collocation-error. Expand $e^{z (1 - \tau)} = \sum_m z^{m} (1 - \tau)^{m}/m!$. The terms with $m < r$ vanish by the assumption, so the integral is $O(z^{r})$. Since $D(0) = M^{(s)}(0) = s! \ne 0$, the factor in front is $O(z^{s + 1})$.
:::

The order on the test equation is the order of the method on every smooth problem: a collocation method whose nodes give a quadrature rule of order $s + r$ has the order $s + r$ [@hairer1993, Section II.7]. The proof for nonlinear problems needs more tools, and we take it from the source. The best nodes make $M$ orthogonal to all polynomials of degree less than $s$.

## Gauss methods

The **Gauss method** with $s$ stages is the collocation method whose nodes are the zeros of the Legendre polynomial of degree $s$, moved to $[0, 1]$. Then $M$ is orthogonal to the polynomials of degree less than $s$, and by @thm:stf-collocation-order the method has the order $2 s$, the highest possible for $s$ stages. The $b_j$ are the weights of [[gaussian-quadrature|Gauss quadrature]] @def:qdr-gauss on $[0, 1]$, which are positive by @prop:qdr-gauss-weights-positive. The Gauss method with one stage is the implicit midpoint rule. With two stages, $c_{1, 2} = \frac{1}{2} \mp \frac{\sqrt{3}}{6}$, and the tableau and the stability function are
$$ \begin{array}{c|cc} \frac{1}{2} - \frac{\sqrt{3}}{6} & \frac{1}{4} & \frac{1}{4} - \frac{\sqrt{3}}{6} \\ \frac{1}{2} + \frac{\sqrt{3}}{6} & \frac{1}{4} + \frac{\sqrt{3}}{6} & \frac{1}{4} \\ \hline & \frac{1}{2} & \frac{1}{2} \end{array} \qquad\qquad R(z) = \frac{1 + \frac{1}{2} z + \frac{1}{12} z^{2}}{1 - \frac{1}{2} z + \frac{1}{12} z^{2}} . $$ {#eq:stf-gauss2}
J. C. Butcher studied these methods in 1964 [@butcher1964a].

::: theorem thm:stf-gauss-a-stable (Gauss methods are A-stable) {lean="none: the proof needs the stability function of the Gauss methods and the zeros of the Legendre polynomials, and it is long"}
For every $s \ge 1$ the Gauss method with $s$ stages is A-stable. Its stability function is $R(z) = D(-z)/D(z)$, and $\lvert R(i y) \rvert = 1$ for all real $y$.
:::

::: proof
Let $\operatorname{Re} z \le 0$ with $D(z) \ne 0$, and let $v$ be the collocation polynomial of the proof of @thm:stf-collocation-order. Then
$$ \lvert v(1) \rvert^{2} - \lvert v(0) \rvert^{2} = \int_0^{1} 2 \operatorname{Re} \big( \overline{v(\tau)} \, v'(\tau) \big) \, d\tau . $$
The integrand is a real polynomial in $\tau$ of degree at most $2 s - 1$. Gauss quadrature with $s$ nodes is exact for such polynomials (@thm:qdr-gauss-exact), so the integral equals
$$ \sum_{j = 1}^{s} b_j \, 2 \operatorname{Re} \big( \overline{v(c_j)} \, v'(c_j) \big) = 2 \operatorname{Re} z \sum_{j = 1}^{s} b_j \lvert v(c_j) \rvert^{2} \le 0 , $$
since $v'(c_j) = z v(c_j)$ and $b_j > 0$. So $\lvert R(z) \rvert = \lvert v(1) \rvert \le 1$. This holds on $\mathbb{C}^{-}$ except at the finitely many zeros of $D$. A pole of $R$ in $\mathbb{C}^{-}$ would make $\lvert R \rvert$ unbounded at nearby points of $\mathbb{C}^{-}$, so $R$ has no pole there, and $\lvert R \rvert \le 1$ on all of $\mathbb{C}^{-}$ by continuity.

The Gauss nodes are symmetric, $c_{s + 1 - i} = 1 - c_i$, so $M(1 - \tau) = (-1)^{s} M(\tau)$. Differentiating $j$ times and putting $\tau = 0$ gives $M^{(j)}(1) = (-1)^{s - j} M^{(j)}(0)$. Then $N(z) = \sum_j M^{(j)}(0) (-z)^{s - j} = D(-z)$. Since $D$ has real coefficients, $D(-i y)$ is the complex conjugate of $D(i y)$, and $\lvert R(i y) \rvert = 1$.
:::

The proof is an energy argument: on the test equation with $\operatorname{Re} \lambda \le 0$ the exact $\lvert y \rvert^{2}$ does not grow, and Gauss quadrature keeps this property. The price is $R(\infty) = 1$ for even $s$ and $-1$ for odd $s$, so the Gauss methods are not L-stable, and @fig:stf-l-stability shows that they damp fast components poorly.

## Radau IIA methods

The **Radau IIA method** with $s$ stages is the collocation method whose nodes are the zeros of
$$ M(\tau) = \frac{s!}{(2 s - 1)!} \, \frac{d^{s - 1}}{d\tau^{s - 1}} \Big( \tau^{s - 1} (\tau - 1)^{s} \Big) . $$ {#eq:stf-radau-nodes}
Integrating by parts $s - 1$ times shows that $M$ is orthogonal to the polynomials of degree at most $s - 2$. The boundary terms vanish, since $\tau^{s - 1} (\tau - 1)^{s}$ has a zero of order $s - 1$ at 0 and of order $s$ at 1. By Rolle's theorem the zeros are real, lie in $(0, 1]$, and the last one is $c_s = 1$. So the method has the order $2 s - 1$ by @thm:stf-collocation-order. With one stage it is implicit Euler. With two stages, $c = (\frac{1}{3}, 1)$, and
$$ \begin{array}{c|cc} \frac{1}{3} & \frac{5}{12} & -\frac{1}{12} \\ 1 & \frac{3}{4} & \frac{1}{4} \\ \hline & \frac{3}{4} & \frac{1}{4} \end{array} \qquad\qquad R(z) = \frac{1 + \frac{1}{3} z}{1 - \frac{2}{3} z + \frac{1}{6} z^{2}} . $$ {#eq:stf-radau2}
The method with three stages has order 5. It is the method of the Go programs and of the code Radau5 of Hairer and Wanner [@hairer1996, Section IV.8].

::: proposition prop:stf-radau-l-stable (Radau IIA methods) {lean="none: the proof needs the nodes of the Radau IIA methods for every s, from the zeros of a Jacobi polynomial, and it is long"}
For every $s$ the Radau IIA method has $a_{sj} = b_j$ for all $j$, so $y_1$ equals the last stage value, and $R(\infty) = 0$. The methods with $s = 1$ and $s = 2$ are A-stable and so L-stable.
:::

::: proof
Since $c_s = 1$, @eq:stf-collocation-tableau gives $a_{sj} = \int_0^{1} \ell_j = b_j$, and $y_1 = u(t_0 + c_s h)$. The coefficient of $z^{s}$ in $N$ is $M(1) = 0$, so $N$ has degree at most $s - 1$, while the coefficient of $z^{s}$ in $D$ is $M(0) = \prod_i (-c_i) \ne 0$, as all nodes are positive. Hence $R(z) \to 0$ as $z \to \infty$. For $s = 1$, $R(z) = 1/(1 - z)$ and @prop:stf-trapezoid-a-stable applies. For $s = 2$ the poles of @eq:stf-radau2 are $2 \pm i \sqrt{2}$, in the right half plane, and
$$ \lvert D(i y) \rvert^{2} - \lvert N(i y) \rvert^{2} = \Big( 1 + \frac{y^{2}}{9} + \frac{y^{4}}{36} \Big) - \Big( 1 + \frac{y^{2}}{9} \Big) = \frac{y^{4}}{36} \ge 0 , $$
with $D$ and $N$ the denominator and numerator of @eq:stf-radau2. So $\lvert R(i y) \rvert \le 1$, and @prop:stf-maximum-principle gives A-stability.
:::

The Radau IIA methods are A-stable for every $s$, by a longer argument with the same test [@hairer1996, Section IV.5]. @fig:stf-implicit-regions shows the regions of four implicit methods. For the trapezoidal method and the Gauss method the region is exactly the closed left half plane. For implicit Euler and Radau IIA it is larger: the unstable set is a bounded part of the right half plane, where the exact solution grows.

::: figure fig:stf-implicit-regions {fig=c1-stf-implicit-regions width=0.95}
The regions of four implicit methods (shaded) in the window $[-3, 7] \times [-5, 5]$. Implicit Euler has the unstable set $\lvert z - 1 \rvert < 1$. The trapezoidal method and the Gauss method with two stages both have the region $\operatorname{Re} z \le 0$. The unstable set of Radau IIA with two stages reaches 6 on the real axis and $3.9$ up, around the poles $2 \pm i \sqrt{2}$.
:::

## The cost of a step

For a system of $n$ equations the $s$ stages are $s n$ unknowns, coupled by nonlinear equations. Write $Z_i = Y_i - y_0$ for the stage values $Y_i = y_0 + h \sum_j a_{ij} k_j$. Then
$$ Z_i = h \sum_{j = 1}^{s} a_{ij} f(t_0 + c_j h, y_0 + Z_j) \qquad (i = 1, \dots, s) . $$ {#eq:stf-stage-system}
Fixed point iteration fails on stiff problems for the reason of @sec:osm-implicit: it converges only when $h$ times the Lipschitz constant is small, and that is the step limit we want to avoid. Newton's method for @eq:stf-stage-system needs the Jacobian of the whole system, a matrix of size $s n$ built from the $s$ Jacobians $\partial f/\partial y$ at the stages. Simplified Newton replaces all of them by one matrix $J \approx \partial f/\partial y (t_0, y_0)$. The matrix of the iteration is then $I - h A \otimes J$, with the blocks $\delta_{ij} I - h a_{ij} J$. It does not change during the step, so one LU factorization of cost about $\frac{2}{3} (s n)^{3}$ serves all iterations, and $J$ can even be kept over several steps. The program builds this matrix and iterates until the corrections are at the level of rounding.

```go file=examples/C1/stiff/stiff.go region=radau-iia
J := jac(t, y)
M := make([][]float64, s*n) // I - h (A kron J)
for i := 0; i < s; i++ {
    for p := 0; p < n; p++ {
        M[i*n+p] = make([]float64, s*n)
        for j := 0; j < s; j++ {
            for q := 0; q < n; q++ {
                M[i*n+p][j*n+q] = -h * m.A[i][j] * J[p][q]
            }
        }
        M[i*n+p][i*n+p]++
    }
}
Z := make([]float64, s*n) // the stage increments Z_i = Y_i - y, from 0
evals := 0
for it := 0; it < 10; it++ {
    F := make([][]float64, s)
    for j := 0; j < s; j++ {
        Y := make([]float64, n)
        for p := range Y {
            Y[p] = y[p] + Z[j*n+p]
        }
        F[j] = f(t+m.C[j]*h, Y)
    }
    evals += s
    G := make([]float64, s*n) // minus the residual of Z = h (A kron I) F
    for i := 0; i < s; i++ {
        for p := 0; p < n; p++ {
            g := Z[i*n+p]
            for j := 0; j < s; j++ {
                g -= h * m.A[i][j] * F[j][p]
            }
            G[i*n+p] = -g
        }
    }
    d := solve(M, G)
    small := true
    for i := range Z {
        Z[i] += d[i]
        if math.Abs(d[i]) > 1e-12*(1+ode.Norm(y)) {
            small = false
        }
    }
    if small {
        z := make([]float64, n)
        for p := range z {
            z[p] = y[p] + Z[(s-1)*n+p] // the method is stiffly accurate: y_1 = Y_s
        }
        return z, evals, true
    }
}
```

Production codes go further. The matrix $A$ of Radau IIA with three stages has one real eigenvalue and a pair of complex ones. A change of basis splits $I - h A \otimes J$ into one real and one complex system of size $n$, which costs about five times less than the full system of size $3 n$ [@hairer1996, Section IV.8]. Our function `Radau` controls the step by step doubling: it compares one step with two half steps, and their difference over $2^{5} - 1$ estimates the error. This is simple and safe, but it costs three steps for each accepted one. On Robertson's problem with the relative tolerance $10^{-6}$ it takes the 23 steps of @fig:stf-robertson.

::: check chk:stf-implicit-rk
1. Find the tableau of the collocation method with $s = 1$ and the node $c_1 = \theta$.
2. Check with @eq:stf-mnd that $c = (\frac{1}{3}, 1)$ gives the $R$ of @eq:stf-radau2.
3. How many unknowns does one step of Radau IIA with three stages have for Robertson's problem, and what is the size of the Newton matrix?
:::
