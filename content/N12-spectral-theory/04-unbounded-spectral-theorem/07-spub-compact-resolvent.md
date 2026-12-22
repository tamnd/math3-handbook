---
title: Compact resolvent
---

The oscillator of @prop:spub-oscillator behaves like a matrix: an orthonormal basis of eigenvectors, and eigenvalues that tend to infinity. This section characterizes the self-adjoint operators of this kind by their resolvent, which is how one usually proves that a differential operator on a bounded interval or domain has a basis of eigenfunctions.

::: definition def:spub-compact-resolvent (Compact resolvent)
A self-adjoint operator $A$ has **compact resolvent** if $R(z) = (z - A)^{-1}$ is compact for some $z \in \rho(A)$.
:::

Then $R(w)$ is compact for every $w \in \rho(A)$. Indeed $R(z) - R(w) = (w - z) R(z) R(w)$, since $(z - A)^{-1} \big( (w - A) - (z - A) \big) (w - A)^{-1}$ is the left side. So $R(w) = R(z) \big( I - (w - z) R(w) \big)$ is the product of a compact and a bounded operator.

::: theorem thm:spub-compact-resolvent (Compact resolvent and eigenvectors)
Let $A$ be self-adjoint in an infinite-dimensional Hilbert space $\mathcal{H}$. The following are equivalent.

1. $A$ has compact resolvent.
2. $\mathcal{H}$ has a complete orthonormal sequence $(e_n)$ with $A e_n = \lambda_n e_n$, where each eigenvalue has finite multiplicity and $|\lambda_n| \to \infty$.

Then $\sigma(A) = \{ \lambda_n : n \ge 1 \}$, every point of the spectrum is an eigenvalue, and $f(A) u = \sum_n f(\lambda_n) \langle e_n, u \rangle e_n$ for every Borel $f$, with $D(f(A)) = \{ u : \sum_n |f(\lambda_n)|^2 |\langle e_n, u \rangle|^2 < \infty \}$.
:::

::: proof
*1 implies 2.* Let $k(\lambda) = (1 + \lambda^2)^{-1}$ and $K = k(A) = R(i) R(-i)$, by part 3 of @prop:spub-integral and the formula $R(z) = \int (z - \lambda)^{-1} \, dE$ in the proof of @prop:spub-commuting-resolvents. $K$ is compact and self-adjoint, and it is injective: $\lVert K x \rVert^2 = \int k^2 \, d\mu_x$ vanishes only if $\mu_x = 0$. By @thm:cst-spectral, $\mathcal{H}$ is the orthogonal sum of the eigenspaces $\ker(K - \kappa)$, $\kappa \ne 0$, each finite-dimensional, and the eigenvalues $\kappa$ tend to $0$. For $\kappa \in (0, 1]$ let $\beta = (\kappa^{-1} - 1)^{1/2}$. The argument of part 2 of @prop:spub-spectrum-support, applied to $K - \kappa = \int (k - \kappa) \, dE$, shows that $\ker(K - \kappa)$ is the range of $E(k^{-1}(\kappa)) = E(\{ \beta, -\beta \})$, which is $\ker(A - \beta) \oplus \ker(A + \beta)$ by part 2 of @prop:spub-spectrum-support. Choose orthonormal bases of these finite-dimensional eigenspaces of $A$. Together they form a complete orthonormal sequence of eigenvectors of $A$. Each eigenvalue $\pm \beta$ has finite multiplicity, and since $\kappa \to 0$ and each $\kappa$ occurs for finitely many $n$, $|\lambda_n| \to \infty$.

*2 implies 1.* Let $U u = (\langle e_n, u \rangle)_n$, a unitary map onto $\ell^2$, and $M$ the multiplication by $\lambda_n$ on its maximal domain. For $u \in D(A)$, $\langle e_n, A u \rangle = \langle A e_n, u \rangle = \lambda_n \langle e_n, u \rangle$, so $A \subset U^{-1} M U$. Both are self-adjoint, so they are equal: $(U^{-1} M U)^* = U^{-1} M U \subset A^* = A$. By @ex:spub-diagonal and @eq:spub-unitary-invariance, $f(A) u = \sum_n f(\lambda_n) \langle e_n, u \rangle e_n$, as claimed. In particular $R(i) u = \sum_n (i - \lambda_n)^{-1} \langle e_n, u \rangle e_n$. For $\varepsilon > 0$ only finitely many $n$ have $|i - \lambda_n|^{-1} \ge \varepsilon$, so the partial sums are operators of finite rank that converge to $R(i)$ in norm, and $R(i)$ is compact.

The statement about the spectrum follows from @prop:spub-spectrum-support, since the support of $\sum_n \delta_{\lambda_n}$ is the closed set $\{ \lambda_n \}$.
:::

The oscillator has compact resolvent by the theorem, and $-\Delta$ on $\mathbb{R}^n$ does not: its spectrum $[0, \infty)$ has no eigenvalues at all.

::: example ex:spub-dirichlet-interval (The Dirichlet operator on an interval)
Let $A_D$ be the operator of @ex:sadj-dirichlet on $L^2(0, 1)$. The formula there gives $A_D^{-1} f = \int_0^1 G(x, t) f(t) \, dt$ with the Green function
$$ G(x, t) = \min(x, t) \big( 1 - \max(x, t) \big) . $$
$G$ is continuous, so $A_D^{-1}$ is a Hilbert-Schmidt operator (@thm:cst-hilbert-schmidt-kernel), compact by @prop:cst-hs-compact, and $A_D$ has compact resolvent with $z = 0$. An eigenvector solves $-u'' = \lambda u$ with $u(0) = u(1) = 0$, so it is a multiple of $\sin k\pi x$ with $\lambda = (k\pi)^2$. By @thm:spub-compact-resolvent the functions $\sqrt 2 \sin k\pi x$, $k \ge 1$, form a complete orthonormal sequence, a second proof of the completeness of the sine series.
:::

::: example ex:spub-periodic (The periodic operator)
Let $P_0 = -i \frac{d}{dx}$ with $u(1) = u(0)$, the operator $A_\theta$ of @ex:sadj-momentum-theta with $\theta = 0$. Solving $i u' + z u = f$ with $u(1) = u(0)$ by variation of constants gives, for $z \notin 2\pi \mathbb{Z}$,
$$ R(z) f(x) = -i \int_0^1 e^{iz(x - t)} \Big( \frac{e^{iz}}{1 - e^{iz}} + \chi_{\{ t < x \}} \Big) f(t) \, dt , $$
an integral operator with a bounded kernel, hence compact. The eigenvectors solve $-i u' = \lambda u$ with $u(1) = u(0)$, so they are $e^{2\pi i k x}$ with $\lambda = 2\pi k$, $k \in \mathbb{Z}$, and they form a complete orthonormal system. Then $A_{\mathrm{per}} = P_0^2 = \int \lambda^2 \, dE_{P_0}$ is the periodic operator $-u''$, with $u$ and $u'$ periodic. It has the eigenvalues $4\pi^2 k^2$, of multiplicity $2$ for $k \ge 1$ with eigenvectors $e^{\pm 2\pi i k x}$, and it has compact resolvent by the theorem.
:::

The same argument applies to every regular Sturm-Liouville operator on a compact interval with separated or periodic boundary conditions: its resolvent is an integral operator with a continuous kernel, so it has compact resolvent and an orthonormal basis of eigenfunctions. The link of @sec:sadj-link-n4 describes the boundary conditions that give self-adjoint operators and the treatment of these operators by their Green functions. There the expansion in eigenfunctions is proved from the Green function itself; here it is a consequence of @thm:spub-compact-resolvent.

::: example ex:spub-heat-interval (The heat operator on an interval)
On $L^2(0, \pi)$ the change of scale $x \mapsto x/\pi$ turns @ex:spub-dirichlet-interval into the Dirichlet operator $A$ with eigenvalues $k^2$ and eigenvectors $\sqrt{2/\pi} \sin kx$. By @thm:spub-compact-resolvent, for $t > 0$,
$$ e^{-tA} u(x) = \int_0^\pi p_t(x, y) u(y) \, dy , \qquad p_t(x, y) = \frac{2}{\pi} \sum_{k \ge 1} e^{-k^2 t} \sin kx \sin ky . $$
The series converges uniformly, since $\sum e^{-k^2 t} < \infty$, so the sum may be taken out of the integral. For $u = 1$, $\langle \sin kx, 1 \rangle = (1 - (-1)^k)/k$, and
$$ e^{-tA} 1 = \frac{4}{\pi} \sum_{k \text{ odd}} \frac{e^{-k^2 t}}{k} \sin kx . $$
At $t = 0$ this is the Fourier sine series of the constant $1$, which converges in $L^2$ but not uniformly. For $t > 0$ the terms decay like $e^{-k^2 t}$, and for large $t$ the first term $\frac{4}{\pi} e^{-t} \sin x$ dominates. In general $\lVert e^{-tA} \rVert = e^{-t}$, the value at the lowest eigenvalue.
:::

::: pitfall
Discrete eigenvalues are not enough. The operator $A \oplus A \oplus \cdots$ on $\ell^2(\mathcal{H})$, for $A$ with compact resolvent, has the same eigenvalues as $A$, each of infinite multiplicity, and its resolvent is not compact. And $|\lambda_n| \to \infty$ is needed: on $\ell^2$, the multiplication by $\lambda_n = 1/n$ is bounded, injective and has distinct eigenvalues of multiplicity $1$, but its resolvent at $z = i$ is not compact, since $(i - 1/n)^{-1} \to -i \ne 0$.
:::

::: check chk:spub-compact-resolvent
1. Show that a bounded self-adjoint operator on an infinite-dimensional space never has compact resolvent.
2. For the periodic operator, find $e^{-t A_{\mathrm{per}}} u$ and its limit as $t \to \infty$.
:::
