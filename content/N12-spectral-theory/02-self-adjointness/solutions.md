---
title: Solutions
---

## Check yourself

::: answer chk:sadj-opening
1. $A_{\max} u = -i$, so $\langle v, A_{\max} u \rangle = -i \int_0^1 (1 + x) \, dx = -\frac{3i}{2}$ and $\langle A_{\max} v, u \rangle = i \int_0^1 (1 + x) \, dx = \frac{3i}{2}$. The difference is $-3i \ne 0$, which agrees with the boundary terms $-i \big( |u(1)|^2 - |u(0)|^2 \big) = -i (4 - 1)$.
2. The eigenvalues are $\pi + 2\pi k = (2k + 1)\pi$, $k \in \mathbb{Z}$. The two smallest in absolute value are $\pi$ and $-\pi$.
3. The solutions of $-i u' = \frac{1}{2} u$ are $c \, e^{ix/2}$, and $u(0) = 0$ forces $c = 0$, so $\frac{1}{2}$ is not an eigenvalue. It is in the spectrum, since the range of $\bar A_0 - \frac{1}{2}$ is orthogonal to $e^{ix/2}$.
:::

::: answer chk:sadj-adjoint
1. $A$ extends by continuity to a bounded operator $\bar A$ on $\mathcal{H}$, and its graph is the closure of the graph of $A$. Since $\langle y, A x \rangle = \langle \bar A^* y, x \rangle$ for $x \in D$ and $D$ is dense, $A^*$ is the bounded adjoint $\bar A^*$, defined on all of $\mathcal{H}$.
2. By part 3 of @prop:sadj-sum-product, $(\bar A_0 - z)^* = \bar A_0^* - \bar z$, and $\bar A_0^* = A_0^* = A_{\max}$ by @ex:sadj-momentum-adjoint. So $\ker(\bar A_0 - z)^* = \mathbb{C} e^{i \bar z x}$, and @prop:sadj-kernel-range says that the range of $\bar A_0 - z$ is orthogonal to $e^{i \bar z x}$. It is not dense, so $z \in \sigma(\bar A_0)$ for every $z$.
3. Taking adjoints reverses inclusions, so $A_{\max}^* \subset A_\theta^* \subset A_0^*$. In fact $A_0^* = A_{\max}$, $A_\theta^* = A_\theta$ and $A_{\max}^* = \bar A_0$.
:::

::: answer chk:sadj-symmetric
1. $\lVert (A \pm i) x \rVert^2 = \lVert A x \rVert^2 + \lVert x \rVert^2 \pm 2 \operatorname{Re}\big( i \langle A x, x \rangle \big)$, and $\langle A x, x \rangle = \langle x, A x \rangle$ is real, so the last term is $0$. Both norms equal $\big( \lVert A x \rVert^2 + \lVert x \rVert^2 \big)^{1/2}$.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
2. $\ker(A^* - i) \ne 0$, so $A$ is not essentially self-adjoint by @cor:sadj-essential-criterion.
3. The eigenvalues of $A_\theta$ for $\theta = 0$ are $2\pi k$, so $\lVert R(z) \rVert = \sup_k \frac{1}{|\pi + i - 2\pi k|}$. The nearest eigenvalues are $0$ and $2\pi$, at the distance $\sqrt{\pi^2 + 1}$, so $\lVert R(z) \rVert = \frac{1}{\sqrt{\pi^2 + 1}} \approx 0.303$. The bound of @prop:sadj-resolvent-bound is $1$.
:::

::: answer chk:sadj-examples
1. $g = n$ on $(\frac{1}{n + 1}, \frac{1}{n}]$. Every $n \ge 1$ is an eigenvalue, with the infinite dimensional eigenspace of the functions supported in that interval. The spectrum is the closure of the essential range, $\{ 1, 2, 3, \dots \}$, which is already closed.
2. $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, and $M_{2\pi\xi}$ is self-adjoint by @ex:sadj-multiplication-adjoint, so $P^* = \mathcal{F}^{-1} M_{2\pi\xi}^* \mathcal{F} = P$. Its spectrum is the essential range $\mathbb{R}$ of $2\pi\xi$, and it has no eigenvalue, since each set $\{ 2\pi\xi = \lambda \}$ has measure $0$.
3. $u = (1 - x) \frac{x^2}{2} + x \frac{(1 - x)^2}{2} = \frac{x (1 - x)}{2}$, and $-u'' = 1$, $u(0) = u(1) = 0$.
:::

::: answer chk:sadj-deficiency
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
1. A self-adjoint operator has the indices $(0, 0)$ by @thm:sadj-basic-criterion. The operator $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$ is essentially self-adjoint (@prop:sadj-laplacian), so its indices, which are those of its closure, are $(0, 0)$ as well.
2. Take $u_+ = \frac{e}{e + 1} e^{-x} \in K_+$, $u_- = \frac{1}{e + 1} e^{x} \in K_-$ and $x = 1 - u_+ - u_-$. Then $x(0) = 1 - \frac{e}{e + 1} - \frac{1}{e + 1} = 0$ and $x(1) = 1 - \frac{1}{e + 1} - \frac{e}{e + 1} = 0$, so $x \in H^1_0(0, 1)$.
3. $\frac{1 - i}{1 + i} = -i$ and $\frac{-1 - i}{-1 + i} = i$.
:::

::: answer chk:sadj-extensions
1. $\beta = 1$ means $\alpha + e^{-1} = 1 + e^{-1} \alpha$, that is, $\alpha = 1$.
2. For $u$ and $v$ with $u(0) = v(0) = 0$ and $u'(1) = v'(1) = 0$ every term of the boundary form @eq:sadj-boundary-form-interval vanishes, so the restriction $B$ of $A^*$ is symmetric. The two conditions are independent, so $\dim D(B) / D(\bar A) = 4 - 2 = 2$, and $B$ is self-adjoint by part 3 of @thm:sadj-extensions. The eigenfunctions are $\sin k x$ with $k \cos k = 0$, so the eigenvalues are $\big( (n + \frac{1}{2}) \pi \big)^2$, $n = 0, 1, 2, \dots$; for $\lambda \le 0$ there is no solution.
3. The three conditions give a symmetric operator $B$ with $\dim D(B) / D(\bar A) = 1$. By part 3 of @thm:sadj-extensions a self-adjoint extension needs dimension $2$. Indeed $B^*$ only asks $v(1) = 0$, so $B \ne B^*$.
:::

::: answer chk:sadj-conjugation
1. $C$ is conjugate linear, $C^2 u(x) = \overline{\overline{u(1 - (1 - x))}} = u(x)$, and $\langle C u, C v \rangle = \int_0^1 u(1 - x) \overline{v(1 - x)} \, dx = \int_0^1 \overline{v} u \, dx = \langle v, u \rangle$.
2. No: $C(i u) = -i \, C u$. A conjugation anticommutes with multiplication by $i$.
3. $\omega^2 = \frac{(1 - i)^2}{2} = -i$, so $u'' = \omega^2 u = -i u$. Since $|e^{-\omega x}| = e^{-x / \sqrt 2}$, $\int_0^\infty |u|^2 = \frac{1}{\sqrt 2}$.
:::

::: answer chk:sadj-weyl
1. Here $\psi_m = \cosh \omega x - \omega \frac{\sinh \omega x}{\omega} = e^{-\omega x}$, and $\psi_m(b)$, $\psi_m'(b)$ tend to $0$. The left side tends to $\int_0^\infty e^{-\sqrt 2 x} \, dx = \frac{1}{\sqrt 2}$, and the right side to $\operatorname{Im} m = \frac{1}{\sqrt 2}$.
2. For $q = x^2 \ge 0$ it is, by @prop:sadj-bounded-below. For $q = -x^4$ it is not: it is in the limit circle case (@ex:sadj-quartic).
3. $\frac{1}{4} - \frac{3}{16} = \frac{1}{16}$, so $a_\pm = \frac{1}{2} \pm \frac{1}{4}$, that is $\frac{3}{4}$ and $\frac{1}{4}$. Both $x^{3/4}$ and $x^{1/4}$ are square integrable near $0$, so $0$ is in the limit circle case, as @prop:sadj-inverse-square says for $c < \frac{3}{4}$.
:::

::: answer chk:sadj-link-n4
1. For $\alpha = 0$ the condition at $a$ is $y(a) = 0$, and for $\beta = \pi$ the condition at $b$ is $-y(b) = 0$.
2. At a regular end every solution of $\tau u = z u$ is continuous on the closed interval, so it is bounded and square integrable near $b$. So all solutions are square integrable near $b$, which is the limit circle case.
:::

## Solutions

::: solution exr:sadj-multiplication-adjoint
The domain $D(M_g) = \{ f : g f \in L^2 \}$ contains $\chi_{X_n} f$ for every $f \in L^2$, and $\chi_{X_n} f \to f$ because $\bigcup_n X_n$ has a null complement. So $D(M_g)$ is dense. If $y \in D(M_{\bar g})$, then $\langle y, g x \rangle = \int \bar y g x = \langle \bar g y, x \rangle$ for $x \in D(M_g)$, so $M_{\bar g} \subset M_g^*$.

Conversely let $y \in D(M_g^*)$ and $w = M_g^* y$. For $h \in L^2$ the function $\chi_{X_n} h$ lies in $D(M_g)$, and $\chi_{X_n} \bar g y \in L^2$ since $|g| \le n$ on $X_n$. So
$$ \langle w, \chi_{X_n} h \rangle = \langle y, g \chi_{X_n} h \rangle = \langle \chi_{X_n} \bar g y, h \rangle \quad \text{for all } h , $$
and $\chi_{X_n} w = \chi_{X_n} \bar g y$ almost everywhere. Letting $n \to \infty$ gives $w = \bar g y$ almost everywhere. Hence $\bar g y = w \in L^2$, so $y \in D(M_{\bar g})$ and $M_g^* y = M_{\bar g} y$.
:::

::: solution exr:sadj-derivative-adjoint
Let $v \in D(D^*)$ and $w = D^* v$, so $\int_0^1 \bar v u' = \int_0^1 \bar w u$ for all $u \in H^1(0, 1)$. Taking $u \in C_c^\infty(0, 1)$, @lem:sadj-weak-derivative gives $v \in H^1(0, 1)$ with $v' = -w$. For general $u \in H^1(0, 1)$ integration by parts gives
$$ \int_0^1 \bar v u' = \overline{v(1)} u(1) - \overline{v(0)} u(0) - \int_0^1 \bar v' u = \overline{v(1)} u(1) - \overline{v(0)} u(0) + \int_0^1 \bar w u , $$
so $\overline{v(1)} u(1) = \overline{v(0)} u(0)$ for all $u \in H^1$. Taking $u = x$ and $u = 1 - x$ gives $v(1) = v(0) = 0$. Conversely every $v \in H^1_0$ satisfies the identity with $w = -v'$. So $D^* = -\frac{d}{dx}$ on $H^1_0(0, 1)$.

For $A_0 = -i \frac{d}{dx}$ on $C_c^\infty(0, 1)$ we have $A_0^* = A_{\max} = -i D$ (@ex:sadj-momentum-adjoint), and by @thm:sadj-closable $\bar A_0 = A_0^{**} = (-i D)^*$. By part 3 of @prop:sadj-sum-product, $(-i D)^* = i D^*$, which is $-i \frac{d}{dx}$ on $H^1_0(0, 1)$.
:::

::: solution exr:sadj-real-spectrum
$\lVert x f \rVert \le \lVert f \rVert$, so $A$ is bounded, and it is self-adjoint by @ex:sadj-multiplication-adjoint, since $x$ is real. For $\lambda \notin [0, 1]$ the function $\frac{1}{x - \lambda}$ is bounded on $(0, 1)$, and multiplication by it inverts $A - \lambda$. For $\lambda \in [0, 1]$ let $f_n$ be the indicator function of $(0, 1) \cap (\lambda - \frac{1}{n}, \lambda + \frac{1}{n})$. Then $\lVert (A - \lambda) f_n \rVert \le \frac{1}{n} \lVert f_n \rVert$, so $A - \lambda$ has no bounded inverse and $\lambda \in \sigma(A)$. Hence $\sigma(A) = [0, 1]$. If $(x - \lambda) f = 0$ almost everywhere, then $f = 0$ off the null set $\{ \lambda \}$, so there is no eigenvalue. The function $f = 1$ is not in the range of $A - \frac{1}{2}$, since $(x - \frac{1}{2}) g = 1$ forces $g = \frac{1}{x - 1/2}$, which is not square integrable near $\frac{1}{2}$.
:::

::: solution exr:sadj-half-line-indices
1. As in @ex:sadj-momentum-adjoint, the adjoint of $-i \frac{d}{dx}$ on $C_c^\infty(0, \infty)$ is $-i \frac{d}{dx}$ on $H^1(0, \infty)$. The equation $-i u' = i u$ has the solutions $c e^{-x}$, which are square integrable on $(0, \infty)$, and $-i u' = -i u$ has the solutions $c e^{x}$, which are not. So the indices are $(1, 0)$. On $(-\infty, 0)$ the roles change and the indices are $(0, 1)$. In both cases $n_+ \ne n_-$, so there is no self-adjoint extension by part 3 of @thm:sadj-extensions.
2. The adjoint is $-\frac{d^2}{dx^2}$ on $H^2(0, \infty)$. The equation $-u'' = i u$ is $u'' = \omega^2 u$ with $\omega = \frac{1 - i}{\sqrt 2}$, with the solutions $e^{\pm \omega x}$. Since $\operatorname{Re} \omega = \frac{1}{\sqrt 2} > 0$, only $e^{-\omega x}$ is square integrable, and it lies in $H^2(0, \infty)$. So $n_+ = 1$. In the same way $-u'' = -i u$ is $u'' = \bar\omega^2 u$, and only $e^{-\bar\omega x}$ is square integrable, so $n_- = 1$.
:::

::: solution exr:sadj-adjoint-graph
$\lVert J(x, y) \rVert^2 = \lVert y \rVert^2 + \lVert x \rVert^2$, and $J$ is onto, so $J$ is unitary, and $J^2 (x, y) = J(-y, x) = (-x, -y)$. Since $J$ keeps inner products, $n \perp M$ if and only if $J n \perp J M$, so $(J M)^\perp = J (M^\perp)$.

Now $(y, w) \perp J \Gamma(A)$ means $\langle (y, w), (-A x, x) \rangle = 0$, that is, $\langle w, x \rangle = \langle y, A x \rangle$ for all $x \in D(A)$. This says exactly that $y \in D(A^*)$ and $A^* y = w$, because $D(A)$ is dense, so $w$ is unique. Hence $\Gamma(A^*) = (J \Gamma(A))^\perp$. An orthogonal complement is closed, so $A^*$ is closed.
:::

::: solution exr:sadj-maximal
$B$ is symmetric, so $B \subset B^*$. Taking adjoints of $A \subset B$ reverses the inclusion: $B^* \subset A^* = A$. So $B \subset B^* \subset A \subset B$, and all are equal.

If $A \subset B$ are self-adjoint, $B$ is symmetric and $A = B$. The symmetric operator $\bar A_0$ on $H^1_0(0, 1)$ (@exr:sadj-derivative-adjoint) lies in $A_\theta$ and differs from it, since $e^{i\theta x} \in D(A_\theta) \setminus H^1_0$, so it is not self-adjoint.
:::

::: solution exr:sadj-neumann-domain
Here $A^* = -\frac{d^2}{dx^2}$ on $H^2(0, 1)$, and $-u'' = i u$ is $u'' = \omega^2 u$, while $-u'' = -i u$ is $u'' = \bar\omega^2 u$.

1. So $K_\pm$ is spanned by $c_\pm$ and $s_\pm$. About $x = \frac{1}{2}$ the functions $c_\pm$ are even and $s_\pm$ are odd, so $\langle c_\pm, s_\pm \rangle = 0$. Since $c_- = \overline{c_+}$ and $s_- = \overline{s_+}$, the norms agree.
2. Let $\kappa_1 = \frac{\omega \sinh(\omega / 2)}{\bar\omega \sinh(\bar\omega / 2)}$ and $\kappa_2 = \frac{\omega \cosh(\omega / 2)}{\bar\omega \cosh(\bar\omega / 2)}$, quotients of conjugate numbers, so $|\kappa_1| = |\kappa_2| = 1$. Since $c_+'(1) = \omega \sinh \frac{\omega}{2}$ and $s_+'(1) = \omega \cosh \frac{\omega}{2}$, the functions $c_+ - \kappa_1 c_-$ and $s_+ - \kappa_2 s_-$ have the derivative $0$ at $1$, and by symmetry at $0$. Let $U c_+ = -\kappa_1 c_-$ and $U s_+ = -\kappa_2 s_-$, a unitary map. Then $A_U$ is contained in the Neumann extension, and both are self-adjoint, so they are equal by @prop:sadj-maximal.
:::

::: solution exr:sadj-bounded-perturbation
$A + B$ is symmetric on $D(A)$. By part 3 of @prop:sadj-sum-product, $(A + B)^* = A^* + B^* = A + B$, so $A + B$ is self-adjoint, and $\sigma(A + B) \subset \mathbb{R}$ by @prop:sadj-resolvent-bound. For the second question: $-\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$ is self-adjoint (@prop:sadj-laplacian), and multiplication by a bounded real continuous $q$ is bounded and self-adjoint (@ex:sadj-multiplication-adjoint). So yes.
:::

::: solution exr:sadj-bounded-below
The equation is $u'' = (q - \lambda) u$ with $q - \lambda \ge -C - \lambda > 0$. Let $t^* = \sup \{ t : u > 0 \text{ on } [0, t] \} > 0$. On $[0, t^*)$ we have $u'' > 0$, so $u'$ increases and $u' \ge u'(0) = 1$, and then $u \ge u(0) = 1$. So $u$ cannot reach $0$, $t^* = \infty$, and $u \ge 1$ on $[0, \infty)$. Hence $u \notin L^2(0, \infty)$, and not every solution of $\tau u = \lambda u$ is square integrable. By part 1 of @thm:sadj-weyl-alternative, then, for no $z \in \mathbb{C}$ is every solution square integrable, which is the limit point case.
:::

::: solution exr:sadj-inverse-square
By part 1 of @thm:sadj-weyl-alternative, applied at the end $0$, it is enough to study $z = 0$, that is, $-u'' + \frac{c}{x^2} u = 0$ on $(0, 1)$. The function $x^a$ solves it when $a (a - 1) = c$, which gives @eq:sadj-inverse-square-exponents. A power $x^a$ with real $a$ lies in $L^2(0, 1)$ if and only if $2a > -1$.

1. $c > -\frac{1}{4}$: the exponents are real and distinct, $a_+ > \frac{1}{2} > a_-$, and $x^{a_+}$, $x^{a_-}$ span the solutions. Always $x^{a_+} \in L^2(0, 1)$, and $x^{a_-} \in L^2(0, 1)$ if and only if $a_- > -\frac{1}{2}$, that is $\sqrt{\frac{1}{4} + c} < 1$, that is $c < \frac{3}{4}$.
2. $c = -\frac{1}{4}$: the solutions are $x^{1/2}$ and $x^{1/2} \log x$, and $\int_0^1 x \log^2 x \, dx = \frac{1}{4}$ is finite. Limit circle.
3. $c < -\frac{1}{4}$: $a_\pm = \frac{1}{2} \pm i \gamma$ with $\gamma = \sqrt{-\frac{1}{4} - c}$, and $|x^{a_\pm}| = x^{1/2}$. The real solutions $x^{1/2} \cos(\gamma \log x)$ and $x^{1/2} \sin(\gamma \log x)$ are square integrable. Limit circle.

So the end $0$ is limit point exactly when $c \ge \frac{3}{4}$.
:::

::: solution exr:sadj-point-interaction
1. $A$ is the direct sum of the operators on $C_c^\infty(-\infty, 0)$ and on $C_c^\infty(0, \infty)$, and the adjoint and the deficiency subspaces of a direct sum are direct sums. By @exr:sadj-half-line-indices the indices are $(1, 1) + (1, 1) = (2, 2)$.
2. For $u, v \in D(A^*)$, two integrations by parts on each half-line give
$$ \langle v, A^* u \rangle - \langle A^* v, u \rangle = \overline{v(0+)} u'(0+) - \overline{v'(0+)} u(0+) - \overline{v(0-)} u'(0-) + \overline{v'(0-)} u(0-) . $$
If $u$ and $v$ lie in $D(B_\alpha)$, this is $\overline{v(0)} \alpha u(0) - \alpha \overline{v(0)} u(0) = 0$, since $\alpha$ is real. So $B_\alpha$ is symmetric. As for @eq:sadj-boundary-form-interval, the map $u \mapsto (u(0-), u'(0-), u(0+), u'(0+))$ identifies $D(A^*) / D(\bar A)$ with $\mathbb{C}^4$. The two conditions of $B_\alpha$ are independent, so $\dim D(B_\alpha) / D(\bar A) = 2$, and $B_\alpha$ is self-adjoint by part 3 of @thm:sadj-extensions.
3. The eigenvalues are real. For $\lambda \ge 0$ no nonzero solution on a half-line is square integrable. For $\lambda = -\kappa^2 < 0$ the square integrable solutions are $a e^{\kappa x}$ on the left and $b e^{-\kappa x}$ on the right. Continuity gives $a = b$, and the jump condition gives $-2\kappa a = \alpha a$. So $\kappa = -\frac{\alpha}{2} > 0$, the only eigenvalue is $-\frac{\alpha^2}{4}$, and the eigenfunction is $e^{-\kappa |x|} = e^{\alpha |x| / 2}$.
:::

::: solution exr:sadj-two-intervals
1. As in @ex:sadj-momentum-adjoint, $A^* = -i \frac{d}{dx}$ on the $u$ in $H^1$ of each interval. $K_+$ is spanned by $e^{-x}$ on $(0, 1)$ and $e^{-x}$ on $(2, 3)$, each extended by $0$, and $K_-$ in the same way by $e^{x}$. So the indices are $(2, 2)$.
2. For $u, v \in D(A^*)$ integration by parts gives
$$ \langle v, A^* u \rangle - \langle A^* v, u \rangle = -i \big( \langle b_{\mathrm{out}}(v), b_{\mathrm{out}}(u) \rangle - \langle b_{\mathrm{in}}(v), b_{\mathrm{in}}(u) \rangle \big) , $$
with the inner product of $\mathbb{C}^2$, and $u \mapsto (b_{\mathrm{in}}(u), b_{\mathrm{out}}(u))$ identifies $D(A^*) / D(\bar A)$ with $\mathbb{C}^4$. For a unitary $U$ the form vanishes on the subspace $b_{\mathrm{out}} = U b_{\mathrm{in}}$ of dimension $2$, so the restriction is self-adjoint by part 3 of @thm:sadj-extensions. Conversely a self-adjoint extension gives a subspace $L \subset \mathbb{C}^4$ of dimension $2$ on which $|b_{\mathrm{out}}| = |b_{\mathrm{in}}|$. So $b_{\mathrm{in}}$ is injective on $L$, hence onto $\mathbb{C}^2$, and $U = b_{\mathrm{out}} \circ b_{\mathrm{in}}^{-1}$ is unitary.
3. The diagonal $U = \operatorname{diag}(e^{i\theta_1}, e^{i\theta_2})$ give the sums $A_{\theta_1} \oplus A_{\theta_2}$. The off-diagonal $U$, with entries $a$, $b$ of modulus $1$, give $u(1) = a u(2)$ and $u(3) = b u(0)$, which glue the two intervals into a ring of length $2$.
:::

::: solution exr:sadj-astara
1. By @prop:sadj-adjoint-graph and $(J M)^\perp = J (M^\perp)$ (@exr:sadj-adjoint-graph), $\Gamma(A)^\perp = J^{-1} \Gamma(A^*) = \{ (-A^* y, y) : y \in D(A^*) \}$. Since $A$ is closed, $\mathcal{H} \oplus \mathcal{H} = \Gamma(A) \oplus \Gamma(A)^\perp$, so $(h, 0) = (x, A x) + (-A^* y, y)$ for some $x \in D(A)$ and $y \in D(A^*)$. The second coordinates give $y = -A x$, so $A x \in D(A^*)$, that is $x \in D(A^* A)$, and the first give $h = x + A^* A x$.
2. If $h \perp D(A^* A)$, write $h = x + A^* A x$ as in part 1. Then $0 = \langle h, x \rangle = \lVert x \rVert^2 + \langle A x, A x \rangle$, so $x = 0$ and $h = 0$. For $x, x' \in D(A^* A)$, $\langle x', A^* A x \rangle = \langle A x', A x \rangle = \langle A^* A x', x \rangle$, and $\langle x, A^* A x \rangle = \lVert A x \rVert^2 \ge 0$.
3. Part 1 says that $\operatorname{ran}(A^* A + 1) = \mathcal{H}$. By @prop:sadj-real-point with $\lambda = -1$, the symmetric operator $A^* A$ is self-adjoint.
:::

::: solution exr:sadj-punctured-laplacian
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
$|u|^2 = \frac{e^{-\sqrt 2 r}}{r^2}$, so $\int_{\mathbb{R}^3} |u|^2 = 4\pi \int_0^\infty e^{-\sqrt 2 r} \, dr = 2\sqrt 2 \, \pi < \infty$. For $r > 0$, $u$ is smooth and $\Delta u = \frac{f''(r)}{r}$ with $f = e^{-\omega r}$, $f'' = \omega^2 f = -i f$, so $-\Delta u = i u$ away from $0$. For $\phi \in C_c^\infty(\mathbb{R}^3 \setminus \{0\})$ the support of $\phi$ avoids a ball around $0$, and Green's formula there gives $\langle u, -\Delta \phi \rangle = \langle -\Delta u, \phi \rangle = \langle i u, \phi \rangle$. So $u \in D(A^*)$ and $A^* u = i u$, $u \ne 0$. By @cor:sadj-essential-criterion $A$ is not essentially self-adjoint. The test functions of $C_c^\infty(\mathbb{R}^3)$ can be nonzero at $0$, where $\Delta \frac{1}{r} = -4\pi \delta$, and they rule $u$ out of the adjoint.
:::

::: solution exr:sadj-weyl-1910
1. By the proof of @lem:sadj-weyl-circles, $Q_b(m) = -y P_b |m|^2 + 2 \operatorname{Re}(e m) + d$ and $c_b = \frac{\bar e}{y P_b}$. Completing the square, $-y P_b |m - c_b|^2 = -y P_b |m|^2 + 2 \operatorname{Re}(e m) - \frac{|e|^2}{y P_b}$, so $Q_b(m) = -y P_b |m - c_b|^2 + \frac{|e|^2 + y P_b d}{y P_b}$. Since $|e|^2 - a d = |e|^2 + y P_b d = \frac{1}{4}$ and $r_b = \frac{1}{2 y P_b}$, the last term is $\frac{1}{4 y P_b} = y P_b r_b^2$.
2. $m_\infty \in D_b$ for every $b$, so $|m_\infty - c_b| \le r_b$, and part 1 gives $0 \le Q_b(m_\infty) \le y P_b r_b^2 = \frac{1}{4 y P_b}$.
3. In the limit point case $r_b = \frac{1}{2 y P_b} \to 0$, so $P_b \to \infty$ and $Q_b(m_\infty) \to 0$ by part 2. Then @eq:sadj-weyl-identity gives $y \int_0^b |\psi_{m_\infty}|^2 = \operatorname{Im} m_\infty - Q_b(m_\infty) \to \operatorname{Im} m_\infty$. Moreover $\varphi \notin L^2(0, \infty)$, since $P_b \to \infty$. The square integrable solutions form a subspace that contains $\psi_{m_\infty} \ne 0$ but not $\varphi$, so it has dimension $1$.
4. Here $m_\infty = -\omega$ and $\psi = e^{-\omega x}$, and $\operatorname{Im} m_\infty = \frac{1}{\sqrt 2} = \int_0^\infty e^{-\sqrt 2 x} \, dx$ (@chk:sadj-weyl).
:::

::: solution exr:sadj-von-neumann-1930
1. Let $B$ be a closed symmetric extension, so $A \subset B \subset A^*$. As in part 2 of the proof of @thm:sadj-extensions, $D(B) = D(A) \oplus M$, and @eq:sadj-boundary-form-deficiency shows that $M$ is the graph of an isometry $W$ from a subspace $D_W \subset K_+$ into $K_-$. The graph norm on $K_+ \oplus K_-$ is $\sqrt 2$ times the norm of $\mathcal{H}$, so $D_W$ is closed because $D(B)$ is. Conversely, for such a $W$ the form vanishes on $\{ x + u + W u \}$ by polarization, and this domain is closed.
2. A proper symmetric extension has a proper closed symmetric extension, its closure, and by part 1 this needs an isometry from some $D_W \ne 0$ into $K_-$. One exists if and only if $K_+ \ne 0$ and $K_- \ne 0$.
3. By @exr:sadj-half-line-indices the indices are $(1, 0)$. So $n_- = 0$ and there is no proper symmetric extension, and $n_+ \ne 0$, so the operator is not self-adjoint by @thm:sadj-basic-criterion.
:::

::: solution exr:sadj-robin-compute
A loop over $h$ that calls `RobinEigenvalues(h, 3, 0.01)` gives the values below.

1. Each $\lambda_k$ increases with $h$. At $h = -2.5$, $-2$ and $-1.5$ the second eigenvalue is $-3.1543$, $0$ and $2.8543$, so it crosses $0$ at $h = -2$, where $F_o(0) = 1 + \frac{h}{2} = 0$.
2. For $k = 1, 2, 3$ the values $h \big( 1 - \lambda_k(h) / (k\pi)^2 \big)$ are $3.882$, $3.878$, $3.872$ at $h = 100$, $3.988$ at $h = 1000$ and $3.999$ at $h = 10000$, so they tend to $4$. The Robin condition acts like a Dirichlet condition at the distance $\frac{1}{h}$ outside each end, so $\lambda_k \approx \frac{(k\pi)^2}{(1 + 2/h)^2} \approx (k\pi)^2 (1 - \frac{4}{h})$.
3. For $h = -10$ the first two eigenvalues are $-100.0181$ and $-99.9818$, and for $h = -20, -40$ both are $-h^2$ to four decimals: the eigenfunctions are close to $e^{h x}$ and $e^{h(1 - x)}$. The third is $15.0716$, $12.1578$ and $10.9332$, and decreases towards $\pi^2 = 9.8696$.
:::

::: solution exr:sadj-lean
This is the remark after @def:sadj-self-adjoint: a self-adjoint operator is closed, because it equals its adjoint, which is closed by @prop:sadj-adjoint-graph. In Mathlib `A.IsClosed` says that the graph of `A` is closed.

```lean
import Mathlib

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (A : E →ₗ.[ℂ] E) (hA : IsSelfAdjoint A) : A.IsClosed :=
  hA.isClosed
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
