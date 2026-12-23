---
title: Exercises
---

::: exercise exr:essp-projection {level=1}
Let $P$ be an orthogonal projection. Find $\sigma(P)$, $\sigma_d(P)$ and $\sigma_{ess}(P)$ when the range and the kernel of $P$ have finite or infinite dimension, in all four cases.
:::

::: exercise exr:essp-compact {level=1}
Let $T$ be compact and self-adjoint on an infinite-dimensional space. Show that $\sigma_{ess}(T) = \{0\}$, first from @thm:essp-weyl and then from part 2 of @prop:essp-characterization and the eigenvalues of $T$.
:::

::: exercise exr:essp-multiplication {level=1}
Let $A = M_x$ on $L^2(0, 1)$ and $\lambda \in [0, 1]$. Show that $x_n = \sqrt n \, \chi_{I_n}$, with $I_n$ an interval of length $\frac1n$ in $[0, 1]$ that contains $\lambda$, is a singular Weyl sequence for $\lambda$. Deduce that $\sigma_{ess}(A) = [0, 1]$.
:::

::: exercise exr:essp-free-band {level=1}
Let $v = 0$ in @eq:essp-jacobi. Show that $\sigma(H) = [-2, 2]$ in three ways: from $H(\theta) = 2 \cos\theta$, from $\Delta(E) = E$, and from @ex:essp-period-two with $a = 0$.
:::

::: exercise exr:essp-characterization {level=2}
Prove @prop:essp-characterization. For part 1, use parts 1 and 2 of @prop:spub-spectrum-support and shrink $\varepsilon$ until $E((\lambda - \varepsilon, \lambda + \varepsilon)) = E(\{\lambda\})$. For part 3, show that the set of $\lambda$ in part 2 is closed.
:::

::: exercise exr:essp-compact-resolvent {level=2}
Prove @cor:essp-compact-resolvent with @thm:spub-compact-resolvent. If $\sigma_{ess}(A) = \emptyset$, cover $[-n, n]$ by finitely many intervals as in part 2 of @prop:essp-characterization, and show that $E([-n, n])$ has finite rank. Then build a complete orthonormal sequence of eigenvectors.
:::

::: exercise exr:essp-confining {level=2}
Prove @thm:essp-confining with the steps after its statement. Show that a bounded set in $Q(q)$ that satisfies @eq:essp-tails and the bound on translates is totally bounded in $L^2(\mathbb{R}^n)$, and deduce that $(H + c + 1)^{-1/2}$ and so $(H + c + 1)^{-1}$ is compact.
:::

::: exercise exr:essp-fredholm {level=2}
Prove @prop:essp-fredholm. For $\lambda \in \sigma_d(A)$, show that the range of $A - \lambda$ is $\operatorname{ran} E(\{\lambda\})^\perp$ with the spectral theorem. For $\lambda \in \sigma_{ess}(A)$ with $\ker(A - \lambda)$ finite-dimensional, take a singular Weyl sequence orthogonal to $\ker(A - \lambda)$, and show that the range of $A - \lambda$ cannot be closed.
:::

::: exercise exr:essp-sech-one {level=2}
Let $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$. Check that $u = (\tanh x - ik) e^{ikx}$ solves $H u = k^2 u$, and that $\operatorname{sech} x$ is the only eigenfunction with a negative eigenvalue. Compare $u$ at $x \to \pm\infty$, and show that the well does not reflect waves: there is no term $e^{-ikx}$ on either side.
:::

::: exercise exr:essp-sech-family {level=3}
Let $H_n = -\frac{d^2}{dx^2} - n(n + 1) \operatorname{sech}^2 x$ and $a_n = \frac{d}{dx} + n \tanh x$. Show that $a_n^* a_n = H_n + n^2$ and $a_n a_n^* = H_{n-1} + n^2$, and that the kernel of $a_n$ is spanned by $\operatorname{sech}^n x$. Deduce by induction that $\sigma_d(H_n) = \{ -1, -4, \ldots, -n^2 \}$, each eigenvalue simple, and $\sigma_{ess}(H_n) = [0, \infty)$.
:::

::: exercise exr:essp-step {level=3}
Let $V = -\chi_{(0, \infty)}$ on $\mathbb{R}$. Show that $M_V$ has relative bound $0$ with respect to $H_0 = -\frac{d^2}{dx^2}$, but that $\sigma_{ess}(H_0 + V) = [-1, \infty)$. Use Weyl sequences at $+\infty$ and $H_0 + V \ge -1$. Why is $M_V$ not relatively compact with respect to $H_0$?
:::

::: exercise exr:essp-jacobi-limit {level=3}
Let $(H u)(n) = a_n u(n + 1) + a_{n-1} u(n - 1) + b_n u(n)$ on $\ell^2(\mathbb{Z})$ with real $a_n \to 1$ and $b_n \to b$ as $|n| \to \infty$. Show that $H$ differs from $H_b = H_{free} + b$ by a compact operator, and that $\sigma_{ess}(H) = [b - 2, b + 2]$. Do the same on $\ell^2(\mathbb{N})$, by comparing $H_{free}$ on $\ell^2(\mathbb{Z})$ with its restrictions to the two half-lines.
:::

::: exercise exr:essp-kronig-limit {level=3}
In the Kronig-Penney model with $\alpha > 0$, let $f(k) = \cos k + \frac{\alpha}{2k} \sin k$. Show that the $k \in ((m - 1)\pi, m\pi]$ with $|f(k)| \le 1$ include $m\pi$ and lie in $[m\pi - \varepsilon_m(\alpha), m\pi]$ with $\varepsilon_m(\alpha) \to 0$ as $\alpha \to \infty$. So the bands shrink to the energies $m^2 \pi^2$, the Dirichlet eigenvalues of $(0, 1)$. Explain this with the condition $u(n) = 0$ in the limit.
:::

::: exercise exr:essp-period-three {level=3}
Let $p = 3$. Write out $H(\theta)$, check part 1 of @thm:essp-floquet-bloch directly, and show that $\det (E - H(\theta)) = \Delta(E) - 2 \cos\theta$ with $\Delta(E) = (E - v_0)(E - v_1)(E - v_2) - (E - v_0) - (E - v_1) - (E - v_2)$. For $v = (0, 0, c)$, show that the bands touch for $c = 0$, and that for $c \ne 0$ there are three bands separated by two gaps. A root of $\Delta \mp 2$ is double exactly when $H(0)$ or $H(\pi)$ has a double eigenvalue.
:::

::: exercise exr:essp-weyl-form {level=4 source=weyl1909}
Weyl [@weyl1909] studied the set of limit points of the spectrum of a bounded self-adjoint $A$, together with its eigenvalues of infinite multiplicity. He proved that this set does not change when a compact self-adjoint operator is added.

1. Show that this set is $\sigma_{ess}(A)$, and deduce Weyl's result from @thm:essp-weyl.
2. Let $r_1, r_2, \ldots$ list the rationals in $[0, 1]$, and let $D$ be diagonal with the eigenvalues $r_j$. Show that $\sigma_{ess}(D) = \sigma_{ess}(M_x) = [0, 1]$ on $L^2(0, 1)$, although $D$ has an orthonormal basis of eigenvectors and $M_x$ has no eigenvalue.
3. Weyl also proved that $D$ can be chosen so that $M_x - U D U^{-1}$ is compact for a unitary $U$. Explain why this does not contradict @thm:essp-weyl.
:::

::: exercise exr:essp-kronig-wells {level=4 source=kronigpenney1931}
Kronig and Penney [@kronigpenney1931] took barriers of height $V_0$ and width $b$ in each period $1$.

1. For $0 < E < V_0$ with $k = \sqrt E$ and $\kappa = \sqrt{V_0 - E}$, show that
$$ \Delta(E) = 2 \cos (k(1 - b)) \cosh (\kappa b) + \frac{\kappa^2 - k^2}{k \kappa} \sin (k(1 - b)) \sinh (\kappa b) . $$
2. Let $b \to 0$ with $V_0 b = \alpha$ fixed, and show that $\Delta(E) \to 2 \cos k + \frac{\alpha}{k} \sin k$, which gives @eq:essp-kronig-penney.
3. In the limit model, show that there is no spectrum below $0$ for $\alpha \ge 0$, and that for $\alpha < 0$ the lowest band starts at $-\kappa^2 < 0$ with $2 \cosh \kappa + \frac{\alpha}{\kappa} \sinh \kappa = 2$.
:::

::: exercise exr:essp-box-sech {level=2 compute=true}
With `BoxEigenvalues` of `examples/N12/essential`, compute the four lowest eigenvalues of $-\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$ on $(-L, L)$ with $h = 10^{-3}$ for $L = 5, 10, 20, 40$. Show that the first two converge to $-4$ and $-1$, and compare the others with $\big( \frac{m\pi}{2(L - 3/2)} \big)^2$, $m = 1, 2$. Use the solutions $(3 \tanh^2 x - 3ik \tanh x - 1 - k^2) e^{ikx}$ to explain the number $\frac32$.
:::

::: exercise exr:essp-lean-compact {level=2 lean=true}
Prove in Lean with Mathlib that for continuous linear maps $S$, $T$ on a normed space over $\mathbb{C}$, if $S$ and $T - S$ are compact then $T$ is compact, with `IsCompactOperator.add`. Then show that "$C - A$ is compact" is a transitive relation. By @thm:essp-weyl the essential spectrum is the same for all bounded self-adjoint operators in one class of this relation.
:::

## Talk about it

- The essential spectrum is stable, the discrete spectrum is not. Which one does an experiment measure, and which one does a computer find?
- A potential that decays does not move $[0, \infty)$, a growing one removes it, a periodic one cuts gaps into it. What does a potential that grows on one side and decays on the other do?
- Project: with `Bands` of `examples/N12/essential`, compute the bands of $v(n) = 2 \cos (2\pi n q/p)$ for the fractions $q/p$ with $p \le 30$, and draw them against $q/p$. Compare the picture with the almost Mathieu operator named in @sec:essp-periodic.
