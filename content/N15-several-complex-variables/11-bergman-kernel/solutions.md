---
title: Solutions
---

## Check yourself

::: answer chk:berg-opening
1. $F'(z) = \frac{2i}{(z+i)^2}$ and $\lvert F'(i) \rvert = \frac12$. Since $F(i) = 0$, we get $m_H(i) = \frac14 \cdot \frac1\pi = \frac{1}{4\pi}$.
2. $m_\Omega(a) \ge m_{\Omega'}(a)$. The restriction to $\Omega$ of a function on $\Omega'$ has the same value at $a$, and its integral is not larger.
3. The constants $f = c / \sqrt\pi$ with $\lvert c \rvert = 1$. By @eq:berg-disc-norm each other coefficient adds to the integral, but not to $f(0)$.
:::

::: answer chk:berg-kernel
1. We use $\int_\Delta z \, d\lambda = 0$ and $\int_\Delta \lvert z \rvert^2 \, d\lambda = \frac\pi2$. So $(f, z) = \int (1 - 2i \bar z) z \, d\lambda = - i \pi$, and $(z, f) = i\pi$ is the conjugate. For $w = \frac i2$ we have $\bar w = - \frac i2$ and $K_w(z) = \frac{1}{\pi (1 + \frac i2 z)^2}$.
2. It is 0 for points in different sets. The space $A^2(\Omega)$ is the orthogonal sum of $A^2(\Omega_1)$ and $A^2(\Omega_2)$, with functions continued by 0. For $z, w \in \Omega_1$ it is $K_{\Omega_1}(z, w)$.
3. The bound on compact sets in part 1. If $e^{-\varphi}$ is near 0, a function can be large and have a small norm.
:::

::: answer chk:berg-examples
1. For the first pair $\langle z, w \rangle = 0$, so $K = \frac{2}{\pi^2} = 0.2026$. For the second pair $\langle z, w \rangle = \frac12 \cdot \overline{\frac i2} = - \frac i4$, so $K = \frac{2}{\pi^2} (1 + \frac i4)^{-3} = 0.1373 - 0.1241 \, i$.
2. On $\Delta \setminus \{0\}$ we have $\int \lvert z \rvert^{-2} \, d\lambda = 2\pi \int_0^1 \frac{d\varrho}{\varrho} = \infty$. On $T$ the variable $z$ runs through a disc of area $\pi \lvert w \rvert^2$. This factor cancels $\lvert w \rvert^{-2}$, and the integral is $\pi^2$.
3. On none of them. For $B_2$, $\Delta^2$ and $E$ one sees $K_\Omega(z, z) \to \infty$ at the boundary from the formulas. On $T$ let $q = \lvert z \rvert^2 / \lvert w \rvert^2 < 1$. Then $K_T = \bigl( \pi^2 \lvert w \rvert^2 (1 - q)^2 (1 - \lvert w \rvert^2)^2 \bigr)^{-1}$. At a boundary point $w \to 0$ or $\lvert w \rvert \to 1$ or $q \to 1$, and the other factors are at most 1.
:::

::: answer chk:berg-metric
1. $\sqrt2 \int_0^{1/2} \frac{dt}{1 - t^2} = \sqrt2 \operatorname{artanh} \frac12 = \frac{\log 3}{\sqrt2} = 0.777$.
2. Here $1 - \lvert z \rvert^2 = \frac34$. For $v = (1, 0)$ the value is $3 \bigl( \frac43 + \frac14 \cdot \frac{16}{9} \bigr) = \frac{16}{3}$. For $v = (0, 1)$ it is $3 \cdot \frac43 = 4$.
3. $f = 1$. At the boundary point 0 the quotient tends to $1 / \frac1\pi = \pi$.
:::

::: answer chk:berg-boundary
1. With $\rho = \frac{1}{2R} (\lvert z \rvert^2 - R^2)$ the gradient has length 1 on the boundary, and $\lambda = \frac{1}{2R}$. So the limit is $\frac{1}{4 \pi^2 R}$. The kernel is $\frac{2 R^2}{\pi^2 (R^2 - \lvert z \rvert^2)^3}$, and $R^2 - \lvert z \rvert^2 = d (2R - d)$. This gives $\frac{2 R^2}{\pi^2 (2R)^3}$, the same number.
2. The set $E_-$ contains all of $\Phi(\Omega \cap U)$, and monotony is enough. The set $E_+$ need not lie in $V$. So we know only $K_{\Phi(\Omega \cap U)} \le K_{E_+ \cap V}$, and the lemma compares $E_+ \cap V$ with $E_+$.
3. It is $\frac{1}{4\pi}$ on both circles. For $n = 1$ each open set is pseudoconvex, each smooth boundary point is strongly pseudoconvex, and the product is empty.
:::

::: answer chk:berg-hypersurface
1. With $\rho = \operatorname{Im} w$ we have $\rho_{\bar z} = 0$ and $\rho_{\bar w} = \frac i2$. So $L = \partial / \partial \bar z$ up to a factor, and $[L, \bar L] = 0$.
2. Only $w^2$, the restriction of a holomorphic function. With @eq:berg-heisenberg we get $L \bar z = 1$ and $L \lvert z \rvert^2 = z$.
:::

::: answer chk:berg-bochner
1. In @prop:berg-cr. Only for a CR function $f$ is there an extension $f_1$ with $\bar\partial f_1 = 0$ at all points of $\partial\Omega$.
2. No. With @eq:berg-sphere-field we get $L(\bar z w) = w^2 \ne 0$. So it is not a CR function. There is also a reason without derivatives. The integral of $\bar z w \cdot z \bar w$ over the sphere is positive. For a continuous $F$ on the closed ball that is holomorphic inside, $\int F \cdot z \bar w \, d\sigma = 0$: replace $z$ by $e^{i\theta} z$ and take the mean over $\theta$.
3. Then $\alpha = \rho \beta_1$ inside and 0 outside. This form is continuous, but in general not of class $C^1$, and @thm:hart-compact does not apply.
:::

::: answer chk:berg-lewy-extension
1. To the inside, where $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1 < 0$. Near $(1, 0)$ the function $\sum_k e^{-\sqrt k} z^k$ of @ex:berg-sphere does not extend to the outside. Suppose that it does, and take $w = 0$. Then the extension and the series have the same values on an arc of the circle $\lvert z \rvert = 1$. By Morera's theorem the series extends holomorphically across $z = 1$. The closed disc with center $\frac12$ and radius $\frac12$ meets the unit circle only at $1$. So the Taylor series at $\frac12$ converges at some $x > 1$. Its coefficients are sums of numbers $\ge 0$. So we may reorder the double sum, and it is $\sum_k e^{-\sqrt k} x^k$. But this series diverges.
2. For these $w$ the form $\alpha(\cdot, w)$ is 0, so $u_0(\cdot, w) = 0$. The identity theorem carries this to all $w \in V$ with $\lvert z \rvert > r$.
:::

::: answer chk:berg-lewy
1. $u = \bar z$.
2. In the reflection. The function $V$ has the boundary values $2\pi\psi$, and @thm:harm-schwarz-reflection needs that they are real.
3. Near $(0, 1)$ yes: there $\psi(t) = t^3$ and $\psi' = 3t^2$ is real analytic, so the Cauchy-Kovalevskaya theorem gives a solution. Near $(0, 0)$ no, because $\lvert t \rvert^3$ is of class $C^1$ but not real analytic.
:::

## Exercises

::: solution exr:berg-radius
Use $F(z) = \frac{z - a}{R}$ in @eq:berg-transform:
$$ K(z, w) = \frac{1}{R^2} \cdot \frac{1}{\pi \bigl( 1 - \frac{(z - a) \overline{(w - a)}}{R^2} \bigr)^2} = \frac{R^2}{\pi \bigl( R^2 - (z - a) \overline{(w - a)} \bigr)^2} . $$
:::

::: solution exr:berg-center
The linear map $F(z) = (z_1 / a_1, \ldots, z_n / a_n)$ takes $\Omega$ onto $B_n$, with $\det F' = (a_1 \cdots a_n)^{-1}$. By @eq:berg-transform and @eq:berg-ball
$$ K_\Omega(0, 0) = \frac{n!}{\pi^n \, a_1^2 \cdots a_n^2} . $$
The volume of $\Omega$ is $a_1^2 \cdots a_n^2 \cdot \frac{\pi^n}{n!}$, so the product of the two numbers is 1.
:::

::: solution exr:berg-product
Fix $(w, w') \in \Omega_1 \times \Omega_2$ and put $k(z, z') = K_{\Omega_1}(z, w) \, K_{\Omega_2}(z', w')$. This function is holomorphic, and by Fubini's theorem $\lVert k \rVert^2 = K_{\Omega_1}(w, w) K_{\Omega_2}(w', w') < \infty$.

Let $f \in A^2(\Omega_1 \times \Omega_2)$. By Fubini's theorem $f(\cdot, z') \in A^2(\Omega_1)$ for almost all $z'$. For these $z'$
$$ \int_{\Omega_1} \overline{K_{\Omega_1}(z, w)} \, f(z, z') \, d\lambda(z) = f(w, z') , \qquad \lvert f(w, z') \rvert^2 \le K_{\Omega_1}(w, w) \int_{\Omega_1} \lvert f(z, z') \rvert^2 \, d\lambda(z) . $$
The second formula shows that $f(w, \cdot) \in A^2(\Omega_2)$. The function $\bar k f$ is integrable, so
$$ (k, f) = \int_{\Omega_2} \overline{K_{\Omega_2}(z', w')} \, f(w, z') \, d\lambda(z') = f(w, w') . $$
Only one function in $A^2(\Omega_1 \times \Omega_2)$ has this property for all $f$, and it is the kernel.
:::

::: solution exr:berg-entire
1. Let $f \in A^2(\mathbb{C}^n)$ and $a \in \mathbb{C}^n$. By @eq:hsev-l2-bound for the polydisc with radii $\delta$ we have $\lvert f(a) \rvert^2 \le (\pi \delta^2)^{-n} \lVert f \rVert^2$ for each $\delta > 0$. Let $\delta \to \infty$.
2. The weight depends only on the numbers $\lvert z_j \rvert$. So the proof of @prop:berg-reinhardt works with $e^{-\lvert z \rvert^2} d\lambda$ in the place of $d\lambda$, and the monomials are a complete orthogonal system. In polar coordinates
$$ \lVert z^\alpha \rVert_\varphi^2 = \prod_{j=1}^n 2\pi \int_0^\infty \varrho^{2\alpha_j + 1} e^{-\varrho^2} \, d\varrho = \pi^n \alpha! , \qquad K_\varphi(z, w) = \frac{1}{\pi^n} \sum_\alpha \frac{z^\alpha \bar w^\alpha}{\alpha!} = \frac{1}{\pi^n} \, e^{\langle z, w \rangle} . $$
:::

::: solution exr:berg-punctured
The set $\Delta \setminus \{0\}$ is a Reinhardt domain. For $k \in \mathbb{Z}$ we have $\int \lvert z \rvert^{2k} \, d\lambda = 2\pi \int_0^1 \varrho^{2k+1} \, d\varrho$, and this is finite only for $k \ge 0$. By the proof of @prop:berg-reinhardt the Laurent series of $f \in A^2(\Delta \setminus \{0\})$ contains only the powers in $\Lambda = \mathbb{N}_0$. So it is a power series, and it defines the extension of $f$ to $\Delta$. One point has measure 0, so the norm is the same.

Hence $A^2(\Delta \setminus \{0\})$ is the space of all restrictions of $A^2(\Delta)$, with the same inner product. The kernel is $\frac{1}{\pi (1 - z \bar w)^2}$.
:::

::: solution exr:berg-triangle
On $T$ we have $w \ne 0$, and $z = 0$ is possible. So $z^a w^b$ is holomorphic for $a \ge 0$ and $b \in \mathbb{Z}$. First integrate over $\lvert z \rvert < \lvert w \rvert$:
$$ \lVert z^a w^b \rVert^2 = \int_\Delta \lvert w \rvert^{2b} \, \frac{\pi \lvert w \rvert^{2a+2}}{a + 1} \, d\lambda(w) = \frac{2\pi^2}{a+1} \int_0^1 \varrho^{2(a + b) + 3} \, d\varrho . $$
This is finite exactly for $a + b \ge -1$, and then it is $\frac{\pi^2}{(a+1)(a+b+2)}$.

Put $m = a + b + 1 \ge 0$, $x = z \overline{z'}$ and $y = w \overline{w'}$. Then $x^a y^b = \frac1y \bigl( \frac xy \bigr)^a y^m$, and
$$ K_T = \frac{1}{\pi^2 y} \sum_{a=0}^\infty (a+1) \Bigl( \frac xy \Bigr)^a \sum_{m=0}^\infty (m+1) \, y^m = \frac{1}{\pi^2 \, y \, \bigl( 1 - \frac xy \bigr)^2 (1 - y)^2} . $$
This is @eq:berg-triangle.
:::

::: solution exr:berg-increasing
Let $k_\nu = K_{\Omega_\nu}(\cdot, w)$ and $c_\nu = K_{\Omega_\nu}(w, w)$. By part 5 of @thm:berg-kernel the numbers $c_\nu$ decrease and are at least $K_\Omega(w, w)$. Let $c$ be their limit.

Each compact set $Q \subset \Omega$ lies in some $\Omega_\mu$. For $\nu \ge \mu$ the norm of $k_\nu$ on $\Omega_\mu$ is at most $\sqrt{c_\nu} \le \sqrt{c_1}$. So by @eq:berg-compact for $\Omega_\mu$ the functions $k_\nu$ with $\nu \ge \mu$ have a common bound on $Q$. By @thm:hsev-montel for $\Omega_1, \Omega_2, \ldots$ and a diagonal sequence, each subsequence of $(k_\nu)$ has a subsequence that converges locally uniformly on $\Omega$ to some $k \in \mathcal{O}(\Omega)$.

We have $k(w) = c$. By @thm:mct-fatou, with $k_\nu$ continued by 0, $\lVert k \rVert^2 \le \lim c_\nu = c$. If $c > 0$, part 4 of @thm:berg-kernel gives $K_\Omega(w, w) \ge \lvert k(w) \rvert^2 / \lVert k \rVert^2 \ge c$. For $c = 0$ this is also true. So $c = K_\Omega(w, w)$, and with $K_w = K_\Omega(\cdot, w)$
$$ \lVert k - K_w \rVert^2 = \lVert k \rVert^2 - 2 \operatorname{Re} (K_w, k) + \lVert K_w \rVert^2 \le c - 2c + c = 0 . $$
So $k = K_w$ for each such subsequence. Hence the whole sequence $(k_\nu)$ converges to $K_w$ locally uniformly.
:::

::: solution exr:berg-bidisc
By @ex:berg-metric-ball a curve $\gamma = (\gamma_1, \gamma_2)$ on $[0, 1]$ has the length $\sqrt2 \int_0^1 \sqrt{h_1^2 + h_2^2} \, dt$ with $h_j = \lvert \gamma_j' \rvert / (1 - \lvert \gamma_j \rvert^2)$. Let $\gamma$ go from $(0, 0)$ to $(r, s)$.

*The lower bound.* We show $\int_0^1 h_1 \, dt \ge R = \operatorname{artanh} r$. For $r > 0$ let $t_0$ be the last zero of $\gamma_1$. For $t > t_0$ we have $\bigl\lvert \frac{d}{dt} \lvert \gamma_1 \rvert \bigr\rvert \le \lvert \gamma_1' \rvert$, so $h_1$ is at least the derivative of $\operatorname{artanh} \lvert \gamma_1 \rvert$. Integrate from $t_0$ to 1. In the same way $\int h_2 \, dt \ge S = \operatorname{artanh} s$. The length of the vector $\int (h_1, h_2) \, dt$ is at most the integral of the length. So the length of $\gamma$ is at least $\sqrt2 \sqrt{R^2 + S^2}$.

*A curve with this length.* Take $\gamma(t) = (\tanh(Rt), \tanh(St))$. Then $h_1 = R$ and $h_2 = S$. The distance is
$$ \sqrt{2} \, \sqrt{(\operatorname{artanh} r)^2 + (\operatorname{artanh} s)^2} . $$
For $0 < s < r$ the quotient $h_1 / h_2$ is not constant on the segment from $(0, 0)$ to $(r, s)$. So the segment is longer than $\gamma$.
:::

::: solution exr:berg-isometry
By @eq:berg-metric-ball $\lvert v \rvert_0^2 = (n+1) \lvert v \rvert^2$. So the linear map $A = F'(0)$ satisfies $\lvert A v \rvert = \lvert v \rvert$ for all $v$, and it is unitary. The map $A^{-1} \circ F$ takes $B_n$ into $B_n$, fixes 0, and has the derivative $I$ there. By @thm:hsev-cartan it is the identity. So $F = A$.

With the automorphisms $\varphi_a$ more follows. A holomorphic map $B_n \to B_n$ that keeps the Bergman metric at one single point is an automorphism.
:::

::: solution exr:berg-annulus-projection
In polar coordinates $\int_A \overline{z^k} \, \bar z \, d\lambda = 0$ for $k \ne -1$. For $k = -1$ the function $\overline{z^{-1}} \, \bar z = 1$ has the integral $\pi (1 - r^2)$. By @ex:berg-annulus $\lVert z^{-1} \rVert^2 = 2\pi \log \frac1r$. So
$$ P_A \bar z = \frac{1 - r^2}{2 \log(1/r)} \cdot \frac1z , \qquad u = \bar z - \frac{1 - r^2}{2 \log(1/r)} \cdot \frac1z . $$
Here $u = \bar z - P_A \bar z$ solves $\bar\partial u = d\bar z$ and is orthogonal to $A^2(A)$. So it is the solution with the least norm. On the disc this solution is $\bar z$ (@ex:berg-projection).
:::

::: solution exr:berg-one-variable
Use $L = \frac{\partial}{\partial\bar z} - i z \frac{\partial}{\partial u}$ from @eq:berg-heisenberg. If $f$ depends only on $z$, then $L f = \partial f / \partial \bar z = 0$, so $f$ is a holomorphic function of $z$. If $f$ depends only on $u$, then $- i z f'(u) = 0$ also at points with $z \ne 0$. So $f' = 0$, and $f$ is constant.

On the flat hypersurface $\operatorname{Im} w = 0$ the second answer is different: there each $C^1$ function of $u$ is a CR function.
:::

::: solution exr:berg-flat-piece
On $M$ the only field, up to a factor, is $\partial / \partial\bar z$. The function $f$ does not depend on $z$, so it is a CR function.

Let $F$ be the extension. The function $w \mapsto F(0, w)$ is continuous near 0 on $\{ \operatorname{Im} w \ge 0 \}$ and holomorphic for $\operatorname{Im} w > 0$. On the real axis it has the real values $h(w)$. By part 2 of @thm:harm-schwarz-reflection it extends to a holomorphic function near 0. So $h$ is real analytic near 0.

For example $h(u) = e^{-1/u^2}$ with $h(0) = 0$ is smooth and not real analytic at 0. For the other side use $w \mapsto F(0, -w)$. So this $f$ extends to no side of $M$, although $M$ and $f$ are smooth.
:::

::: solution exr:berg-moments
1. By @thm:berg-bochner there is a continuous function $F$ on the closed ball that is holomorphic inside, with $F = f$ on $S$. For $\zeta = (z, w) \in S$ let $q(\zeta) = z^a w^b$ and $m = a + b \ge 1$. The function $\lambda \mapsto \lambda^m F(\lambda \zeta)$ is continuous for $\lvert \lambda \rvert \le 1$, holomorphic for $\lvert \lambda \rvert < 1$, and 0 at $\lambda = 0$. So its mean over the unit circle is 0. The measure $\sigma$ does not change under $\zeta \mapsto e^{i\theta} \zeta$. Hence
$$ \int_S f q \, d\sigma = \int_S \Bigl( \frac{1}{2\pi} \int_0^{2\pi} F(e^{i\theta} \zeta) \, e^{i m \theta} \, d\theta \Bigr) q(\zeta) \, d\sigma(\zeta) = 0 . $$
2. Take $f = \lvert z \rvert^2$. The same rotation gives $\int_S f q \, d\sigma = e^{i m \theta} \int_S f q \, d\sigma$ for all $\theta$, so the integral is 0. But $L f = z w \ne 0$ (@ex:berg-boundary-sphere).

In one variable the condition $\oint f z^{k} \, dz = 0$ for all $k \ge 0$ is also sufficient. Here it is not.
:::

::: solution exr:berg-compute
1. Let $r_0 = \lvert z \rvert^2 + \lvert w \rvert^4 - 1$. Its real gradient at a point with real coordinates is $(2z, 4 w^3)$. At $p$ this is $(\sqrt3, \sqrt2)$, with length $\sqrt5$. So $\nu = \frac{1}{\sqrt5} (\sqrt3, \sqrt2)$ and $\rho = r_0 / \sqrt5$. The complex tangent vectors at $p$ are the multiples of the unit vector $\frac{1}{\sqrt5} (\sqrt2, -\sqrt3)$. The Levi form of $r_0$ is $\lvert v_1 \rvert^2 + 4 \lvert w \rvert^2 \lvert v_2 \rvert^2$ with $4 \lvert w \rvert^2 = 2$. Hence
$$ \lambda = \frac{1}{\sqrt5} \cdot \frac{2 + 2 \cdot 3}{5} = \frac{8}{5\sqrt5} = 0.71554 , \qquad \lim_{d \to 0} d^3 K_E = \frac{\lambda}{2 \pi^2} = 0.03625 . $$
2. The norms are in @ex:berg-ellipsoid. The program uses their logarithms, because the numbers $a!$ are too large for large $a$.

```go file=examples/N15/bergman/bergman.go region=kernel
// LogNorm gives the logarithm of ‖z^a w^b‖² on a domain.
type LogNorm func(a, b int) float64

func lgamma(x float64) float64 {
    v, _ := math.Lgamma(x)
    return v
}

// Ball is for |z|² + |w|² < 1, Bidisc for |z|, |w| < 1.
func Ball(a, b int) float64 {
    return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(float64(b+1)) - lgamma(float64(a+b+3))
}

func Bidisc(a, b int) float64 {
    return 2*math.Log(math.Pi) - math.Log(float64(a+1)*float64(b+1))
}

// Ellipsoid is for |z|² + |w|⁴ < 1.
func Ellipsoid(a, b int) float64 {
    c := float64(b+3) / 2
    return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(c) -
        math.Log(float64(b+1)) - lgamma(float64(a+1)+c)
}

// Diagonal sums |z^a w^b|² / ‖z^a w^b‖² for a, b < n, with x = |z|² > 0
// and y = |w|² > 0.
func Diagonal(norm LogNorm, x, y float64, n int) float64 {
    lx, ly := math.Log(x), math.Log(y)
    s := 0.0
    for a := range n {
        for b := range n {
            s += math.Exp(float64(a)*lx + float64(b)*ly - norm(a, b))
        }
    }
    return s
}

// Limit multiplies the kernel at p - dν by d³. The point p and the normal ν
// have real coordinates.
func Limit(norm LogNorm, p, nu [2]float64, d float64, n int) float64 {
    z, w := p[0]-d*nu[0], p[1]-d*nu[1]
    return d * d * d * Diagonal(norm, z*z, w*w, n)
}
```

The sum with $n = 200$ gives $0.03872$ for $d = 0.1$. For $d = 0.01$ we need more terms: $n = 2000$ gives $0.03648$. The closed form @eq:berg-ellipsoid gives the same numbers, and $0.03625$ for $d = 0.0001$. Near the boundary the series is slow, because the number of terms that we need grows like $\frac1d$ in each variable.
:::

::: solution exr:berg-annulus-zeros
Let $\ell = \log \frac1r$.

1. For $t = -r$ both powers in @eq:berg-annulus are $(-r)^k$, so
$$ g(-r) = \frac{1}{2 \ell} + 2 \sum_{k=1}^\infty (-1)^k b_k , \qquad b_k = \frac{k \, r^k}{1 - r^{2k}} . $$
We have $b_{k+1} / b_k \le \frac{k+1}{k} \, r \le 2r < 1$. So the $b_k$ decrease to 0, and the alternating sum is at least $-b_1$. This gives $g(-r) \ge \frac{1}{2\ell} - \frac{2r}{1 - r^2}$, which is positive exactly if $r \ell < \frac14 (1 - r^2)$. The function $r \log \frac1r$ increases for $r < \frac1e$. So for $r \le \frac1{10}$ it is at most $\frac{\log 10}{10} < 0.231$, and $\frac14 (1 - r^2) \ge 0.247$.
2. Let $q = r^2$ and $q < x < 1$. We use $\frac{1}{1 - q^k} = 1 + \frac{q^k}{1 - q^k}$ for the powers of $t = -x$, and $\sum_{k \ge 1} k (-x)^k = - \frac{x}{(1+x)^2}$:
$$ g(-x) = \frac{1}{2\ell} - \frac{x}{(1 + x)^2} + \sum_{k=1}^\infty (-1)^k \, \frac{k \, q^k}{1 - q^k} \bigl( x^k + x^{-k} \bigr) . $$
The series converges uniformly for $x$ near 1. So for $x \to 1$ the limit is
$$ \frac{1}{2\ell} - \frac14 + 2 \sum_{k=1}^\infty (-1)^k \, \frac{k \, q^k}{1 - q^k} . $$
The last sum is negative, since its terms alternate and decrease in absolute value, and the first one is negative. Further $\frac{1}{2\ell} \le \frac{1}{2 \log 10} < 0.218$. So the limit is negative.
3. The function $x \mapsto g(-x)$ is continuous on $(r^2, 1)$. It is positive at $x = r$ and negative near 1. So it has a zero $x_0 \in (r, 1)$. For $\lvert z \rvert^2 = x_0$ and $w = -z$ we have $t = -x_0 \ne 0$, and $\pi t \, K_A(z, -z) = g(-x_0) = 0$. If $F \colon A \to D$ is biholomorphic, @eq:berg-transform gives $K_D(F(z), F(-z)) = 0$, because the determinants are not 0.

Skwarczyński was the first to find such zeros, for annuli with $r < e^{-2}$ [@skwarczynski1969]. Rosenthal extended this to all $r$ with $0 < r < 1$ [@dinew2010].
:::

::: solution exr:berg-proper
1. Let $\Omega_1 = \{ z \in \Omega : \det F'(z) \ne 0 \}$. By @thm:hsev-inverse this open set is a countable union of open sets on which $F$ is injective. So it is a countable disjoint union of Borel sets $B_i$ on which $F$ is injective. For $f \in A^2(\Omega')$ the change of variables on each $B_i$ gives
$$ \int_\Omega \lvert f \circ F \rvert^2 \, \lvert \det F' \rvert^2 \, d\lambda = \sum_i \int_{F(B_i)} \lvert f \rvert^2 \, d\lambda = \int_{\Omega'} N \, \lvert f \rvert^2 \, d\lambda \le m \, \lVert f \rVert^2 , $$
where $N(w) \le m$ is the number of preimages of $w$ in $\Omega_1$. So $T f = (f \circ F) \det F'$ lies in $A^2(\Omega)$ with $\lVert T f \rVert^2 \le m \lVert f \rVert^2$. Choose $f$ with $\lVert f \rVert \le 1$ and $\lvert f(F(z)) \rvert^2 = K_{\Omega'}(F(z), F(z))$. Then $\lvert T f(z) \rvert^2 \le m \, K_\Omega(z, z)$ by part 4 of @thm:berg-kernel.
2. Here $E = F^{-1}(B_2)$ and $\det F' = 2w$. Each point of $B_2$ with second coordinate $\ne 0$ has exactly two preimages. So $N = 2$ almost everywhere, and $T / \sqrt2$ keeps norms and inner products. It maps $z^a w^b$ to $\sqrt2 \, z^a w^{2b+1}$, a multiple of a monomial with an odd power of $w$, and each such monomial occurs. So a complete orthonormal system $(e_j)$ of monomials on $B_2$ gives the odd part of such a system on $E$. In @eq:berg-monomials the odd part of $K_E$ is
$$ \sum_j \tfrac{1}{\sqrt2} \, T e_j(z, w) \, \overline{\tfrac{1}{\sqrt2} \, T e_j(z', w')} = \tfrac12 \cdot 2w \cdot 2 \overline{w'} \, K_{B_2}\bigl( F(z, w), F(z', w') \bigr) . $$
*The check.* In the notation of @eq:berg-ellipsoid the odd part in $y$ is
$$ \frac{1}{4 \pi^2 s^3} \Bigl( \frac{3s - y}{(s - y)^3} - \frac{3s + y}{(s + y)^3} \Bigr) = \frac{1}{4 \pi^2 s^3} \cdot \frac{16 \, s^3 y}{(s^2 - y^2)^3} = \frac{4 y}{\pi^2 (1 - x - y^2)^3} . $$
By @eq:berg-ball this is $2 y \, K_{B_2}(F(z, w), F(z', w'))$.
:::

::: solution exr:berg-wong
We write $e = (0, \ldots, 0, 1)$ and $\eta B_n = \{ \eta \zeta : \zeta \in B_n \}$.

*Step 1.* Let $A = \Psi'(0)$, and let $v, v'$ be unit vectors. The function $\lambda \mapsto \langle \Psi(\lambda v), v' \rangle$ maps $\Delta$ into $\Delta$ and 0 to 0. By Schwarz's lemma $\lvert \langle A v, v' \rangle \rvert \le 1$. So all singular values of $A$ are at most 1, and $\lvert \det A \rvert$ is their product. If it is 1, all of them are 1, and $A$ is unitary. Then $A^{-1} \circ \Psi$ maps $B_n$ into $B_n$, fixes 0 and has the derivative $I$ there. By @thm:hsev-cartan it is the identity, so $\Psi = A$.

*Step 2.* Suppose that $G(x) \in \partial\Omega$ for some $x \in D$. By part 2 of @lem:plsh-strong there is a strictly plurisubharmonic defining function $\rho$ near $G(x)$. The function $\rho \circ G$ is plurisubharmonic near $x$, at most 0, and 0 at $x$. By the maximum principle it is 0 near $x$. By @eq:plsh-levi-map its Levi form is $L_\rho(G; G' v) = 0$, so $G' = 0$ near $x$. By @thm:hsev-identity $G$ is constant.

The maps $F_\nu$ are uniformly bounded. By @thm:hsev-montel each subsequence has a subsequence that converges locally uniformly to some $G \colon \Omega \to \mathbb{C}^n$, with values in $\overline\Omega$ and $G(a) = p$. So $G$ is constant and equal to $p$. Hence $F_\nu \to p$ locally uniformly.

*Step 3, the constants.* Near $p$ take one defining function $\rho$ of class $C^2$, and for $q \in \partial\Omega$ near $p$ the function $\rho / \lvert d\rho(q) \rvert$. The eigenvalues $\lambda_j(q)$ are continuous functions of $q$, up to their order. So they lie between two positive constants. The second derivatives of $\rho$ are uniformly continuous near $p$. So the error $o(\lvert z - q \rvert^2)$ in Taylor's formula at $q$ is small uniformly in $q$, and the polynomials $Q$ have bounded coefficients.

Fix $\varepsilon > 0$ smaller than all $\lambda_j(q)$. Then $C$ and $M$ can be chosen for all $q$ near $p$ together. The map $\Phi_q$ is a unitary map and a translation, followed by the identity plus a polynomial of degree 2 with bounded coefficients. So there are $r, r' > 0$ such that each $\Phi_q$ is biholomorphic on the ball $U_q$ of radius $r$ around $q$, and its image contains $V = \{ \lvert w \rvert < r' \}$. For small $r$ and $r'$ the proof of @thm:berg-boundary gives
$$ E_{+,q} \cap V \subseteq \Phi_q(\Omega \cap U_q) \subseteq E_{-,q} . $$

*Step 3, the maps.* Let $a_\nu = F_\nu(a)$, let $q_\nu$ be a boundary point nearest to $a_\nu$, and $d_\nu$ their distance. Then $q_\nu \to p$, and $a_\nu$ lies on the inner normal at $q_\nu$. Write $\Phi_\nu$ and $E_{\pm,\nu}$ for $q = q_\nu$. As in the proof of the theorem, $w_\nu = \Phi_\nu(a_\nu)$ has $w_\nu' = 0$ and $-q_\pm(w_\nu) = d_\nu + O(d_\nu^2)$, where $q_\pm$ are the functions of $E_{\pm,\nu}$.

Let $A_\pm$ be the affine maps from $E_{\pm,\nu}$ onto $B_n$ in the proof of @lem:berg-model, and $b_\pm = A_\pm(w_\nu)$. The maps $\varphi_b$ are those of @prop:hsev-automorphisms. Then
$$ h_\pm = A_\pm^{-1} \circ \varphi_{b_\pm} \colon B_n \to E_{\pm,\nu} , \qquad h_\pm(0) = w_\nu $$
are biholomorphic. Since $w_\nu \to 0$, we have $b_\pm \to e$.

Fix $\eta \in (0, 1)$. From the formula for $\varphi_b$ one computes $1 - \langle \varphi_b(\zeta), b \rangle = (1 - \lvert b \rvert^2) / (1 - \langle \zeta, b \rangle)$. For $\zeta \in \eta B_n$ this is at most $(1 - \lvert b \rvert^2) / (1 - \eta)$ in absolute value. Further $\lvert \varphi_b(\zeta) - b \rvert^2 \le 2 \operatorname{Re} (1 - \langle \varphi_b(\zeta), b \rangle)$. So $\varphi_{b_+} \to e$ uniformly on $\eta B_n$. The maps $A_+^{-1}$ take $e$ to 0, and their linear parts are bounded. Hence $h_+(\eta B_n) \subseteq E_{+,\nu} \cap V$ for large $\nu$, and
$$ g_\nu(\zeta) = F_\nu^{-1} \bigl( \Phi_\nu^{-1} ( h_+(\eta \zeta) ) \bigr) , \qquad g_\nu \colon B_n \to \Omega , \quad g_\nu(0) = a . $$

Let $Q \subset \Omega$ be compact with $a$ in its interior. By step 2 $F_\nu(Q) \subseteq U_{q_\nu}$ for large $\nu$. So $H_\nu = h_-^{-1} \circ \Phi_\nu \circ F_\nu$ is defined near $Q$, with values in $B_n$ and $H_\nu(a) = 0$. Near 0 we have $H_\nu(g_\nu(\zeta)) = h_-^{-1}(h_+(\eta \zeta))$.

*Step 3, the determinant.* By @thm:berg-transform $\lvert \det h_\pm'(0) \rvert^2 \, K_{E_{\pm,\nu}}(w_\nu, w_\nu) = K_{B_n}(0, 0)$. So by @eq:berg-model
$$ \lvert \det (H_\nu \circ g_\nu)'(0) \rvert^2 = \eta^{2n} \, \frac{K_{E_{-,\nu}}(w_\nu, w_\nu)}{K_{E_{+,\nu}}(w_\nu, w_\nu)} = \eta^{2n} \prod_{j<n} \frac{\lambda_j(q_\nu) - \varepsilon}{\lambda_j(q_\nu) + \varepsilon} \cdot \Bigl( \frac{d_\nu + O(d_\nu^2)}{d_\nu + O(d_\nu^2)} \Bigr)^{n+1} . $$
The last factor tends to 1 for $\nu \to \infty$. Now let $Q_1 \subset Q_2 \subset \cdots$ be compact sets whose interiors have the union $\Omega$, with $a$ in the interior of $Q_1$. For each $k$ take $\varepsilon = \frac1k$, for large $k$, and $\eta = 1 - \frac1k$. Then choose $\nu = \nu_k$ so large that $g_\nu$ is defined, $H_\nu$ is defined near $Q_k$, and the last factor is at least $1 - \frac1k$. We write $g_k$ and $H_k$ for these maps. Then $\liminf \lvert \det (H_k \circ g_k)'(0) \rvert \ge 1$.

*Step 4.* By @thm:hsev-montel and a diagonal sequence we may assume that $g_k \to g$ locally uniformly on $B_n$ and $H_k \to H$ locally uniformly on $\Omega$. The values of $g$ lie in $\overline\Omega$, and $g(0) = a \in \Omega$. By step 2 $g(B_n) \subseteq \Omega$. The values of $H$ lie in the closed ball, and $H(a) = 0$. If $\lvert H(x) \rvert = 1$ for some $x$, the function $\langle H, H(x) \rangle$ has its largest absolute value at $x$. Then it is constant on the connected set $\Omega$, against $H(a) = 0$. So $H(\Omega) \subseteq B_n$.

Let $\Psi = H \circ g \colon B_n \to B_n$. Near 0 the maps $H_k \circ g_k$ converge uniformly to $\Psi$, so their derivatives at 0 converge too. Hence $\Psi(0) = 0$ and $\lvert \det \Psi'(0) \rvert \ge 1$. By step 1 $\Psi$ is unitary.

Put $g_0 = g \circ \Psi^{-1}$. Then $H \circ g_0 = \mathrm{id}$ on $B_n$. So $\det g_0' \ne 0$, and by @thm:hsev-inverse the set $g_0(B_n)$ is open. On this set $g_0 \circ H = \mathrm{id}$. By @thm:hsev-identity this holds on the connected set $\Omega$. So $H \colon \Omega \to B_n$ is biholomorphic with the inverse $g_0$.

The first theorem of this kind is by Burns and Shnider, with the methods of Chern and Moser. Wong [@wong1977] and Rosay found that it is enough to know the boundary near $p$. Pinchuk made the proof simpler with a change of scale, and our proof is of this type. These remarks follow [@sukhov2019].
:::

::: solution exr:berg-lean
The vector `kerVec b ev w` is $k_w$. In Mathlib the inner product is linear in the second place, as in this chapter.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Reproducing

open ComplexConjugate

variable {X ι H : Type*} [Fintype ι] [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The vector that represents the evaluation at `w`. -/
noncomputable def kerVec (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) : H :=
  ∑ i, conj (ev (b i) w) • b i

theorem kerVec_inner (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) (f : H) :
    inner ℂ (kerVec b ev w) f = ev f w := by
  conv_rhs => rw [← b.sum_repr f]
  simp only [kerVec, sum_inner, inner_smul_left, Complex.conj_conj, map_sum, map_smul,
    Finset.sum_apply, Pi.smul_apply, smul_eq_mul, b.repr_apply_apply]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

theorem ev_kerVec (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (z w : X) :
    ev (kerVec b ev w) z = ∑ i, ev (b i) z * conj (ev (b i) w) := by
  simp only [kerVec, map_sum, map_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

theorem kerVec_unique (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) (k : H)
    (hk : ∀ f, inner ℂ k f = ev f w) : k = kerVec b ev w :=
  ext_inner_right ℂ fun f => by rw [hk f, kerVec_inner]
```

The first proof writes $f = \sum_i \langle b_i, f \rangle \, b_i$ and uses that $\mathrm{ev}$ is linear. In the last one two vectors with the same inner products are equal. For infinite dimension Mathlib has `RKHS.kernel`, where the evaluations must be bounded.
:::
