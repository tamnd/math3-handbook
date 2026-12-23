---
title: Uses
---

This section applies the theory to multiplication operators and to the algebra $L^1(\mathbb{R})$. The last part links Wiener's lemma with the prime number theorem of N5.

## Multiplication operators

Let $K$ be a compact Hausdorff space, and let $g \in C(K)$. On the Banach space $C(K)$, the operator $T_g f = g f$ has the spectrum $g(K)$. If $z \notin g(K)$, then $1/(z - g)$ is continuous, and $T_{1/(z - g)}$ is the inverse of $z - T_g$. If $z = g(s)$, then each $(z - T_g) f$ vanishes at $s$, so the constant $1$ is not in the range of $z - T_g$.

On $L^2[0, 1]$ the same holds, and the functional calculus explains it. Let $M$ be the multiplication by $x$ on $L^2[0, 1]$ (@def:bop-multiplication). It is self-adjoint, and $\sigma(M) = [0, 1]$ by @prop:sptr-multiplication.

::: corollary cor:gelf-multiplication (Multiplication by a continuous function)
Let $g \in C[0, 1]$, and let $M_g f = g f$ on $L^2[0, 1]$. Then $M_g = g(M)$, and $\sigma(M_g) = g([0, 1])$.
:::

::: proof
The map $h \mapsto M_h$ from $C[0, 1]$ to $B(L^2[0, 1])$ is linear and multiplicative, with $M_1 = I$ and $M_u = M$ for $u(x) = x$. Since $\langle M_h f, k \rangle = \int_0^1 \overline{h f} \, k \, dx = \langle f, M_{\overline{h}} k \rangle$, it satisfies $M_h^* = M_{\overline{h}}$. By @prop:bop-mult-norm, $\lVert M_h \rVert$ is the essential supremum of $|h|$. For a continuous $h$ this is $\max |h|$, since $|h| > \max |h| - \varepsilon$ on an interval of positive length. By the uniqueness in @thm:gelf-functional-calculus, $M_h = h(M)$ for each $h \in C[0, 1]$. Then @prop:gelf-spectral-mapping gives $\sigma(M_g) = g(\sigma(M)) = g([0, 1])$.
:::

::: lean cor:gelf-multiplication
:::

This is part 1 of @exr:sptr-multiplication-continuous, now as a consequence of the general theory. The functional calculus of $M$ is multiplication: $\sqrt{M} = M_{\sqrt{x}}$, and $e^{i t M} = M_{e^{i t x}}$ is unitary for real $t$, since $|e^{i t x}| = 1$.

## The algebra of the line

The Banach space $L^1(\mathbb{R})$ is an algebra under the product
$$ (f * g)(x) = \int_{\mathbb{R}} f(x - y) \, g(y) \, dy . $$
Fubini's theorem shows that the integral converges for almost all $x$, that $f * g = g * f$, and that $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. So $L^1(\mathbb{R})$ is a commutative Banach algebra in the sense of @def:gelf-banach-algebra, except that it has no unit. It plays the role of $\ell^1(\mathbb{Z})$, with $\mathbb{R}$ in place of $\mathbb{Z}$.

For each $\xi \in \mathbb{R}$, the Fourier transform at $\xi$,
$$ \varphi_\xi(f) = \int_{\mathbb{R}} f(x) \, e^{-i \xi x} \, dx , $$
is a nonzero linear map with $|\varphi_\xi(f)| \le \lVert f \rVert_1$. Fubini's theorem and $e^{-i \xi x} = e^{-i \xi (x - y)} e^{-i \xi y}$ give $\varphi_\xi(f * g) = \varphi_\xi(f) \, \varphi_\xi(g)$. One can show that each nonzero multiplicative linear map on $L^1(\mathbb{R})$ is some $\varphi_\xi$. So the characters form a copy of $\mathbb{R}$, which is locally compact and not compact; this reflects the lack of a unit. The Gelfand transform is the Fourier transform.

The same holds for the circle. On $L^1(\mathbb{T})$, with the product $(f * g)(t) = \frac{1}{2 \pi} \int_0^{2 \pi} f(t - s) g(s) \, ds$, the characters are the Fourier coefficients $f \mapsto c_n(f)$ with $n \in \mathbb{Z}$. So the characters of the group $\mathbb{Z}$ form $\mathbb{T}$, those of $\mathbb{T}$ form $\mathbb{Z}$, and those of $\mathbb{R}$ form $\mathbb{R}$. This is the start of the Pontryagin duality of N8, for all locally compact abelian groups.

## Link: Wiener's Tauberian theorem {#sec:gelf-tauberian link=N5}

This part uses N5, and the rest of the book does not depend on it.

A Tauberian theorem passes from the limit of an average of a function to the limit of other averages. Wiener's version for $L^1(\mathbb{R})$ reads as follows [@wiener1932]. Let $k \in L^1(\mathbb{R})$ with $\varphi_\xi(k) \ne 0$ for each $\xi \in \mathbb{R}$.

1. The translates $x \mapsto k(x - y)$ with $y \in \mathbb{R}$ span a dense subspace of $L^1(\mathbb{R})$.
2. Let $h$ be bounded and measurable on $\mathbb{R}$, and suppose that $(k * h)(x) \to c \, \varphi_0(k)$ as $x \to \infty$. Then $(g * h)(x) \to c \, \varphi_0(g)$ for each $g \in L^1(\mathbb{R})$.

A closed subspace of $L^1(\mathbb{R})$ that contains all the translates of its elements is a closed ideal, and conversely. So part 1 says that $k$ lies in no proper closed ideal. The hypothesis says that no character vanishes at $k$, as in @thm:gelf-wiener. Since $L^1(\mathbb{R})$ has no unit, the proof also needs a local form of Wiener's lemma, and we do not give it here.

Part 2 follows from part 1. Let $E$ be the set of the $g \in L^1(\mathbb{R})$ with $(g * h)(x) \to c \, \varphi_0(g)$. It is a subspace, and it contains all the translates of its elements. It is closed, since $|(g * h)(x)| \le \lVert g \rVert_1 \lVert h \rVert_\infty$ and $|\varphi_0(g)| \le \lVert g \rVert_1$. It contains $k$, so $E = L^1(\mathbb{R})$ by part 1.

Wiener used this theorem to prove @thm:gz-prime-number. Let $\psi(x) = \sum_{p^m \le x} \ln p$, the sum over the prime powers. The prime number theorem follows from $\psi(x) / x \to 1$. For $\operatorname{Re} s > 1$ the Euler product and a summation by parts give
$$ - \frac{\zeta'(s)}{\zeta(s)} = \sum_{p, m} \frac{\ln p}{p^{m s}} = s \int_1^\infty \psi(x) \, x^{-s - 1} \, dx . $$
Wiener applied part 2 to $h(u) = e^{-u} \psi(e^u)$, with a kernel $k$ built from $\zeta$. The condition $\varphi_\xi(k) \ne 0$ then becomes the statement that $\zeta(1 + i t) \ne 0$ for real $t \ne 0$, which is @thm:gz-no-zeros-line. @fig:gelf-tauberian compares $|\zeta|$ on the line $\operatorname{Re} s = 1$ with $|\zeta|$ on the critical line.

::: figure fig:gelf-tauberian {fig=n7-gelf-tauberian width=0.95}
The modulus $|\zeta(1 + i t)|$ for $2 \le t \le 30$, and $|\zeta(\frac12 + i t)|$ in grey on the same range, computed by Euler-Maclaurin summation.
:::

On the line $\operatorname{Re} s = 1$ the modulus stays above $0.3$ in this range, while on the critical line it reaches $0$ at $t \approx 14.1347$, $21.0220$ and $25.0109$. The condition of @thm:gelf-wiener, that a function has no zero on a line, is the condition Wiener needed for the primes.

::: check chk:gelf-applications
1. Find the spectrum of $T_g$ on $C[0, 1]$ for $g(s) = s (1 - s)$.
2. Let $g(x) = e^{i \pi x}$ on $[0, 1]$. Show that $M_g$ is unitary, and find $\sigma(M_g)$.
3. Let $f$ be the indicator function of $[0, 1]$. Find $f * f$, and check that $\varphi_\xi(f * f) = \varphi_\xi(f)^2$ for $\xi \ne 0$.
:::
