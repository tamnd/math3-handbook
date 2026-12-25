---
title: Counting bound states
---

For a Schrödinger operator $H = -\Delta + V$ with $\sigma_{ess}(H) = [0, \infty)$, the negative eigenvalues are the bound states, and $N(0, H)$ counts them. By Glazman's lemma, $N(0, H) \ge N$ once the form is negative on a subspace of dimension $N$. The Coulomb potential has infinitely many bound states, a weak well in one dimension has one, and a weak potential below $c/|x|^2$ in three dimensions has none.

::: theorem thm:mmax-coulomb-infinite (Infinitely many bound states of hydrogen)
The operator $H = -\Delta - 1/|x|$ on $H^2(\mathbb{R}^3)$ has infinitely many negative eigenvalues, and they accumulate at $0$.
:::

::: proof
Fix a real $\varphi \in C_c^\infty(\mathbb{R}^3)$ with support in $\{ 1 < |x| < 2 \}$ and $\lVert \varphi \rVert = 1$, and let $a = \lVert \nabla \varphi \rVert^2$ and $b = \int \varphi^2 / |x| \, dx > 0$. For $R > 0$ let $\varphi_R(x) = R^{-3/2} \varphi(x / R)$. Then $\lVert \varphi_R \rVert = 1$, the support of $\varphi_R$ lies in $\{ R < |x| < 2R \}$, and the change of variables $x = R y$ gives
$$ \langle \varphi_R, H \varphi_R \rangle = \frac{a}{R^2} - \frac{b}{R} \le -\frac{b}{2R} \qquad \text{for } R \ge \frac{2a}{b} . $$
Let $R_0 = 2a/b$ and $R_k = 2^k R_0$. The supports of $\varphi_{R_0}, \varphi_{R_1}, \ldots$ are disjoint, and $H \varphi_{R_k}$ vanishes outside the support of $\varphi_{R_k}$, since $H$ acts by derivatives and multiplication. So for $u = \sum_{k < N} c_k \varphi_{R_k}$,
$$ \langle u, H u \rangle = \sum_{k < N} |c_k|^2 \langle \varphi_{R_k}, H \varphi_{R_k} \rangle \le -\frac{b}{2 R_{N-1}} \lVert u \rVert^2 . $$
The span of $\varphi_{R_0}, \ldots, \varphi_{R_{N-1}}$ lies in $D(H) \subset Q(H)$ and has dimension $N$, so @lem:mmax-glazman gives $N(0, H) \ge N$ for every $N$. By @ex:essp-hydrogen and @thm:essp-schrodinger, $\sigma_{ess}(H) = [0, \infty)$ and the spectrum below $0$ consists of eigenvalues of finite multiplicity that can accumulate only at $0$. Since $\operatorname{ran} E((-\infty, 0))$ has infinite dimension, there are infinitely many of them, and they accumulate at $0$.
:::

The proof gives more: $N(-b/(4R_{N-1}), H) \ge N$, so $N(-E, H)$ grows at least like $\log(1/E)$ as $E \to 0$. The true eigenvalues $-1/(4n^2)$ of @ex:essp-hydrogen, derived in Chapter 10, have the multiplicity $n^2$, so their number grows much faster, like $E^{-3/2}$. The argument works because the potential energy $b/R$ beats the kinetic energy $a/R^2$ at large scales (@fig:mmax-coulomb); a potential that decays faster than $1/|x|^2$ loses there.

::: figure fig:mmax-coulomb {fig=n12-mmax-coulomb width=0.95}
(a) The radial profiles of the trial functions $\varphi_R$ at the scales $R = 1, 2, 4, 8$, each supported in $R < |x| < 2R$, so the supports are disjoint. (b) $R/b$ times the energy $a/R^2 - b/R$, that is $R_0/(2R) - 1$, against $R$ on a log scale. It is negative once $R > a/b$, and at most $-\frac12$ at the scales $R_k = 2^k R_0$ of the proof (dots).
:::

In one dimension any attractive well binds, however weak. Let $V$ be real and bounded with $\int (1 + |x|) |V| \, dx < \infty$ and $c = -\int V \, dx > 0$, and let $H_\lambda = -\frac{d^2}{dx^2} + \lambda V$ for $\lambda > 0$. By @thm:essp-schrodinger, $H_\lambda$ is self-adjoint on $H^2(\mathbb{R})$ with $\sigma_{ess}(H_\lambda) = [0, \infty)$. Its form is $q_\lambda(u) = \lVert u' \rVert^2 + \lambda \int V |u|^2 \, dx$ on $H^1(\mathbb{R})$: the form sum $-\frac{d^2}{dx^2} \dotplus \lambda V$ of @thm:krel-klmn has this form and extends $H_\lambda$ (part 4 of @thm:qfrm-representation), so it is $H_\lambda$. Write $M_0 = \int |V| \, dx$ and $M_1 = \int |x| |V| \, dx$, both finite.

::: proposition prop:mmax-weak-coupling (Weak coupling in one dimension)
For every $\lambda > 0$ the operator $H_\lambda$ has a negative eigenvalue, and its lowest eigenvalue satisfies
$$ E(\lambda) = -\frac{\lambda^2}{4} \Big( \int V \, dx \Big)^2 + O(\lambda^3) \qquad \text{as } \lambda \to 0 . $$ {#eq:mmax-weak-coupling}
:::

::: proof
*The upper bound.* Let $u(x) = e^{-\varepsilon |x|}$ with $\varepsilon > 0$. Then $\lVert u \rVert^2 = 1/\varepsilon$ and $\lVert u' \rVert^2 = \varepsilon$, and since $0 \le 1 - e^{-2\varepsilon |x|} \le 2\varepsilon |x|$, $\int V e^{-2\varepsilon |x|} \, dx = -c - \int V (1 - e^{-2\varepsilon |x|}) \, dx \le -c + 2\varepsilon M_1$. So
$$ \frac{q_\lambda(u)}{\lVert u \rVert^2} \le \varepsilon^2 - \lambda c \varepsilon + 2 \lambda M_1 \varepsilon^2 . $$
For small $\varepsilon$ this is negative, so $\mu_1(H_\lambda) < 0$, and by @thm:mmax-min-max it is an eigenvalue $E(\lambda) = -\kappa^2$ with $\kappa > 0$. The choice $\varepsilon = \lambda c / 2$ gives $E(\lambda) \le -\frac{\lambda^2 c^2}{4} + \frac{\lambda^3 c^2 M_1}{2}$.

*An integral equation.* Let $u \in H^2(\mathbb{R})$ be an eigenfunction for $E(\lambda) = -\kappa^2$, so $-u'' + \kappa^2 u = -\lambda V u$, where $Vu \in L^1 \cap L^2$. By @ex:ftr-four and a change of scale, $G_\kappa(x) = e^{-\kappa |x|} / (2\kappa)$ has $\hat G_\kappa(\xi) = 1/(\kappa^2 + 4\pi^2 \xi^2)$. The Fourier transform of the equation is $(\kappa^2 + 4\pi^2 \xi^2) \hat u = -\lambda \widehat{Vu}$, so $\hat u = -\lambda \hat G_\kappa \widehat{Vu}$, which by @thm:ftr-convolution is the transform of $-\lambda G_\kappa * (Vu)$. Both sides lie in $L^2$, so by @thm:plch-plancherel, with $\rho = \lambda / (2\kappa)$,
$$ u(x) = -\rho \int e^{-\kappa |x - y|} V(y) u(y) \, dy $$ {#eq:mmax-integral-equation}
for almost every $x$, and for every $x$ after changing $u$ on a null set.

*The lower bound.* Let $m = \int |V| |u| \, dy$, which is positive since otherwise $Vu = 0$ and $u = 0$ by @eq:mmax-integral-equation, and let $s = \int V u \, dy$. By @eq:mmax-integral-equation, $|u| \le \rho m$; multiplying by $|V|$ and integrating gives $m \le \rho m M_0$, so $\kappa \le \lambda M_0 / 2$. If $\lambda M_1 \le \frac14$, the upper bound gives $\kappa^2 \ge \frac{\lambda^2 c^2}{8}$, so $\kappa \ge \lambda c / 3$ and $\rho \le 2/c$. Write $e^{-\kappa |x - y|} = 1 - r(x, y)$ with $0 \le r \le \kappa (|x| + |y|)$. Since $\rho \kappa = \lambda / 2$ and $\int |y| |V| |u| \, dy \le \rho m M_1$,
$$ | u(x) + \rho s | \le \frac{\lambda m}{2} \big( |x| + \rho M_1 \big) . $$
Multiply by $V$ and integrate, using $\int V \, dx = -c$, and then multiply by $|V|$ and integrate:
$$ | s - \rho c s | \le \frac{\lambda m M_1}{2} (1 + \rho M_0) , \qquad m \le \rho |s| M_0 + \frac{\lambda m M_1}{2} (1 + \rho M_0) . $$
For $\lambda$ so small that also $\lambda M_1 (1 + 2 M_0 / c) \le 1$, the second inequality gives $m \le 2 \rho |s| M_0$, so $s \ne 0$, and the first gives $|1 - \rho c| \le \lambda \rho M_0 M_1 (1 + \rho M_0) \le C \lambda$ with $C = \frac{2}{c} M_0 M_1 (1 + \frac{2 M_0}{c})$. So $\frac{\lambda c}{2 \kappa} = 1 + O(\lambda)$, that is, $\kappa = \frac{\lambda c}{2} (1 + O(\lambda))$, and $E(\lambda) = -\kappa^2 = -\frac{\lambda^2 c^2}{4} (1 + O(\lambda))$.
:::

For small $\lambda$ the potential $\lambda V$ acts like the point interaction $-\lambda c \, \delta$, and @eq:mmax-weak-coupling is the bound state $-\alpha^2/4$ of @ex:krel-delta-bound-state with $\alpha = -\lambda c$. The eigenvalue is of order $\lambda^2$, not $\lambda$, since $0$ is not an eigenvalue of $H_0$ and first-order perturbation theory does not apply. @fig:mmax-weak-coupling compares the two for a square well.

::: figure fig:mmax-weak-coupling {fig=n12-mmax-weak-coupling width=0.95}
(a) The square well $V = -\mathbf{1}_{(-1, 1)}$, with $\int V = -2$, and the even bound state of $-\frac{d^2}{dx^2} + \lambda V$ for $\lambda = 0.5$. (b) The eigenvalue $E(\lambda) = -\kappa^2$, from $k \tan k = \kappa$ and $k^2 + \kappa^2 = \lambda$, against $\lambda \in [0, 1]$, with the weak coupling value $-\lambda^2$ (dashed).
:::

In three dimensions a weak potential need not bind. Let $V$ be real and $|V(x)| \le c / |x|^2$, and let $\lambda c < \frac14$. By @thm:krel-hardy with $n = 3$, $\lambda \int |V| |u|^2 \, dx \le 4 \lambda c \lVert \nabla u \rVert^2$ for $u \in H^1(\mathbb{R}^3)$. So @thm:krel-klmn defines $H = -\Delta \dotplus \lambda V$ with the form domain $H^1(\mathbb{R}^3)$, and its form satisfies
$$ q(u) \ge (1 - 4 \lambda c) \lVert \nabla u \rVert^2 \ge 0 . $$
By @thm:mmax-min-max, $\inf \sigma(H) = \mu_1(H) \ge 0$, and $H$ has no negative eigenvalues. In one and two dimensions, by contrast, every attractive well binds (@exr:mmax-two-dimensions).

::: check chk:mmax-bound-states
1. In the proof of @thm:mmax-coulomb-infinite, why may one not take the trial functions $\varphi_{R_k}$ with overlapping supports and keep the same estimate?
2. For $V = -\mathbf{1}_{(-1, 1)}$, what does @eq:mmax-weak-coupling predict for $E(0.01)$?
:::
