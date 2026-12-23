---
title: The Borel functional calculus
---

In this section $A \in B(\mathcal{H})$ is self-adjoint and $K = \sigma(A)$, a nonempty compact subset of $\mathbb{R}$ (@thm:sptr-self-adjoint). By @thm:gelf-functional-calculus each $f \in C(K)$ gives an operator $f(A)$, and $f \mapsto f(A)$ is linear and multiplicative, with $\overline{f}(A) = f(A)^*$, $1(A) = I$, $\lambda(A) = A$ and $\lVert f(A) \rVert = \max_K |f|$. Since polynomials are dense in $C(K)$ (@thm:sw-stone-weierstrass), $f(A)$ is the norm limit of $p_n(A)$ for any polynomials $p_n \to f$ uniformly on $K$.

## The spectral measure of a vector

Let $f \in C(K)$ be real with $f \ge 0$, and let $g = \sqrt f \in C(K)$. Then $f(A) = g(A)^2 = g(A)^* g(A)$, so
$$ \langle x, f(A) x \rangle = \lVert g(A) x \rVert^2 \ge 0 . $$
So $f \mapsto \langle x, f(A) x \rangle$ is a positive linear functional on $C(K)$, and @thm:rmk-riesz turns it into a measure.

::: definition def:spbd-spectral-measure (Spectral measure)
Let $x \in \mathcal{H}$. The **spectral measure** of $x$ for $A$ is the Radon measure $\mu_x$ on $K$ with
$$ \langle x, f(A) x \rangle = \int_K f \, d\mu_x \qquad \text{for every } f \in C(K) . $$ {#eq:spbd-spectral-measure}
:::

With $f = 1$, $\mu_x(K) = \lVert x \rVert^2$. We extend $\mu_x$ by $0$ to the Borel sets of $\mathbb{R}$ when that is convenient. For $\mathbb{R}$, $\mathbb{C}$ and their compact subsets every open set is $\sigma$-compact, so every finite Borel measure there is a Radon measure (@thm:rmk-regular). With the uniqueness in @thm:rmk-riesz this gives the principle we use throughout: two finite positive Borel measures on $K$ with the same integrals of all continuous functions are equal. A complex combination of finite positive measures is determined by these integrals too: split the coefficients into real and imaginary parts and move the negative terms to the other side.

::: example ex:spbd-matrix-measure
If $A x = \lambda x$, then $p(A) x = p(\lambda) x$ for polynomials, and by the limit above $f(A) x = f(\lambda) x$ for $f \in C(K)$. So $\mu_x = \lVert x \rVert^2 \delta_\lambda$. For a self-adjoint matrix $A = \sum_j \lambda_j P_j$, with distinct eigenvalues $\lambda_j$ and the projections $P_j$ onto the eigenspaces, it follows that $\mu_x = \sum_j \lVert P_j x \rVert^2 \delta_{\lambda_j}$. For the $4 \times 4$ matrix with $2$ on the diagonal and $-1$ beside it, the eigenvalues are $2 - 2 \cos \frac{k\pi}{5}$ with the unit eigenvectors $\sqrt{2/5} \, (\sin \frac{jk\pi}{5})_{j}$, so $\mu_{e_1}$ has four atoms of mass $\frac25 \sin^2 \frac{k\pi}{5}$ (@fig:spbd-riesz).
:::

::: figure fig:spbd-riesz {fig=n12-spbd-riesz width=0.8}
The spectral measure of $e_1$ for the $4 \times 4$ matrix with $2$ on the diagonal and $-1$ beside it. The atoms sit at $2 - 2 \cos \frac{k\pi}{5} \approx 0.38, 1.38, 2.62, 3.62$, with the masses $0.138, 0.362, 0.362, 0.138$.
:::

For $x, y \in \mathcal{H}$ let
$$ \mu_{x, y} = \frac14 \sum_{k=0}^{3} i^{-k} \mu_{x + i^k y} . $$
Expanding $\langle x + i^k y, f(A)(x + i^k y) \rangle$ shows that $\int f \, d\mu_{x, y} = \langle x, f(A) y \rangle$ for $f \in C(K)$, and $\mu_{x, x} = \mu_x$. By the principle above, $\mu_{x, y}$ is linear in $y$, $\mu_{y, x} = \overline{\mu_{x, y}}$ and $\mu_{cx} = |c|^2 \mu_x$: in each case both sides have the same integrals of continuous functions. For instance $\int f \, d\mu_{y, x} = \langle y, f(A) x \rangle = \overline{\langle x, f(A) y \rangle}$ for real $f$.

## Bounded Borel functions

Let $B_b(K)$ be the bounded Borel functions on $K$, with $\lVert f \rVert_\infty = \sup_K |f|$.

::: theorem thm:spbd-borel-calculus (Borel functional calculus)
For each $f \in B_b(K)$ there is exactly one $f(A) \in B(\mathcal{H})$ with
$$ \langle x, f(A) y \rangle = \int_K f \, d\mu_{x, y} \qquad \text{for all } x, y \in \mathcal{H} . $$ {#eq:spbd-borel}
For continuous $f$ it is the operator of @thm:gelf-functional-calculus, and:

1. $f \mapsto f(A)$ is linear and multiplicative, $\overline{f}(A) = f(A)^*$, and $\lVert f(A) \rVert \le \lVert f \rVert_\infty$;
2. $\lVert f(A) x \rVert^2 = \int_K |f|^2 \, d\mu_x$ for every $x$;
3. if $f_n \to f$ pointwise on $K$ and $\sup_n \lVert f_n \rVert_\infty < \infty$, then $f_n(A) x \to f(A) x$ for every $x$;
4. if $B \in B(\mathcal{H})$ commutes with $A$, then $B$ commutes with $f(A)$.
:::

::: proof
*The bound.* Fix a Borel set $\Omega \subseteq K$. The form $(x, y) \mapsto \mu_{x, y}(\Omega)$ is linear in $y$, conjugate linear in $x$, and $\mu_{x, x}(\Omega) = \mu_x(\Omega) \ge 0$. So the Cauchy-Schwarz inequality holds for it: $|\mu_{x, y}(\Omega)|^2 \le \mu_x(\Omega) \mu_y(\Omega)$. For a simple function $s = \sum_j c_j \chi_{\Omega_j}$ with disjoint $\Omega_j$, this and the Cauchy-Schwarz inequality for sums give
$$ \Big| \int s \, d\mu_{x, y} \Big| \le \lVert s \rVert_\infty \sum_j \mu_x(\Omega_j)^{1/2} \mu_y(\Omega_j)^{1/2} \le \lVert s \rVert_\infty \lVert x \rVert \lVert y \rVert . $$
Each $f \in B_b(K)$ is a uniform limit of simple functions $s$ with $\lVert s \rVert_\infty \le \lVert f \rVert_\infty$, and the integrals converge, so $|\int f \, d\mu_{x, y}| \le \lVert f \rVert_\infty \lVert x \rVert \lVert y \rVert$.

*Existence.* Fix $y$. The map $x \mapsto \overline{\int f \, d\mu_{x, y}}$ is linear and bounded, so by @thm:hilb-riesz-frechet it is $x \mapsto \langle w, x \rangle$ for exactly one $w$, with $\lVert w \rVert \le \lVert f \rVert_\infty \lVert y \rVert$. Put $f(A) y = w$. Then @eq:spbd-borel holds, it determines $f(A)$, and $f(A)$ is linear in $y$ and in $f$ with $\lVert f(A) \rVert \le \lVert f \rVert_\infty$. For continuous $f$ the operator of @thm:gelf-functional-calculus satisfies @eq:spbd-borel, so the two agree. The adjoint: $\langle x, \overline{f}(A) y \rangle = \int \overline{f} \, d\mu_{x, y} = \overline{\int f \, d\mu_{y, x}} = \overline{\langle y, f(A) x \rangle} = \langle f(A) x, y \rangle$.

*Products.* Let $g$ be continuous. For $h \in C(K)$,
$$ \int h \, d\mu_{x, g(A) y} = \langle x, h(A) g(A) y \rangle = \langle x, (h g)(A) y \rangle = \int h g \, d\mu_{x, y} , $$
so $\mu_{x, g(A) y} = g \mu_{x, y}$, the measure with the density $g$. Integrating a Borel $f$ gives $\langle x, f(A) g(A) y \rangle = \langle x, (fg)(A) y \rangle$. So $(f g)(A) = f(A) g(A)$ when $g$ is continuous. Then for $h \in C(K)$,
$$ \int h \, d\mu_{f(A)^* x, y} = \langle x, f(A) h(A) y \rangle = \int f h \, d\mu_{x, y} , $$
so $\mu_{f(A)^* x, y} = f \mu_{x, y}$. For Borel $g$ this gives $\langle x, f(A) g(A) y \rangle = \langle f(A)^* x, g(A) y \rangle = \int g f \, d\mu_{x, y} = \langle x, (fg)(A) y \rangle$.

*Parts 2 and 3.* $\lVert f(A) x \rVert^2 = \langle x, f(A)^* f(A) x \rangle = \langle x, |f|^2(A) x \rangle = \int |f|^2 \, d\mu_x$. Under the hypothesis of part 3, $|f_n - f|^2$ is bounded and tends to $0$ pointwise, and $\mu_x$ is finite, so $\lVert f_n(A) x - f(A) x \rVert^2 = \int |f_n - f|^2 \, d\mu_x \to 0$ by @thm:mct-dominated.

*Part 4.* $B$ commutes with every $p(A)$, hence with every $h(A)$, $h \in C(K)$. So $\int h \, d\mu_{x, B y} = \langle B^* x, h(A) y \rangle = \int h \, d\mu_{B^* x, y}$, and $\mu_{x, B y} = \mu_{B^* x, y}$. Integrating $f$ gives $\langle x, f(A) B y \rangle = \langle x, B f(A) y \rangle$.
:::

The map $f \mapsto f(A)$ on $B_b(K)$ is the **Borel functional calculus** of $A$. The proof used only the continuous calculus: a linear and multiplicative map $f \mapsto f(A)$ from $C(K)$ to $B(\mathcal{H})$ with $\overline{f}(A) = f(A)^*$, $1(A) = I$ and $\lVert f(A) \rVert \le \lVert f \rVert_\infty$. For any compact $K \subseteq \mathbb{C}$ and any such map, the same argument gives measures $\mu_{x, y}$ on $K$ and an extension to $B_b(K)$ with parts 1 to 3. @sec:spbd-normal uses this for normal operators.

::: pitfall
The bound $\lVert f(A) \rVert \le \lVert f \rVert_\infty$ can be strict for Borel $f$, while it is an equality for continuous $f$. For $M_x$ on $L^2[0, 1]$ no spectral measure $\mu_u$ has an atom (@ex:spbd-position), so $f = \chi_{\{1/2\}}$ has $\lVert f(M_x) u \rVert^2 = \mu_u(\{\frac12\}) = 0$ for all $u$ and $f(M_x) = 0$, although $\lVert f \rVert_\infty = 1$.
:::

::: check chk:spbd-borel
1. Let $A x = 3 x$ with $\lVert x \rVert = 2$. Find $\mu_x$ and $f(A) x$ for $f \in B_b(K)$.
2. Let $f = g$ outside a Borel set $N$ with $\mu_x(N) = 0$ for every $x$. Show that $f(A) = g(A)$.
:::
