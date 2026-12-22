---
title: Integrals of unbounded functions
---

Let $E$ be a projection-valued measure on $\mathbb{R}$, on $\mathbb{C}$ or on $\mathbb{R}^n$, defined as in @def:spbd-pvm, with the spectral measures $\mu_x(\Omega) = \langle x, E(\Omega) x \rangle = \lVert E(\Omega) x \rVert^2$. By @prop:spbd-pvm-integral, a bounded Borel function $f$ has the integral $I(f) = \int f \, dE \in B(\mathcal{H})$ with
$$ \lVert I(f) x \rVert^2 = \int |f|^2 \, d\mu_x . $$ {#eq:spub-bounded-norm}
For an unbounded $f$ the right side may be infinite, and it tells us where $I(f)$ can be defined. Two facts about bounded $g$ are used again and again. First, $E(\Omega) I(g) = I(\chi_\Omega g)$, so by @eq:spub-bounded-norm
$$ \mu_{I(g) x}(\Omega) = \lVert I(\chi_\Omega g) x \rVert^2 = \int_\Omega |g|^2 \, d\mu_x , \qquad \text{that is,} \qquad d\mu_{I(g) x} = |g|^2 \, d\mu_x . $$ {#eq:spub-measure-change}
Second, $\mu_{x + y}(\Omega) = \lVert E(\Omega) x + E(\Omega) y \rVert^2 \le 2 \mu_x(\Omega) + 2 \mu_y(\Omega)$.

::: proposition prop:spub-integral (Integral of an unbounded function)
Let $f$ be a Borel function with complex values, finite everywhere, and let
$$ D_f = \Big\{ x \in \mathcal{H} : \int |f|^2 \, d\mu_x < \infty \Big\} . $$
1. $D_f$ is a dense subspace. Let $\Omega_n = \{ |f| \le n \}$ and $f_n = f \chi_{\Omega_n}$. For $x \in D_f$ the limit $I(f) x = \lim_n I(f_n) x$ exists, and the operator $I(f) = \int f \, dE$ on $D(I(f)) = D_f$ satisfies
$$ \lVert I(f) x \rVert^2 = \int |f|^2 \, d\mu_x , \qquad \langle x, I(f) x \rangle = \int f \, d\mu_x . $$ {#eq:spub-unbounded-norm}
2. $I(f)$ is closed, $I(f)^* = I(\overline f)$, and $\lVert I(f) x \rVert = \lVert I(f)^* x \rVert$ for $x \in D_f = D(I(f)^*)$. So $I(f)$ is normal, and it is self-adjoint when $f$ is real.
3. If $g$ is bounded, then $I(f) I(g) = I(f g)$, and $I(g) I(f) \subset I(f g)$. For a constant $c$, $I(f) + c = I(f + c)$.
4. For any Borel $g$, $I(f) + I(g) \subset I(f + g)$ and $I(f) I(g) \subset I(f g)$, with $D(I(f) I(g)) = D_g \cap D_{fg}$.
:::

::: proof
*Part 1.* $D_f$ is a subspace by the second fact above. Let $x \in \mathcal{H}$. By @eq:spub-measure-change with $g = \chi_{\Omega_n}$, $\int |f|^2 \, d\mu_{E(\Omega_n) x} = \int_{\Omega_n} |f|^2 \, d\mu_x \le n^2 \lVert x \rVert^2$, so $E(\Omega_n) x \in D_f$. Since $f$ is finite, the $\Omega_n$ increase to the whole space, and $E(\Omega_n) x \to x$ by @eq:spbd-pvm. So $D_f$ is dense.

Let $x \in D_f$. By @eq:spub-bounded-norm, $\lVert I(f_n) x - I(f_m) x \rVert^2 = \int |f_n - f_m|^2 \, d\mu_x$. The integrand tends to $0$ pointwise and is at most $|f|^2$, which is $\mu_x$-integrable, so the integral tends to $0$ by dominated convergence (@thm:mct-dominated). Hence $I(f_n) x$ is a Cauchy sequence. Its limit $I(f) x$ is linear in $x$, and $\lVert I(f) x \rVert^2 = \lim \int |f_n|^2 \, d\mu_x = \int |f|^2 \, d\mu_x$. Also $\langle x, I(f_n) x \rangle = \int f_n \, d\mu_x$ by @prop:spbd-pvm-integral, and since $|f_n| \le |f| \le 1 + |f|^2$ and $\mu_x$ is finite, dominated convergence gives the second formula of @eq:spub-unbounded-norm.

*Part 3.* Let $x \in \mathcal{H}$. By @eq:spub-measure-change, $\int |f|^2 \, d\mu_{I(g) x} = \int |f g|^2 \, d\mu_x$, so $I(g) x \in D_f$ exactly when $x \in D_{fg}$. For such $x$, $I(f) I(g) x = \lim I(f_n) I(g) x = \lim I(f_n g) x$. Now $f_n g = (f g) \chi_{\Omega_n}$. Both $f_n g$ and the truncations $(f g) \chi_{\{ |f g| \le n \}}$ tend to $f g$ pointwise and are at most $|f g|$ in modulus, so by @eq:spub-bounded-norm and dominated convergence the two sequences of vectors have the same limit, and $I(f_n g) x \to I(f g) x$. So $I(f) I(g) = I(f g)$. If $x \in D_f$, then $x \in D_{fg}$, since $|f g| \le \sup |g| \, |f|$, and $I(g) I(f) x = \lim I(g) I(f_n) x = \lim I(g f_n) x = I(f g) x$. The rule for constants is clear, since $D_{f + c} = D_f$ and $(f + c) \chi_{\Omega_n} - f_n - c \to 0$ boundedly.

*Part 2.* Write $T = I(f)$ and $S = I(\overline f)$, both with domain $D_f$. For $x, y \in D_f$, $\langle S y, x \rangle = \lim \langle I(\overline{f_n}) y, x \rangle = \lim \langle y, I(f_n) x \rangle = \langle y, T x \rangle$ by @prop:spbd-pvm-integral, so $S \subset T^*$. Conversely, let $y \in D(T^*)$ and $z = T^* y$. For every $x$, part 3 gives $T E(\Omega_n) x = I(f_n) x$, so
$$ \langle E(\Omega_n) z, x \rangle = \langle z, E(\Omega_n) x \rangle = \langle y, T E(\Omega_n) x \rangle = \langle y, I(f_n) x \rangle = \langle I(\overline{f_n}) y, x \rangle . $$
Hence $I(\overline{f_n}) y = E(\Omega_n) z$, and $\int_{\Omega_n} |f|^2 \, d\mu_y = \lVert E(\Omega_n) z \rVert^2 \le \lVert z \rVert^2$. By monotone convergence (@thm:mct-monotone), $y \in D_f$. So $T^* = S$. The same argument with $\overline f$ in place of $f$ gives $S^* = T$, so $T$ is closed, being an adjoint. Finally $\lVert T x \rVert^2 = \int |f|^2 \, d\mu_x = \lVert S x \rVert^2$ for $x \in D_f$.

Part 4 is @exr:spub-integral-rules.
:::

The inclusions of part 4 can be strict. If $f(\lambda) = \lambda$ and $g(\lambda) = -\lambda$, then $f + g = 0$ and $I(f + g) = I$ is defined everywhere, while $I(f) + I(g)$ is defined only on $D_f$. The domain $D_f$ is decided by the tail of $\mu_x$ alone. Two vectors whose spectral measures have the same total mass may lie on different sides of it (@fig:spub-domain).

::: figure fig:spub-domain {fig=n12-spub-domain width=0.95}
Two unit vectors $x$ and $y$ for the operator $A = \int \lambda \, dE$ of @sec:spub-opening. (a) The densities of $\mu_x$, proportional to $e^{-\lambda/2\pi} \lambda^{-1/2}$, and of $\mu_y$, proportional to $(1 + \lambda)^{-5/2}$. (b) The partial integrals $\int_0^\Lambda \lambda^2 \, d\mu$. For $x$ they converge, so $x \in D(A)$. For $y$ they grow like $\Lambda^{1/2}$, so $y \notin D(A)$.
:::

::: pitfall
The formula $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$ for the complex measure $\mu_{y, x}(\Omega) = \langle y, E(\Omega) x \rangle$ holds for $x \in D_f$ and every $y$ (@exr:spub-integral-rules), but it does not define $I(f) x$ for other $x$. If $x \notin D_f$, the integral may still exist for many $y$. For $E$ of @sec:spub-opening and $f(\lambda) = \lambda$, take $\hat x(\xi) = (1 + \xi^2)^{-1}$, which is not in $D_f$, and any $y$ with $\hat y$ of compact support.
:::

::: check chk:spub-integrals
1. Let $E$ be the projection-valued measure on $\mathbb{R}$ of a diagonal operator on $\ell^2$, $E(\Omega) x = \sum_{n : n \in \Omega} x_n \delta_n$. Find $D_f$ and $I(f)$ for $f(\lambda) = \lambda^2$.
2. Show that $D_f = \mathcal{H}$ when $f$ is bounded, and that then $I(f)$ is the operator of @prop:spbd-pvm-integral.
:::
