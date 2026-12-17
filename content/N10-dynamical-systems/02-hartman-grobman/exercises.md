---
title: Exercises
---

::: exercise exr:hgr-which-hyperbolic {level=1}
Which of these matrices are hyperbolic? For each hyperbolic one, give $E^s$ and $E^u$.
$$ \begin{pmatrix} 2 & 0 \\ 0 & \frac13 \end{pmatrix}, \quad \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \quad \begin{pmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{pmatrix} . $$
:::

::: exercise exr:hgr-three-by-three {level=1}
Find the stable and unstable subspaces of
$$ A = \begin{pmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & \frac12 \end{pmatrix} , $$
and describe the orbit $A^k x$ of $x = (1, 1, 1)$ as $k \to \infty$ and as $k \to -\infty$.
:::

::: exercise exr:hgr-time-one-eigenvalues {level=1}
Let $B$ be a real $2 \times 2$ matrix. Express the eigenvalues of $e^B$ through those of $B$. Show that $e^B$ is hyperbolic if and only if $B$ has no eigenvalue on the imaginary axis. Find a matrix $B$ with eigenvalues off the imaginary axis for which $e^B$ has a pair of complex eigenvalues.
:::

::: exercise exr:hgr-henon-fixed {level=1}
Let $H(x, y) = (1 - a x^2 + y, \, 0.3 x)$ with $a = 0.3$. Find the two fixed points of $H$ exactly, compute the eigenvalues of $DH$ at each, and decide whether each is a sink, a source or a saddle. For which $a$ does $H$ have a fixed point at all?
:::

::: exercise exr:hgr-classify {level=2}
Let $\lambda, \mu$ be real numbers with $|\lambda|, |\mu| \notin \{ 0, 1 \}$. Show that the maps $x \mapsto \lambda x$ and $x \mapsto \mu x$ of $\mathbb{R}$ are topologically conjugate if and only if $\lambda$ and $\mu$ have the same sign and either both $|\lambda|, |\mu| < 1$ or both $|\lambda|, |\mu| > 1$. (Hint: try $h(x) = \operatorname{sign}(x) |x|^\alpha$, and note that a homeomorphism of $\mathbb{R}$ is monotone.)
:::

::: exercise exr:hgr-adapted-two {level=2}
Let $A$ be the matrix with rows $(0, 1)$ and $(-\frac12, 1)$.

1. Show that $A$ is contracting, and that its Euclidean operator norm is greater than $1$.
2. Show that $\lVert (x, y) \rVert = \sqrt{x^2 + (2y - x)^2}$ satisfies $\lVert A z \rVert = \lVert z \rVert / \sqrt 2$ for all $z$.
3. Explain where this norm comes from, using the real and imaginary parts of an eigenvector.
:::

::: exercise exr:hgr-planar-conjugacy {level=2}
Show that the linear maps $\operatorname{diag}(\frac12, 2)$ and $\operatorname{diag}(\frac13, 5)$ of the plane are topologically conjugate, with a conjugacy of the form $h(x, y) = (h_1(x), h_2(y))$. Is $h$ or $h^{-1}$ differentiable at $0$?
:::

::: exercise exr:hgr-power-conjugacy {level=2}
Find a homeomorphism $h$ of $\mathbb{R}$ with $h(x/2) = h(x)/3$. Show that $h$ is differentiable at $0$ and that $h^{-1}$ is not. Can a homeomorphism $k$ with $k(x/2) = k(x)/3$ be differentiable at $0$ with $k'(0) \ne 0$?
:::

::: exercise exr:hgr-koenigs-second {level=2}
Let $f(x) = \lambda x + x^2$ with $0 < |\lambda| < 1$. Find the coefficients $a$ and $b$ of Koenigs' function $\varphi(x) = x + a x^2 + b x^3 + O(x^4)$. Check that $\lambda = \frac12$ gives the values $4$ and $\frac{32}{3}$ of @sec:hgr-koenigs.
:::

::: exercise exr:hgr-cycle-multipliers {level=2}
In polar coordinates let $r' = r(1 - r^2)$, $\theta' = 1$.

1. Show that the unit circle is a periodic orbit, and find its Floquet multipliers from the Poincaré map on the section $\theta = 0$.
2. Check your answer against @eq:pbt-multiplier, by computing the divergence of the vector field on the circle.
3. Add the equation $z' = c z$ in cylindrical coordinates. For which $c$ is the cycle in $\mathbb{R}^3$ hyperbolic, and when is it a saddle?
:::

::: exercise exr:hgr-saddle-unstable {level=2}
Let $p$ be a hyperbolic fixed point of a $C^1$ map of $\mathbb{R}^n$ with $E^u \ne \{ 0 \}$. Using @thm:hgr-hartman-grobman, show that $p$ is not stable: there is a neighbourhood $N$ of $p$ such that every neighbourhood of $p$ contains a point whose forward orbit leaves $N$.
:::

::: exercise exr:hgr-adapted-necessary {level=3}
1. Show that if a norm satisfies $\lVert A x \rVert \le \lambda \lVert x \rVert$ for all $x$, then every eigenvalue of $A$ has modulus at most $\lambda$.
2. Deduce that the condition $\max(\rho_s, \rho_u) < \lambda$ in @thm:hgr-adapted-norm cannot be weakened to $\max(\rho_s, \rho_u) \le \lambda$ in general, by an example with a Jordan block.
3. Show that it can be weakened when $A$ is diagonalizable over $\mathbb{C}$.
:::

::: exercise exr:hgr-continuous-dependence {level=3}
In the setting of @lem:hgr-unique with $F = 0$, let $u_G$ be the solution for the perturbation $G$, so that $k = I + u_G$ satisfies $k \circ A = (A + G) \circ k$. Show that $\lVert u_G - u_{G'} \rVert_\infty \le C \lVert G - G' \rVert_\infty$ for two perturbations $G$ and $G'$ with the Lipschitz constant $\delta$, with $C = 1/(1 - \lambda - \delta)$. (Hint: $u_G$ is the fixed point of a contraction that depends on $G$.)
:::

::: exercise exr:hgr-resonant-family {level=3}
Let $\lambda > 1$ and $f(x, y) = (\lambda x, \, \lambda^2 y + x^2)$.

1. Show that no $C^2$ diffeomorphism near $0$ conjugates $f$ to $\operatorname{diag}(\lambda, \lambda^2)$.
2. Find a $C^1$ conjugacy of the form $h(x, y) = (x, y + c x^2 \log|x|)$.
3. Show that $f(x, y) = (\lambda x, \, \mu y + x^2)$ with $\mu \ne \lambda^2$ is conjugate to its linear part by a polynomial map.
:::

::: exercise exr:hgr-koenigs-repelling {level=3}
Let $f$ be a $C^2$ map near $0$ in $\mathbb{R}$ with $f(0) = 0$ and $f'(0) = \lambda$, $|\lambda| > 1$. Show that $f$ has a $C^2$ inverse $g$ near $0$, and that $\varphi(x) = \lim_{n \to \infty} \lambda^n g^n(x)$ is a $C^1$ diffeomorphism near $0$ with $\varphi \circ f = \lambda \varphi$. Compute $\varphi$ to second order for $f(x) = 2x + x^2$.
:::

::: exercise exr:hgr-compute-grid {level=2 compute=true}
Take the saddle $f(x, y) = (x/2, 3y) + 0.2 \, \chi(\lVert z \rVert_2) (y^2, x^2)$ of @fig:hgr-conjugacy-grid, with the cut-off $\chi$ of @prop:hgr-cutoff.

1. Compute $h(z)$ by @alg:hgr-conjugacy, with the package `linearize` or your own program, on the grid of points $(0.15 i, 0.15 j)$ for $-10 \le i, j \le 10$, and print the largest error of $h(f(z)) = A h(z)$ for $n = 5$, $10$ and $15$ terms.
2. The rates $|\lambda_u|^{-n} = 3^{-n}$ and $|\lambda_s|^n = 2^{-n}$ bound the tails of the two series. Why does the error on this grid fall faster, and reach the rounding level at a finite $n$?
3. Replace $0.2$ by $2$. Does the method still work? Estimate the Lipschitz constant of $F$ in both cases, and compare it with the bound $1 - \lambda = \frac12$ that the proof of @lem:hgr-unique needs.
:::

::: exercise exr:hgr-lean {level=2 lean=true}
Let $A$ be the diagonal matrix with the entries $2$ and $\frac12$, as a `Matrix (Fin 2) (Fin 2) ℝ`. Prove in Lean that $\det A = 1$ and $\operatorname{tr} A = \frac52$, using `Matrix.det_fin_two_of` and `norm_num`. Deduce by hand that the eigenvalues of $A$ are $2$ and $\frac12$, the roots of $\mu^2 - \frac52 \mu + 1$.
:::

::: exercise exr:hgr-hartman {level=4 source=hartman1960}
Hartman's paper [@hartman1960] proves the theorem for maps first and deduces the version for flows.

1. Read the statement of his lemma. What does he assume about the perturbation of the linear map, and how does it compare with @lem:hgr-unique?
2. Compare his construction of the conjugacy with the contraction of @eq:hgr-operator. Where does each argument use that the perturbation has a small Lipschitz constant?
3. Explain how he passes from maps to flows, and compare with the proof of @thm:hgr-flows.
:::

::: exercise exr:hgr-grobman {level=4 source=grobman1959}
Grobman's note [@grobman1959] announced the theorem for flows independently of Hartman.

1. Using the note, or its review in zbMATH, state Grobman's theorem: the class of systems, the condition on the eigenvalues, and the conclusion.
2. Show that his hypotheses imply those of @thm:hgr-flows, and deduce his conclusion from it.
3. The theorem for flows in this chapter is local. Find an example of a system with a hyperbolic equilibrium that is not conjugate to its linear part on the whole space.
:::
