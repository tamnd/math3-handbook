---
title: Examples
---

Most self-adjoint operators in practice are multiplication operators in disguise. Let $U : \mathcal{H} \to \mathcal{K}$ be unitary and $A$ densely defined in $\mathcal{H}$, and let $B = U A U^{-1}$ on $D(B) = U D(A)$. Then
$$ B^* = U A^* U^{-1} , $$ {#eq:sadj-unitary-adjoint}
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
because $\langle y, B x \rangle = \langle U^{-1} y, A U^{-1} x \rangle$, and as $x$ runs over $D(B)$, $U^{-1} x$ runs over $D(A)$. So $B$ is symmetric, self-adjoint or essentially self-adjoint when $A$ is, and $\sigma(B) = \sigma(A)$.

## Multiplication operators

By @ex:sadj-multiplication-adjoint, $M_g$ is self-adjoint on its maximal domain when $g$ is real, and by @thm:ubd-multiplication-spectrum its spectrum is the essential range of $g$, a closed subset of $\mathbb{R}$. A diagonal operator is the case of the counting measure on $\mathbb{Z}$. This settles the spectrum of the momentum with a phase.

::: example ex:sadj-momentum-diagonal (The spectrum of $A_\theta$)
Let $e_k(x) = e^{i(\theta + 2\pi k) x}$ and $\lambda_k = \theta + 2\pi k$ for $k \in \mathbb{Z}$, and let $U f = (\langle e_k, f \rangle)_{k \in \mathbb{Z}}$, a unitary map from $L^2(0, 1)$ onto $\ell^2(\mathbb{Z})$ by @sec:sadj-opening. Let $M$ be multiplication by $\lambda_k$ on $\ell^2(\mathbb{Z})$. For $u \in D(A_\theta)$, since $A_\theta$ is symmetric, $\langle e_k, A_\theta u \rangle = \langle A_\theta e_k, u \rangle = \lambda_k \langle e_k, u \rangle$. So $U u \in D(M)$ and $U A_\theta u = M U u$, that is, $A_\theta \subset U^{-1} M U$. Both operators are self-adjoint (@ex:sadj-momentum-theta and @eq:sadj-unitary-adjoint), so they are equal by @prop:sadj-maximal. Hence $\sigma(A_\theta) = \{ \theta + 2\pi k : k \in \mathbb{Z} \}$, and $\lVert R(z) \rVert$ is the reciprocal of the distance from $z$ to this set.
:::

## Momentum and the Laplacian on the whole space

Let $\mathcal{F}$ be the Fourier transform on $L^2(\mathbb{R}^n)$, which is unitary by Plancherel's theorem (@thm:plch-plancherel). By @def:tdis-sobolev, $\mathcal{F}$ maps $H^m(\mathbb{R}^n)$ onto the $\varphi \in L^2$ with $(1 + |\xi|^2)^{m/2} \varphi \in L^2$. By @prop:tdis-sobolev-integer the derivatives $\partial^\beta u$ of order $|\beta| \le m$ of $u \in H^m(\mathbb{R}^n)$ lie in $L^2$, and by @prop:fpde-laplacian-multiplier their transforms are $(2\pi i \xi)^\beta \hat u$.

For $n = 1$ let $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$. Then $\widehat{P u} = 2\pi \xi \, \hat u$, and $\mathcal{F}$ maps $H^1(\mathbb{R})$ onto the domain of $M_{2\pi\xi}$, since $(1 + |\xi|^2)^{1/2} \varphi \in L^2$ if and only if $\varphi$ and $\xi \varphi$ are in $L^2$. So $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, and by @eq:sadj-unitary-adjoint $P$ is self-adjoint with $\sigma(P) = \mathbb{R}$. On the whole line the momentum needs no boundary condition.

::: proposition prop:sadj-laplacian (The Laplacian)
1. $-\Delta$ on $H^2(\mathbb{R}^n)$ is self-adjoint, and $\sigma(-\Delta) = [0, \infty)$.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
2. $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$ is essentially self-adjoint, and its closure is the operator of part 1.
:::

::: proof
By the facts above, $\widehat{-\Delta u} = 4\pi^2 |\xi|^2 \hat u$ for $u \in H^2(\mathbb{R}^n)$, and $\mathcal{F}$ maps $H^2(\mathbb{R}^n)$ onto the $\varphi \in L^2$ with $(1 + |\xi|^2) \varphi \in L^2$, which is the domain of $M_{4\pi^2 |\xi|^2}$. So $-\Delta = \mathcal{F}^{-1} M_{4\pi^2 |\xi|^2} \mathcal{F}$ is self-adjoint by @ex:sadj-multiplication-adjoint and @eq:sadj-unitary-adjoint, and its spectrum is the essential range $[0, \infty)$ of $4\pi^2 |\xi|^2$ (@thm:ubd-multiplication-spectrum).

By @prop:ubd-laplacian-core, $C_c^\infty(\mathbb{R}^n)$ is a core for the operator of part 1, so the closure of $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$ is that operator, which is self-adjoint. The restriction is symmetric, as a restriction of a self-adjoint operator.
:::

## A real point of the resolvent set

The basic criterion uses $\pm i$, but any real point where the range is everything will do.

::: proposition prop:sadj-real-point (A real point)
Let $A$ be symmetric, and suppose that $\operatorname{ran}(A - \lambda) = \mathcal{H}$ for some real $\lambda$. Then $A$ is self-adjoint.
:::

::: proof
Let $y \in D(A^*)$. Choose $x \in D(A)$ with $(A - \lambda) x = (A^* - \lambda) y$. Since $A \subset A^*$, $(A^* - \lambda)(y - x) = 0$. By @prop:sadj-sum-product and @prop:sadj-kernel-range, $\ker(A^* - \lambda) = \operatorname{ran}(A - \lambda)^\perp = 0$, so $y = x \in D(A)$.
:::

::: example ex:sadj-dirichlet (The Dirichlet condition)
Let $A_D = -\frac{d^2}{dx^2}$ on the $u \in H^2(0, 1)$ with $u(0) = u(1) = 0$. Two integrations by parts show that $A_D$ is symmetric, since the boundary terms $\big[ \bar v u' - \bar v' u \big]_0^1$ vanish. For $f \in L^2(0, 1)$ let $u(x) = (1 - x) \int_0^x t f(t) \, dt + x \int_x^1 (1 - t) f(t) \, dt$. Then $u(0) = u(1) = 0$, $u'(x) = - \int_0^x t f + \int_x^1 (1 - t) f$ lies in $H^1(0, 1)$, and $u'' = -x f - (1 - x) f = -f$. So $\operatorname{ran} A_D = L^2(0, 1)$, and $A_D$ is self-adjoint by @prop:sadj-real-point with $\lambda = 0$. Its eigenvalues are $(k\pi)^2$, $k \ge 1$, with the eigenfunctions $\sin k\pi x$.
:::

## The oscillator

The operator $T = -\frac{d^2}{dx^2} + x^2$ on $C_c^\infty(\mathbb{R})$ is symmetric. It is not a Fourier multiplier, but it has a complete orthonormal system of eigenfunctions, and that is enough. In N8 the operator $-\frac{d^2}{dy^2} + 4\pi^2 y^2$ has the eigenfunctions $h_n$ with the eigenvalues $2\pi(2n + 1)$ (@prop:uncp-oscillator). Put $g_n(x) = (2\pi)^{-1/4} e_n(x / \sqrt{2\pi})$, where $e_n$ are the normalized Hermite functions of @thm:plch-hermite-basis. With $y = x / \sqrt{2\pi}$, $\frac{d^2}{dx^2} = \frac{1}{2\pi} \frac{d^2}{dy^2}$ and $x^2 = 2\pi y^2$, so
$$ -g_n'' + x^2 g_n = \frac{1}{2\pi} \Big( - \frac{d^2}{dy^2} + 4\pi^2 y^2 \Big) (2\pi)^{-1/4} e_n = (2n + 1) \, g_n . $$ {#eq:sadj-oscillator-eigen}
The scaling $f \mapsto (2\pi)^{-1/4} f(x / \sqrt{2\pi})$ is unitary on $L^2(\mathbb{R})$, so the $g_n$ form a complete orthonormal system.

::: example ex:sadj-oscillator (The oscillator)
The functions $g_n$ are in $\mathcal{S}(\mathbb{R})$ but not in $C_c^\infty(\mathbb{R})$, so first we show that they lie in $D(\bar T)$. Let $\chi \in C_c^\infty(\mathbb{R})$ with $\chi = 1$ on $[-1, 1]$, and $\chi_R(x) = \chi(x / R)$. Then $\chi_R g_n \in C_c^\infty(\mathbb{R})$, $\chi_R g_n \to g_n$ in $L^2$, and $T(\chi_R g_n) = \chi_R \, T g_n - \frac{2}{R} \chi'(x / R) \, g_n' - \frac{1}{R^2} \chi''(x / R) \, g_n \to T g_n$ in $L^2$ as $R \to \infty$, by dominated convergence. So $g_n \in D(\bar T)$ and $\bar T g_n = (2n + 1) g_n$.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Now let $v \in D(T^*)$ with $T^* v = \pm i v$. Since $\bar T \subset T^*$ and $T^* = (\bar T)^*$, $\pm i \langle g_n, v \rangle = \langle g_n, T^* v \rangle = \langle \bar T g_n, v \rangle = (2n + 1) \langle g_n, v \rangle$, so $\langle g_n, v \rangle = 0$ for every $n$, and $v = 0$ by completeness. By @cor:sadj-essential-criterion, $T$ is essentially self-adjoint, and as in @ex:sadj-momentum-diagonal its closure is the diagonal operator with the eigenvalues $2n + 1$.
:::

The proof fails for $A_0$ on $(0, 1)$: the eigenfunctions of $A_\theta$ do not vanish at the ends, so they are not in $D(\bar A_0)$.

::: check chk:sadj-examples
1. What are the eigenvalues and the spectrum of $M_g$ on $L^2(0, 1)$ for $g(x) = \lfloor 1/x \rfloor$?
2. Use @eq:sadj-unitary-adjoint to show that $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$ is self-adjoint with spectrum $\mathbb{R}$ and no eigenvalues.
3. In @ex:sadj-dirichlet, compute $u$ for $f = 1$ and check that $-u'' = 1$.
:::
