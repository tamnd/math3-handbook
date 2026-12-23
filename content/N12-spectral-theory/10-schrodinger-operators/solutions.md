---
title: Solutions
---

## Check yourself

::: answer chk:schr-opening
1. $\frac1{n^2}$ decreases to $0$, so $\frac14 - \frac1{n^2}$ increases to $\frac14$.
2. $E_n - E_1 = \frac14 \big( 1 - \frac1{n^2} \big)$, so the numbers are $1 - \frac1{n^2}$ for $n \ge 2$.
:::

::: answer chk:schr-ladder
1. $a + a^* = \sqrt 2 \, x$ by @eq:schr-ladder, so $x \varphi_n = (a \varphi_n + a^* \varphi_n)/\sqrt 2$, with $a \varphi_n = \sqrt n \, \varphi_{n-1}$, $a^* \varphi_n = \sqrt{n+1} \, \varphi_{n+1}$.
2. $a^* f = 0$ means $f' = x f$ in the sense of distributions, so $(e^{-x^2/2} f)' = 0$ and $f = c \, e^{x^2/2}$, which is in $L^2$ only for $c = 0$.
:::

::: answer chk:schr-mehler
1. The formula is symmetric in $x$ and $y$. At $x = 0$ the integral is $(2\pi \sinh 2t)^{-1/2} \pi^{-1/4} \int e^{-A y^2} \, dy$ with $A = \frac{\cosh 2t}{2 \sinh 2t} + \frac12 = \frac{e^{2t}}{2 \sinh 2t}$, and $\sqrt{\pi/A} = \sqrt{2\pi \sinh 2t} \, e^{-t}$. So it is $e^{-t} \pi^{-1/4} = e^{-t} \varphi_0(0)$.
2. Since $(\cosh 2t - 1)/\sinh 2t = \tanh t$, $K_t(x, x) = (2\pi \sinh 2t)^{-1/2} e^{-x^2 \tanh t}$, and $\tanh t > 0$.
:::

::: answer chk:schr-ccr
1. $e^{isP}$ is the translation $(e^{isP} f)(x) = f(x + s)$, and $e^{itQ}$ is the multiplication by $e^{itx}$. At $x = 0$ the left side is $(e^{itQ} \varphi_0)(s) = e^{its} \varphi_0(s)$, and the right side is $e^{ist} (e^{isP} \varphi_0)(0) = e^{ist} \varphi_0(s)$.
2. $\binom{N}{0} = 1$: every eigenvalue is simple, as in @cor:schr-oscillator-spectrum.
:::

::: answer chk:schr-radial
1. $\Delta (x_1 + i x_2)^\ell = \ell(\ell - 1)(x_1 + i x_2)^{\ell - 2} (1 + i^2) = 0$.
2. $u'' = (-1 + r/4) e^{-r/2}$, so $\tau_0 u = -u'' - u/r = -\frac r4 e^{-r/2} = -\frac14 u$. With $Y = 1 \in \mathcal{H}_0$, @eq:schr-radial gives $(-\Delta - 1/|x|) e^{-|x|/2} = -\frac14 e^{-|x|/2}$.
:::

::: answer chk:schr-hydrogen
1. The eigenvalue $-\frac1{16}$ has $n = 2$, and a component with $\ell$ needs $n \ge \ell + 1 = 3$. In Step 4 the coefficients with $\ell \ge n$ vanish.
2. $-\frac94$, with the ground state $e^{-3|x|/2} = \psi_0(3x)$. Dilation by $3$ divides the mean radius $3$ by $3$, so it is $1$.
:::

::: answer chk:schr-virial
1. $\psi = r^{-1} u_{21} Y$ with $Y$ proportional to $x_3/r$, so $\langle 1/r \rangle = \int_0^\infty r^3 e^{-r/2} \, dr / 768 = 96/768 = \frac18$. Here $x \cdot \nabla V = 1/r$, so the right side of @eq:schr-virial is $\frac18$, and the left side is $2T = -2E = \frac18$.
2. $|x|^2$ is homogeneous of degree $2$, so $\beta = -2$ is not in $(0, \frac32)$, and $|x|^2$ is not in $L^2 + L^\infty$. Indeed all its eigenvalues are positive.
:::

::: answer chk:schr-stability
1. Write $-\Delta = \frac12 (-\Delta) + \frac12 (-\Delta)$. Then $\frac12 (-\Delta) - \frac{1}{|x|} = \frac12 \big( -\Delta - \frac{2}{|x|} \big) \ge -\frac12$ by @eq:schr-stability with $Z = 2$, and the same holds for $\frac12 (-\Delta) - \frac{1}{|x - y|}$ after a translation. So the operator is at least $-1$.
2. $\int_{|x| > 1} |x|^{-5\beta/2} \, dx = 4\pi \int_1^\infty r^{2 - 5\beta/2} \, dr$ is finite exactly for $\beta > \frac65$.
:::

::: answer chk:schr-computing
1. The function $u_{n\ell}$ lives at radii of the order $n^2$ (the mean radius in @exr:schr-mean-values is $n(2n + 1)$), and it decays like $e^{-r/(2n)}$ beyond. A fixed relative error at the wall needs $R$ of the order $n^2$.
2. $\varphi_0(1) = \pi^{-1/4} e^{-1/2} \approx 0.4556$, $\varphi_1(1) = \sqrt 2 \, \varphi_0(1) \approx 0.6443$ and $\varphi_2(1) = (\sqrt 2 \, \varphi_1(1) - \varphi_0(1))/\sqrt 2 = \varphi_0(1)/\sqrt 2 \approx 0.3221$, which is $\frac{2 - 1}{\sqrt 2 \, \pi^{1/4}} e^{-1/2}$.
:::

::: answer chk:schr-link-n9
1. $x_1 x_2 = r^2 Y$, and $\Delta(r^2 Y) = (2 + 4) Y + \Delta_S Y = 0$, so $-\Delta_S Y = 6 Y$.
2. $u_{32} = r^3 e^{-r/6}$ and $r^2$ times the Legendre polynomial in $x_3/r$ is $(3x_3^2 - |x|^2)/2$. So the eigenvector is $(3x_3^2 - |x|^2) e^{-|x|/6}$, up to a constant.
:::

::: solution exr:schr-commutator
Since $iP = \frac{d}{dx}$, $(Q \pm iP)/\sqrt 2 = (x \pm \frac{d}{dx})/\sqrt 2$. Then
$$ [a, a^*] = \tfrac12 [Q + iP, Q - iP] = \tfrac12 \big( -i[Q, P] + i[P, Q] \big) = \tfrac12 (1 + 1) = 1 , $$
and $2 a^* a = (Q - iP)(Q + iP) = Q^2 + P^2 + i[Q, P] = Q^2 + P^2 - 1$.
:::

::: solution exr:schr-phi-two
With $e = e^{-x^2/2}$, $(x - \frac{d}{dx})((2x^2 - 1) e) = (4x^3 - 6x) e$, so $\varphi_3 = \frac{(4x^3 - 6x) e}{\sqrt 3 \cdot \sqrt 2 \cdot \sqrt 2 \, \pi^{1/4}} = \frac{2x^3 - 3x}{\sqrt 3 \, \pi^{1/4}} e$. @eq:schr-hermite gives $(48\sqrt\pi)^{-1/2} (8x^3 - 12x) e$, the same. Next $(x + \frac{d}{dx})((2x^2 - 1) e) = 4x e$, so $a \varphi_2 = \frac{2x}{\pi^{1/4}} e = \sqrt 2 \, \varphi_1$. For $f = (2x^2 - 1) e$, $f'' = (2x^4 - 11x^2 + 5) e$ and $-f'' + x^2 f = (10x^2 - 5) e = 5f$. With $\int x^2 e^{-x^2} = \frac{\sqrt\pi}{2}$ and $\int x^4 e^{-x^2} = \frac{3\sqrt\pi}{4}$, $\lVert \varphi_2 \rVert^2 = \frac{1}{2\sqrt\pi} (3\sqrt\pi - 2\sqrt\pi + \sqrt\pi) = 1$ and $\langle \varphi_0, \varphi_2 \rangle \propto \int (2x^2 - 1) e^{-x^2} \, dx = 0$.
:::

::: solution exr:schr-planar-degeneracy
By @eq:schr-oscillator-multiplicity with $n = 2$ the multiplicity is $\binom{N + 1}{1} = N + 1$: $k_1 = 0, \ldots, N$ and $k_2 = N - k_1$. For $N = 2$ the eigenvectors are $\varphi_2(x_1) \varphi_0(x_2) = \frac{2x_1^2 - 1}{\sqrt{2\pi}} e^{-|x|^2/2}$, $\varphi_1(x_1) \varphi_1(x_2) = \frac{2 x_1 x_2}{\sqrt\pi} e^{-|x|^2/2}$ and $\varphi_0(x_1) \varphi_2(x_2) = \frac{2x_2^2 - 1}{\sqrt{2\pi}} e^{-|x|^2/2}$.
:::

::: solution exr:schr-helium-ion
By @eq:schr-product with $\ell = 0$ and $g = e^{-r}$, $\Delta e^{-r} = (1 - 2/r) e^{-r}$, so $-\Delta f - 2f/r = -f$. For the bound let $f \in C_c^\infty(\mathbb{R}^3)$ and $f = e^{-r} g$. Then $|\nabla f|^2 = e^{-2r} (|\nabla g|^2 - \frac{x}{r} \cdot \nabla |g|^2 + |g|^2)$. With $F = e^{-2r} x/r$, $\operatorname{div} F = e^{-2r} (2/r - 2)$, and the cutoff of @prop:schr-ground-state,
$$ \lVert \nabla f \rVert^2 = \int e^{-2r} |\nabla g|^2 \, dx + \int \Big( \frac2r - 2 \Big) |f|^2 \, dx + \lVert f \rVert^2 , $$
so $\langle f, (-\Delta - 2/|x|) f \rangle = \int e^{-2r} |\nabla g|^2 \, dx - \lVert f \rVert^2 \ge -\lVert f \rVert^2$. By the cutoff argument $e^{-r}$ is an eigenvector, so the bottom is $-1$. This is $-Z^2/4$ for $Z = 2$, with the ground state $e^{-Zr/2}$, as the scaling says.
:::

::: solution exr:schr-mehler-trace
$e^{-t \bar H}$ is diagonal in the basis $\varphi_n$ with the positive eigenvalues $e^{-(2n+1)t} \to 0$, so it is compact and positive, and its singular values are these eigenvalues. Their sum is $e^{-t} \sum_n e^{-2nt} = \frac{e^{-t}}{1 - e^{-2t}} = \frac{1}{2 \sinh t}$, so $e^{-t \bar H}$ is trace class with this trace. On the other side $K_t(x, x) = (2\pi \sinh 2t)^{-1/2} e^{-x^2 \tanh t}$ by @chk:schr-mehler, so
$$ \int K_t(x, x) \, dx = \frac{1}{\sqrt{2\pi \sinh 2t}} \sqrt{\frac{\pi}{\tanh t}} = \frac{1}{\sqrt{4 \sinh t \cosh t \cdot \sinh t/\cosh t}} = \frac{1}{2 \sinh t} . $$
:::

::: solution exr:schr-oscillator-n
*Basis.* The $\varphi_k$ are orthonormal by Fubini's theorem. For completeness use induction on $n$. Let $f \in L^2(\mathbb{R}^n)$ be orthogonal to all $\varphi_k$, and for $j \ge 0$ let $F_j(x') = \int f(x', x_n) \varphi_j(x_n) \, dx_n$ for $x' \in \mathbb{R}^{n-1}$. By Fubini's theorem and Parseval's identity in $x_n$ for almost every $x'$, $\sum_j \lVert F_j \rVert^2 = \lVert f \rVert^2$. Each $F_j$ is orthogonal to all $\varphi_{k'}$ on $\mathbb{R}^{n-1}$, so $F_j = 0$ by induction, and $f = 0$.

*Closure.* Let $\Lambda u = \sum_k (2|k| + n) \langle \varphi_k, u \rangle \varphi_k$ on $\{ u : \sum_k (2|k| + n)^2 |\langle \varphi_k, u \rangle|^2 < \infty \}$, a self-adjoint operator. For $f \in \mathcal{S}(\mathbb{R}^n)$, $\langle \varphi_k, H f \rangle = \langle H \varphi_k, f \rangle = (2|k| + n) \langle \varphi_k, f \rangle$, so $H \subset \Lambda$ and $\bar H \subset \Lambda$. The finite sums of the $\varphi_k$ lie in $\mathcal{S}(\mathbb{R}^n)$, and the partial sums of $u \in D(\Lambda)$ tend to $u$ in the graph norm of $\Lambda$. So $\Lambda \subset \bar H$, and $\bar H = \Lambda$. Its spectrum is the closed set $\{ 2N + n \}$.

*Count.* The $k$ with $|k| = N$ are the ways to put $N$ balls into $n$ boxes, which is $\binom{N + n - 1}{n - 1}$: choose the places of $n - 1$ walls among $N + n - 1$ places.
:::

::: solution exr:schr-heisenberg
$x = (a + a^*)/\sqrt 2$ and $\frac{d}{dx} = (a - a^*)/\sqrt 2$. So $x \varphi_n = (\sqrt n \, \varphi_{n-1} + \sqrt{n+1} \, \varphi_{n+1})/\sqrt 2$ and $\varphi_n' = (\sqrt n \, \varphi_{n-1} - \sqrt{n+1} \, \varphi_{n+1})/\sqrt 2$, both with the squared norm $\frac{n + (n + 1)}{2} = n + \frac12$. The product is $(n + \frac12)^2 \ge \frac14$, with equality only for $n = 0$. With the Fourier transform of @thm:uncp-heisenberg, $\hat{f'}(\xi) = 2\pi i \xi \hat f(\xi)$, so $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$, and @thm:uncp-heisenberg, $\lVert x f \rVert \lVert \xi \hat f \rVert \ge \frac{1}{4\pi} \lVert f \rVert^2$, becomes $\lVert x f \rVert \lVert f' \rVert \ge \frac12$ for unit $f$. Equality holds for Gaussians, and $\varphi_0$ is one.
:::

::: solution exr:schr-harmonic-dimension
$\Delta p = \sum_k \big( x_3^k \Delta' p_k + k(k - 1) x_3^{k-2} p_k \big)$ with $\Delta' = \partial_1^2 + \partial_2^2$. The coefficient of $x_3^k$ is $\Delta' p_k + (k + 2)(k + 1) p_{k+2}$, so $\Delta p = 0$ if and only if the recurrence holds. Given $p_0$ and $p_1$, it defines all $p_k$, homogeneous of degree $\ell - k$; for $k > \ell$ it gives $0$, since $\Delta'$ kills polynomials of degree at most $1$. So $p \mapsto (p_0, p_1)$ is a bijection of $h_\ell$ onto a space of dimension $(\ell + 1) + \ell = 2\ell + 1$ (for $\ell = 0$ there is no $p_1$, and the dimension is $1$).
:::

::: solution exr:schr-ground-state
Let $\Phi = r^{\ell + 1} e^{-\kappa r}$, so $u = \Phi v$. Then $u'^2 = \Phi^2 v'^2 + \Phi \Phi' (v^2)' + \Phi'^2 v^2$, and an integration by parts gives $\int u'^2 = \int \Phi^2 v'^2 - \int (\Phi''/\Phi) u^2$. Here
$$ \frac{\Phi''}{\Phi} = \Big( \frac{\ell + 1}{r} - \kappa \Big)^2 - \frac{\ell + 1}{r^2} = \frac{\ell(\ell + 1)}{r^2} - \frac{2\kappa(\ell + 1)}{r} + \kappa^2 , $$
and $2\kappa(\ell + 1) = 1$, which gives the identity. So the form is at least $-\kappa^2 \lVert u \rVert^2$. Take $v = \eta(r/R)(1 - \eta(r/\varepsilon))$ with $\eta = 1$ on $[0, 1]$ and $0$ on $[2, \infty)$. Then $\int \Phi^2 v'^2 \le C(\varepsilon^{2\ell + 1} + R^{2\ell + 1} e^{-2\kappa R}) \to 0$, so the bottom is $-\kappa^2$. For $f = \sum_{\ell, m} r^{-1} u_{\ell m} Y_{\ell m}$, a finite sum with $u_{\ell m} \in C_c^\infty(0, \infty)$, @prop:schr-radial-reduction gives $\langle f, H f \rangle = \sum \langle u_{\ell m}, \tau_\ell u_{\ell m} \rangle$. Since $\tau_\ell$ is real, the real and imaginary parts add, and the sum is at least $-\sum_{\ell, m} \frac{1}{4(\ell + 1)^2} \lVert u_{\ell m} \rVert^2 \ge -\frac14 \lVert f \rVert^2$.
:::

::: solution exr:schr-laguerre
1. With $\kappa = \frac{1}{2n}$ and $s = r/n$, the equation of Step 2 becomes $s v'' + (2\ell + 2 - s) v' + (n - \ell - 1) v = 0$, the Laguerre equation with $\alpha = 2\ell + 1$ and $k = n - \ell - 1$. Its polynomial solutions are determined by the constant term, as in Step 2, so $v_{n\ell}(r) = L_{n - \ell - 1}^{(2\ell + 1)}(r/n) / \binom{n + \ell}{n - \ell - 1}$.
2. From $\int_0^\infty r^m e^{-cr} \, dr = m!/c^{m+1}$:
$$ u_{20} = \tfrac14 r (1 - \tfrac r4) e^{-r/4} , \quad u_{21} = \tfrac{1}{16\sqrt 3} r^2 e^{-r/4} , $$
$$ u_{30} = \tfrac{1}{3\sqrt 6} r (1 - \tfrac r3 + \tfrac{r^2}{54}) e^{-r/6} , \quad u_{31} = \tfrac{1}{27\sqrt 3} r^2 (1 - \tfrac{r}{12}) e^{-r/6} , \quad u_{32} = \tfrac{1}{324\sqrt{15}} r^3 e^{-r/6} . $$
For the orthogonality, $(1 - \frac r4)(1 - \frac r3 + \frac{r^2}{54}) = 1 - \frac{7r}{12} + \frac{11 r^2}{108} - \frac{r^3}{216}$, and with $q = \frac{12}{5}$, $\int_0^\infty r^2 (\cdots) e^{-5r/12} \, dr = q^3 (2 - \frac72 q + \frac{22}{9} q^2 - \frac59 q^3) = q^3 (2 - 8.4 + 14.08 - 7.68) = 0$.
3. $u_{30}$ vanishes where $r^2 - 18r + 54 = 0$, at $r = 9 \pm 3\sqrt 3 \approx 3.80$ and $14.20$, and $u_{31}$ at $r = 12$. These are the zeros in panel (b) of @fig:schr-hydrogen.
:::

::: solution exr:schr-mean-values
1. Let $J_m = \int_0^\infty r^m e^{-r/n} \, dr = m! \, n^{m+1}$. Then $\langle r \rangle = J_{2n+1}/J_{2n} = n(2n + 1)$ and $\langle 1/r \rangle = J_{2n-1}/J_{2n} = 1/(2n^2)$. The virial theorem gives $\langle V \rangle = 2E = -1/(2n^2)$, the same.
2. $\langle r^2 \rangle = J_{2n+2}/J_{2n} = (2n + 1)(2n + 2) n^2$, so the variance is $n^2 (2n + 1)$ and the relative spread is $1/\sqrt{2n + 1} \to 0$. The state is concentrated near the radius $2n^2$, and with the largest $\ell$ it resembles a circular orbit, the orbit of Bohr's model with the radius $n^2$ times the Bohr radius $2$.
:::

::: solution exr:schr-oscillator-virial
1. $\Delta(x \cdot \nabla f) = 2\Delta f + x \cdot \nabla \Delta f$, so $[\Delta, x \cdot \nabla] = 2\Delta$ and $[-\Delta, A] = -2\Delta$. Also $|x|^2 x \cdot \nabla f - x \cdot \nabla (|x|^2 f) = -2|x|^2 f$.
2. By @prop:schr-oscillator-n the eigenspace of $2N + n$ is spanned by the $\varphi_k$ with $|k| = N$, which lie in $\mathcal{S}(\mathbb{R}^n)$. Since $H$ is symmetric on $\mathcal{S}$ and $A \psi \in \mathcal{S}$, $\langle \psi, H A \psi \rangle - \langle \psi, A H \psi \rangle = \lambda \langle \psi, A\psi \rangle - \lambda \langle \psi, A \psi \rangle = 0$. By part 1, $[H, A] = 2(-\Delta) - 2|x|^2$, so $\lVert \nabla \psi \rVert^2 = \lVert |x| \psi \rVert^2$.
3. By part 2 of @prop:ston-dilation, $\frac{d}{d\theta} U(\theta) \psi = A \psi$ at $\theta = 0$, and $A$ is skew on $\mathcal{S}$. So $\frac{d}{d\theta} \langle \psi_\theta, H \psi_\theta \rangle = 2 \lambda \operatorname{Re} \langle \psi, A \psi \rangle = 0$ at $\theta = 0$, while $E'(1) = 2T - 2\langle \psi, |x|^2 \psi \rangle$.
:::

::: solution exr:schr-planar-oscillator
1. Let $\mu = |m|$, $f = e^{im\theta} R(r)$ and $R = \Phi w$ with $\Phi = r^\mu e^{-r^2/2}$. Then $H f = e^{im\theta} (-R'' - R'/r + (\mu^2/r^2 + r^2) R)$, and with $\Phi'/\Phi = \mu/r - r$ a computation gives
$$ -R'' - \frac{R'}{r} + \Big( \frac{\mu^2}{r^2} + r^2 \Big) R = \Phi \Big( -w'' - \Big( \frac{2\mu + 1}{r} - 2r \Big) w' + (2\mu + 2) w \Big) . $$
With $w(r) = y(r^2)$ and $s = r^2$ the bracket is $-4(s y'' + (\mu + 1 - s) y') + (2\mu + 2) y = (4k + 2\mu + 2) y$ for $y = L_k^{(\mu)}$. Also $f = (x_1 \pm i x_2)^\mu L_k^{(\mu)}(|x|^2) e^{-|x|^2/2}$ lies in $\mathcal{S}(\mathbb{R}^2)$.
2. $2(2k + |m| + 1) = 2N + 2$ means $2k + |m| = N$, so $m \in \{ -N, -N + 2, \ldots, N \}$, $N + 1$ values, each with one $k$. Functions with different $m$ are orthogonal, so these are $N + 1$ orthogonal eigenvectors, as many as @exr:schr-planar-degeneracy counts, and they form a basis of the eigenspace.
3. $\partial_\theta = x_1 \partial_2 - x_2 \partial_1$ commutes with $\Delta$ and with $|x|^2$, by a direct computation or because rotations preserve both, and $-i\partial_\theta f = m f$.
:::

::: solution exr:schr-explicit-bound
1. With $V_2 = 0$ the bound is $-N^4/(64\pi^2 \alpha^3 (1 - \alpha))$. The function $\alpha^3 (1 - \alpha)$ is largest at $\alpha = \frac34$, with the value $\frac{27}{256}$, which gives $-\frac{256 N^4}{64 \cdot 27 \pi^2} = -\frac{4N^4}{27\pi^2}$.
2. $\lVert V_Z \rVert_2^4 = (4\pi Z^2)^2 = 16\pi^2 Z^4$, so part 1 gives $-\frac{64 Z^4}{27}$. And $-\Delta + V_Z \ge -\Delta - Z/|x| \ge -Z^2/4$.
3. $\frac{64 Z^4}{27} < \frac{Z^2}{4}$ exactly for $Z < \sqrt{27}/16 \approx 0.325$. For large $Z$ the ground state of $-\Delta + V_Z$ sits at the scale $1/Z$ inside the unit ball, where $V_Z$ is the Coulomb potential, so the bottom is close to $-Z^2/4$. A bound that depends only on $\lVert V \rVert_2$ must be of the order $\lVert V \rVert_2^4$ by scaling, and that is $Z^4$.
:::

::: solution exr:schr-schrodinger1926a
1. For a test function $\eta$ with compact support away from $0$, the derivative at $\varepsilon = 0$ of $\int (|\nabla(\psi + \varepsilon\eta)|^2 - |\psi + \varepsilon\eta|^2/r - E|\psi + \varepsilon\eta|^2)$ is $2 \operatorname{Re} \int (-\Delta \bar\psi - \bar\psi/r - E\bar\psi) \eta$. It vanishes for $\eta$ and $i\eta$, so $-\Delta \psi - \psi/r = E\psi$.
2. With $\frac{d}{dr} = 2\kappa \frac{d}{dz}$ and $r = z/(2\kappa)$ the equation becomes $2\kappa (z v'' + (2\ell + 2 - z) v') + (1 - 2\kappa(\ell + 1)) v = 0$; divide by $2\kappa$.
3. Under the integral, $z t^2 + (b - z) t - a = -(z t(1 - t) + a - bt)$, and $\frac{d}{dt} \big( e^{zt} t^a (1 - t)^{b-a} \big) = e^{zt} t^{a-1} (1 - t)^{b-a-1} (z t(1 - t) + a - bt)$. So $z w'' + (b - z) w' - a w = -[e^{zt} t^a (1 - t)^{b-a}]_0^1 = 0$, as $a > 0$ and $b - a > 0$. Also $w(0) = \int_0^1 t^{a-1} (1 - t)^{b-a-1} \, dt > 0$. With $t = 1 - \sigma/z$,
$$ w(z) = e^z z^{a-b} \int_0^z e^{-\sigma} \sigma^{b-a-1} (1 - \sigma/z)^{a-1} \, d\sigma . $$
On $[0, z/2]$ the last factor lies between two constants and tends to $1$, so by dominated convergence that part tends to $\Gamma(b - a)$. The part over $[z/2, z]$ is at most $e^{-z/2}$ times a power of $z$, and tends to $0$.
4. $a > 0$ means $\kappa > 1/(2\ell + 2)$. Then $r^{\ell+1} e^{-\kappa r} w(2\kappa r)$ is a solution that is $O(r^{\ell+1})$ at $0$, so it is $C u_0$ with $C \ne 0$ by Step 2, and it behaves like $\Gamma(b - a) (2\kappa)^{a-b} e^{\kappa r} r^{\ell + 1 + a - b}$, with $\ell + 1 + a - b = -1/(2\kappa)$. So $u_0 \notin L^2$. In physical units let $x = \rho y$ with $\rho = \hbar^2/(2me^2)$. Then $-\frac{\hbar^2}{2m} \Delta_x - \frac{e^2}{|x|} = \frac{e^2}{\rho} \big( -\Delta_y - \frac{1}{|y|} \big)$, and the dilation is unitary up to the factor, so the levels are $\frac{2me^4}{\hbar^2} \cdot \big( -\frac{1}{4n^2} \big) = -\frac{m e^4}{2\hbar^2 n^2}$.
:::

::: solution exr:schr-pauli1926
1. $L$ is constant, as the force is central. Then $\frac{d}{dt} (2 p \times L) = -\frac{2}{r^3} x \times (x \times p) = \frac{2p}{r} - \frac{2x (x \cdot p)}{r^3}$, and $\frac{d}{dt} \frac{x}{r} = \frac{2p}{r} - \frac{2x(x \cdot p)}{r^3}$ as $\dot x = 2p$. So $\dot A = 0$. Since $p \perp L$ and $(p \times L) \cdot x = L \cdot (x \times p) = |L|^2$, $|A|^2 = 4|p|^2 |L|^2 - 4|L|^2/r + 1 = 4H|L|^2 + 1$.
2. $M$ commutes with $H$, so it acts on the eigenspace, with $[L_j, M_k] = i\epsilon_{jkl} M_l$ and $[M_j, M_k] = -4iE \epsilon_{jkl} L_l/(-4E) = i \epsilon_{jkl} L_l$. Hence $[K_j, K_k] = \frac14 i \epsilon_{jkl} (L_l + M_l + M_l + L_l) = i \epsilon_{jkl} K_l$, the same for $N$, and $[K_j, N_k] = \frac14 i\epsilon_{jkl}(L_l - M_l + M_l - L_l) = 0$. Next $|K|^2 - |N|^2 = \frac12 (L \cdot M + M \cdot L) = 0$ and $|K|^2 + |N|^2 = \frac12 (|L|^2 + |M|^2)$. From $|A|^2 = 4E(|L|^2 + 1) + 1$, $|M|^2 = -|L|^2 - 1 - \frac{1}{4E}$. So $2|K|^2 = \frac12 (-1 - \frac{1}{4E})$, that is $4|K|^2 + 1 = -\frac{1}{4E}$.
3. On an irreducible piece $4j(j + 1) + 1 = (2j + 1)^2 = -1/(4E)$, so $E = -1/(4n^2)$ with $n = 2j + 1$, and by @thm:schr-hydrogen every positive integer $n$ occurs. Two commuting angular momenta with the same $j$ act irreducibly on a space of dimension $(2j + 1)^2 = n^2$. By the rule for adding angular momenta, $L = K + N$ splits it into the values $\ell = 0, 1, \ldots, 2j = n - 1$, each once, and $\sum_{\ell < n} (2\ell + 1) = n^2$.
:::

::: solution exr:schr-compute-radial
With $h = 0.01$ and $R = 200$ the values for $\ell \le 2$ and $n \le 4$ are in the table of @sec:schr-computing. The others are:

| $\ell$ | $n$ | computed | error |
| --- | --- | --- | --- |
| $1$ | $5$ | $-0.0099999938$ | $6 \cdot 10^{-9}$ |
| $2$ | $5$ | $-0.0099999951$ | $5 \cdot 10^{-9}$ |
| $2$ | $6$ | $-0.0069385999$ | $5.8 \cdot 10^{-6}$ |
| $3$ | $4$ | $-0.0156250002$ | $-2 \cdot 10^{-10}$ |
| $3$ | $5$ | $-0.0099999982$ | $2 \cdot 10^{-9}$ |
| $3$ | $6$ | $-0.0069413306$ | $3.1 \cdot 10^{-6}$ |
| $3$ | $7$ | $-0.0049424733$ | $1.6 \cdot 10^{-4}$ |

The value for $\ell = 0$, $n = 1$ is off by $1.6 \cdot 10^{-6}$, the error $h^2/64$ of the difference quotient. The values for $n = 6$ and $7$ are too high because of the wall: $r^n e^{-r/(2n)}$ is largest at $r = 2n^2$, and at $r = 200$ it is still about $1\%$ of its maximum for $n = 6$ and $10\%$ for $n = 7$. With $R = 300$ the error for $n = 7$ drops to $1.3 \cdot 10^{-7}$, and with $R = 400$ to $2 \cdot 10^{-10}$.
:::

::: solution exr:schr-lean-hermite
```lean
import Mathlib

open Polynomial

theorem hermite_three : hermite 3 = X ^ 3 - 3 * X := by
  rw [hermite_succ, hermite_succ, hermite_one]
  simp only [derivative_sub, derivative_mul, derivative_X, derivative_one]
  ring
```

`hermite_succ` unfolds `hermite 3` twice, down to `hermite 1 = X`, the `derivative` lemmas compute the derivatives on the way, and `ring` collects the terms. By hand, $He_1 = x$, $He_2 = x^2 - 1$ and $He_3 = x(x^2 - 1) - 2x = x^3 - 3x$. Then $2^{3/2} He_3(\sqrt 2 \, x) = 2^{3/2} (2\sqrt 2 \, x^3 - 3\sqrt 2 \, x) = 8x^3 - 12x = H_3(x)$.

The code was checked with Lean 4.36.0 and Mathlib.
:::
