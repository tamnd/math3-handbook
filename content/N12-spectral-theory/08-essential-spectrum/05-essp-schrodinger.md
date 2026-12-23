---
title: Schrödinger operators that decay
---

We write $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$ if for every $\varepsilon > 0$ there is a splitting $V = V_1 + V_2$ with $V_1 \in L^2(\mathbb{R}^n)$ and $\lVert V_2 \rVert_\infty \le \varepsilon$. A bounded $V$ with $V(x) \to 0$ as $|x| \to \infty$ is of this kind: take $V_1 = V \chi_{|x| < R}$ for large $R$. Let $\hat g_\gamma(\xi) = (4\pi^2 |\xi|^2 + \gamma^2)^{-1}$ for $\gamma > 0$. For $n \le 3$ it is in $L^2(\mathbb{R}^n)$, and the change of variables $\xi = \gamma \eta$ gives $\lVert \hat g_\gamma \rVert_2 = \gamma^{n/2 - 2} \lVert \hat g_1 \rVert_2$.

::: lemma lem:essp-local-compact (Decaying potentials are relatively compact)
Let $n \le 3$ and $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$. Then $D(H_0) \subset D(M_V)$, the relative bound of $M_V$ with respect to $H_0$ is $0$, and $M_V$ is relatively compact with respect to $H_0$.
:::

::: proof
*Step 1: the resolvent is smoothing.* Let $f \in L^2$ and $u = (H_0 + \gamma^2)^{-1} f$, so $\hat u = \hat g_\gamma \hat f$. By the Cauchy-Schwarz inequality and Plancherel's theorem, $\lVert \hat u \rVert_1 \le \lVert \hat g_\gamma \rVert_2 \lVert f \rVert$. By @thm:plch-plancherel, $u$ is the inverse transform of $\hat u$, and $\mathcal{F}^{-1} g(x) = (\mathcal{F} g)(-x)$. Since $\hat u \in L^1 \cap L^2$, part 2 of @thm:plch-plancherel gives $u(x) = \int \hat u(\xi) e^{2\pi i x \xi} \, d\xi$ for almost every $x$. So $u$ has a continuous version with $\lVert u \rVert_\infty \le \lVert \hat g_\gamma \rVert_2 \lVert f \rVert$, and for $h \in \mathbb{R}^n$
$$ \sup_x |u(x + h) - u(x)| \le \int |e^{2\pi i h \xi} - 1| \, \hat g_\gamma |\hat f| \, d\xi \le \omega(h) \lVert f \rVert , \qquad \omega(h) = \lVert (e^{2\pi i h \xi} - 1) \hat g_\gamma \rVert_2 . $$ {#eq:essp-smoothing}
By dominated convergence, $\omega(h) \to 0$ as $h \to 0$.

*Step 2: the relative bound.* Let $\varepsilon = 1$ in the splitting. For $u \in D(H_0)$, Step 1 gives $\lVert V u \rVert \le \lVert V_1 \rVert_2 \lVert u \rVert_\infty + \lVert u \rVert \le \lVert V_1 \rVert_2 \gamma^{n/2 - 2} \lVert \hat g_1 \rVert_2 (\lVert H_0 u \rVert + \gamma^2 \lVert u \rVert) + \lVert u \rVert$. So $D(H_0) \subset D(M_V)$, and the factor of $\lVert H_0 u \rVert$ tends to $0$ as $\gamma \to \infty$, since $n/2 - 2 < 0$.

*Step 3: $V \in L^2$.* Let $\gamma = 1$ and $\mathcal{F} = \{ V u : u = (H_0 + 1)^{-1} f, \ \lVert f \rVert \le 1 \}$. We check the three conditions of @thm:lsp-kolmogorov-riesz with $p = 2$. By Step 1, $\lVert V u \rVert \le \lVert V \rVert_2 \lVert \hat g_1 \rVert_2$, and $\int_{|x| > R} |V u|^2 \le \lVert \hat g_1 \rVert_2^2 \int_{|x| > R} |V|^2 \to 0$ uniformly in $f$. With $\tau_h w(x) = w(x + h)$,
$$ \tau_h (V u) - V u = (\tau_h V)(\tau_h u - u) + (\tau_h V - V) u , \qquad \lVert \tau_h (V u) - V u \rVert \le \lVert V \rVert_2 \, \omega(h) + \lVert \tau_h V - V \rVert_2 \lVert \hat g_1 \rVert_2 . $$
By Plancherel's theorem $\lVert \tau_h V - V \rVert_2 = \lVert (e^{2\pi i h \xi} - 1) \hat V \rVert_2$, which tends to $0$ by dominated convergence. So $\mathcal{F}$ is totally bounded, and $V (H_0 + 1)^{-1}$ is compact.

*Step 4: the general case.* Let $\varepsilon > 0$ and $V = V_1 + V_2$ as above. By Step 3 the image of the unit ball under $V_1 (H_0 + 1)^{-1}$ is covered by finitely many balls of radius $\varepsilon$. Since $\lVert V_2 (H_0 + 1)^{-1} \rVert \le \varepsilon$, the balls with the same centers and radius $2\varepsilon$ cover the image under $V (H_0 + 1)^{-1}$. So $V (H_0 + 1)^{-1}$ is compact, and so is $V (H_0 - i)^{-1} = V (H_0 + 1)^{-1} \cdot (H_0 + 1)(H_0 - i)^{-1}$.
:::

::: theorem thm:essp-schrodinger (Essential spectrum of decaying potentials)
Let $n \le 3$ and let $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$ be real. Then $H = -\Delta + V$ is self-adjoint on $H^2(\mathbb{R}^n)$ and bounded below, and $\sigma_{ess}(H) = [0, \infty)$. The spectrum of $H$ in $(-\infty, 0)$ consists of eigenvalues of finite multiplicity, which can accumulate only at $0$.
:::

::: proof
By the lemma, $M_V$ is symmetric with relative bound $0$, so $H$ is self-adjoint on $D(H_0) = H^2(\mathbb{R}^n)$ and bounded below by @thm:krel-kato-rellich. For $n = 3$ this is @thm:krel-kato. By the lemma and part 2 of @thm:essp-weyl, $\sigma_{ess}(H) = \sigma_{ess}(H_0) = [0, \infty)$ (@ex:essp-parts). So every point of $\sigma(H) \cap (-\infty, 0)$ is in $\sigma_d(H)$. By part 3 of @prop:essp-characterization, a limit point of these eigenvalues lies in $[0, \infty)$, and it lies in $(-\infty, 0]$ as a limit of negative numbers. Since $H$ is bounded below, each interval $(-\infty, -\delta]$ with $\delta > 0$ holds only finitely many of them.
:::

The sech² wells of @sec:essp-opening are bounded and in $L^2(\mathbb{R})$, so their spectrum is $[0, \infty)$ together with negative eigenvalues of finite multiplicity, which can accumulate only at $0$. For $-n(n + 1) \operatorname{sech}^2 x$ there are exactly $n$ of them (@exr:essp-sech-family).

::: example ex:essp-hydrogen (Hydrogen)
Let $V(x) = -1/|x|$ in $\mathbb{R}^3$. For $R > 0$ let $V_1 = V \chi_{|x| < R}$ and $V_2 = V \chi_{|x| \ge R}$. Then $\lVert V_1 \rVert_2^2 = 4\pi R$ by polar coordinates and $\lVert V_2 \rVert_\infty = 1/R$. So $V \in L^2 + L^\infty_\varepsilon$, and $\sigma_{ess}(-\Delta - 1/|x|) = [0, \infty)$. Chapter 10 finds the negative eigenvalues $-\frac{1}{4k^2}$ for $k \ge 1$, with multiplicity $k^2$. They accumulate at $0$, as the theorem allows (@fig:essp-coulomb).
:::

::: figure fig:essp-coulomb {fig=n12-essp-coulomb width=0.95}
(a) The potential $-1/r$ against $r = |x|$, with the levels $-\frac{1}{4k^2}$ for $k = 1, \ldots, 8$, which crowd under $0$. (b) The same levels as dots on the energy axis, against the essential spectrum $[0, \infty)$, thick. The multiplicity $k^2$ grows while the levels approach $0$.
:::

For an atom with $N$ electrons and the nuclear charge $Z$, the operator is $H = \sum_j (-\Delta_j - Z/|x_j|) + \sum_{i < j} 1/|x_i - x_j|$ in $L^2(\mathbb{R}^{3N})$. The potentials do not decay in all directions of $\mathbb{R}^{3N}$: the term $Z/|x_1|$ stays large when only the other electrons move away. The theorem of Hunziker, van Winter and Zhislin states that $\sigma_{ess}(H) = [\Sigma, \infty)$, where $\Sigma$ is the lowest energy of the ion with $N - 1$ electrons. Volume C14 treats it.

::: check chk:essp-schrodinger
1. Is $V(x) = (1 + |x|)^{-1/4}$ in $L^2(\mathbb{R}^3) + L^\infty_\varepsilon(\mathbb{R}^3)$? Is it in $L^2(\mathbb{R}^3)$?
2. Let $V = c \chi_{[-1, 1]}$ on $\mathbb{R}$ with $c > 0$. Why is $\sigma(H) = [0, \infty)$?
:::
