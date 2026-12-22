---
title: Functional calculus and the multiplication form
---

::: definition def:spub-functional-calculus (Functional calculus)
Let $A$ be self-adjoint with projection-valued measure $E$. For a Borel function $f \colon \mathbb{R} \to \mathbb{C}$,
$$ f(A) = \int f \, dE , \qquad D(f(A)) = \Big\{ x : \int |f|^2 \, d\mu_x < \infty \Big\} . $$
The map $f \mapsto f(A)$ is the **functional calculus of a self-adjoint operator**.
:::

By @prop:spub-integral, $f(A)$ is closed and normal, $f(A)^* = \overline f(A)$, and $f(A)$ is self-adjoint when $f$ is real. For bounded $f$ the operator $f(A)$ is bounded, and the rules of @thm:spbd-borel-calculus hold with the same proofs: $f \mapsto f(A)$ is a multiplicative $*$-map on the bounded Borel functions, and bounded pointwise limits give strong limits. For $f(\lambda) = \lambda$ we get $A$ itself by @thm:spub-spectral. By part 4 of @prop:spub-integral and induction, $A^k = \int \lambda^k \, dE$ with the domain $D(A^k) = \{ x : \int \lambda^{2k} \, d\mu_x < \infty \}$, and so $p(A) = \int p \, dE$ for each polynomial $p$, with the natural domain $D(A^{\deg p})$. Also $f(A) = g(A)$ when $f = g$ almost everywhere for $E$, that is, off a set $N$ with $E(N) = 0$.

The calculus is invariant under unitary maps. If $U \colon \mathcal{H} \to \mathcal{K}$ is unitary, then $\Omega \mapsto U E(\Omega) U^{-1}$ is a projection-valued measure whose integral against $\lambda$ is $U A U^{-1}$, so by uniqueness it is the measure of $U A U^{-1}$, and
$$ f(U A U^{-1}) = U f(A) U^{-1} . $$ {#eq:spub-unitary-invariance}

::: example ex:spub-multiplication-pvm (Functions of a multiplication operator)
Let $(X, \mu)$ be a $\sigma$-finite measure space and $g$ a real measurable function on $X$. Then $M_g$ is self-adjoint (@ex:sadj-multiplication-adjoint), and
$$ E_{M_g}(\Omega) = M_{\chi_\Omega \circ g} , \qquad f(M_g) = M_{f \circ g} $$
for every Borel $f$, on the maximal domain. Indeed $G(\Omega) = M_{\chi_\Omega \circ g}$ is a projection-valued measure, by dominated convergence in $L^2(X, \mu)$, and $\int f \, dG = M_{f \circ g}$ for simple $f$, hence for bounded $f$ by uniform limits. The spectral measure of $u$ is $\mu^G_u(\Omega) = \int_{g^{-1}(\Omega)} |u|^2 \, d\mu$, so $\int |f|^2 \, d\mu^G_u = \int |f \circ g|^2 |u|^2 \, d\mu$, and the domain of $\int f \, dG$ is the maximal domain of $M_{f \circ g}$. On it the truncations $(f_n \circ g) u$ tend to $(f \circ g) u$ in $L^2$ by dominated convergence. With $f(\lambda) = \lambda$ this gives $\int \lambda \, dG = M_g$, so $G = E_{M_g}$ by uniqueness.
:::

With @eq:spub-unitary-invariance this is the calculus of @sec:spub-opening: by @eq:spub-laplacian-line, $f(-\frac{d^2}{dx^2}) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F}$ for every Borel $f$. The same holds for the momentum.

::: example ex:spub-momentum (Spectral projections of the momentum)
Let $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$. By Section 2.4, $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, so
$$ E_P(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(2\pi\xi)} \mathcal{F} , \qquad f(P) = \mathcal{F}^{-1} M_{f(2\pi\xi)} \mathcal{F} . $$
The projection $\chi_{(-\infty, 0)}(P)$ keeps the negative frequencies: its range is the set of $u \in L^2(\mathbb{R})$ with $\hat u = 0$ on $(0, \infty)$. For example $v(x) = (1 + i x)^{-1}$ has $\hat v(\xi) = 2\pi e^{2\pi\xi}$ for $\xi < 0$ and $\hat v(\xi) = 0$ for $\xi > 0$, since the inverse transform of this function is $\int_{-\infty}^0 2\pi e^{2\pi \xi (1 + i x)} \, d\xi = (1 + i x)^{-1}$. So $\chi_{(-\infty, 0)}(P) v = v$, and $\chi_{(-\infty, 0)}(P) \overline v = 0$. The operator $|P|$ is the multiplier $2\pi |\xi|$, and $\operatorname{sgn}(P)$ is the multiplier $\operatorname{sgn} \xi$, a unitary operator since $E_P(\{0\}) = 0$. They give the polar decomposition $P = \operatorname{sgn}(P) \, |P|$, and $P^2 = |P|^2 = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$.
:::

Every self-adjoint operator on a separable space is a multiplication operator in this way. The proof reduces it to Chapter 3 with the bounded function
$$ h(t) = \frac{t}{\sqrt{1 + t^2}} , $$
which maps $\mathbb{R}$ one to one onto $(-1, 1)$, with inverse $s / \sqrt{1 - s^2}$. Let $\tilde h \colon \mathbb{R} \to \mathbb{R}$ be this inverse on $(-1, 1)$ and $0$ elsewhere, so that $\tilde h \circ h$ is the identity.

::: theorem thm:spub-multiplication-form (Multiplication form)
Let $\mathcal{H}$ be separable and $A$ self-adjoint in $\mathcal{H}$. There are a finite measure space $(X, \mu)$, a real measurable function $g$ on $X$ and a unitary $W \colon L^2(X, \mu) \to \mathcal{H}$ such that
$$ W^{-1} A W = M_g $$
on the maximal domain $\{ u : g u \in L^2(X, \mu) \}$. Then $W^{-1} f(A) W = M_{f \circ g}$ for every Borel $f$.
:::

::: proof
$B = h(A)$ is bounded and self-adjoint, since $h$ is real with $|h| < 1$. By @thm:spbd-multiplication-form there are a finite measure space $(X, \mu)$, a bounded real measurable $k$ and a unitary $W$ with $W^{-1} B W = M_k$.

The image $h_* E_A$ of @lem:spub-image is a projection-valued measure with support in $[-1, 1]$, and $\int s \, d(h_* E_A)(s) = \int h \, dE_A = B$. By the uniqueness in @thm:spbd-spectral, $h_* E_A = E_B$. Since $\tilde h \circ h$ is the identity, @lem:spub-image gives $E_A = \tilde h_* E_B$ and
$$ A = \int \lambda \, dE_A(\lambda) = \int \tilde h \, dE_B = \tilde h(B) . $$
By @ex:spub-multiplication-pvm and @eq:spub-unitary-invariance, $W^{-1} \tilde h(B) W = M_{\tilde h \circ k}$. So $g = \tilde h \circ k$ works. The last statement follows from @ex:spub-multiplication-pvm.
:::

Under the multiplication form, the spectral projection $E(\Omega)$ becomes the multiplication by the indicator of $g^{-1}(\Omega)$, and the spectral measure of $W u$ is the image of $|u|^2 \mu$ under $g$. @fig:spub-multiplication shows the case of $-\frac{d^2}{dx^2}$, with $X = \mathbb{R}$, $\mu$ the Lebesgue measure, $W = \mathcal{F}^{-1}$ and $g(\xi) = 4\pi^2 \xi^2$. Here $\mu$ is not finite, which @ex:spub-multiplication-pvm allows. The proof of the theorem produces a finite measure, at the price of a less explicit $X$.

::: figure fig:spub-multiplication {fig=n12-spub-multiplication width=0.95}
The two sides of $-\frac{d^2}{dx^2} = \mathcal{F}^{-1} M_{4\pi^2 \xi^2} \mathcal{F}$ for $u(x) = e^{-\pi x^2}$. (a) $u$ and $-u'' = (2\pi - 4\pi^2 x^2) e^{-\pi x^2}$ in position space. (b) $\hat u(\xi) = e^{-\pi \xi^2}$ and $4\pi^2 \xi^2 e^{-\pi \xi^2}$: the operator only multiplies.
:::

::: proposition prop:spub-spectrum-support (Spectrum and support)
Let $A$ be self-adjoint with projection-valued measure $E$.

1. $\sigma(A)$ is the support of $E$. If $W^{-1} A W = M_g$ as in @thm:spub-multiplication-form, it is the essential range of $g$.
2. $\lambda$ is an eigenvalue of $A$ if and only if $E(\{\lambda\}) \ne 0$, and $E(\{\lambda\})$ is the orthogonal projection onto $\ker(A - \lambda)$.
:::

::: proof
*Part 2.* By part 3 of @prop:spub-integral, $A - \lambda = \int (t - \lambda) \, dE(t)$, so for $x \in D(A)$, $\lVert (A - \lambda) x \rVert^2 = \int (t - \lambda)^2 \, d\mu_x(t)$ by @eq:spub-unbounded-norm. This vanishes if and only if $\mu_x$ is carried by $\{ \lambda \}$, that is, $\mu_x(\mathbb{R} \setminus \{\lambda\}) = \lVert x - E(\{\lambda\}) x \rVert^2 = 0$. And every $x$ with $E(\{\lambda\}) x = x$ lies in $D(A)$, since then $\int t^2 \, d\mu_x = \lambda^2 \lVert x \rVert^2$.

*Part 1, for separable $\mathcal{H}$.* Take $W$ and $g$ from @thm:spub-multiplication-form. By @ex:spub-multiplication-pvm, $W^{-1} E((\lambda - \varepsilon, \lambda + \varepsilon)) W$ is the multiplication by the indicator of $\{ |g - \lambda| < \varepsilon \}$, which is $0$ exactly when this set is $\mu$-null. So $\lambda$ lies outside the support of $E$ if and only if it lies outside the essential range of $g$ (@def:ubd-essential-range). By @thm:ubd-multiplication-spectrum and @eq:spub-unitary-invariance, the essential range of $g$ is $\sigma(M_g) = \sigma(A)$.
:::

@exr:spub-spectrum-support proves part 1 for any $\mathcal{H}$, with $(\lambda - t)^{-1}$ as in the remark after @prop:spbd-support. The spectral types of @def:spbd-spectral-types carry over word for word: $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$ are defined by the spectral measures, the proof of @thm:spbd-spectral-subspaces does not use boundedness, and the three spectra are those of the parts of $A$.

::: check chk:spub-multiplication
1. For $P = -i \frac{d}{dx}$, describe $E_P([0, 2\pi])$ and $e^{i s P}$ as Fourier multipliers, and find $(e^{i s P} u)(x)$ for $u \in L^2(\mathbb{R})$.
2. Let $A$ be self-adjoint with $\sigma(A) = \{ 0 \}$. Show that $A = 0$.
:::
