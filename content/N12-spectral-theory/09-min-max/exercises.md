---
title: Exercises
---

::: exercise exr:mmax-interval-trial {level=1}
Let $A$ be the Dirichlet Laplacian of $(0, 1)$, with the form $q(u) = \lVert u' \rVert^2$ on $H_0^1(0, 1)$ and $\mu_1 = \pi^2$. Compute the Rayleigh quotient of $u(x) = x(1 - x)$ and of $u(x) = \sin \pi x + b \sin 3\pi x$, and explain why both are at least $\pi^2$.
:::

::: exercise exr:mmax-two-dimensional {level=1}
Let $L \subset Q(A)$ have dimension $2$. Show from @eq:mmax-mu that $\mu_2(A)$ is at most the largest value of $q(u)/\lVert u \rVert^2$ on $L$. For the Dirichlet Laplacian of $(0, 1)$ and the span of $x(1 - x)$ and $x(1 - x)(1 - 2x)$, show that this value is $42$, and compare with $4\pi^2$.
:::

::: exercise exr:mmax-intervals {level=1}
Let $(a, b) \subset (c, d)$. Show that extension by $0$ maps $H_0^1(a, b)$ into $H_0^1(c, d)$ and keeps the form, and check part 2 of @cor:mmax-monotone against the eigenvalues $\pi^2 k^2 / (b - a)^2$.
:::

::: exercise exr:mmax-square-count {level=1}
For the Dirichlet Laplacian of the unit square, show that $N(\lambda)$ is the number of pairs of integers $j, k \ge 1$ with $j^2 + k^2 < \lambda / \pi^2$. Compute $N(100)$ and $N(200)$, and compare them with $\lambda / (4\pi)$.
:::

::: exercise exr:mmax-core {level=2}
@prop:mmax-core needs a form core, not only a dense subspace. Let $A = -\Delta_{(0,1)}^N$ be the Neumann Laplacian of $(0, 1)$, with the form $\lVert u' \rVert^2$ on $H^1(0, 1)$ and the eigenvalues $\pi^2 (k - 1)^2$, and let $C = C_c^\infty(0, 1)$, which is dense in $L^2(0, 1)$.

1. Show that the right side of @prop:mmax-core with this $C$ is $\pi^2 k^2$, so the formula fails.
2. Find the step of the proof of @prop:mmax-core that fails, and show that $C$ is not a form core of $A$.
:::

::: exercise exr:mmax-monotone {level=2}
Prove @cor:mmax-monotone. For part 1, use @prop:mmax-core for $A'$, and @eq:mmax-mu for $A$ on the subspaces of a form core of $q'$. For part 2, show that extension by $0$ maps $Q_U$ into $Q_V$ and keeps the form.
:::

::: exercise exr:mmax-ritz {level=2}
Prove @prop:mmax-ritz. Use @eq:mmax-mu for $A$ on the span of the first $k$ eigenvectors of $h$, and @thm:man-courant-fischer for the compressions of $A$ to $L$ and to $L'$.
:::

::: exercise exr:mmax-hydrogen {level=2}
Let $H = -\Delta - 1/|x|$ on $\mathbb{R}^3$.

1. Check the three integrals for $u_a = e^{-a|x|^2/2}$ in @ex:mmax-gaussian.
2. For $u = e^{-b|x|}$ with $b > 0$, which lies in $H^1(\mathbb{R}^3) = Q(H)$, show that $q(u)/\lVert u \rVert^2 = b^2 - b$. Find the best $b$, and show that $e^{-|x|/2}$ is an eigenfunction of $H$ with the eigenvalue $-\frac14$.
:::

::: exercise exr:mmax-triangle {level=2}
Let $S = (0, 1)^2$ and let $T = \{ (x, y) \in S : y < x \}$.

1. Show that $\mu_k(-\Delta_T) \ge \mu_k(-\Delta_S)$ for every $k$.
2. Show that $\sin \pi j x \sin \pi k y - \sin \pi k x \sin \pi j y$ with $j > k \ge 1$ vanishes on $\partial T$ and is an eigenfunction of $-\Delta_T$.
3. Extend $u \in Q_T$ to $S$ by $u(y, x) = -u(x, y)$. Use the min-max principle on the antisymmetric functions of $Q_S$ to show that $\mu_1(-\Delta_T) = 5\pi^2$.
:::

::: exercise exr:mmax-temple {level=3}
This two-sided version of @thm:mmax-temple is due to Kato. Let $A$ be self-adjoint, let $u \in D(A)$ with $\lVert u \rVert = 1$, $e = \langle u, A u \rangle$ and $\delta^2 = \lVert A u \rVert^2 - e^2$, and let $\alpha < e < \beta$ with $\sigma(A) \cap (\alpha, \beta) = \{ \mu \}$.

1. Integrate $(t - \alpha)(t - \beta)$ against $\mu_u$, and show that $\mu_u((\alpha, \beta)) > 0$ if $\delta^2 < (e - \alpha)(\beta - e)$.
2. Integrate $(t - \mu)(t - \beta)$ and $(t - \mu)(t - \alpha)$, and show that $e - \frac{\delta^2}{\beta - e} \le \mu \le e + \frac{\delta^2}{e - \alpha}$.
3. Show that @thm:mmax-temple is the case $\alpha < \inf \sigma(A)$ of the left inequality.
:::

::: exercise exr:mmax-square-well {level=3}
Let $H_\lambda = -\frac{d^2}{dx^2} - \lambda \mathbf{1}_{(-1, 1)}$ with $\lambda > 0$.

1. For $j \ge 1$ let $\varphi_j(x) = \sin(j\pi(x + 1)/2)$ on $(-1, 1)$ and $0$ outside. Use @lem:mmax-glazman to show that $N(0, H_\lambda)$ is at least the number of $j \ge 1$ with $j\pi/2 < \sqrt\lambda$.
2. Show that a negative eigenvalue $-\kappa^2$ has an even eigenfunction with $k \tan k = \kappa$ or an odd one with $-k \cot k = \kappa$, where $k^2 + \kappa^2 = \lambda$ and $0 < k < \sqrt\lambda$.
3. Deduce that $H_\lambda$ has exactly as many negative eigenvalues as there are integers $j \ge 0$ with $j\pi/2 < \sqrt\lambda$, and compare with part 1.
:::

::: exercise exr:mmax-weak-existence {level=3}
Let $V$ be real and bounded with $\int |V| \, dx < \infty$ and $c = -\int V \, dx > 0$, with no assumption on $\int |x| |V| \, dx$. Use the trial function $e^{-\varepsilon |x|}$ and dominated convergence to show that $H_\lambda = -\frac{d^2}{dx^2} + \lambda V$ has a negative eigenvalue for every $\lambda > 0$, and that $\mu_1(H_\lambda) \le -\frac{\lambda^2 c^2}{4} + o(\lambda^2)$ as $\lambda \to 0$.
:::

::: exercise exr:mmax-two-dimensions {level=3 source=simon1976}
In two dimensions a weak well also binds, but the energy is exponentially small [@simon1976]. Let $V$ be real and bounded with support in the unit disc and $c = -\int V \, dx > 0$, and let $H = -\Delta + \lambda V$ on $H^2(\mathbb{R}^2)$ with $\lambda > 0$.

1. Show that $\sigma_{ess}(H) = [0, \infty)$.
2. For $R > 1$ let $\varphi = 1$ on $|x| \le 1$, $\varphi = 1 - \log |x| / \log R$ on $1 \le |x| \le R$ and $\varphi = 0$ outside. Show that $\varphi \in H^1(\mathbb{R}^2)$ with $\lVert \nabla \varphi \rVert^2 = 2\pi / \log R$, and that $\lVert \varphi \rVert^2 \le \pi R^2$.
3. Choose $R$ to show that $H$ has a negative eigenvalue $E \le -\frac{\lambda c}{2\pi} e^{-8\pi/(\lambda c)}$.
4. Why does the trial $e^{-\varepsilon |x|}$ of @prop:mmax-weak-coupling not work here?
:::

::: exercise exr:mmax-weyl-box {level=3}
Let $R = (0, a) \times (0, b)$.

1. Show that $N(\lambda, -\Delta_R)$ and $N(\lambda, -\Delta_R^N)$ are both $\frac{ab}{4\pi} \lambda + O(\sqrt\lambda)$, by counting points of a lattice in a quarter of an ellipse.
2. Let $U$ be the interior of a finite union of closed squares of side $2^{-j}$ from the grid $2^{-j} \mathbb{Z}^2$. Use @thm:mmax-bracketing to show that $N(\lambda, -\Delta_U) / \lambda \to |U| / (4\pi)$ as $\lambda \to \infty$.
3. Let $U$ be bounded and open, and suppose that the squares of the grid $2^{-j} \mathbb{Z}^2$ that meet $\partial U$ have a total area that tends to $0$. Show that $N(\lambda, -\Delta_U) / \lambda \to |U| / (4\pi)$. This is Weyl's law, without the next term of @eq:eei-weyl-two.
:::

::: exercise exr:mmax-fischer1905 {level=4 source=fischer1905}
Fischer [@fischer1905] and Courant [@courant1920] also used a max-min form of the principle. Let $A$ be self-adjoint and bounded below with the form $q$.

1. Show that for every $k \ge 1$
$$ \mu_k(A) = \sup_{y_1, \ldots, y_{k-1} \in \mathcal{H}} \ \inf \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in Q(A) , \ u \ne 0 , \ u \perp y_1, \ldots, y_{k-1} \Big\} . $$
For "$\ge$", intersect a $k$-dimensional subspace with the complement of the $y_j$. For "$\le$", take eigenvectors as the $y_j$, or use $E((-\infty, \mu_k - \varepsilon))$ if there are too few.
2. Let $\mu_k(A; z_1, \ldots, z_m)$ be the min-max value of @eq:mmax-mu over subspaces of $Q(A) \cap \{ z_1, \ldots, z_m \}^\perp$. Show that $\mu_k(A) \le \mu_k(A; z_1, \ldots, z_m) \le \mu_{k+m}(A)$.
:::

::: exercise exr:mmax-temple1928 {level=4 source=temple1928}
Temple [@temple1928] noticed that his bound cannot be improved with the same data. Keep the notation of @thm:mmax-temple.

1. Let $\nu$ be an eigenvalue. Show that equality holds in the left inequality of @eq:mmax-temple when $u$ lies in the span of an eigenvector for $\mu_1$ and one for $\nu$.
2. Let numbers $e < \nu$ and $s > e^2$ be given. Show that a probability measure on $\{ \mu_1 \} \cup [\nu, \infty)$ with the first moment $e$ and the second moment $s$ exists if and only if $e - (s - e^2)/(\nu - e) \le \mu_1 < e$.
3. Deduce that no lower bound for $\mu_1$ that depends only on $e$, $\lVert A u \rVert^2$ and $\nu$ is better than Temple's.
:::

::: exercise exr:mmax-compute-quartic {level=2 compute=true}
With `Quartic` of `examples/N12/minmax`, compute the Rayleigh-Ritz and Temple bounds for $-\frac{d^2}{dx^2} + x^4$ with $n = 2, 4, \ldots, 30$ Hermite functions. Find the least $n$ with a positive lower bound and the least $n$ with bounds that agree to $10^{-5}$. Then use `Temple` with the true $\mu_2 = 3.7996730298$ in place of `Nu`, and measure how much the lower bound improves.
:::

::: exercise exr:mmax-lean-top {level=2 lean=true}
Let `E` be a finite-dimensional real inner product space, nontrivial, and `T : E →ₗ[ℝ] E` with `T.IsSymmetric`. This is the top eigenvalue of @thm:man-courant-fischer. Prove in Lean with Mathlib that the supremum of `⟪T x, x⟫ / ‖x‖ ^ 2` over `x ≠ 0` is an eigenvalue of `T`, using `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional`.
:::

## Talk about it

- Explain why every trial function gives an upper bound, while a lower bound needs to know about the whole spectrum.
- The Gaussian misses the hydrogen ground state by $15$ percent and the quartic one by $2$ percent. What in the shape of the true eigenfunction decides this?
- Why does a weak well bind in one and two dimensions but not in three? Relate the answer to Hardy's inequality.
- Project: use @thm:mmax-bracketing with $3 \cdot 4^j$ squares to compute upper and lower bounds for $N(\lambda, -\Delta_U)$ of the L-shape, and see how fast $N(\lambda)/\lambda$ approaches $\frac{3}{4\pi}$.
