---
title: Fundamental solutions
---

Let $L = \sum_{|\alpha| \le k} a_\alpha \partial^\alpha$ be a differential operator on $\mathbb{R}^n$ with constant coefficients $a_\alpha \in \mathbb{C}$. To solve $L u = f$ for many right sides $f$, it is enough to solve it once, for $f = \delta$.

::: definition def:lcvx-fundamental (Fundamental solution)
A **fundamental solution of a differential operator** $L$ with constant coefficients on $\mathbb{R}^n$ is a distribution $E \in \mathcal{D}'(\mathbb{R}^n)$ with $L E = \delta$.
:::

::: lean def:lcvx-fundamental
:::

By @prop:lcvx-heaviside, $H$ is a fundamental solution of $d/dx$, and $\frac12 |x|$ is one of $d^2/dx^2$. If $L h = 0$, then $E + h$ is another one, for example $\frac12 |x| + a x + b$ for $d^2/dx^2$.

## The Laplacian in the plane and in space

Let $\Delta = \partial_1^2 + \dots + \partial_n^2$. For a radial function $e(r)$ with $r = |x|$, $\Delta e = e'' + e'/r$ in the plane and $e'' + 2 e'/r$ in space. So $\log |x|$ on $\mathbb{R}^2$ and $1/|x|$ on $\mathbb{R}^3$ are harmonic away from $0$. Both are locally integrable, since in polar coordinates $\int_0^1 r |\log r| \, dr$ and $\int_0^1 r^2 \, r^{-1} \, dr$ are finite. The delta comes from the boundary terms of Green and Gauss at $0$. @fig:lcvx-fundamental shows the two functions.

::: figure fig:lcvx-fundamental {fig=n7-lcvx-fundamental width=0.95}
Left: level curves of $E_2(x) = \frac{1}{2 \pi} \log |x|$ in the plane, circles about $0$. Right: $E_2$ and $E_3(x) = -\frac{1}{4 \pi |x|}$ along a line through $0$, for $|x| \le 2$. Both tend to $-\infty$ at $0$, $E_3$ faster.
:::

::: theorem thm:lcvx-fundamental-laplace (Fundamental solutions of the Laplacian) {lean="none: Mathlib has no Green formula for the region outside a ball"}
1. On $\mathbb{R}^2$, $E_2(x) = \frac{1}{2 \pi} \log |x|$ satisfies $\Delta E_2 = \delta$.
2. On $\mathbb{R}^3$, $E_3(x) = - \frac{1}{4 \pi |x|}$ satisfies $\Delta E_3 = \delta$.
:::

::: proof
Part 1. Let $\varphi$ have support in $B(0, R)$. By dominated convergence,
$$ \langle \Delta E_2, \varphi \rangle = \int E_2 \, \Delta \varphi \, dx = \lim_{\varepsilon \to 0} \iint_{D_\varepsilon} E_2 \, \Delta \varphi \, dA , $$
where $D_\varepsilon$ is the annulus $\varepsilon \le |x| \le R$. Write $E = E_2$ and $x = (x_1, x_2)$, and let
$$ P = - (E \, \partial_2 \varphi - \varphi \, \partial_2 E) , \qquad Q = E \, \partial_1 \varphi - \varphi \, \partial_1 E . $$
Then $\partial_1 Q - \partial_2 P = E \Delta \varphi - \varphi \Delta E = E \Delta \varphi$ on $D_\varepsilon$. Apply @thm:green-general with the outer circle run counterclockwise and the inner circle clockwise. On the outer circle $\varphi = 0$ with its derivatives. On the circle $(\varepsilon \cos t, \varepsilon \sin t)$, $P \, dx_1 + Q \, dx_2 = (E \, \partial_r \varphi - \varphi \, \partial_r E) \, \varepsilon \, dt$, where $\partial_r$ is the derivative along $x/|x|$. So
$$ \iint_{D_\varepsilon} E \, \Delta \varphi \, dA = - \int_0^{2 \pi} \Big( \frac{\log \varepsilon}{2 \pi} \partial_r \varphi - \frac{\varphi}{2 \pi \varepsilon} \Big) \varepsilon \, dt . $$
The first part is at most $\varepsilon |\log \varepsilon| \sup |\nabla \varphi| \to 0$. The second part is the mean of $\varphi$ on the circle, which tends to $\varphi(0)$.

Part 2. Let $S_\varepsilon$ be the shell $\varepsilon \le |x| \le R$ in $\mathbb{R}^3$, $E = E_3$, and $\mathbf{F} = E \nabla \varphi - \varphi \nabla E$. Then $\operatorname{div} \mathbf{F} = E \Delta \varphi$ on $S_\varepsilon$, and by @thm:gauss-general, $\iiint_{S_\varepsilon} E \Delta \varphi \, dV$ is the flux of $\mathbf{F}$ out of $S_\varepsilon$. On the inner sphere the outward normal is $- x/\varepsilon$, $E = -1/(4 \pi \varepsilon)$ and $\partial_r E = 1/(4 \pi \varepsilon^2)$. So the flux is
$$ \iint_{|x| = \varepsilon} \Big( \frac{1}{4 \pi \varepsilon} \partial_r \varphi + \frac{\varphi}{4 \pi \varepsilon^2} \Big) \, dS . $$
The first part is at most $\varepsilon \sup |\nabla \varphi|$, and the second part is the mean of $\varphi$ over the sphere, which tends to $\varphi(0)$.
:::

Up to sign, the constants are the inverses of the length of the unit circle and the area of the unit sphere. @exr:lcvx-heat treats the heat operator.

## Convolution and the solution of Lu = f

For $u \in \mathcal{D}'(\mathbb{R}^n)$ and $f \in C_c^\infty(\mathbb{R}^n)$, the convolution is the function
$$ (u * f)(x) = \langle u , f(x - \cdot) \rangle , $$
where $f(x - \cdot)$ is the test function $y \mapsto f(x - y)$. For $u = u_g$ it is the convolution $g * f$ of N6, and $\delta * f = f$.

::: proposition prop:lcvx-solve (Solving Lu = f) {lean="none: Mathlib has no convolution of a distribution and a test function"}
Let $u \in \mathcal{D}'(\mathbb{R}^n)$ and $f \in C_c^\infty(\mathbb{R}^n)$.

1. The function $u * f$ is smooth, and $\partial^\alpha (u * f) = u * \partial^\alpha f = (\partial^\alpha u) * f$.
2. If $E$ is a fundamental solution of $L$, then $L (E * f) = f$.
:::

::: proof
Part 1. Fix $x$ and a unit vector $e_j$, and let $\theta_t(y) = (f(x + t e_j - y) - f(x - y))/t$ for $0 < |t| \le 1$. These have supports in one compact set, and by the mean value theorem $\partial^\beta \theta_t \to \partial^\beta [(\partial_j f)(x - \cdot)]$ uniformly. So $\theta_t \to (\partial_j f)(x - \cdot)$ in $\mathcal{D}(\mathbb{R}^n)$, and $\partial_j (u * f)(x) = (u * \partial_j f)(x)$. In the same way $u * f$ is continuous, and induction gives all derivatives. Since $(\partial_j f)(x - y) = - \partial_{y_j} [f(x - y)]$, also $u * \partial_j f = (\partial_j u) * f$.

Part 2. By part 1, $L (E * f) = (L E) * f = \delta * f = f$.
:::

For $n = 2$ and $f \in C_c^\infty(\mathbb{R}^2)$, this says that
$$ u(x) = \frac{1}{2 \pi} \int_{\mathbb{R}^2} \log |x - y| \, f(y) \, dy $$ {#eq:lcvx-log-potential}
solves $\Delta u = f$. Each other solution differs from it by a harmonic function.

Do all operators with constant coefficients have a fundamental solution? Malgrange and Ehrenpreis answered yes, independently [@malgrange1956; @ehrenpreis1954].

::: theorem thm:lcvx-malgrange-ehrenpreis (Malgrange-Ehrenpreis) {lean="none: Mathlib has no theorem on fundamental solutions of operators with constant coefficients"}
Each differential operator $L \ne 0$ with constant coefficients on $\mathbb{R}^n$ has a fundamental solution.
:::

The proofs use the Fourier transform of N8 and the Hahn-Banach theorem. @exr:lcvx-malgrange1956 treats ordinary differential operators.

## The Poisson equation on a grid

We check @eq:lcvx-log-potential on a computer against the five point difference equation.

::: algorithm alg:lcvx-poisson (Solve the Poisson equation by convolution)
1. given $f$ with support in the square $[-1, 1]^2$ and an even number $N$; let $h = 2/N$, and let $y_{i j}$ be the centres of the $N^2$ cells of side $h$ in the square
2. for each node $x$ of the grid of step $h$ on $[-2, 2]^2$, set $u(x) = \frac{h^2}{2 \pi} \sum_{i, j} f(y_{i j}) \log |x - y_{i j}|$
3. find $v$ on the same nodes with $v = u$ on the boundary of $[-2, 2]^2$ and, at each interior node, $v(x + h e_1) + v(x - h e_1) + v(x + h e_2) + v(x - h e_2) - 4 v(x) = h^2 f(x)$, by successive over-relaxation
4. return $\max |u - v|$ over the nodes
:::

```go file=examples/N7/distrib/distrib.go region=poisson
u := make([][]float64, m+1)
for a := range m + 1 {
    u[a] = make([]float64, m+1)
    for b := range m + 1 {
        x1, x2 := -2+float64(a)*h, -2+float64(b)*h
        s := 0.0
        for i := range n {
            for j := range n {
                y1, y2 := -1+(float64(i)+0.5)*h, -1+(float64(j)+0.5)*h
                s += f(y1, y2) * math.Log(math.Hypot(x1-y1, x2-y2))
            }
        }
        u[a][b] = h * h / (2 * math.Pi) * s
    }
}
```

The nodes are never cell centres, so the logarithm is finite. The package test runs the algorithm for $f(x) = \psi(|x|)$. The difference is $6.37 \times 10^{-4}$ for $N = 16$ and $1.69 \times 10^{-4}$ for $N = 32$. It falls by the factor $3.78$, near $4$, as for a method of order $2$.

::: check chk:lcvx-fundamental
1. Show that $\frac12 \operatorname{sign} x$ is a fundamental solution of $d/dx$. Which functions $c H + d$ with constants $c$ and $d$ are?
2. Check that $\Delta \log |x| = 0$ on $\mathbb{R}^2 \setminus \{0\}$ in the coordinates $x$ and $y$.
3. For $f \in C_c^\infty(\mathbb{R})$, write $H * f$ as an integral, and check that its derivative is $f$.
:::
