---
title: Exercises
---

::: exercise exr:spub-abs-momentum-domain {level=1}
Let $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$ be the momentum on $H^1(\mathbb{R})$, as in @ex:spub-momentum. Show that $D(|P|) = H^1(\mathbb{R})$ and $\lVert |P| u \rVert = \lVert P u \rVert$ for $u \in H^1(\mathbb{R})$, that $|P|^2 = P^2 = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$, and that $|P| \ne P$. Is $|P|$ local, in the sense that $|P| u = 0$ on every open interval where $u = 0$? Test with a smooth $u \ne 0$ with compact support in $(0, 1)$, and use that the transform of a function in $L^2$ with compact support extends to an entire function.
:::

::: exercise exr:spub-zero-projection {level=1}
Let $f = \chi_{\{0\}}$. Show that $f(-\Delta) = 0$ for $-\Delta$ on $\mathbb{R}^n$. For the periodic operator $A_{\mathrm{per}}$ of @ex:spub-periodic, show that $f(A_{\mathrm{per}})$ is the projection onto the constants, $u \mapsto \int_0^1 u$. Explain the difference by @prop:spub-spectrum-support.
:::

::: exercise exr:spub-hermite-measure {level=1}
Let $\bar H$ be the oscillator of @prop:spub-oscillator with the normalized Hermite functions $e_n$. Find the spectral measure of $e_n$ for $\bar H$, and of $u = e_0 + 2 e_1$. Compute $\lVert e^{-t\bar H} u \rVert$ and $\langle u, \bar H u \rangle$, and find the spectral measure of $e_n$ for $\bar H^2 - 1$.
:::

::: exercise exr:spub-resolvent {level=1}
Let $A$ be self-adjoint with projection-valued measure $E$, and let $z \notin \sigma(A)$. Show that $(A - z)^{-1} = \int (\lambda - z)^{-1} \, dE(\lambda)$ and that $\lVert (A - z)^{-1} \rVert = 1/\operatorname{dist}(z, \sigma(A))$. Deduce that $\lVert (A - z)^{-1} \rVert \le 1/|\operatorname{Im} z|$ for nonreal $z$.
:::

::: exercise exr:spub-integral-rules {level=2}
Prove part 4 of @prop:spub-integral. Show first that $\mu_{I(g) x}$ has the density $|g|^2$ with respect to $\mu_x$ for $x \in D_g$, as in @eq:spub-measure-change, and deduce that $x \in D(I(f) I(g))$ if and only if $x \in D_g \cap D_{fg}$. Show that $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$ for $x \in D_f$ and every $y$. Give an example on $L^2(\mathbb{R})$ with $f g = 1$ where $I(f) I(g) \ne I(f g)$, and an example with $f + g = 0$ where $I(f) + I(g) \ne I(f + g)$.
:::

::: exercise exr:spub-spectrum-support {level=2}
Prove part 1 of @prop:spub-spectrum-support without the multiplication form. If $\lambda$ lies outside the support of $E$, show that $\int (\lambda - t)^{-1} \, dE(t)$ is bounded and inverts $\lambda - A$. If $\lambda$ lies in the support, take unit vectors $x_n$ in the ranges of $E((\lambda - \frac1n, \lambda + \frac1n))$ and show that $\lVert (A - \lambda) x_n \rVert \le \frac1n$.
:::

::: exercise exr:spub-bounded-support {level=2}
Show that a self-adjoint operator $A$ is bounded if and only if its projection-valued measure $E$ has bounded support, and that then $\lVert A \rVert = \sup \{ |\lambda| : \lambda \in \operatorname{supp} E \}$. Deduce that $1 \in \sigma(V)$ for the Cayley transform $V$ of an unbounded self-adjoint $A$, although $1$ is never an eigenvalue of $V$.
:::

::: exercise exr:spub-eigenvalue-sequence {level=2}
Let $(\lambda_n)$ be real numbers with $|\lambda_n| \to \infty$. Construct a self-adjoint operator $A$ on $\ell^2$ with compact resolvent whose eigenvalues, counted with multiplicity, are the $\lambda_n$. Describe $D(A)$, show that $A$ is unbounded, and show that $D(A)$ is not all of $\ell^2$. For $\lambda_n = n$, find a vector in $D(A^{1/2})$, defined for $A \ge 0$ by the functional calculus, that is not in $D(A)$.
:::

::: exercise exr:spub-gaussian-rn {level=2}
Find the spectral measure of $u(x) = e^{-\pi |x|^2}$ for $-\Delta$ on $\mathbb{R}^n$. Show that it has the density
$$ \frac{|S^{n-1}|}{4\pi} \Big( \frac{\sqrt\lambda}{2\pi} \Big)^{n-1} \frac{e^{-\lambda/2\pi}}{\sqrt\lambda} $$
on $(0, \infty)$, where $|S^{n-1}|$ is the area of the unit sphere, and that its mass is $2^{-n/2}$. Check that $n = 1$ gives @eq:spub-gaussian-density, and find $\int \lambda \, d\mu_u = \lVert \nabla u \rVert^2$.
:::

::: exercise exr:spub-positive {level=3}
Call a self-adjoint $A$ positive, $A \ge 0$, if $\langle x, A x \rangle \ge 0$ for all $x \in D(A)$. Show that $A \ge 0$ if and only if $\sigma(A) \subset [0, \infty)$. Show that a positive $A$ has exactly one positive self-adjoint $B$ with $B^2 = A$, namely $B = \int \sqrt\lambda \, dE(\lambda)$. Find $B$ for $A = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$, and for $A = T^* T$ with $T$ closed and densely defined, take for granted that $T^* T$ is self-adjoint and that $D(T^* T)$ is a core for $T$, and show that $D(B) = D(T)$ and $\lVert B x \rVert = \lVert T x \rVert$.
:::

::: exercise exr:spub-joint-two {level=3}
Prove @thm:spub-joint for two operators by a different route. For strongly commuting $A_1$ and $A_2$, let $B_k = h(A_k)$ with $h(t) = t/\sqrt{1 + t^2}$, and show that $N = B_1 + i B_2$ is a bounded normal operator. Apply @thm:spbd-normal to $N$, move its projection-valued measure from the open square $(-1, 1)^2$ to $\mathbb{R}^2$ by the inverse of $(h, h)$, and show that the marginals are $E_{A_1}$ and $E_{A_2}$.
:::

::: exercise exr:spub-heat-limit {level=3}
Let $A \ge 0$ be self-adjoint. Show that $e^{-tA} x \to E(\{0\}) x$ as $t \to \infty$ for every $x$, where $E(\{0\})$ is the projection onto $\ker A$. Show that the convergence is in norm if and only if $0$ is not a limit point of $\sigma(A)$. For $-\Delta$ on $\mathbb{R}^n$, show that $e^{t\Delta} u \to 0$ for every $u$ while $\lVert e^{t\Delta} \rVert = 1$ for all $t$, and find the rate for $u = e^{-\pi |x|^2}$.
:::

::: exercise exr:spub-neumann {level=3}
Let $(J_+ u)(x) = 2^{-1/2} u(|x|)$, a unitary map of $L^2(0, \infty)$ onto the even functions in $L^2(\mathbb{R})$, and let $A_N = J_+^{-1} (-\frac{d^2}{dx^2}) J_+$ on $J_+^{-1}(H^2(\mathbb{R}) \cap \{ \text{even} \})$. Show that $A_N$ is $-u''$ with $u'(0) = 0$, that the cosine transform $(C u)(k) = \sqrt{2/\pi} \int_0^\infty u(x) \cos(kx) \, dx$ is unitary on $L^2(0, \infty)$, and that $A_N = C^{-1} M_{k^2} C$. Find the heat kernel of $A_N$ and compare it with the Dirichlet kernel of @chk:spub-examples.
:::

::: exercise exr:spub-compact-resolvent-proof {level=3}
Give a second proof of @thm:spub-compact-resolvent. Show that a self-adjoint $A$ has compact resolvent if and only if $E((-r, r))$ has finite rank for every $r > 0$. For one direction, use $E((-r, r)) = R(i) \, g(A)$ with the bounded function $g(\lambda) = (i - \lambda) \chi_{(-r, r)}(\lambda)$. For the other, approximate $R(i)$ in norm by $R(i) E((-r, r))$. Deduce both directions of the theorem from this.
:::

::: exercise exr:spub-nelson {level=4 source=nelson1959}
Let $X$ be the Riemann surface of $\sqrt z$ without its branch point: two copies of the plane slit along $(-\infty, 0]$ and glued crosswise, with the area measure. Every horizontal and every vertical line of the plane that misses $0$ lifts to two lines in $X$, each a copy of $\mathbb{R}$. Let $A$ and $B$ be $-i \frac{d}{ds}$ along these horizontal and vertical lines, defined by the transform on each line as in @ex:spub-momentum, so that $A$ and $B$ are self-adjoint and $e^{isA}$ and $e^{itB}$ move a function by $s$ along the horizontal lines and by $t$ along the vertical lines. Let $D$ be the smooth functions with compact support in $X$. Show that $D \subset D(A) \cap D(B)$, that $A = -i \partial_x$ and $B = -i \partial_y$ on $D$, that $D$ is invariant under both, and that $A B u = B A u$ for $u \in D$. Let $u \in D$ be supported near the point $(1, \frac12)$ of one sheet. Show that $e^{2iA} e^{iB} u$ and $e^{iB} e^{2iA} u$ differ near the point $(-1, -\frac12)$ of the same sheet, since the two paths from there pass the branch point on different sides. Conclude that $A$ and $B$ do not commute strongly.
:::

::: exercise exr:spub-stieltjes {level=4 source=stone1932}
This exercise gives a second proof of @thm:spub-spectral. Let $A$ be self-adjoint and $F_x(z) = \langle x, (A - z)^{-1} x \rangle$ for $\operatorname{Im} z > 0$.

1. Show that $F_x$ is holomorphic, $\operatorname{Im} F_x(z) = \operatorname{Im} z \, \lVert (A - z)^{-1} x \rVert^2 > 0$, $|F_x(z)| \le \lVert x \rVert^2 / \operatorname{Im} z$, and $-i y F_x(i y) \to \lVert x \rVert^2$ as $y \to \infty$.
2. Use the Herglotz representation of such functions, which you may take for granted, to get a positive measure $\mu_x$ of mass $\lVert x \rVert^2$ with $F_x(z) = \int (t - z)^{-1} \, d\mu_x(t)$, and prove Stieltjes inversion: $\frac12 \mu_x([a, b]) + \frac12 \mu_x((a, b)) = \lim_{\varepsilon \to 0} \frac1\pi \int_a^b \operatorname{Im} F_x(\lambda + i \varepsilon) \, d\lambda$.
3. Polarize to define $E(\Omega)$ with $\langle y, E(\Omega) x \rangle = \mu_{y, x}(\Omega)$, and use the resolvent identity to show that $E$ is a projection-valued measure and $A = \int \lambda \, dE(\lambda)$.

Finally, show for the projection-valued measure of any self-adjoint $A$ that $\frac12 (E([a, b]) + E((a, b))) x = \lim_{\varepsilon \to 0} \frac{1}{2\pi i} \int_a^b (R(\lambda - i\varepsilon) - R(\lambda + i\varepsilon)) x \, d\lambda$, the formula of Stone.
:::

::: exercise exr:spub-compute-density {level=2 compute=true}
With the function `SpectralMeasure` of `examples/N12/functionalcalculus`, compute the atoms and weights of $u = e^{-\pi x^2}$ for the box of length $L = 40$ with $N = 512$. The atoms are $\lambda_k = 4\pi^2 k^2 / L^2$, and $\pm k$ give the same atom. Estimate the density at $\lambda_k$ by $2 w_k / (\lambda_{k + 1/2} - \lambda_{k - 1/2})$, with $\lambda_{k \pm 1/2} = 4\pi^2 (k \pm \frac12)^2 / L^2$, and compare it with @eq:spub-gaussian-density for $k = 1, \dots, 100$. Then compare $\mu_u([0, \lambda_{K + 1/2}])$ from the weights with the exact value $\frac{1}{\sqrt 2} \operatorname{erf} \sqrt{\lambda_{K + 1/2} / 2\pi}$ for $K = 1, \dots, 100$. Explain why a histogram with bins $[\frac{j}{10}, \frac{j+1}{10})$ would fail.
:::

::: exercise exr:spub-lean-cayley {level=2 lean=true}
For real $t$, prove in Lean with Mathlib that the Cayley transform $(t - i)/(t + i)$ has norm $1$: state `‖((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)‖ = 1` for `t : ℝ`. Reduce it to `Complex.normSq` of the numerator and the denominator, both equal to $t^2 + 1$, and finish with `field_simp`.
:::

## Talk about it

- The spectral theorem for a bounded operator gives $f(A)$ for bounded Borel $f$. Explain to a classmate why $f(\lambda) = \lambda$ is enough to get all of $A$, and why one needs domains as soon as $f$ is unbounded.
- @thm:spub-spectral moves the measure from the circle to the line. Discuss what the point $1$ of the circle means for $A$, and why it carries no mass.
- Discuss whether the box operator of @sec:spub-computing is a good model of $-\frac{d^2}{dx^2}$ on the line: its spectrum is discrete, but $f(A_L) u$ is close to $f(A) u$ for the Gaussian.
- Project: compute the heat flow of $\chi_{(0, \pi)}$ for the Dirichlet operator on $(0, \pi)$ with @alg:spub-sine-calculus for $m = 64, 128, 256$, and compare the series of @ex:spub-heat-interval for small $t$.
