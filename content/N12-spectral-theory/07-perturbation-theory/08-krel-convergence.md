---
title: Convergence in the resolvent sense
---

Unbounded operators do not converge in norm, but their resolvents can. Here $A_n$ and $A$ are self-adjoint, with resolvents $R_n(z)$ and $R(z)$.

::: definition def:krel-norm-resolvent (Norm resolvent convergence)
$A_n \to A$ in the norm resolvent sense if $\lVert R_n(z) - R(z) \rVert \to 0$ for every $z \in \mathbb{C} \setminus \mathbb{R}$. This is **norm resolvent convergence**.
:::

::: definition def:krel-strong-resolvent (Strong resolvent convergence)
$A_n \to A$ in the strong resolvent sense if $R_n(z) x \to R(z) x$ for every $x \in \mathcal{H}$ and every $z \in \mathbb{C} \setminus \mathbb{R}$. This is **strong resolvent convergence**.
:::

Norm resolvent convergence implies strong resolvent convergence. For the norm sense, $z = i$ is enough: if $\lVert R_n(i) - R(i) \rVert \to 0$, then $W_n(z) \to W(z)$ in norm in @eq:krel-resolvent-at-i, so $W_n(z)^{-1} \to W(z)^{-1}$ and $R_n(z) \to R(z)$. So @thm:krel-stability is a theorem about norm resolvent convergence.

For self-adjoint $A$, $\lVert R(z) x \rVert^2 = \int |z - t|^{-2} \, d\mu_x(t)$ (@prop:spub-integral) gives $\lVert R(z) \rVert \le 1 / \operatorname{dist}(z, \sigma(A))$.

::: theorem thm:krel-spectral-continuity (The spectrum in the limit)
1. If $A_n \to A$ in the strong resolvent sense and $\lambda \in \sigma(A)$, then there are $\lambda_n \in \sigma(A_n)$ with $\lambda_n \to \lambda$.
2. If $A_n \to A$ in the norm resolvent sense and $\lambda \in \mathbb{R} \setminus \sigma(A)$, then there is a $\delta > 0$ with $(\lambda - \delta, \lambda + \delta) \cap \sigma(A_n) = \emptyset$ for all large $n$. So every limit of a sequence $\lambda_{n_k} \in \sigma(A_{n_k})$ lies in $\sigma(A)$.
:::

::: proof
*Part 1.* If not, there are a $\delta > 0$ and a subsequence, still written $A_n$, with $\operatorname{dist}(\lambda, \sigma(A_n)) \ge \delta$. Let $0 < \eta < \delta / \sqrt2$ and $z = \lambda + i\eta$. Then $\lVert R_n(z) \rVert \le (\delta^2 + \eta^2)^{-1/2} < \delta^{-1}$. Since $\lambda$ is in the support of the projection-valued measure $E$ of $A$ (@prop:spub-spectrum-support), there is a unit vector $x$ with $E((\lambda - \eta, \lambda + \eta)) x = x$. Its measure $\mu_x$ lives on $(\lambda - \eta, \lambda + \eta)$, where $|z - t|^2 \le 2\eta^2$, so
$$ \lVert R(z) x \rVert^2 = \int |z - t|^{-2} \, d\mu_x(t) \ge \frac{1}{2\eta^2} > \frac{1}{\delta^2} . $$
But $\lVert R(z) x \rVert = \lim_n \lVert R_n(z) x \rVert \le \delta^{-1}$, a contradiction.

*Part 2.* Let $2\delta = \operatorname{dist}(\lambda, \sigma(A))$ and $I = [\lambda - \delta, \lambda + \delta]$. For $t \in I$, $W(t)$ of @eq:krel-resolvent-at-i is invertible and continuous in $t$, so $\lVert W(t)^{-1} \rVert \le M$ on $I$. Since $\lVert W_n(t) - W(t) \rVert \le |t - i| \, \lVert R_n(i) - R(i) \rVert \to 0$ uniformly on $I$, $W_n(t)$ is invertible for all $t \in I$ once $n$ is large, and $I \subset \rho(A_n)$ by @eq:krel-resolvent-at-i. If $\lambda_{n_k} \to \lambda \notin \sigma(A)$, this is false for large $k$.
:::

So in the limit the spectrum cannot suddenly grow, and in the norm sense it cannot suddenly shrink. In the strong sense it can, as the example below shows.

Strong convergence is easy to check. Let $D$ be a core of $A$ such that each $\varphi \in D$ is in $D(A_n)$ for all large $n$, and $A_n \varphi \to A \varphi$. For $z \notin \mathbb{R}$ and $y = (A - z) \varphi$,
$$ R_n(z) y - R(z) y = R_n(z) \big( (A - z) \varphi - (A_n - z) \varphi \big) = R_n(z) (A - A_n) \varphi \to 0 , $$ {#eq:krel-core-test}
since $\lVert R_n(z) \rVert \le 1 / |\operatorname{Im} z|$ (@prop:sadj-resolvent-bound). Since $D$ is a core and $\operatorname{ran}(A - z) = \mathcal{H}$, these $y$ are dense, and the same bound gives $R_n(z) x \to R(z) x$ for every $x$.

::: example ex:krel-boxes (Boxes that grow)
Let $A = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$, with $\sigma(A) = [0, \infty)$. For $L > 0$ let $H_L$ be the Dirichlet Laplacian of $(-L, L)$ (@def:qfrm-dirichlet-laplacian) on $L^2(-L, L)$, and $-1$ times the identity on $L^2(\mathbb{R} \setminus (-L, L))$. By @ex:qfrm-box with $a = 2L$, translated by $L$,
$$ \sigma(H_L) = \{ -1 \} \cup \Big\{ \Big( \frac{k \pi}{2L} \Big)^2 : k \ge 1 \Big\} . $$
For $\varphi \in C_c^\infty(\mathbb{R})$ with support in $(-L, L)$, $H_L \varphi = -\varphi'' = A \varphi$. $C_c^\infty(\mathbb{R})$ is a core of $A$ (@prop:ubd-laplacian-core), so @eq:krel-core-test gives $H_L \to A$ in the strong resolvent sense as $L \to \infty$. As part 1 of @thm:krel-spectral-continuity requires, the eigenvalues fill $[0, \infty)$ (@fig:krel-convergence): their gaps near $\lambda$ are about $\pi \sqrt\lambda / L$. But $-1 \in \sigma(H_L)$ for every $L$ and $-1 \notin \sigma(A)$, so by part 2 the convergence is not in norm.
:::

::: figure fig:krel-convergence {fig=n12-krel-convergence width=0.95}
(a) The spectra of $H_L$ in @ex:krel-boxes in $[-1.5, 10]$ for $L = 1, 2, 4, 8$. The eigenvalues fill $[0, \infty)$, and the point $-1$ stays. (b) The error $\lVert R_L(i) \varphi - R(i) \varphi \rVert$ for $\varphi = e^{-x^2}$ against $L$, on a log scale, computed with finite differences of step $0.01$. It decays like $e^{-cL}$, since $R(i)\varphi$ decays exponentially.
:::

::: proposition prop:krel-strong-functions (Functions under strong convergence)
If $A_n \to A$ in the strong resolvent sense, then $f(A_n) x \to f(A) x$ for every bounded continuous $f \colon \mathbb{R} \to \mathbb{C}$ and every $x \in \mathcal{H}$.
:::

@exr:krel-strong-functions proves it. With $f(t) = e^{-ist}$ it gives $e^{-isA_n} x \to e^{-isA} x$: the unitary groups of @thm:ston-stone converge strongly too.

::: check chk:krel-convergence
1. Let $A_n = n I$. Show that $R_n(i) \to 0$ in norm, and that $0$ is not the resolvent of a self-adjoint operator.
2. In @ex:krel-boxes, take $\varphi \in C_c^\infty(\mathbb{R})$ with support in $(-1, 1)$. For which $L$ is $(H_L - A) \varphi = 0$?
:::
