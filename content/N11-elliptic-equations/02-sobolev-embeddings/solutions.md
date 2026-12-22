---
title: Solutions
---

## Check yourself

::: answer chk:esm-opening
For $q = 1^* = \frac{2}{2-1} = 2$ only. In the second inequality the exponent $1 - \frac np + \frac nq$ of $r$ in the proof of @prop:esm-scaling is $1 \ne 0$ for $p = q = 2$. So the inequality is false for every $C$ and every $n$.
:::

::: answer chk:esm-sobolev
$u$ is bounded and has compact support. The function $u = 1$ is not in any $L^{p^*}(\mathbb{R}^n)$, so we cannot divide. Also @eq:esm-lines is false for it, since $u$ does not tend to $0$ along the lines.
:::

::: answer chk:esm-morrey
The integral of $|z|^{-(n-1)p'}$ over $B_R$. For $p = n$ the power is $-n$, and the integral is infinite. It is no accident: for $p = n \ge 2$ there are functions in $W^{1,n}(\mathbb{R}^n)$ that are not bounded, for example a cutoff function times $\log\log \frac{e}{|x|}$ in the plane.
:::

::: answer chk:esm-domains
$H^1(U) \subset L^q(U)$ for $1 \le q \le 4$. For $H^2(U)$ we have $kp = 4 = n$, so $H^2(U) \subset L^q(U)$ for all $q < \infty$. For $H^3(U)$ we have $\frac np = 2$, an integer, and $m = 0$. So $H^3(U) \subset C^{0,\gamma}(\bar U)$ for each $\gamma < 1$.
:::

::: answer chk:esm-compactness
In the plane $p = n = 2$, and the embedding is compact for every $q < \infty$. In space $6 = 2^*$, and it is not compact: put the bubbles of @eq:esm-bubbles into a small ball in $U$.
:::

::: answer chk:esm-poincare
$C = \frac L\pi$, from @eq:esm-wirtinger by the substitution $x \to \frac{\pi x}{L}$. The set is a Lipschitz domain, but it is not connected.
:::

::: answer chk:esm-limit
The power $\frac32$. For $n \to \infty$ the power $\frac{n}{n-1}$ tends to $1$, so not much more than the integrability of $e^{c|u|}$ is left.
:::

::: answer chk:esm-best-constant
$\frac{\Gamma(4)}{\Gamma(2)} = 6$ and $\pi n (n-2) = 8\pi$, so $S_4 = \frac{6^{1/4}}{\sqrt{8\pi}} = \frac{1.5651}{5.0133} = 0.3122$. The function is $u = (1 + |x|^2)^{-1}$: $a = 1$ and $b = 1$.
:::

::: answer chk:esm-computing
The points are $e^{i/m}$. The new function at the point with the number $i$ is the old function at the point with the number $i + 1$. In the sums only the number of the term changes, and both sums get the same factors as in @eq:esm-scaling: with $t = e^{1/m}$ they are $t^{-n}$ and $t^{p-n}$. The roots of order $p^*$ and $p$ of these factors are equal.
:::

## Exercises

::: solution exr:esm-pairs
$2$, $\frac32$, $6$, $4$ and $\frac{15}{2}$. From $\frac12 = \frac1p - \frac1n$ we get $p = \frac{2n}{n+2}$. This is at least $1$ for $n \ge 2$.
:::

::: solution exr:esm-holder-plane
$\gamma = 1 - \frac24 = \frac12$. For $W^{2,4}(U)$ we have $k - \frac np = 2 - \frac12 = \frac32$, so $m = 1$ and $\gamma = \frac12$: the space is $C^{1,1/2}(\bar U)$.
:::

::: solution exr:esm-h1-space
For $2 \le q \le 6$, by @thm:esm-sobolev and @eq:esm-between.

*$q < 2$.* Let $u = (1 + |x|^2)^{-a}$ with $\frac34 < a \le \frac{3}{2q}$. Then $u^2 \le |x|^{-4a}$ with $4a > 3$, so $u \in L^2$, and the gradient decays even faster. But $u^q$ has the size $|x|^{-2aq}$ for large $|x|$ with $2aq \le 3$, so $u \notin L^q$.

*$q > 6$.* Let $u = \chi(x) |x|^{-a}$ with a cutoff function $\chi$ that is $1$ near $0$ and $\frac3q \le a < \frac12$. By @prop:esb-powers and @lem:esb-leibniz $u \in H^1(\mathbb{R}^3)$, and $aq \ge 3$ gives $u \notin L^q$.
:::

::: solution exr:esm-interval
Let $u \in H^1(0, L)$ and $v(y) = u(\frac{Ly}{\pi})$ on $(0, \pi)$. The means agree, $\int_0^\pi (v - v_{(0,\pi)})^2 \, dy = \frac\pi L \int_0^L (u - u_U)^2 \, dx$ and $\int_0^\pi v'^2 \, dy = \frac L\pi \int_0^L u'^2 \, dx$. So @eq:esm-wirtinger gives $C = \frac L\pi$. For $u = \cos \frac{\pi x}{L}$ and its multiples there is equality.
:::

::: solution exr:esm-box
1. The shadow in the direction $i$ is a box with the volume $\prod_{j \ne i} a_j$. In the product of all shadows each $a_j$ occurs $n - 1$ times. So the product is $(a_1 \cdots a_n)^{n-1} = |E|^{n-1}$.
2. The volume is $\frac{4\pi}{3}$ and each shadow is a disc of area $\pi$. The left side is $\frac{16\pi^2}{9} = 17.55$, and the right side is $\pi^3 = 31.01$.
:::

::: solution exr:esm-plane
By @eq:esm-lines $|u(x_1, x_2)| \le \frac12 \int |\partial_1 u(s, x_2)| \, ds =: g(x_2)$ and $|u(x_1, x_2)| \le \frac12 \int |\partial_2 u(x_1, t)| \, dt =: f(x_1)$. So $u^2 \le f(x_1) \, g(x_2)$, and by Tonelli's theorem
$$ \int u^2 \, dx \le \int f \, dx_1 \int g \, dx_2 = \frac14 \int |\partial_1 u| \, dx \int |\partial_2 u| \, dx . $$
With $ab \le \frac14 (a + b)^2$ and $|\partial_1 u| + |\partial_2 u| \le \sqrt2 \, |\nabla u|$ the right side is at most $\frac{1}{16} \cdot 2 \, \lVert \nabla u \rVert_{L^1}^2 = \frac18 \lVert \nabla u \rVert_{L^1}^2$.
:::

::: solution exr:esm-strip
$S$ lies between two parallel lines at the distance $1$, so @prop:psv-poincare with $d = 1$ gives the first claim.

*Embedding.* Let $Q_j = (j, j+1) \times (0, 1)$. By @thm:esm-embedding with $p = n = 2$ we have $\lVert u \rVert_{L^q(Q_j)} \le C \lVert u \rVert_{H^1(Q_j)}$ with one $C$ for all $j$. Since $q \ge 2$, a sum of terms $a_j^{q/2}$ with $a_j \ge 0$ is at most $(\sum_j a_j)^{q/2}$. So $\int_S |u|^q \le C^q \sum_j \lVert u \rVert_{H^1(Q_j)}^q \le C^q \lVert u \rVert_{H^1(S)}^q$.

*Not compact.* Take a test function $\varphi \ne 0$ on $Q_0$ and $u_k(x) = \varphi(x_1 - k, x_2)$. The sequence is bounded in $H_0^1(S)$, and $\lVert u_j - u_k \rVert_{L^q}^q = 2 \lVert \varphi \rVert_{L^q}^q$ for $j \ne k$. No subsequence is a Cauchy sequence.
:::

::: solution exr:esm-nash
In @eq:esm-between take $a = 1$, $q = 2$ and $b = 2^* = \frac{2n}{n-2}$. From $\frac12 = \theta + (1 - \theta) \frac{n-2}{2n}$ we get $\theta = \frac{2}{n+2}$. With @thm:esm-sobolev
$$ \lVert u \rVert_{L^2} \le \lVert u \rVert_{L^1}^{2/(n+2)} \big( K_{n,2} \lVert \nabla u \rVert_{L^2} \big)^{n/(n+2)} . $$
Raise this to the power $\frac{n+2}{n} = 1 + \frac2n$. For $u(rx)$ the left side has the factor $r^{-\frac n2 (1 + \frac2n)} = r^{-n/2 - 1}$. The right side has $r^{1 - n/2} \cdot r^{-n \cdot \frac2n} = r^{-1 - n/2}$.
:::

::: solution exr:esm-zero-set
On $Z$ we have $|u - u_U| = |u_U|$ almost everywhere. So
$$ |Z| \, |u_U|^p = \int_Z |u - u_U|^p \, dx \le \lVert u - u_U \rVert_{L^p(U)}^p . $$
The constant function $u_U$ has the norm $|U|^{1/p} |u_U| \le \big( \frac{|U|}{|Z|} \big)^{1/p} \lVert u - u_U \rVert_{L^p(U)}$. By Minkowski's inequality $\lVert u \rVert_{L^p(U)} \le \lVert u - u_U \rVert_{L^p(U)} + |U|^{1/p} |u_U|$. Now use @eq:esm-poincare-wirtinger.
:::

::: solution exr:esm-differentiable
1. For each vector $c$ with rational coordinates, @thm:ldiff-lebesgue-differentiation for the locally integrable function $|\nabla u - c|^p$ says that for almost every $x$ the mean of $|\nabla u(z) - c|^p$ over $B_r(x)$ tends to $|\nabla u(x) - c|^p$. Take an $x$ for which this holds for all these $c$. For $\varepsilon > 0$ choose $c$ with $|\nabla u(x) - c| < \varepsilon$. By $|a + b|^p \le 2^p (|a|^p + |b|^p)$ the upper limit of the means of $|\nabla u(z) - \nabla u(x)|^p$ is at most $2^{p+1} \varepsilon^p$. This holds for every $\varepsilon$, and $|B_r| = \omega_n r^n$.
2. Let $\chi$ be a cutoff function with $\chi = 1$ on $B_2(x)$. Then $\chi w \in W^{1,p}(\mathbb{R}^n)$, and for $|y - x| = r < 1$ Morrey's inequality for $\chi w$ uses only $B_{2r}(x)$, where $\nabla (\chi w) = \nabla u - \nabla u(x)$. Since $w(x) = 0$ and $\gamma = 1 - \frac np$,
$$ |w(y)| \le C r^{1 - n/p} \Big( \int_{B_{2r}(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \Big)^{1/p} = C r \Big( r^{-n} \int_{B_{2r}(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \Big)^{1/p} . $$
By part 1 this is $o(r)$, and this is the definition of the derivative.
:::

::: solution exr:esm-radial
1. Let $u$ be a radial test function, a function of $r = |x|$. Then $u(r)^2 = -2 \int_r^\infty u u' \, ds$, and $r \le s$ in the integral gives
$$ r^{n-1} u(r)^2 \le 2 \int_r^\infty |u u'| \, s^{n-1} \, ds \le \frac{2}{n \omega_n} \int_{\mathbb{R}^n} |u| \, |\nabla u| \, dx \le \frac{2}{n \omega_n} \lVert u \rVert_{L^2} \lVert \nabla u \rVert_{L^2} . $$
For $u \in H$ take radial test functions $u_j \to u$ in $H^1$ that converge almost everywhere.
2. Let $\lVert u_j \rVert_{H^1} \le M$ with $u_j \in H$. By part 1 $|u_j(x)|^2 \le C M^2 R^{1-n}$ for $|x| > R$, so $\int_{|x| > R} |u_j|^q \, dx \le (C M^2 R^{1-n})^{(q-2)/2} M^2$. This tends to $0$ for $R \to \infty$ uniformly in $j$, since $q > 2$ and $n \ge 2$. On each ball $B_R$ with an integer $R$ the embedding $H^1(B_R) \to L^q(B_R)$ is compact (@thm:esm-rellich-kondrachov). A diagonal subsequence converges in $L^q(B_R)$ for all these $R$. With the bound for the tails it is a Cauchy sequence in $L^q(\mathbb{R}^n)$.
3. It blocks the translation to infinity. For $q = 2$ the embedding is not compact. Let $u_k(x) = k^{-n/2} \varphi(x/k)$ with a radial test function $\varphi \ne 0$. The norm in $L^2$ is constant and the gradient tends to $0$, so the sequence is bounded. But $\sup |u_k| \to 0$, so the only possible limit is $0$.
:::

::: solution exr:esm-convex
By @thm:esb-meyers-serrin we may take $u \in C^\infty(K) \cap W^{1,p}(K)$. For $x, y \in K$ the segment lies in $K$, and Hölder's inequality for $u(y) - u(x) = \int_0^1 (y - x) \cdot \nabla u(x + t(y-x)) \, dt$ gives the bound of the exercise. By Jensen's inequality
$$ \int_K |u - u_K|^p \, dx \le \frac{1}{|K|} \int_K \int_K |u(x) - u(y)|^p \, dy \, dx \le \frac{d^p}{|K|} \int_0^1 \int_K \int_K |\nabla u(x + t(y - x))|^p \, dy \, dx \, dt . $$
If we exchange $x$ and $y$, then $t$ becomes $1 - t$. So the part with $t \le \frac12$ is equal to the part with $t \ge \frac12$. For $t \ge \frac12$ and fixed $x$ put $z = x + t(y - x) \in K$. Then $dy = t^{-n} dz \le 2^n dz$, and the integral over $y$ is at most $2^n \int_K |\nabla u|^p \, dz$. The integral over $x$ gives $|K|$. Together the right side is at most $\frac{d^p}{|K|} \cdot 2 \cdot \frac12 \cdot 2^n |K| \int_K |\nabla u|^p \, dz$.
:::

::: solution exr:esm-iso-constant
1. The ratio is $\frac{1}{2\sqrt n} \cdot n \omega_n^{1/n} = \frac{\sqrt n}{2} \, \omega_n^{1/n}$. For $n = 2$ it is $\frac{\sqrt{2\pi}}{2} = 1.2533$, and for $n = 3$ it is $\frac{\sqrt3}{2} \big( \frac{4\pi}{3} \big)^{1/3} = 1.3960$. By Stirling's formula for $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$ we have $\sqrt n \, \omega_n^{1/n} \to \sqrt{2\pi e}$. So the limit is $\sqrt{\pi e / 2} = 2.0664$.
2. The proof of @thm:esm-sobolev gives $\lVert u \rVert_{L^{n/(n-1)}} \le \frac12 \prod_i \lVert \partial_i u \rVert_{L^1}^{1/n}$. For $u_\varepsilon$ as in the proof of @prop:esm-isoperimetric the coordinate $i$ of the formula for $\nabla u_\varepsilon$ gives $\lVert \partial_i u_\varepsilon \rVert_{L^1} \le \int_{\partial E} |\nu_i| \, dS$. Let $\varepsilon \to 0$. For a box with sides $a_j$ parallel to the axes $\int_{\partial E} |\nu_i| \, dS = 2 \prod_{j \ne i} a_j$. The right side is $\big( |E|^{n-1} \big)^{1/n}$, so there is equality.
:::

::: solution exr:esm-trudinger-sharp
1. The function is Lipschitz and $0$ on the sphere, so it is in $W_0^{1,n}(B_1)$ (@prop:esb-zero-boundary). Its gradient is $0$ for $|x| < \frac1k$ and has the length $(n \omega_n \log k)^{-1/n} |x|^{-1}$ for $|x| > \frac1k$. The integral of $|x|^{-n}$ over $\frac1k < |x| < 1$ is $n \omega_n \log k$.
2. For $|x| < \frac1k$ we have $w_k = (n \omega_n)^{-1/n} (\log k)^{1 - 1/n}$. So
$$ \int_{B_1} \exp(c \, w_k^\beta) \, dx \ge \omega_n \exp \big( c \, (n\omega_n)^{-\beta/n} (\log k)^{\beta(n-1)/n} - n \log k \big) . $$
Since $\beta \frac{n-1}{n} > 1$, the exponent tends to $\infty$.
3. Now the exponent is $\big( c \, (n\omega_n)^{-1/(n-1)} - n \big) \log k$. It tends to $\infty$ for $c > n \, (n \omega_n)^{1/(n-1)}$. For $n = 2$ this is $c > 4\pi$. Moser's theorem says that the integrals are bounded for all smaller $c$ and for equality.
:::

::: solution exr:esm-talenti
1. From $u = e^{-s/2} v$ we get $r u'(r) = \frac{du}{ds} = e^{-s/2} (v' - \frac v2)$. With $r^2 \, dr = e^{3s} \, ds$ and $u'^2 = e^{-2s} \cdot e^{-s} (v' - \frac v2)^2$
$$ \int_0^\infty u'^2 r^2 \, dr = \int_{\mathbb{R}} \Big( v' - \frac v2 \Big)^2 ds = \int_{\mathbb{R}} \Big( v'^2 + \frac{v^2}{4} \Big) ds - \int_{\mathbb{R}} v v' \, ds . $$
The last integral is $0$: $v = e^{s/2} u$ tends to $0$ for $s \to -\infty$ and is $0$ for large $s$. In the same way $u^6 r^2 \, dr = v^6 \, ds$. The unit sphere gives the factor $4\pi$.
2. We have $g(v)^2 = \frac{v^2}{4} - \frac{v^6}{4m^4}$. So $A = \int (v'^2 + g(v)^2) \, ds + \frac{B}{4m^4} \ge 2 \int |v'| \, g(v) \, ds + \frac{B}{4m^4}$. The function $v$ goes from $0$ up to $m$ and back to $0$. So the integral is at least $2 \int_0^m g(t) \, dt$. With $y = t^2/m^2$ this is $\frac{m^2}{2} \int_0^1 \sqrt{1 - y^2} \, dy = \frac{\pi m^2}{8}$, and twice it is $\frac{\pi m^2}{4}$.
3. Let $z = m^2$. The function $\frac{B}{4z^2} + \frac{\pi z}{4}$ has its minimum over $z > 0$ at $z^3 = \frac{2B}{\pi}$. There $\frac{B}{4z^2} = \frac{\pi z}{8}$, and the value is $\frac{3\pi}{8} z$. So $A^3 \ge \frac{27\pi^3}{512} \cdot \frac{2B}{\pi} = \frac{27\pi^2}{256} B$. Hence
$$ \frac{\lVert u \rVert_{L^6}^6}{\lVert \nabla u \rVert_{L^2}^6} = \frac{4\pi B}{(4\pi A)^3} \le \frac{1}{16\pi^2} \cdot \frac{256}{27\pi^2} = \frac{16}{27\pi^4} . $$
The root of order $6$ is $\frac{2^{2/3}}{\sqrt3 \, \pi^{2/3}} = S_3$. Equality in part 2 needs $|v'| = g(v)$. This gives $v = m (\cosh(s - s_0))^{-1/2}$, and then $u$ is a multiple of $(1 + b^2 r^2)^{-1/2}$ with $b = e^{-s_0}$. It does not have compact support, but it is the limit in @ex:esm-extremal.
:::

::: solution exr:esm-rellich
1. We have $\int_Q u^2 = \int_Q (u - u_Q)^2 + |Q| u_Q^2$, and $|Q| u_Q^2 = h^{-n} \big( \int_Q u \big)^2$. The cube is convex with the diameter $h \sqrt n$, so @exr:esm-convex with $p = 2$ bounds the first term by $2^n n h^2 \int_Q |\nabla u|^2$.
2. Finitely many cubes of each grid meet $\bar U$, so we need countably many cubes. For each of them the numbers $\int_Q u_j$ are bounded, because $|\int_Q u_j| \le |Q|^{1/2} \lVert u_j \rVert_{L^2}$. A diagonal subsequence converges for all of them.
3. Let $\lVert u_j \rVert_{H^1} \le M$. The extended functions are in $H^1(\mathbb{R}^n)$. We use part 1 for $w = u_j - u_k$ and add over the cubes $Q$ of the grid with side $h$ that meet $\bar U$:
$$ \int_U (u_j - u_k)^2 \, dx \le h^{-n} \sum_Q \Big( \int_Q (u_j - u_k) \, dx \Big)^2 + 2^n n h^2 (2M)^2 . $$
For $\varepsilon > 0$ choose $h$ so small that the last term is less than $\varepsilon$. For this $h$ the finite sum tends to $0$ for $j, k \to \infty$ along the subsequence.
:::

::: solution exr:esm-compute-dumbbell
`Dumbbell(w, 64).FirstNeumann(6)` in `examples/N11/embeddings` gives

| $w$ | $\lambda$ | $\lambda^{-1/2}$ | $\frac{4w}{2 + w/3}$ | $\frac{\lambda}{2w}$ |
| --- | --- | --- | --- | --- |
| $\frac14$ | $0.3653$ | $1.655$ | $0.4800$ | $0.731$ |
| $\frac18$ | $0.2014$ | $2.228$ | $0.2449$ | $0.806$ |
| $\frac1{16}$ | $0.1085$ | $3.035$ | $0.1237$ | $0.868$ |

The eigenvalues lie below the bound of @eq:esm-dumbbell, as they must. The quotient $\frac{\lambda}{2w}$ grows towards $1$. This is what the simple function predicts for $w \to 0$: the rooms are at the temperatures $\pm 1$, and all the energy is in the corridor. The corners of the corridor make the convergence slow.
:::

::: solution exr:esm-lean-exponent
Write the left side as one fraction. It is $0$ if its numerator $pq - nq + np$ is $0$, and this is the equation $q (n - p) = np$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

theorem sobolev_exponent (n p q : ℝ) (hp : 0 < p) (hpn : p < n) (hq : 0 < q) :
    1 - n / p + n / q = 0 ↔ q = n * p / (n - p) := by
  have hnp : n - p ≠ 0 := (sub_pos.mpr hpn).ne'
  have hpq : p * q ≠ 0 := (mul_pos hp hq).ne'
  have h : 1 - n / p + n / q = (p * q - n * q + n * p) / (p * q) := by
    field_simp
  rw [h, eq_div_iff hnp, div_eq_zero_iff, or_iff_left hpq]
  constructor <;> intro h1 <;> linarith
```
:::
