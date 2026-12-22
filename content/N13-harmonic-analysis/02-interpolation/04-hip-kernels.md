---
title: Kernels
---

Many operators have the form $Tf(y) = \int_X K(y, x) f(x) \, d\mu(x)$ with a measurable kernel $K$. What do bounds on $K$ say about $T$? The two easy bounds are $L^1 \to L^\infty$, with the constant $\sup |K|$, and the bounds of $\int |K| \, d\mu$ and $\int |K| \, d\nu$. Interpolation gives the rest.

::: corollary cor:hip-young (Young's inequality) {lean="none: Mathlib has convolution but not Young's inequality for its norms"}
Let $1 \le p, q, r \le \infty$ with $1 + \frac1q = \frac1p + \frac1r$. If $f \in L^p(\mathbb{R}^n)$ and $g \in L^r(\mathbb{R}^n)$, then $f * g$ exists almost everywhere, and
$$ \lVert f * g \rVert_q \le \lVert f \rVert_p \lVert g \rVert_r . $$
:::

::: proof
Fix $g \in L^r$, and let $Tf = f * g$. By @prop:lsp-young-convolution, $T$ has norm at most $\lVert g \rVert_r$ from $L^1$ to $L^r$, and the integral converges absolutely almost everywhere. By Hölder's inequality $|f * g| \le \lVert f \rVert_{r'} \lVert g \rVert_r$ everywhere, so $T$ has norm at most $\lVert g \rVert_r$ from $L^{r'}$ to $L^\infty$. Hence $T$ is linear on $L^1 + L^{r'}$. The point with the parameter $\theta$ between the two is
$$ \frac1p = 1 - \theta + \frac{\theta}{r'} = 1 - \frac{\theta}{r} , \qquad \frac1q = \frac{1 - \theta}{r} = \frac1p + \frac1r - 1 . $$
For $0 \le \theta \le 1$ this gives each $p$ with $1 \le p \le r'$, and these are all exponents for which some $q$ exists. So @thm:hip-riesz-thorin proves the claim.
:::

::: remark rem:hip-even (A second proof for an even exponent)
Young's inequality gives the bound of Hausdorff and Young directly for $p' = 4$. For $f \in L^1 \cap L^2$ the convolution $f * f$ is in $L^1 \cap L^2$, and its transform is $\hat f^{\,2}$. By Plancherel's theorem $\lVert \hat f \rVert_4^2 = \lVert \hat f^{\,2} \rVert_2 = \lVert f * f \rVert_2 \le \lVert f \rVert_{4/3}^2$, because $1 + \frac12 = \frac34 + \frac34$. This was the way of W. H. Young, for the exponents $4, 6, 8, \dots$ [@young1912].
:::

## The Schur test

For a kernel whose rows and columns are bounded in $L^1$ we get all $L^p$ at once. A better test uses two positive weight functions, as @prop:bop-schur did on $L^2$.

::: proposition prop:hip-schur (Schur test on $L^p$) {lean="none: Mathlib has no Schur test for integral operators"}
Let $\mu$ and $\nu$ be $\sigma$-finite, let $K$ be measurable on $Y \times X$, and let $1 < p < \infty$. Suppose that there are measurable functions $u > 0$ on $X$ and $v > 0$ on $Y$, and constants $A, B$, with
$$ \int_X |K(y, x)| \, u(x)^{p'} d\mu(x) \le A^{p'} v(y)^{p'} , \qquad \int_Y |K(y, x)| \, v(y)^{p} \, d\nu(y) \le B^{p} \, u(x)^{p} $$
for almost every $y$ and almost every $x$. Then $\int_X K(y, x) f(x) \, d\mu(x)$ converges absolutely for almost every $y$ if $f \in L^p(\mu)$, and the operator $T$ with the kernel $K$ satisfies $\lVert Tf \rVert_p \le A B \lVert f \rVert_p$.
:::

This is the **Schur test**. The proof splits the integrand as $|K|^{1/p'} u \cdot |K|^{1/p} u^{-1} |f|$ and uses Hölder's inequality and Tonelli's theorem. @exr:hip-schur asks for it. With $u = v = 1$ the test says the following. If $\int |K(y, x)| \, d\mu(x) \le A_\infty$ for almost every $y$ and $\int |K(y, x)| \, d\nu(y) \le A_1$ for almost every $x$, then the norm on $L^p$ is at most $A_\infty^{1/p'} A_1^{1/p}$. @thm:hip-riesz-thorin gives the same constant from the bounds on $L^1$ and $L^\infty$. The weights help when the two integrals diverge, as for $\frac{1}{x + y}$.

::: proposition prop:hip-hilbert-kernel (The kernel $\frac{1}{x + y}$) {lean="none: Mathlib has neither this operator nor its norm"}
Let $1 < p < \infty$. The operator $Tf(y) = \int_0^\infty \frac{f(x)}{x + y} \, dx$ is bounded on $L^p(0, \infty)$, and its norm is exactly $\frac{\pi}{\sin(\pi/p)}$.
:::

::: proof
*The upper bound.* The kernel is homogeneous: for $0 < a < 1$ the substitution $x = y t$ and @eq:res-keyhole give
$$ \int_0^\infty \frac{x^{-a}}{x + y} \, dx = y^{-a} \int_0^\infty \frac{t^{-a}}{1 + t} \, dt = \frac{\pi}{\sin \pi a} \, y^{-a} . $$
We use $u(x) = v(x) = x^{-1/(p p')}$ in @prop:hip-schur. Then $u^{p'} = x^{-1/p}$ and $v^p = y^{-1/p'}$. The two conditions hold with $A^{p'} = \frac{\pi}{\sin(\pi/p)}$ and $B^p = \frac{\pi}{\sin(\pi/p')}$. These two numbers are equal, because $\frac{\pi}{p'} = \pi - \frac{\pi}{p}$. So $AB = \big( \frac{\pi}{\sin(\pi/p)} \big)^{1/p' + 1/p} = \frac{\pi}{\sin(\pi/p)}$.

*The lower bound.* Let $N > 1$, $f(x) = x^{-1/p} 1_{(1,N)}(x)$ and $h(y) = y^{-1/p'} 1_{(1,N)}(y)$. Then $\lVert f \rVert_p^p = \lVert h \rVert_{p'}^{p'} = \log N$, so $\lVert T \rVert \ge \frac{1}{\log N} \int (Tf) h \, dy$. Substitute $x = yt$ and then $y = N^s$. This gives
$$ \frac{1}{\log N} \int_1^N \! \int_{1/y}^{N/y} \frac{t^{-1/p}}{1 + t} \, dt \, \frac{dy}{y} = \int_0^1 \int_{N^{-s}}^{N^{1-s}} \frac{t^{-1/p}}{1 + t} \, dt \, ds . $$
For each $s \in (0, 1)$ the inner interval increases to $(0, \infty)$ as $N \to \infty$. By monotone convergence the right side tends to $\frac{\pi}{\sin(\pi/p)}$.
:::

The power $x^{-1/p}$ would give equality in the test, but it is not in $L^p$, so the norm is not attained by it; the cut functions come close. For $p = 2$ the constant is $\pi$, as for the Hilbert matrix in @thm:bop-hilbert-inequality. @exr:hip-hilbert-compute treats the matrix on $\ell^p$.

::: example ex:hip-hardy (Hardy's operator)
Let $Hf(y) = \frac1y \int_0^y f(x) \, dx$ on $(0, \infty)$, the mean of $f$ over $(0, y)$. Its kernel is $\frac1y 1_{\{x < y\}}$. The norm from $L^\infty$ to $L^\infty$ is $1$. On $L^1$ there is no bound, because $\int_x^\infty \frac{dy}{y} = \infty$. For $1 < p < \infty$ we put $f$ into the form $Hf(y) = \int_0^1 f(ty) \, dt$. The function $y \mapsto f(ty)$ has the norm $t^{-1/p} \lVert f \rVert_p$, so
$$ \lVert Hf \rVert_p \le \int_0^1 t^{-1/p} \, dt \, \lVert f \rVert_p = p' \, \lVert f \rVert_p . $$
This is Hardy's inequality. The first step is the triangle inequality for an integral of functions. @exr:hip-hardy proves the bound with the Schur test, and shows that $p'$ is the best constant. For $p = 2$ the constant is $2$.
:::

::: check chk:hip-kernels
1. For which $q$ does Young's inequality bound $f * g$ if $f \in L^{3/2}(\mathbb{R}^n)$ and $g \in L^{6/5}(\mathbb{R}^n)$?
2. A matrix with entries at least $0$ has row sums at most $2$ and column sums at most $8$. Bound its norm on $\ell^3$.
3. What is the norm of the operator with the kernel $\frac{1}{x + y}$ on $L^4(0, \infty)$?
:::
