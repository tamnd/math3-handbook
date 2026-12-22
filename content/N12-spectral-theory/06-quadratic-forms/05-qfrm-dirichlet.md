---
title: The Dirichlet Laplacian
---

Let $U \subset \mathbb{R}^n$ be a nonempty open set. The operator $-\Delta$ on $C_c^\infty(U)$ is symmetric in $L^2(U)$, and integration by parts gives $\langle u, -\Delta u \rangle = \int_U |\nabla u|^2 \ge 0$. So it has a Friedrichs extension, for every open set, with no condition on the boundary.

::: definition def:qfrm-dirichlet-laplacian (Dirichlet Laplacian)
The **Dirichlet Laplacian** $-\Delta_U$ of an open set $U \subset \mathbb{R}^n$ is the Friedrichs extension of $-\Delta$ on $C_c^\infty(U)$. Its form domain is written $Q_U$, and its closed form $q_U$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
For $U = \mathbb{R}^n$, $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$ is essentially self-adjoint with closure $-\Delta$ on $H^2(\mathbb{R}^n)$ (@prop:sadj-laplacian). A self-adjoint extension contains the closure, so it equals the closure by @prop:sadj-maximal, and $-\Delta_{\mathbb{R}^n}$ is $-\Delta$ on $H^2(\mathbb{R}^n)$. By @prop:spub-laplacian it is the multiplier $4\pi^2 |\xi|^2$, and part 3 of @thm:qfrm-representation gives $Q_{\mathbb{R}^n} = H^1(\mathbb{R}^n)$ with $q(u) = \int 4\pi^2 |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2$.

For general $U$ extend each $u \in C_c^\infty(U)$ by $0$ outside $U$. Then the form norm of $u$ for $-\Delta_U$ is its form norm for $-\Delta_{\mathbb{R}^n}$, which lies between the $H^1(\mathbb{R}^n)$ norm of @def:tdis-sobolev and $2\pi$ times it. So $Q_U$ is the closure of $C_c^\infty(U)$ in $H^1(\mathbb{R}^n)$, a closed subspace of functions that vanish outside $U$, and $q_U(u) = \int |\nabla u|^2$ on it. By part 3 of @thm:qfrm-friedrichs, with $S^*$ the operator $-\Delta$ on the $v \in L^2(U)$ whose distributional Laplacian lies in $L^2(U)$,
$$ D(-\Delta_U) = \{ v \in Q_U : \Delta v \in L^2(U) \} , \qquad -\Delta_U v = -\Delta v . $$ {#eq:qfrm-dirichlet-domain}
This is the precise meaning of "$u = 0$ on the boundary": $u$ is a limit of functions with compact support in $U$, in the energy norm. It needs no smoothness of the boundary, and on the L-shape it contains the function $v$ of @sec:qfrm-opening (@chk:qfrm-dirichlet). By part 3 of @thm:qfrm-representation, $Q_U = D((-\Delta_U)^{1/2})$, and @eq:ston-fractional writes the powers $(-\Delta_U)^s$ through the heat operators $e^{t \Delta_U}$, with no Fourier transform.

## Bounded sets

::: lemma lem:qfrm-compact-embedding (Compact embedding)
Let $U$ be bounded. Then the inclusion of $Q_U$, with the form norm, into $L^2(U)$ is compact.
:::

::: proof
Let $\mathcal{F}$ be the unit ball of $Q_U$, so $\int |\nabla u|^2 + \lVert u \rVert^2 \le 1$ for $u \in \mathcal{F}$, as functions on $\mathbb{R}^n$. We check the three conditions of @thm:lsp-kolmogorov-riesz with $p = 2$. The set is bounded in $L^2$. Its tails vanish: $u = 0$ outside $U$, which lies in a ball. For the translates, the transform of $\tau_h u - u$ is $(e^{-2\pi i h \cdot \xi} - 1) \hat u$, and $|e^{-2\pi i h \cdot \xi} - 1| \le 2\pi |h| |\xi|$, so by Plancherel's theorem
$$ \lVert \tau_h u - u \rVert^2 \le 4\pi^2 |h|^2 \int |\xi|^2 |\hat u|^2 \, d\xi = |h|^2 \int |\nabla u|^2 \le |h|^2 . $$
So $\mathcal{F}$ is totally bounded in $L^2(\mathbb{R}^n)$, and hence in $L^2(U)$.
:::

::: theorem thm:qfrm-dirichlet-compact (Eigenfunctions of a bounded set)
Let $U$ be bounded. Then $-\Delta_U$ has compact resolvent. There is a complete orthonormal sequence $(e_k)$ in $L^2(U)$ with $-\Delta_U e_k = \lambda_k e_k$ and $0 < \lambda_1 \le \lambda_2 \le \cdots \to \infty$, and
$$ \lambda_1 = \min \Big\{ \int |\nabla u|^2 : u \in Q_U , \ \lVert u \rVert = 1 \Big\} , $$
attained at $u = e_1$. If $U$ lies between two parallel hyperplanes at distance $a$, then $\lambda_1 \ge \pi^2 / a^2$.
:::

::: proof
The operator $G = (1 - \Delta_U)^{-1}$ is the operator $G$ in the proof of @thm:qfrm-representation, after the shift by $1$. It maps $L^2(U)$ into $Q_U$ with $\lVert G f \rVert_q \le \lVert f \rVert$. So $G$ is a bounded map into $Q_U$ followed by the inclusion into $L^2(U)$, which is compact by @lem:qfrm-compact-embedding, and $G$ is compact. By @thm:spub-compact-resolvent there is a complete orthonormal sequence of eigenvectors with eigenvalues of finite multiplicity and $|\lambda_k| \to \infty$, and the eigenvalues are $\ge 0$ since $-\Delta_U \ge 0$. By part 1 of @thm:qfrm-representation, $\lambda_1 = \inf \sigma(-\Delta_U)$ is the infimum of the form over unit vectors, and $q_U(e_1) = \langle e_1, -\Delta_U e_1 \rangle = \lambda_1$.

Rotate and translate so that $U \subset \{ 0 < x_1 < a \}$. For $u \in C_c^\infty(U)$ and fixed $x' = (x_2, \ldots, x_n)$, the function $t \mapsto u(t, x')$ has compact support in $(0, a)$. By @ex:qfrm-friedrichs-interval, scaled from $(0, 1)$ to $(0, a)$, $\int_0^a |\partial_1 u|^2 \, dt \ge \frac{\pi^2}{a^2} \int_0^a |u|^2 \, dt$. Integrating over $x'$ gives $q_U(u) \ge \frac{\pi^2}{a^2} \lVert u \rVert^2$ on $C_c^\infty(U)$, which is a form core. So $\lambda_1 \ge \pi^2 / a^2 > 0$.
:::

Larger sets have smaller eigenvalues.

::: proposition prop:qfrm-domain-inclusion (Domain monotonicity)
Let $U \subset V$ be open. Extension by $0$ maps $Q_U$ into $Q_V$, with $q_V(u) = q_U(u)$, and $\inf \sigma(-\Delta_V) \le \inf \sigma(-\Delta_U)$.
:::

The proof is @exr:qfrm-domain-inclusion. Chapter 9 extends the inequality to every eigenvalue by the min-max principle.

::: example ex:qfrm-box (A box)
Let $R = (0, a_1) \times \cdots \times (0, a_n)$ and, for $k = (k_1, \ldots, k_n)$ with $k_j \ge 1$,
$$ e_k(x) = \prod_{j=1}^n \sqrt{2 / a_j} \, \sin(k_j \pi x_j / a_j) , \qquad \lambda_k = \pi^2 \sum_{j=1}^n \frac{k_j^2}{a_j^2} . $$
Each factor lies in $H_0^1(0, a_j)$ and is the limit of functions $\varphi_{j, m} \in C_c^\infty(0, a_j)$ in $H^1(0, a_j)$ (@ex:qfrm-friedrichs-interval). The products $\prod_j \varphi_{j, m}(x_j)$ lie in $C_c^\infty(R)$, and they converge to $e_k$ in $H^1$, since the norms of products of functions of separate variables are products of norms. So $e_k \in Q_R$. It is smooth with $-\Delta e_k = \lambda_k e_k$, so $e_k \in D(-\Delta_R)$ by @eq:qfrm-dirichlet-domain. The $e_k$ are complete: if $f \perp e_k$ for all $k$, then by Fubini's theorem the function $x_1 \mapsto \int f(x_1, x') \prod_{j \ge 2} \sin(k_j \pi x_j / a_j) \, dx'$ is orthogonal to every $\sin(k_1 \pi x_1 / a_1)$, so it vanishes, and induction on $n$ gives $f = 0$. So these are all the eigenvalues of $-\Delta_R$. For the unit square they are $\pi^2 (j^2 + k^2)$, and the first six, with $(j, k) = (1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)$, are $2\pi^2, 5\pi^2, 5\pi^2, 8\pi^2, 10\pi^2, 10\pi^2$ (@fig:qfrm-dirichlet-square).
:::

::: figure fig:qfrm-dirichlet-square {fig=n12-qfrm-dirichlet-square width=0.95}
The first six Dirichlet eigenfunctions $\sin j\pi x \sin k\pi y$ of the unit square, for $(j, k) = (1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)$, with the eigenvalue $\pi^2 (j^2 + k^2)$ under each square. Positive and negative values are shaded in two colours, and the nodal lines, where the eigenfunction vanishes, are drawn in black.
:::

::: example ex:qfrm-disk (The disk, named)
For the unit disk, separation of variables in polar coordinates gives the eigenfunctions $J_m(j_{m,k} r) \cos m\theta$ and $J_m(j_{m,k} r) \sin m\theta$, where $j_{m,k}$ is the $k$-th positive zero of the Bessel function $J_m$, with the eigenvalues $j_{m,k}^2$. We name this result and do not prove it here. The first eigenvalue is $j_{0,1}^2 \approx 5.7832$. The square with the same area $\pi$ has the side $\sqrt \pi$ and the first eigenvalue $2\pi^2 / \pi = 2\pi \approx 6.2832$. Of the two shapes the disk has the lower first frequency, and the inequality of Faber and Krahn says that among all regions of the same area the disk has the smallest first eigenvalue.
:::

::: example ex:qfrm-punctured (Space minus a point)
Let $U = \mathbb{R}^n \setminus \{0\}$ with $n \ge 2$, so $L^2(U) = L^2(\mathbb{R}^n)$. Choose $\eta_\varepsilon \in C_c^\infty(\mathbb{R}^n)$ with $0 \le \eta_\varepsilon \le 1$, $\eta_\varepsilon = 1$ near $0$, support in the ball of radius $\varepsilon$, and $\int |\nabla \eta_\varepsilon|^2 \to 0$. For $n \ge 3$ take $\eta_\varepsilon(x) = \eta(x / \varepsilon)$ for a fixed $\eta$, with $\int |\nabla \eta_\varepsilon|^2 = \varepsilon^{n-2} \int |\nabla \eta|^2$. For $n = 2$ take $\eta_\varepsilon(x) = \psi(\log |x| / \log \varepsilon)$ for $\varepsilon < 1$, where $\psi$ is smooth, $0$ on $(-\infty, 1]$ and $1$ on $[2, \infty)$. Then $\eta_\varepsilon = 1$ for $|x| \le \varepsilon^2$, $|\nabla \eta_\varepsilon| \le \lVert \psi' \rVert_\infty / (|x| \log(1/\varepsilon))$, and
$$ \int |\nabla \eta_\varepsilon|^2 \le \frac{\lVert \psi' \rVert_\infty^2}{\log^2 (1/\varepsilon)} \int_{\varepsilon^2 < |x| < \varepsilon} \frac{dx}{|x|^2} = \frac{2\pi \lVert \psi' \rVert_\infty^2}{\log (1/\varepsilon)} \to 0 . $$
For $\varphi \in C_c^\infty(\mathbb{R}^n)$, the function $(1 - \eta_\varepsilon) \varphi$ lies in $C_c^\infty(U)$, and $\eta_\varepsilon \varphi \to 0$ in $H^1$, since $\lVert \nabla(\eta_\varepsilon \varphi) \rVert \le \lVert \nabla \varphi \rVert_\infty \lVert \eta_\varepsilon \rVert + \lVert \varphi \rVert_\infty \lVert \nabla \eta_\varepsilon \rVert$. So $Q_U$ contains $C_c^\infty(\mathbb{R}^n)$, a form core of $-\Delta_{\mathbb{R}^n}$, and $Q_U = H^1(\mathbb{R}^n)$ with the same form. By the uniqueness in @thm:qfrm-representation, $-\Delta_U$ is $-\Delta$ on $H^2(\mathbb{R}^n)$: a point is too small for a membrane to feel. For $n = 1$ this fails. Functions of $H^1(\mathbb{R})$ are continuous with $|u(0)|^2 \le \pi \lVert u \rVert_{H^1}^2$ (@ex:qfrm-point-form), so $Q_U = \{ u \in H^1(\mathbb{R}) : u(0) = 0 \}$, and $-\Delta_U$ is the sum of two copies of the half-line operator $A_D^{+}$ of Chapter 4, on $(0, \infty)$ and on $(-\infty, 0)$.
:::

The Neumann condition on a box needs a form domain larger than $Q_R$. Let $H^1(R)$ be the set of $u \in L^2(R)$ whose distributional derivatives $\partial_j u$ lie in $L^2(R)$.

::: proposition prop:qfrm-neumann-box (The Neumann Laplacian of a box)
Let $R$ be the box of @ex:qfrm-box and, for $k_j \ge 0$, $c_k(x) = \prod_j \nu_{k_j} \cos(k_j \pi x_j / a_j)$ with $\nu_0 = a_j^{-1/2}$ and $\nu_{k_j} = (2/a_j)^{1/2}$ for $k_j \ge 1$, and $\mu_k = \pi^2 \sum_j k_j^2 / a_j^2$.

1. The $c_k$ form a complete orthonormal sequence in $L^2(R)$.
2. $u \in L^2(R)$ lies in $H^1(R)$ if and only if $\sum_k \mu_k |\langle c_k, u \rangle|^2 < \infty$, and then $\int_R |\nabla u|^2 = \sum_k \mu_k |\langle c_k, u \rangle|^2$.
3. The form $\int_R |\nabla u|^2$ on $H^1(R)$ is closed. Its operator, the Neumann Laplacian $-\Delta_R^N$, has the eigenvectors $c_k$ with the eigenvalues $\mu_k$, the lower bound $0$ and compact resolvent.
:::

The proof is @exr:qfrm-neumann-box. The domain of $-\Delta_R^N$ is not written with a boundary condition, yet its functions satisfy $\partial_\nu u = 0$ on the faces: the condition comes out of the form instead of being put in. Such a condition is called natural.

::: check chk:qfrm-dirichlet
1. Let $v = \chi w$ on the L-shape as in @sec:qfrm-opening. Show that $v \in Q_U$: the functions $\chi G_\varepsilon(w)$, with $G_\varepsilon$ as before @lem:qfrm-lattice, are $C^1$ with compact support in $U$, and their gradients converge in $L^2$.
2. Show that $\lambda_1$ of the L-shape lies between $\pi^2 / 2$ and $5\pi^2 / 4$, by @prop:qfrm-domain-inclusion with the rectangle $(-1, 1) \times (0, 1)$ inside it and the square $(-1, 1)^2$ around it.
:::
