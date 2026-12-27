---
title: Exercises
---

::: exercise exr:gelf-inverse-l1 {level=1}
1. Show that $e_0 - \frac12 e_1$ is invertible in $\ell^1(\mathbb{N})$, and find its inverse.
2. Show that $e_1 - \frac12 e_0$ is invertible in $\ell^1(\mathbb{Z})$ and not in $\ell^1(\mathbb{N})$. Find its inverse in $\ell^1(\mathbb{Z})$.
:::

::: exercise exr:gelf-c2 {level=1}
1. Give $\mathbb{C}^2$ the product $(a_1, a_2)(b_1, b_2) = (a_1 b_1, a_2 b_2)$ and the norm $\max(|a_1|, |a_2|)$. Find all its characters, and find the spectrum of $(a_1, a_2)$.
2. Show that the algebra of the complex $2 \times 2$ matrices has no nonzero multiplicative linear functional.
:::

::: exercise exr:gelf-c-star-ck {level=1}
1. Show that $C(K)$ with $f^* = \overline{f}$ satisfies @eq:gelf-c-star.
2. On $\ell^1(\mathbb{Z})$ put $(x^*)_n = \overline{x_{-n}}$. Show that this is an involution with $\lVert x^* \rVert_1 = \lVert x \rVert_1$, and compute $\lVert x^* x \rVert_1$ and $\lVert x \rVert_1^2$ for $x = e_0 + e_1 - e_2$.
:::

::: exercise exr:gelf-weighted {level=2}
Let $\ell^1_\omega(\mathbb{Z})$ be the space of the sequences $x$ on $\mathbb{Z}$ with $\lVert x \rVert_\omega = \sum_n |x_n| \, 2^{|n|} < \infty$, with the product @eq:gelf-convolution.

1. Show that $\ell^1_\omega(\mathbb{Z})$ is a commutative Banach algebra with unit.
2. Show that its characters are the maps $x \mapsto \sum_n x_n w^n$ with $\frac12 \le |w| \le 2$. Find $\sigma(e_1)$.
3. Is $2 e_0 - e_1$ invertible in $\ell^1_\omega(\mathbb{Z})$? Is it invertible in $\ell^1(\mathbb{Z})$?
:::

::: exercise exr:gelf-bidisc {level=2}
Let $\ell^1(\mathbb{N}^2)$ be the space of the families $(x_{j k})_{j, k \ge 0}$ with $\sum_{j, k} |x_{j k}| < \infty$, with the product $(x * y)_{j k} = \sum_{p \le j, \, q \le k} x_{p q} \, y_{j - p, \, k - q}$.

1. Show that it is a commutative Banach algebra with unit.
2. Show that its characters are the maps $x \mapsto \sum_{j, k} x_{j k} w_1^j w_2^k$ with $|w_1| \le 1$ and $|w_2| \le 1$, and that $\Delta(\ell^1(\mathbb{N}^2))$ is homeomorphic to the closed bidisc.
3. Let $e_{j k}$ be the family with $1$ at $(j, k)$ and $0$ elsewhere. Is $e_{0 0} - \frac12 e_{1 0} - \frac12 e_{0 1}$ invertible?
:::

::: exercise exr:gelf-cos-squared {level=2}
Let $f(t) = (2 + \cos t)^{-2}$ and $r = 2 - \sqrt3$.

1. Show that $f \in W$ in two ways: by @thm:gelf-wiener, and by @eq:gelf-two-plus-cos with @eq:gelf-product.
2. Show that the coefficients of $f$ are $c_n = (-r)^{|n|} \big( \frac{2}{3 \sqrt3} + \frac{|n|}{3} \big)$.
3. Find $\lVert f \rVert_W$.
:::

::: exercise exr:gelf-not-dense {level=2}
Identify $\Delta(\ell^1(\mathbb{N}))$ with $\overline{\mathbb{D}}$ by @prop:gelf-disc. Let $g(w) = |w|^2$.

1. Show that $p(0) = \frac{1}{2 \pi} \int_0^{2 \pi} p(e^{i t}) \, dt$ for each transform $p = \hat{x}$ with $x \in \ell^1(\mathbb{N})$.
2. Show that $\lVert \hat{x} - g \rVert_\infty \ge \frac12$ for each $x \in \ell^1(\mathbb{N})$. Deduce that the range of the Gelfand transform is not dense in $C(\overline{\mathbb{D}})$.
:::

::: exercise exr:gelf-c1 {level=2}
Let $A = C^1[0, 1]$, the functions with a continuous derivative, with the norm $\lVert f \rVert = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$.

1. Show that $A$ is a commutative Banach algebra with unit.
2. Show that the characters of $A$ are the evaluations $\delta_s$ with $s \in [0, 1]$.
3. Let $u(x) = x$. Find $r(u)$ and $\lVert u \rVert$, and show that the Gelfand transform of $A$ does not keep the norm.
:::

::: exercise exr:gelf-exponential {level=2}
Let $A$ be a commutative Banach algebra with unit, and let $e^a = \sum_{n \ge 0} a^n / n!$ for $a \in A$.

1. Show that the series converges, that $e^{a + b} = e^a e^b$, and that $e^a$ is invertible.
2. Show that $\sigma(e^a) = \{ e^z : z \in \sigma(a) \}$.
3. Let $h$ be a self-adjoint element of a C*-algebra. Show that $e^{i h}$ is unitary.
:::

::: exercise exr:gelf-polar {level=2}
1. Find $|T|$ and $U$ of @prop:gelf-square-root for the matrix $T$ with the rows $(0, 1)$ and $(0, 0)$.
2. Do the same for $M_g$ on $L^2[0, 1]$, with $g \in C[0, 1]$.
3. Let $T \in B(H)$ be invertible. Show that $T$ is normal if and only if $U |T| = |T| U$.
:::

::: exercise exr:gelf-real-mazur {level=3}
Let $A$ be a commutative real Banach algebra with unit, defined as in @def:gelf-banach-algebra with real scalars, in which each $a \ne 0$ is invertible. This exercise shows that $A$ is isomorphic to $\mathbb{R}$ or to $\mathbb{C}$.

1. Let $B$ be the set of the pairs $(x, y) \in A \times A$, written $x + i y$, with $(x + i y)(u + i v) = (x u - y v) + i (x v + y u)$. Put $\lVert x + i y \rVert_1 = \sup_\theta \big( \lVert x \cos \theta - y \sin \theta \rVert + \lVert x \sin \theta + y \cos \theta \rVert \big)$. Show that $B$ is a complex algebra, and that $\lVert \cdot \rVert_1$ is a complete norm with $\lVert z w \rVert_1 \le \lVert z \rVert_1 \lVert w \rVert_1$. Find an equivalent norm on $B$ that makes it a Banach algebra.
2. Let $a \in A$, and let $\alpha + i \beta \in \sigma_B(a)$ with $\alpha, \beta$ real. Show that $a^2 - 2 \alpha a + \alpha^2 + \beta^2 = 0$.
3. Deduce that $A = \mathbb{R} 1$, or that $A = \mathbb{R} 1 + \mathbb{R} j$ with $j^2 = -1$.
:::

::: exercise exr:gelf-isometric-transform {level=3}
Let $A$ be a commutative Banach algebra with unit.

1. Show that $\lVert \hat{a} \rVert_\infty = \lVert a \rVert$ for each $a \in A$ if and only if $\lVert a^2 \rVert = \lVert a \rVert^2$ for each $a \in A$.
2. Check that the algebra of @exr:gelf-c1 fails the second condition.
:::

::: exercise exr:gelf-wiener-two {level=3}
Let $f(s, t) = \sum_{m, n \in \mathbb{Z}} c_{m n} e^{i (m s + n t)}$ with $\sum_{m, n} |c_{m n}| < \infty$, and suppose that $f$ has no zero on $\mathbb{R}^2$. Show that $1 / f$ has the same form. Describe the algebra and its characters that you use.
:::

::: exercise exr:gelf-c-star-norm {level=3}
Let $A$ and $B$ be C*-algebras with unit, and let $\pi \colon A \to B$ be linear and multiplicative, with $\pi(1) = 1$ and $\pi(a^*) = \pi(a)^*$. Do not assume that $\pi$ is continuous.

1. Show that $\sigma(\pi(a)) \subseteq \sigma(a)$ for each $a \in A$.
2. Show that $\lVert \pi(a) \rVert \le \lVert a \rVert$.
3. Deduce that an algebra with an involution has at most one norm that makes it a C*-algebra.
:::

::: exercise exr:gelf-gelfand1941 {level=4 source=gelfand1941}
Gelfand's paper defined the radical of a commutative normed ring. Let $A$ be a commutative Banach algebra with unit. Its radical is the intersection of its maximal ideals.

1. Show that the radical is the kernel of the Gelfand transform, and that it is the set of the $a$ with $\lVert a^n \rVert^{1/n} \to 0$.
2. On $L^1[0, 1]$ put $(f * g)(x) = \int_0^x f(x - y) \, g(y) \, dy$. Show that $f * g = g * f$, and that $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$.
3. Let $f$ be bounded, and let $f^{* n}$ be the product of $n$ factors $f$. Show that $\lVert f^{* n} \rVert_1 \le \lVert f \rVert_\infty^n / n!$.
4. Let $A_1 = L^1[0, 1] \times \mathbb{C}$, with $(f, \lambda)(g, \mu) = (f * g + \lambda g + \mu f, \lambda \mu)$ and $\lVert (f, \lambda) \rVert = \lVert f \rVert_1 + |\lambda|$. Show that $A_1$ is a commutative Banach algebra with unit, that $(f, \lambda) \mapsto \lambda$ is its only character, and that its radical is $L^1[0, 1] \times \{0\}$.
:::

::: exercise exr:gelf-gelfandnaimark1943 {level=4 source=gelfandnaimark1943}
Gelfand and Naimark showed, under extra hypotheses such as the one assumed below, that a C*-algebra is a closed subalgebra of some $B(H)$ that is closed under adjoints. Let $A$ be a C*-algebra with unit, and assume that $\sigma(a^* a) \subseteq [0, \infty)$ for each $a \in A$. This holds in each C*-algebra, but the proof is longer. A state of $A$ is a linear map $\omega \colon A \to \mathbb{C}$ with $\omega(1) = 1 = \lVert \omega \rVert$.

1. Let $\omega$ be a state. Show that $\omega(h)$ is real for $h = h^*$, and that $\omega(a^* a) \ge 0$. For the second claim, take $p = a^* a$ with $\lVert p \rVert \le 1$, and find $\lVert 1 - p \rVert$.
2. Show that $\langle a, b \rangle = \omega(a^* b)$ is a positive semidefinite form on $A$, and that $N = \{ a : \omega(a^* a) = 0 \}$ is a subspace with $b a \in N$ for $a \in N$ and $b \in A$.
3. Show that $\omega(b^* a^* a b) \le \lVert a \rVert^2 \omega(b^* b)$. Use the square root $c$ of $\lVert a \rVert^2 - a^* a$ in the commutative C*-algebra generated by $1$ and $a^* a$.
4. Let $H_\omega$ be the completion of $A / N$ with this inner product. Show that $\pi_\omega(a) [b] = [a b]$ extends to an operator in $B(H_\omega)$ with $\lVert \pi_\omega(a) \rVert \le \lVert a \rVert$, that $\pi_\omega(a^*) = \pi_\omega(a)^*$, and that $\langle [1], \pi_\omega(a) [1] \rangle = \omega(a)$.
5. For $a \in A$, find a state with $\omega(a^* a) = \lVert a \rVert^2$. Deduce that the direct sum of the $\pi_\omega$ over all the states keeps the norm.
:::

::: exercise exr:gelf-fft-aliasing {level=2 compute=true}
Use @alg:gelf-inverse for $f = a + \cos t$ with $a > 1$.

1. Find the coefficients of $1/f$, as in Section 11.1.
2. For $a = 2$, tabulate the error in $d_0$ for $N = 4$, $8$, $16$ and $32$, and compare it with the error formula of Section 11.4.
3. For $a = 1.01$, find the least power of two $N$ for which the error in $d_0$ is below $10^{-12}$, and explain why it is so much larger than for $a = 2$.
:::

::: exercise exr:gelf-lean {level=2 lean=true}
In Lean with Mathlib, let `A` be a complex Banach algebra and `a : A`. Prove Gelfand's formula of @prop:gelf-radius in the form that `(‖a ^ n‖₊ : ℝ≥0∞) ^ (1 / n : ℝ)` tends to `spectralRadius ℂ a`. Use `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. Then prove that `spectralRadius ℂ a` is at most `‖a ^ (n + 1)‖₊ ^ (1 / (n + 1))` when `‖1‖ = 1`.
:::

::: lean exr:gelf-lean
:::
