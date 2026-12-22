---
title: Exercises
---

::: exercise exr:pfs-symbols {level=1}
Give the symbol and its real zeros for $\frac{d}{dx} + 2$ on $\mathbb{R}$, for $\Delta^2$ on $\mathbb{R}^n$, for $\partial_x\partial_y$ and $\partial_x + i\partial_y$ on $\mathbb{R}^2$, and for $i\partial_t + \Delta$ and $\partial_t^2 - \Delta + \mu^2$ on $\mathbb{R}^n \times \mathbb{R}$ with $\mu > 0$. The dual variable of $t$ is $\tau$.
:::

::: exercise exr:pfs-first-order {level=1}
Let $a \in \mathbb{R}$. Find a fundamental solution of $\frac{d}{dx} + a$ with support in $[0, \infty)$, and one with support in $(-\infty, 0]$. Which of them are tempered?
:::

::: exercise exr:pfs-third-order {level=1}
Find the dispersion relation of $u_t + u_{xxx} = 0$ on the line, the phase speed and the group velocity. In which direction do packets move?
:::

::: exercise exr:pfs-heat-semigroup {level=1}
Write down the transform of $K_t$. Use it to prove $\int K_t \, dx = 1$ and $K_s * K_t = K_{s+t}$ for $s, t > 0$.
:::

::: exercise exr:pfs-exponential {level=2}
Let $a > 0$. Find the fundamental solution of $\frac{d^2}{dx^2} - a^2$ on $\mathbb{R}$ that tends to $0$ at $\pm\infty$, and the one with support in $[0, \infty)$. What is their difference?
:::

::: exercise exr:pfs-heat-proof {level=2}
Prove part 1 of @prop:pfs-heat with the transform in $x$, as in Steps 5 and 6 of the proof of @thm:pfs-wave.
:::

::: exercise exr:pfs-complex {level=2}
Prove without the logarithm that $E = \frac{1}{2\pi(x + iy)}$ satisfies $(\partial_x + i\partial_y)E = \delta$. Use polar coordinates.
:::

::: exercise exr:pfs-difference {level=2}
1. Show that two fundamental solutions of $P(\partial)$ differ by a solution of $P(\partial)u = 0$, and that each such $u$ occurs. Find all fundamental solutions of $\frac{d^2}{dx^2}$.
2. Show that $E$ of @eq:pfs-heat is the only tempered forward fundamental solution of $\partial_t - \Delta$. What is the support of the transform of the difference of two of them?
:::

::: exercise exr:pfs-tensor {level=2}
Let $E_1$ and $E_2$ be locally integrable functions on $\mathbb{R}$ with $P_1(\frac{d}{dx})E_1 = \delta$ and $P_2(\frac{d}{dx})E_2 = \delta$. Show that $E_1(x)E_2(y)$ is a fundamental solution of $P_1(\partial_x)P_2(\partial_y)$ on $\mathbb{R}^2$. Find one of $\partial_x\partial_y$.
:::

::: exercise exr:pfs-laplace-proof {level=3}
Prove part 2 of @prop:pfs-laplace. Study $m(t) = \int K_t\varphi \, dx$ for a test function $\varphi$.
:::

::: exercise exr:pfs-bilaplacian {level=3}
Show that $-\frac{|x|}{8\pi}$ is a fundamental solution of $\Delta^2$ on $\mathbb{R}^3$. Find a radial one on $\mathbb{R}^5$ of the form $c|x|^{-1}$.
:::

::: exercise exr:pfs-three-weights {level=3}
Let $m = 2$ in @lem:pfs-weights.

1. Check the three sums by a computation, and show that $\sum_j a_j\lambda_j^3 = \lambda_0 + \lambda_1 + \lambda_2$.
2. Use @eq:pfs-wagner with $\eta = 1$ and positive $\lambda_j$ for $\frac{d^2}{dx^2}$. Which fundamental solution do you find?
:::

::: exercise exr:pfs-plane-wave {level=3}
Prove part 1 of @thm:pfs-wave for $n = 2$ without the sphere: turn $\xi$ to the first axis and integrate first over $x_2$. Then write the solution of $u_{tt} = \Delta u$ on $\mathbb{R}^2$ with $u = g$, $u_t = h$ at $t = 0$ and $g, h \in \mathcal{S}(\mathbb{R}^2)$ for $t > 0$ as integrals.
:::

::: exercise exr:pfs-liouville {level=3}
1. Let the symbol of $P(\partial)$ on $\mathbb{R}^n$ have no real zero except perhaps $\xi = 0$. Show that each tempered solution of $P(\partial)u = 0$ is a polynomial.
2. Let $u$ be harmonic on $\mathbb{R}^n$ with $|u(x)| \le C(1 + |x|)^N$. Show that $u$ is a polynomial of degree at most $N$.
:::

::: exercise exr:pfs-malgrange1956 {level=4 source=malgrange1956}
The first proofs of Malgrange and of Ehrenpreis [@ehrenpreis1954] start from an estimate for $P(\partial)\varphi$ and use the Hahn-Banach theorem. Here is an estimate of this kind. Let $P$ have the degree $m$ with $P_m(\eta) \ne 0$ for some $\eta \in \mathbb{R}^n$.

1. Let $p(z)$ be a polynomial of degree $m$ in one variable with the leading coefficient $a$, and let $F$ be holomorphic on $\mathbb{C}$. Show that $|aF(0)| \le \frac{1}{2\pi} \int_0^{2\pi} |p(e^{i\theta})F(e^{i\theta})| \, d\theta$. The polynomial $z^m \, \overline{p(1/\bar z)}$ has the same modulus on the unit circle.
2. Let $\varphi \in C_c^\infty(\mathbb{R}^n)$ be $0$ for $|x| > R$. Apply part 1 to $p(z) = P(2\pi i\xi + z\eta)$ and $F(z) = \int \varphi(x) e^{-(2\pi i\xi + z\eta) \cdot x} \, dx$, and show that $|P_m(\eta)| \, \lVert\varphi\rVert_{L^2} \le e^{|\eta|R} \, \lVert P(\partial)\varphi \rVert_{L^2}$.
3. Let $U$ be bounded and open and $f \in L^2(U)$. Use part 2 for $P(-\partial)$ to find $u \in L^2(U)$ with $P(\partial)u = f$ in the sense of distributions.
:::

::: exercise exr:pfs-lewy1957 {level=4 source=lewy1957}
Let $z = x + iy$ and $L = \partial_x + i\partial_y - 2iz\partial_t$ on $\mathbb{R}^3$. Suppose that $u$ is of class $C^1$ near $0$ and $Lu = \psi'(t)$ with a real function $\psi$ of class $C^1$.

1. For small $r > 0$ let $V(r^2, t) = \int_{|z| = r} u(x, y, t) \, dz$. Show that $V_s = i\pi\psi' + iV_t$ with $s = r^2$.
2. Show that $V + \pi\psi$ is holomorphic in $t + is$ for $s > 0$, continuous up to $s = 0$ and real there. Conclude by reflection that $\psi$ is analytic near $0$.
3. Find a smooth $f$ for which $Lu = f$ has no solution of class $C^1$ near $0$.
:::

::: exercise exr:pfs-period {level=2 compute=true}
Solve the heat equation with $g = e^{-x^2}$ by @alg:pfs-spectral with $N = 256$ and $t = 1$.

1. Compute the largest error on the grid for $\ell = 8, 12, 16, 20$, and compare with @eq:pfs-period-error.
2. Compute the error at $x = 0$ for $\ell = 8$. Which copies cause it?
3. Which period would you take for $t = 4$ and an error below $10^{-6}$?
:::

::: exercise exr:pfs-lean {level=2 lean=true}
In Lean with Mathlib, let $x$, $y$ and $z$ be three different real numbers. Prove that the weights of @lem:pfs-weights for $m = 2$ have the sum $0$. Use `field_simp` and `ring`.
:::

## Talk about it

- Two people find different fundamental solutions of one operator. How can they check both, and which one should they use?
- Heat arrives everywhere at once, and a sound does not. Where do you see this in the pictures of $E$ and $W$?
- Why does a stone in a pond make rings of different wave lengths, although the splash has no wave length?
- Project: record ten seconds of a spring or a long wire that is struck once. Make a picture of time against frequency by short transforms. Find the arrival time of each frequency, and compare the group velocity with the model $u_{tt} + a^2 u_{xxxx} = 0$.
