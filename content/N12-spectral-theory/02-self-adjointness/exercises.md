---
title: Exercises
---

::: exercise exr:sadj-multiplication-adjoint {level=1}
Let $(X, \mu)$ be a $\sigma$-finite measure space and $g$ a measurable function on $X$ that is finite almost everywhere. Show that $M_g^* = M_{\bar g}$. For the inclusion $M_g^* \subset M_{\bar g}$, test the definition with the functions $\chi_{X_n} h$, where $X_n = \{ |g| \le n \}$.
:::

::: exercise exr:sadj-derivative-adjoint {level=1}
Let $D = \frac{d}{dx}$ on $H^1(0, 1)$. Show that $D^*$ is $-\frac{d}{dx}$ on $H^1_0(0, 1) = \{ u \in H^1(0, 1) : u(0) = u(1) = 0 \}$. Deduce from @thm:sadj-closable the result of @exr:ubd-closure-cc: the closure of $-i \frac{d}{dx}$ on $C_c^\infty(0, 1)$, which is not closed by @ex:ubd-cc-not-closed, is $-i \frac{d}{dx}$ on $H^1_0(0, 1)$.
:::

::: exercise exr:sadj-real-spectrum {level=1}
Let $A = M_x$ on $L^2(0, 1)$. Show that $A$ is bounded and self-adjoint, that $\sigma(A) = [0, 1]$, and that $A$ has no eigenvalue. Find a function $f \in L^2(0, 1)$ that is not in the range of $A - \frac{1}{2}$.
:::

::: exercise exr:sadj-half-line-indices {level=1}
1. Find the deficiency indices of $-i \frac{d}{dx}$ on $C_c^\infty(0, \infty)$ and on $C_c^\infty(-\infty, 0)$, and show that neither operator has a self-adjoint extension.
2. Show that $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, \infty)$ has the indices $(1, 1)$.
:::

::: exercise exr:sadj-adjoint-graph {level=2}
Prove @prop:sadj-adjoint-graph. Show first that $J(x, y) = (-y, x)$ is unitary on $\mathcal{H} \oplus \mathcal{H}$ with $J^2 = -1$, and that $(J M)^\perp = J (M^\perp)$ for every subspace $M$.
:::

::: exercise exr:sadj-maximal {level=2}
Prove @prop:sadj-maximal. Deduce that two different self-adjoint operators are never extensions of each other, and that the closure of $-i \frac{d}{dx}$ on $C_c^\infty(0, 1)$, which is $-i \frac{d}{dx}$ on $H^1_0(0, 1)$, is not self-adjoint.
:::

::: exercise exr:sadj-neumann-domain {level=2}
Let $A$ be the closure of $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, and let $\omega = \frac{1 - i}{\sqrt 2}$, so that $\omega^2 = -i$. Let $c_+ = \cosh \omega(x - \frac{1}{2})$, $s_+ = \sinh \omega(x - \frac{1}{2})$, and let $c_-$, $s_-$ be the same functions with $\bar\omega$ in place of $\omega$.

1. Show that $c_\pm, s_\pm$ is an orthogonal basis of $K_\pm$, and that $\lVert c_+ \rVert = \lVert c_- \rVert$ and $\lVert s_+ \rVert = \lVert s_- \rVert$.
2. Find the unitary map $U : K_+ \to K_-$ of @thm:sadj-extensions for which $A_U$ is the Neumann extension, $u'(0) = u'(1) = 0$.
:::

::: exercise exr:sadj-bounded-perturbation {level=2}
Let $A$ be self-adjoint and $B$ bounded and self-adjoint with $D(B) = \mathcal{H}$. Show that $A + B$ on $D(A)$ is self-adjoint, and that $\sigma(A + B) \subset \mathbb{R}$. Is $-\frac{d^2}{dx^2} + q$ on $H^2(\mathbb{R})$ self-adjoint for every bounded real continuous $q$?
:::

::: exercise exr:sadj-bounded-below {level=2}
Prove @prop:sadj-bounded-below. Let $\lambda < -C$ and let $u$ solve $\tau u = \lambda u$ with $u(0) = u'(0) = 1$. Show that $u \ge 1$ on $[0, \infty)$, and conclude with @thm:sadj-weyl-alternative.
:::

::: exercise exr:sadj-inverse-square {level=3}
Prove @prop:sadj-inverse-square. Treat the cases $c > -\frac{1}{4}$, $c = -\frac{1}{4}$ (where the solutions are $x^{1/2}$ and $x^{1/2} \log x$) and $c < -\frac{1}{4}$ (where the exponents are complex) separately.
:::

::: exercise exr:sadj-point-interaction {level=3}
Let $A = -\frac{d^2}{dx^2}$ on $C_c^\infty(\mathbb{R} \setminus \{0\})$.

1. Show that $A^*$ is $-\frac{d^2}{dx^2}$ on the $u \in L^2(\mathbb{R})$ whose restrictions to $(-\infty, 0)$ and $(0, \infty)$ lie in $H^2$, and that the indices of $A$ are $(2, 2)$.
2. For real $\alpha$, let $B_\alpha$ be $A^*$ on the $u$ with $u(0+) = u(0-)$ and $u'(0+) - u'(0-) = \alpha u(0)$. Show that $B_\alpha$ is a self-adjoint extension of $A$.
3. For $\alpha < 0$, show that $B_\alpha$ has exactly one eigenvalue, $-\frac{\alpha^2}{4}$, with the eigenfunction $e^{\alpha |x| / 2}$.
:::

::: exercise exr:sadj-two-intervals {level=3}
Let $I = (0, 1) \cup (2, 3)$ and $A = -i \frac{d}{dx}$ on $C_c^\infty(I)$ in $L^2(I)$. For $u$ in the domain of $A^*$ let $b_{\mathrm{in}}(u) = (u(0), u(2))$ and $b_{\mathrm{out}}(u) = (u(1), u(3))$.

1. Show that $A$ has the indices $(2, 2)$.
2. Show that the self-adjoint extensions of $A$ are the restrictions of $A^*$ to $\{ u : b_{\mathrm{out}}(u) = U b_{\mathrm{in}}(u) \}$, one for each unitary $2 \times 2$ matrix $U$.
3. Which $U$ give extensions that are sums of extensions on $(0, 1)$ and on $(2, 3)$? Which describe a single ring of length $2$?
:::

::: exercise exr:sadj-astara {level=3}
Let $A$ be closed and densely defined, and let $A^* A$ have the domain $\{ x \in D(A) : A x \in D(A^*) \}$.

1. Use @prop:sadj-adjoint-graph to show that every $h \in \mathcal{H}$ can be written $h = x + A^* A x$ with $x \in D(A^* A)$.
2. Show that $D(A^* A)$ is dense and that $A^* A$ is symmetric with $\langle x, A^* A x \rangle \ge 0$.
3. Conclude that $A^* A$ is self-adjoint.
:::

::: exercise exr:sadj-punctured-laplacian {level=3}
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Let $A = -\Delta$ on $C_c^\infty(\mathbb{R}^3 \setminus \{0\})$ and $\omega = \frac{1 - i}{\sqrt 2}$. Show that $u(x) = \frac{e^{-\omega |x|}}{|x|}$ lies in $L^2(\mathbb{R}^3)$ and in $\ker(A^* - i)$. Deduce that $A$ is not essentially self-adjoint, although $-\Delta$ on $C_c^\infty(\mathbb{R}^3)$ is (@prop:sadj-laplacian). Use that $\Delta \frac{f(r)}{r} = \frac{f''(r)}{r}$ for $r = |x| > 0$.
:::

::: exercise exr:sadj-weyl-1910 {level=4 source=weyl1910b}
Weyl proved the alternative with the circles of @lem:sadj-weyl-circles and studied the point $m_\infty$ of the limit point case. Keep the notation of @sec:sadj-weyl, with $P_b = \int_0^b |\varphi|^2$.

1. Show that $\operatorname{Im}(\overline{\psi_m(b)} \psi_m'(b)) = -y P_b \big( |m - c_b|^2 - r_b^2 \big)$, where $c_b$ and $r_b$ are the center and the radius of $D_b$.
2. Let $m_\infty \in D_\infty$. Show that $0 \le \operatorname{Im}(\overline{\psi(b)} \psi'(b)) \le \frac{1}{4 y P_b}$ for $\psi = \psi_{m_\infty}$.
3. In the limit point case, show that $\operatorname{Im} m_\infty = y \int_0^\infty |\psi_{m_\infty}|^2$, and that $\psi_{m_\infty}$ is, up to a factor, the only solution of $\tau u = z u$ in $L^2(0, \infty)$.
4. Check part 3 for $q = 0$, $z = i$ and $\alpha = 0$.
:::

::: exercise exr:sadj-von-neumann-1930 {level=4 source=vonneumann1930}
Von Neumann described all closed symmetric extensions, not only the self-adjoint ones. Let $A$ be closed and symmetric.

1. Show that the closed symmetric extensions $B$ of $A$ correspond to the isometries $W$ from a closed subspace $D_W \subset K_+$ into $K_-$, by $D(B) = \{ x + u + W u : x \in D(A), \ u \in D_W \}$.
2. Show that $A$ has no proper symmetric extension if and only if $n_+ = 0$ or $n_- = 0$.
3. Show that the closure of $-i \frac{d}{dx}$ on $C_c^\infty(0, \infty)$ has no proper symmetric extension and is not self-adjoint.
:::

::: exercise exr:sadj-robin-compute {level=2 compute=true}
Use `RobinEigenvalues` of `examples/N12/extensions` to compute the first three eigenvalues of the Robin extensions $u'(0) = h u(0)$, $u'(1) = -h u(1)$ of $-\frac{d^2}{dx^2}$ on $(0, 1)$ for the $41$ values $h = -10, -9.5, \dots, 10$.

1. Check that the eigenvalues increase with $h$, and find where $\lambda_2$ crosses $0$.
2. For $h = 10^2, 10^3, 10^4$, compare $\lambda_k(h)$ with the Dirichlet values $(k\pi)^2$, and show numerically that $h \big( 1 - \lambda_k(h) / (k\pi)^2 \big)$ tends to $4$.
3. For $h = -10, -20, -40$, compare $\lambda_1$ and $\lambda_2$ with $-h^2$, and $\lambda_3$ with $\pi^2$.
:::

::: exercise exr:sadj-lean {level=2 lean=true}
In Mathlib an operator with a domain is a `LinearPMap`, written `E →ₗ.[ℂ] E`, and `IsSelfAdjoint A` means `A† = A` for its adjoint `A†`. State in Lean that a self-adjoint `A` on a complex Hilbert space is closed, and prove it with `IsSelfAdjoint.isClosed`. Which statement of the chapter is this?
:::

## Talk about it

- A physicist writes "the momentum operator $p = -i \frac{d}{dx}$". Explain to a classmate why this does not yet define an operator on $L^2(0, 1)$, and what the choice of $\theta$ means for a particle on a ring.
- Symmetric and self-adjoint are the same for matrices and for bounded operators. Discuss which step of the spectral theorem for matrices would fail for $A_c$ on $(0, 1)$.
- In the limit circle case a classical particle reaches infinity in finite time. Discuss why quantum mechanics then needs a boundary condition at infinity, and what it could mean physically.
- Project: compute Weyl's circles for $q(x) = -x^\gamma$ for several $\gamma$ between $1$ and $3$, and guess where the limit point case ends.
