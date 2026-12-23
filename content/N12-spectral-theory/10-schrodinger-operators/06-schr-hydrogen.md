---
title: The hydrogen atom
---

An electron of mass $m$ and charge $-e$ in the field of a fixed proton has the energy operator $-\frac{\hbar^2}{2m} \Delta - \frac{e^2}{|x|}$. We choose units with $\frac{\hbar^2}{2m} = 1$ and $e^2 = 1$, and study
$$ H = -\Delta - \frac{1}{|x|} \qquad \text{on } H^2(\mathbb{R}^3) . $$ {#eq:schr-hydrogen}
By @ex:krel-hydrogen and @thm:krel-kato, $H$ is self-adjoint and $C_c^\infty(\mathbb{R}^3)$ is a core. An eigenvector of a Schrödinger operator with an eigenvalue below its essential spectrum is a **bound state**. If the bottom of the spectrum is an eigenvalue, its eigenvectors are the **ground state** and the eigenvalue is the ground state energy.

Let $\chi \in C^\infty(\mathbb{R})$ be $0$ on $(-\infty, 1]$ and $1$ on $[2, \infty)$, and $\chi_\varepsilon(x) = \chi(|x|/\varepsilon)$ on $\mathbb{R}^3$. Then $|\nabla \chi_\varepsilon| \le C/\varepsilon$ and $|\Delta \chi_\varepsilon| \le C/\varepsilon^2$, both supported in the shell $\varepsilon \le |x| \le 2\varepsilon$ of volume $28\pi\varepsilon^3/3$.

::: proposition prop:schr-ground-state (Ground state of hydrogen)
The function $\psi_0(x) = e^{-|x|/2}$ lies in $H^2(\mathbb{R}^3)$ and $H \psi_0 = -\frac14 \psi_0$. For every $f \in H^2(\mathbb{R}^3)$, $\langle f, H f \rangle \ge -\frac14 \lVert f \rVert^2$. So $-\frac14$ is the bottom of the spectrum of $H$.
:::

::: proof
*The eigenvector.* We prove more, for @thm:schr-hydrogen. Let $f \in C^2(\mathbb{R}^3 \setminus \{0\})$, with $f$ and $\nabla f$ bounded on $0 < |x| < 1$, and such that $f$ and $g = -\Delta f - f/|x|$, computed on $\mathbb{R}^3 \setminus \{0\}$, lie in $L^2(\mathbb{R}^3)$. We show $f \in H^2(\mathbb{R}^3)$ and $H f = g$. Let $\varphi \in C_c^\infty(\mathbb{R}^3)$. The function $\chi_\varepsilon f$ is $C^2$ on $\mathbb{R}^3$, so two integrations by parts give
$$ \int \chi_\varepsilon f \, \Delta \bar\varphi \, dx = \int \big( \chi_\varepsilon \Delta f + 2 \nabla \chi_\varepsilon \cdot \nabla f + f \Delta \chi_\varepsilon \big) \bar\varphi \, dx . $$
The last two terms are $O(\varepsilon^{-1} \varepsilon^3)$ and $O(\varepsilon^{-2} \varepsilon^3)$. Since $\Delta f = -g - f/|x|$ and $1/|x|$ is integrable near $0$, dominated convergence (@thm:mct-dominated) gives, as $\varepsilon \to 0$, $\langle H \varphi, f \rangle = \langle \varphi, g \rangle$. Since $C_c^\infty(\mathbb{R}^3)$ is a core, the adjoint of $H$ restricted to it is $H^* = H$, so $f \in H^2(\mathbb{R}^3)$ and $H f = g$. For $\psi_0$, @chk:schr-radial gives $g = -\frac14 \psi_0$, and $|\nabla \psi_0| = \frac12 \psi_0$.

*The bound.* Both sides of the inequality are continuous in the graph norm of $H$, so it suffices to take $f \in C_c^\infty(\mathbb{R}^3)$. Write $f = \psi_0 g$ with $g = e^{|x|/2} f$, which is Lipschitz with compact support. From $\nabla \psi_0 = -\frac12 \psi_0 \, x/|x|$,
$$ |\nabla f|^2 = e^{-r} \Big( |\nabla g|^2 - \frac{x}{2r} \cdot \nabla |g|^2 + \frac{|g|^2}{4} \Big) . $$
Let $F = e^{-r} x/r$, with $\operatorname{div} F = e^{-r} (2/r - 1)$ for $x \ne 0$. Integrating $\chi_\varepsilon F \cdot \nabla |g|^2$ by parts, with an error $O(\varepsilon^2)$ from $\nabla \chi_\varepsilon$, gives $-\frac12 \int F \cdot \nabla |g|^2 \, dx = \frac12 \int e^{-r} (2/r - 1) |g|^2 \, dx$. So
$$ \langle f, H f \rangle = \int |\nabla f|^2 \, dx - \int \frac{|f|^2}{r} \, dx = \int e^{-r} |\nabla g|^2 \, dx - \frac14 \lVert f \rVert^2 \ge -\frac14 \lVert f \rVert^2 . $$
:::

Let $Y_{\ell m}$ be orthonormal bases of the $\mathcal{H}_\ell$, as in @prop:schr-radial-reduction.

::: theorem thm:schr-hydrogen (Spectrum of hydrogen)
The operator $H = -\Delta - 1/|x|$ on $H^2(\mathbb{R}^3)$ has the essential spectrum $[0, \infty)$, and
$$ \sigma(H) = \Big\{ -\frac{1}{4n^2} : n = 1, 2, 3, \ldots \Big\} \cup [0, \infty) . $$ {#eq:schr-hydrogen-spectrum}
Each $-1/(4n^2)$ is an eigenvalue of multiplicity $n^2$, with the eigenvectors $\psi_{n\ell m} = r^{-1} u_{n\ell}(r) Y_{\ell m}(\omega)$ for $0 \le \ell \le n - 1$ and $-\ell \le m \le \ell$. Here $u_{n\ell}(r) = r^{\ell + 1} e^{-r/(2n)} v_{n\ell}(r)$, and $v_{n\ell} = \sum_k c_k r^k$ is the polynomial of degree $n - \ell - 1$ with $c_0 = 1$ and
$$ c_{k+1} = \frac{2\kappa (k + \ell + 1) - 1}{(k + 1)(k + 2\ell + 2)} \, c_k , \qquad \kappa = \frac{1}{2n} . $$ {#eq:schr-series}
:::

The set @eq:schr-hydrogen-spectrum is the **spectrum of the hydrogen atom**.

::: proof
*Plan.* The radial coefficients @eq:schr-radial-coefficient of an eigenvector solve $\tau_\ell u = \lambda u$ and vanish at $0$. We solve this by a power series, which must end for an $L^2$ solution; it ends exactly when $\lambda = -1/(4n^2)$.

*Step 0.* By @ex:essp-hydrogen, which applies @thm:essp-schrodinger, $\sigma_{ess}(H) = [0, \infty)$, and $\sigma(H) \cap (-\infty, 0)$ consists of eigenvalues of finite multiplicity.

*Step 1.* Let $H\psi = \lambda \psi$ with $\psi \ne 0$ and $\lambda = -\kappa^2 < 0$. By @lem:krel-sobolev-infinity, $\psi$ is bounded and continuous. For $Y \in \mathcal{H}_\ell$ let $u(r) = r \int_{S^2} \overline{Y(\omega)} \psi(r\omega) \, d\sigma(\omega)$. Then $u$ is continuous, $|u(r)| \le C r$, and $u \in L^2(0, \infty)$ by @prop:schr-radial-reduction. For real $w \in C_c^\infty(0, \infty)$, $\varphi = r^{-1} w(r) Y(\omega)$ lies in $C_c^\infty(\mathbb{R}^3)$, and $H\varphi = r^{-1} (\tau_\ell w) Y$ by @eq:schr-radial with $v(r) = -1/r$. Polar coordinates turn $\langle H\varphi, \psi \rangle = \lambda \langle \varphi, \psi \rangle$ into
$$ \int_0^\infty (\tau_\ell w) \, u \, dr = \lambda \int_0^\infty w u \, dr . $$
So $u'' = q u$ as distributions on $(0, \infty)$, with $q(r) = \ell(\ell + 1)/r^2 - 1/r + \kappa^2$. The function $F(r) = \int_1^r (r - s) q(s) u(s) \, ds$ is $C^2$ with $F'' = q u$, so $(u - F)'' = 0$, and $u - F$ is affine (mollify). So $u$ is a $C^2$ solution of $u'' = q u$.

*Step 2.* Put $u = r^{\ell + 1} e^{-\kappa r} v$. Then $u'' = q u$ becomes
$$ r v'' + 2(\ell + 1 - \kappa r) v' + \big( 1 - 2\kappa(\ell + 1) \big) v = 0 . $$
A power series $v = \sum c_k r^k$ solves it if and only if the coefficients satisfy @eq:schr-series. As $c_{k+1}/c_k \to 0$, with $c_0 = 1$ the series converges for all $r$ and gives a solution $u_0 = r^{\ell + 1} e^{-\kappa r} v_0$ with $u_0(r)/r^{\ell + 1} \to 1$ as $r \to 0$. The Wronskian $W = u_0 u' - u_0' u$ is constant. On an interval $(0, r_1]$ where $u_0 > 0$, $(u/u_0)' = W/u_0^2$, so
$$ u(r) = u_0(r) \Big( \frac{u(r_1)}{u_0(r_1)} - W \int_r^{r_1} \frac{ds}{u_0(s)^2} \Big) . $$
As $r \to 0$ the integral is about $r^{-2\ell - 1}/(2\ell + 1)$, and the term with $W$ is about $-W r^{-\ell}/(2\ell + 1)$. That is not $O(r)$ unless $W = 0$. So $u = C u_0$ on $(0, r_1]$, and on $(0, \infty)$ by the uniqueness in @thm:cmap-picard-lindelof.

*Step 3.* Suppose that the series does not end, so that no $c_k$ is $0$. For $k \ge K$, with $K$ large, the factor in @eq:schr-series is at least $\frac{3\kappa/2}{k + 1}$, so the $c_k$ with $k \ge K$ have one sign and $|c_k| \ge c' (3\kappa/2)^k / k!$ with $c' > 0$. Then $|v_0(r)| \ge c' e^{3\kappa r/2} - p(r)$ for a polynomial $p$, and $|u_0(r)| \ge e^{\kappa r/2}$ for large $r$. So $u_0 \notin L^2$ and $C = 0$. The series ends when $c_{k+1} = 0 \ne c_k$ for some $k$, that is $2\kappa(k + \ell + 1) = 1$, or $\lambda = -1/(4n^2)$ with $n = k + \ell + 1 \ge \ell + 1$. Then $v_0 = v_{n\ell}$ and $u_0 = u_{n\ell}$.

*Step 4.* If $\lambda \ne -1/(4n^2)$ for all $n$, all the coefficients of $\psi$ vanish, so $\psi = 0$. If $\lambda = -1/(4n^2)$, the coefficient of $\psi$ along $Y_{\ell m}$ is $0$ for $\ell \ge n$ and a multiple $C_{\ell m} u_{n\ell}$ for $\ell < n$. So $\psi \mapsto (C_{\ell m})$ is injective into $\mathbb{C}^N$, $N = \sum_{\ell < n} (2\ell + 1) = n^2$. Conversely, write $Y_{\ell m} = p|_{S^2}$ with $p \in h_\ell$. Then $\psi_{n\ell m} = e^{-r/(2n)} v_{n\ell}(r) p(x)$ is smooth away from $0$, bounded near $0$ with its gradient, decays exponentially with its derivatives, and solves $-\Delta f - f/|x| = \lambda f$ away from $0$ by @eq:schr-radial. By the proof of @prop:schr-ground-state, $H \psi_{n\ell m} = \lambda \psi_{n\ell m}$. The $n^2$ functions $\psi_{n\ell m}$ are orthogonal by @prop:schr-radial-reduction, so the multiplicity is $n^2$.
:::

The energy $-1/(4n^2)$ does not depend on $\ell < n$. Rotation invariance explains the factor $2\ell + 1$, but not this; @exr:schr-pauli1926 finds the larger symmetry behind it. The eigenvalues accumulate at $0$ with infinite total multiplicity, as @thm:mmax-coulomb-infinite predicts. There are no eigenvalues in $[0, \infty)$ (@cor:schr-no-positive).

::: example ex:schr-hydrogen-states (The first states of hydrogen)
For $n = 1$ the only $\ell$ is $0$, and $v_{10} = 1$. Since $\int_0^\infty r^2 e^{-r} \, dr = 2$, the normalized radial function is $u_{10} = r e^{-r/2}/\sqrt 2$, and with $Y_{00} = (4\pi)^{-1/2}$ the ground state is $\psi_{100} = (8\pi)^{-1/2} e^{-r/2}$. The probability density of $r$ is $\frac12 r^2 e^{-r}$, largest at $r = 2$, the Bohr radius in these units. The mean radius is
$$ \langle r \rangle = \frac12 \int_0^\infty r^3 e^{-r} \, dr = 3 , \qquad \Big\langle \frac1r \Big\rangle = \frac12 \int_0^\infty r e^{-r} \, dr = \frac12 . $$
For $n = 2$ and $\ell = 1$, @eq:schr-series gives $v_{21} = 1$ and $u_{21} = r^2 e^{-r/4}$, with $\int_0^\infty r^4 e^{-r/2} \, dr = 768$. With $p = x_3$ the eigenvector is $x_3 e^{-|x|/4}$. For $n = 2$ and $\ell = 0$, $c_1 = -\frac14$ and $v_{20} = 1 - r/4$, with a node at $r = 4$ (@fig:schr-hydrogen).
:::

::: figure fig:schr-hydrogen {fig=n12-schr-hydrogen width=0.95}
The normalized radial functions $u_{n\ell}$ of hydrogen against $r$. (a) $n = 1, \ell = 0$ and $n = 2, \ell = 0, 1$. (b) $n = 3$, $\ell = 0, 1, 2$. Each $u_{n\ell}$ has $n - \ell - 1$ zeros in $(0, \infty)$, and the functions spread out like $n^2$.
:::

For a nucleus of charge $Z > 0$, let $e^\theta = Z$ in @prop:ston-dilation. Since $U(\theta)$ scales $-\Delta$ by $Z^{-2}$ and $|x|^{-1}$ by $Z^{-1}$,
$$ -\Delta - \frac{Z}{|x|} = Z^2 \, U(\theta) H U(\theta)^{-1} . $$
Its eigenvalues are $-Z^2/(4n^2)$, of multiplicity $n^2$, with the eigenvectors $\psi_{n\ell m}(Zx)$; the ground state is $e^{-Z|x|/2}$.

::: check chk:schr-hydrogen
1. Why has $H$ no eigenvector $r^{-1} u(r) Y(\omega)$ with $Y \in \mathcal{H}_2$ and the eigenvalue $-\frac1{16}$?
2. What is the ground state energy of $-\Delta - 3/|x|$, and what is the mean radius of its ground state?
:::
