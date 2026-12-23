---
title: The Dirichlet Laplacian
---

Let $U \subset \mathbb{R}^n$ be a nonempty open set. The operator $-\Delta$ on $C_c^\infty(U)$ is symmetric in $L^2(U)$ with $\langle u, -\Delta u \rangle = \int_U |\nabla u|^2 \ge 0$, so it has a Friedrichs extension.

::: definition def:qfrm-dirichlet-laplacian (Dirichlet Laplacian)
The **Dirichlet Laplacian** $-\Delta_U$ of an open set $U \subset \mathbb{R}^n$ is the Friedrichs extension of $-\Delta$ on $C_c^\infty(U)$. Its form domain is written $Q_U$, and its closed form $q_U$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
For $U = \mathbb{R}^n$, $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$ is essentially self-adjoint with closure $-\Delta$ on $H^2(\mathbb{R}^n)$ (@prop:sadj-laplacian), so by @prop:sadj-maximal $-\Delta_{\mathbb{R}^n}$ is this closure, the multiplier $4\pi^2 |\xi|^2$ (@prop:spub-laplacian). Part 3 of @thm:qfrm-representation gives $Q_{\mathbb{R}^n} = H^1(\mathbb{R}^n)$ with $q(u) = \int 4\pi^2 |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2$.

For general $U$ extend each $u \in C_c^\infty(U)$ by $0$; its form norm is that of $-\Delta_{\mathbb{R}^n}$. So $Q_U$ is the closure of $C_c^\infty(U)$ in $H^1(\mathbb{R}^n)$ (@def:tdis-sobolev), and $q_U(u) = \int |\nabla u|^2$ on it. Its elements vanish almost everywhere outside $U$, as $L^2$ limits of functions that do, so restriction to $U$ identifies $Q_U$ with a subspace of $L^2(U)$; we pass freely between the two pictures. By part 3 of @thm:qfrm-friedrichs, with $S^*$ the operator $-\Delta$ on the $v \in L^2(U)$ whose distributional Laplacian lies in $L^2(U)$,
$$ D(-\Delta_U) = \{ v \in Q_U : \Delta v \in L^2(U) \} , \qquad -\Delta_U v = -\Delta v . $$ {#eq:qfrm-dirichlet-domain}
So "$u = 0$ on the boundary" means that $u$ is an energy limit of functions with compact support in $U$, with no smoothness of the boundary needed. On the L-shape the domain contains the $v$ of @sec:qfrm-opening (@chk:qfrm-dirichlet).

## Bounded sets

::: lemma lem:qfrm-compact-embedding (Compact embedding)
Let $U$ be bounded. Then the inclusion of $Q_U$, with the form norm, into $L^2(U)$ is compact.
:::

::: proof
We check @thm:lsp-kolmogorov-riesz with $p = 2$ for the unit ball $\mathcal{F}$ of $Q_U$, as functions on $\mathbb{R}^n$. It is bounded in $L^2$, and vanishes outside the bounded set $U$. For the translates, the transform of $\tau_h u - u$ is $(e^{-2\pi i h \cdot \xi} - 1) \hat u$, and $|e^{-2\pi i h \cdot \xi} - 1| \le 2\pi |h| |\xi|$, so by Plancherel's theorem
$$ \lVert \tau_h u - u \rVert^2 \le 4\pi^2 |h|^2 \int |\xi|^2 |\hat u|^2 \, d\xi = |h|^2 \int |\nabla u|^2 \le |h|^2 . $$
So $\mathcal{F}$ is totally bounded in $L^2(\mathbb{R}^n)$, and hence in $L^2(U)$.
:::

::: theorem thm:qfrm-dirichlet-compact (Eigenfunctions of a bounded set)
Let $U$ be bounded. Then $-\Delta_U$ has compact resolvent. There is a complete orthonormal sequence $(e_k)$ in $L^2(U)$ with $-\Delta_U e_k = \lambda_k e_k$ and $0 < \lambda_1 \le \lambda_2 \le \cdots \to \infty$, and
$$ \lambda_1 = \min \Big\{ \int |\nabla u|^2 : u \in Q_U , \ \lVert u \rVert = 1 \Big\} , $$
attained at $u = e_1$. If $U$ lies between two parallel hyperplanes at distance $a$, then $\lambda_1 \ge \pi^2 / a^2$.
:::

::: proof
The resolvent $G = (1 - \Delta_U)^{-1}$ is the $G$ of the proof of @thm:qfrm-representation, with $\lVert G f \rVert_q \le \lVert f \rVert$, so by @lem:qfrm-compact-embedding it is compact. @thm:spub-compact-resolvent gives the eigenvectors, and part 1 of @thm:qfrm-representation the formula for $\lambda_1$, with $q_U(e_1) = \langle e_1, -\Delta_U e_1 \rangle = \lambda_1$.

Move $U$ into $\{ 0 < x_1 < a \}$. For $u \in C_c^\infty(U)$ and fixed $x' = (x_2, \ldots, x_n)$, @ex:qfrm-friedrichs-interval, scaled, gives $\int_0^a |\partial_1 u|^2 \, dx_1 \ge \frac{\pi^2}{a^2} \int_0^a |u|^2 \, dx_1$. Integrating over $x'$ gives $q_U(u) \ge \frac{\pi^2}{a^2} \lVert u \rVert^2$ on the form core $C_c^\infty(U)$, so $\lambda_1 \ge \pi^2 / a^2$. A bounded $U$ lies between two such hyperplanes, so $\lambda_1 > 0$.
:::

::: proposition prop:qfrm-domain-inclusion (Domain monotonicity)
Let $U \subset V$ be open. Extension by $0$ maps $Q_U$ into $Q_V$, with $q_V(u) = q_U(u)$, and $\inf \sigma(-\Delta_V) \le \inf \sigma(-\Delta_U)$.
:::

The proof is @exr:qfrm-domain-inclusion. Chapter 9 extends the inequality to every eigenvalue by the min-max principle.

::: example ex:qfrm-box (A box)
Let $R = (0, a_1) \times \cdots \times (0, a_n)$ and, for $k = (k_1, \ldots, k_n)$ with $k_j \ge 1$,
$$ e_k(x) = \prod_{j=1}^n \sqrt{2 / a_j} \, \sin(k_j \pi x_j / a_j) , \qquad \lambda_k = \pi^2 \sum_{j=1}^n \frac{k_j^2}{a_j^2} . $$
Each factor is an $H^1$ limit of functions $\varphi_{j, m} \in C_c^\infty(0, a_j)$ (@ex:qfrm-friedrichs-interval), and the products $\prod_j \varphi_{j, m}(x_j) \in C_c^\infty(R)$ converge to $e_k$ in $H^1$. So $e_k \in Q_R$, and $e_k \in D(-\Delta_R)$ by @eq:qfrm-dirichlet-domain. The $e_k$ are complete. If $f \perp e_k$ for all $k$, then by Fubini's theorem $x_1 \mapsto \int f(x_1, x') \prod_{j \ge 2} \sin(k_j \pi x_j / a_j) \, dx'$ is orthogonal to every $\sin(k_1 \pi x_1 / a_1)$. So it vanishes by the completeness of the sine series (@ex:spub-dirichlet-interval, scaled to $(0, a_1)$), and induction on $n$ gives $f = 0$. For the unit square the eigenvalues are $\pi^2 (j^2 + k^2)$ (@fig:qfrm-dirichlet-square).
:::

::: figure fig:qfrm-dirichlet-square {fig=n12-qfrm-dirichlet-square width=0.95}
The first six Dirichlet eigenfunctions $\sin j\pi x \sin k\pi y$ of the unit square, for $(j, k) = (1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)$, with the eigenvalue $\pi^2 (j^2 + k^2)$ under each square, the signs in two colours and the nodal lines in black.
:::

::: example ex:qfrm-disk (The disk, named)
For the unit disk, separation of variables gives the eigenfunctions $J_m(j_{m,k} r) \cos m\theta$ and $J_m(j_{m,k} r) \sin m\theta$, with $j_{m,k}$ the $k$-th positive zero of the Bessel function $J_m$, and the eigenvalues $j_{m,k}^2$; we do not prove it. The first is $j_{0,1}^2 \approx 5.7832$, below the value $2\pi$ of the square of the same area. By the inequality of Faber and Krahn the disk has the smallest first eigenvalue among regions of the same area.
:::

::: example ex:qfrm-punctured (Space minus a point)
Let $U = \mathbb{R}^n \setminus \{0\}$ with $n \ge 2$, so $L^2(U) = L^2(\mathbb{R}^n)$. Choose $\eta_\varepsilon \in C_c^\infty(\mathbb{R}^n)$ with $0 \le \eta_\varepsilon \le 1$, $\eta_\varepsilon = 1$ near $0$, support in the ball of radius $\varepsilon$, and $\int |\nabla \eta_\varepsilon|^2 \to 0$. For $n \ge 3$ fix a smooth $\eta$ with support in the unit ball, $0 \le \eta \le 1$ and $\eta = 1$ near $0$, and take $\eta_\varepsilon(x) = \eta(x / \varepsilon)$, with $\int |\nabla \eta_\varepsilon|^2 = \varepsilon^{n-2} \int |\nabla \eta|^2$. For $n = 2$ take $\eta_\varepsilon(x) = \psi(\log |x| / \log \varepsilon)$ for $\varepsilon < 1$, where $\psi$ is smooth, $0$ on $(-\infty, 1]$ and $1$ on $[2, \infty)$. Then $\eta_\varepsilon = 1$ for $|x| \le \varepsilon^2$, $|\nabla \eta_\varepsilon| \le \lVert \psi' \rVert_\infty / (|x| \log(1/\varepsilon))$, and
$$ \int |\nabla \eta_\varepsilon|^2 \le \frac{\lVert \psi' \rVert_\infty^2}{\log^2 (1/\varepsilon)} \int_{\varepsilon^2 < |x| < \varepsilon} \frac{dx}{|x|^2} = \frac{2\pi \lVert \psi' \rVert_\infty^2}{\log (1/\varepsilon)} \to 0 . $$
For $\varphi \in C_c^\infty(\mathbb{R}^n)$, the function $(1 - \eta_\varepsilon) \varphi$ lies in $C_c^\infty(U)$, and $\eta_\varepsilon \varphi \to 0$ in $H^1$, since $\lVert \nabla(\eta_\varepsilon \varphi) \rVert \le \lVert \nabla \varphi \rVert_\infty \lVert \eta_\varepsilon \rVert + \lVert \varphi \rVert_\infty \lVert \nabla \eta_\varepsilon \rVert$. So $Q_U$ contains the form core $C_c^\infty(\mathbb{R}^n)$, $Q_U = H^1(\mathbb{R}^n)$, and by @thm:qfrm-representation $-\Delta_U = -\Delta_{\mathbb{R}^n}$: a membrane does not feel a point. For $n = 1$ this fails: $u(0)$ is continuous on $H^1(\mathbb{R})$ (@ex:qfrm-point-form), so $Q_U$ lies in $\{ u \in H^1(\mathbb{R}) : u(0) = 0 \}$. It is all of this set, since by @exr:qfrm-half-line-friedrichs the restriction of such a $u$ to each half-line is an $H^1$ limit of test functions on that half-line. So $-\Delta_U$ is the sum of two copies of the half-line operator $A_D^{+}$ of Chapter 4.
:::

The Neumann condition needs a larger form domain. Let $H^1(R)$ be the set of $u \in L^2(R)$ whose distributional derivatives $\partial_j u$ lie in $L^2(R)$.

::: proposition prop:qfrm-neumann-box (The Neumann Laplacian of a box)
Let $R$ be the box of @ex:qfrm-box and, for $k_j \ge 0$, $c_k(x) = \prod_j \nu_j \cos(k_j \pi x_j / a_j)$ with $\nu_j = a_j^{-1/2}$ for $k_j = 0$ and $\nu_j = (2/a_j)^{1/2}$ for $k_j \ge 1$, and $\mu_k = \pi^2 \sum_j k_j^2 / a_j^2$.

1. The $c_k$ form a complete orthonormal sequence in $L^2(R)$.
2. $u \in L^2(R)$ lies in $H^1(R)$ if and only if $\sum_k \mu_k |\langle c_k, u \rangle|^2 < \infty$, and then $\int_R |\nabla u|^2 = \sum_k \mu_k |\langle c_k, u \rangle|^2$.
3. The form $\int_R |\nabla u|^2$ on $H^1(R)$ is closed. Its operator, the Neumann Laplacian $-\Delta_R^N$, has the eigenvectors $c_k$ with the eigenvalues $\mu_k$, the lower bound $0$ and compact resolvent.
:::

The proof is @exr:qfrm-neumann-box. The form has no boundary condition, yet $D(-\Delta_R^N)$ satisfies $\partial_\nu u = 0$ on the faces, a natural condition.

To cut off the small values of a real function we use, for $\varepsilon > 0$,
$$ G_\varepsilon(s) = \operatorname{sign}(s) \, g_\varepsilon(|s|) , \qquad g_\varepsilon(r) = \begin{cases} 0 , & r \le \varepsilon , \\ (r - \varepsilon)^2 / (2\varepsilon) , & \varepsilon \le r \le 2\varepsilon , \\ r - \frac32 \varepsilon , & r \ge 2\varepsilon . \end{cases} $$ {#eq:qfrm-cutoff}
Then $G_\varepsilon$ is $C^1$ with $0 \le G_\varepsilon' \le 1$, $G_\varepsilon = 0$ on $[-\varepsilon, \varepsilon]$, and $|G_\varepsilon(s) - s| \le 2\varepsilon$.

::: check chk:qfrm-dirichlet
1. Let $v = \chi w$ on the L-shape as in @sec:qfrm-opening. Show that $v \in Q_U$: the functions $\chi G_\varepsilon(w)$, with $G_\varepsilon$ of @eq:qfrm-cutoff, are $C^1$ with compact support in $U$, and their gradients converge in $L^2$.
2. Show that $\lambda_1$ of the L-shape lies between $\pi^2 / 2$ and $5\pi^2 / 4$, by @prop:qfrm-domain-inclusion with the rectangle $(-1, 1) \times (0, 1)$ inside it and the square $(-1, 1)^2$ around it.
:::
