---
title: Exercises
---

::: exercise exr:ston-multiplication-generator {level=1}
Let $g$ be a real measurable function on a σ-finite measure space $(X, \mu)$, and let $U(t)$ be multiplication by $e^{itg}$ on $L^2(X, \mu)$. Show directly that $U$ is a strongly continuous unitary group, with generator $M_g$ on the maximal domain $\{ u : g u \in L^2 \}$.
:::

::: exercise exr:ston-weyl-relations {level=1}
Let $Q = M_x$ on its maximal domain in $L^2(\mathbb{R})$ and $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$. Find $e^{itQ}$ and $e^{isP}$, and prove the Weyl relation $e^{isP} e^{itQ} = e^{ist} e^{itQ} e^{isP}$ for all real $s$ and $t$. Differentiate it at $s = t = 0$, applied to $u \in \mathcal{S}(\mathbb{R})$, to recover the commutation relation $(P Q - Q P) u = -i u$ of @eq:ubd-ccr.
:::

::: exercise exr:ston-oscillator-period {level=1}
Let $\bar H$ be the oscillator of @prop:spub-oscillator, with the eigenvalues $2\pi(2n + 1)$ and the Hermite functions $e_n$, and let $(\Pi u)(x) = u(-x)$. Show that $e_n(-x) = (-1)^n e_n(x)$, and deduce that $e^{-i\bar H/4} = -i \Pi$ and $e^{-i\bar H/2} = -I$. So the group $e^{-it\bar H}$ has period $1$, and period $\frac12$ up to the phase $-1$. What is $e^{-i\bar H/4} u$ for $u(x) = e^{-\pi(x - a)^2}$?
:::

::: exercise exr:ston-dilation-unitary {level=1}
Let $(U(\theta) f)(x) = e^{n\theta/2} f(e^\theta x)$ on $L^2(\mathbb{R}^n)$. Show that $U(\theta)$ is unitary, that $U(\theta + \varphi) = U(\theta) U(\varphi)$, and that $U(\theta)^{-1} = U(-\theta)$. For $g(x) = e^{-\pi |x|^2}$, show that $\langle g, U(\theta) g \rangle / \lVert g \rVert^2 = (\cosh \theta)^{-n/2}$.
:::

::: exercise exr:ston-exp-multiplication {level=2}
Let $\mathcal{H}$ be separable. Prove @prop:ston-exp again, from @thm:spub-multiplication-form and @exr:ston-multiplication-generator: reduce to $A = M_g$ on $L^2(X, \mu)$, and check that each of the three parts is invariant under a unitary change of space.
:::

::: exercise exr:ston-spectral-mapping {level=2}
Prove @prop:ston-spectral-mapping. If $z$ is in the $E$-essential range of $f$, find unit vectors $x$ with $\lVert (f(A) - z) x \rVert \le \varepsilon$; if not, invert $f(A) - z$. For continuous $f$, use @prop:spub-spectrum-support. Find $\sigma(\chi_{\mathbb{Q}}(A))$ for $A = M_x$ on $L^2(\mathbb{R})$.
:::

::: exercise exr:ston-fractional {level=2}
Prove @prop:ston-fractional. For $x \in D(A)$, show that $\lVert x - e^{-tA} x \rVert \le \min(\lVert x \rVert, t \lVert A x \rVert)$, and that the integral over $[a, b]$ is $h_{a, b}(A) x$ for a bounded function $h_{a, b}$; let $a \to 0$ and $b \to \infty$ with part 3 of @prop:ston-calculus-rules.
:::

::: exercise exr:ston-weak-continuity {level=2}
Let $U$ satisfy the conditions of @def:ston-unitary-group, except that $t \mapsto \langle y, U(t) x \rangle$ is only assumed continuous for all $x$ and $y$. Show that $\lVert U(t) x - x \rVert^2 = 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle$, and deduce that $U$ is strongly continuous. Does the same argument work for a family of contractions?
:::

::: exercise exr:ston-ac-decay {level=2}
Prove @prop:ston-ac-decay. For $y = x \in \mathcal{H}_{ac}$, write $\mu_x = \rho \, d\lambda$ with $\rho \in L^1(\mathbb{R})$ by @thm:radn-radon-nikodym, and express the return amplitude through $\hat \rho$. Polarize for general $y$. Show that the amplitude of the Gaussian $2^{1/4} e^{-\pi x^2}$ for $-\frac{d^2}{dx^2}$ decays like $|2\pi t|^{-1/2}$.
:::

::: exercise exr:ston-half-line {level=3}
On $L^2(0, \infty)$ let $(S(t) u)(x) = u(x - t)$ for $x > t$ and $0$ for $x < t$, where $t \ge 0$. Show that each $S(t)$ is an isometry and not unitary, that $S(s + t) = S(s) S(t)$, and that $t \mapsto S(t) u$ is continuous. Find $S(t)^*$. Let $B = -i \frac{d}{dx}$ on $\{ u \in H^1(0, \infty) : u(0) = 0 \}$. Show that $(S(t) u - u)/t \to -u'$ for $u \in D(B)$, that $B$ is closed and symmetric with deficiency indices $(1, 0)$ (@def:sadj-deficiency-indices), that $B$ has no self-adjoint extension, and that no unitary group $U$ on $L^2(0, \infty)$ has $U(t) = S(t)$ for all $t \ge 0$.
:::

::: exercise exr:ston-rage-pp {level=3}
Prove part 2 of @thm:ston-rage. Show that $\mathcal{H}_{pp}$ is the closed span of the eigenvectors of $A$, and write $x \in \mathcal{H}_{pp}$ as $\sum_k c_k \varphi_k$ with orthonormal eigenvectors $\varphi_k$ and eigenvalues $\lambda_k$. Show that the orbit lies in the set of $\sum_k a_k \varphi_k$ with $|a_k| = |c_k|$, and that this set is compact. Deduce that for $A = H$ on $L^2(\mathbb{R}^n)$, $\sup_t \lVert \chi_{\{|x| > R\}} e^{-itH} x \rVert \to 0$ as $R \to \infty$.
:::

::: exercise exr:ston-oscillator-core {level=3}
Let $H_n = -\Delta + 4\pi^2 |x|^2$ on $\mathcal{S}(\mathbb{R}^n)$. Take as given that the products $\Phi_k(x) = e_{k_1}(x_1) \cdots e_{k_n}(x_n)$ of the Hermite functions of @prop:spub-oscillator form an orthonormal basis of $L^2(\mathbb{R}^n)$, and let $\bar H_n$ be the self-adjoint operator diagonal in the basis $\Phi_k$, on its maximal domain, with $\bar H_n \Phi_k = 2\pi (2|k| + n) \Phi_k$. Use @thm:ston-core to show that $\mathcal{S}(\mathbb{R}^n)$ is a core for $\bar H_n$, which extends $H_n$. Then use the dilation $U(\theta)$ with $e^{2\theta} = 1/2\pi$ and @prop:ston-dilation to show that $\mathcal{S}(\mathbb{R}^n)$ is a core for the closure of $-\Delta + |x|^2$, with the eigenvalues $2|k| + n$.
:::

::: exercise exr:ston-euler-rate {level=3}
Show that the number $\delta_n$ of @eq:ston-euler satisfies $\delta_n \le 1/n$, so that $\lVert (1 + \frac tn A)^{-n} - e^{-tA} \rVert \le \frac1n$ for every $A \ge 0$ and $t \ge 0$. Split at $s = \sqrt n$: for $s \le \sqrt n$ use $0 \le s - n \log(1 + \frac sn) \le \frac{s^2}{2n}$, and for $s \ge \sqrt n$ show that $(1 + \frac{1}{\sqrt n})^{-n} \le e^{1/2 - \sqrt n} \le \frac1n$. Show that $n \delta_n \to 2 e^{-2}$.
:::

::: exercise exr:ston-strang-order {level=3}
Let $A$ and $B$ be bounded and self-adjoint, $S(\tau) = e^{i\tau A/2} e^{i\tau B} e^{i\tau A/2}$ and $V(\tau) = e^{i\tau(A + B)}$. Show that $S(\tau) - V(\tau) = O(\tau^3)$, by expanding up to the terms of order $\tau^2$ and bounding the rest by the tails of the power series. Deduce that $\lVert S(t/n)^n - V(t) \rVert \le C |t|^3 / n^2$ for $|t| \le 1$, with $C$ depending on $\lVert A \rVert + \lVert B \rVert$. Explain why $S(\tau) S(-\tau) = I$ makes $\log S(\tau)$ an odd function of $\tau$ for small $\tau$, so that no term of order $\tau^4$ appears in it.
:::

::: exercise exr:ston-stone-announcement {level=4 source=stone1932b}
This exercise proves the theorem of Stone's paper [@stone1932b] through positive definite functions. A function $\varphi$ on $\mathbb{R}$ is positive definite if $\sum_{j, k} \overline{c_j} c_k \varphi(t_k - t_j) \ge 0$ for all finite families $t_j$, $c_j$. Take as given Bochner's theorem: a continuous positive definite $\varphi$ is $\int e^{it\lambda} \, d\mu(\lambda)$ for a unique finite positive measure $\mu$.

1. Let $U$ be a strongly continuous unitary group. Show that $\varphi_x(t) = \langle x, U(t) x \rangle$ is continuous and positive definite, and get measures $\mu_x$ with $\mu_x(\mathbb{R}) = \lVert x \rVert^2$.
2. Polarize to get complex measures $\mu_{y, x}$ with $\langle y, U(t) x \rangle = \int e^{it\lambda} \, d\mu_{y, x}$, and define $E(\Omega)$ by $\langle y, E(\Omega) x \rangle = \mu_{y, x}(\Omega)$. Show that $E(\Omega)$ is bounded and self-adjoint.
3. Show from the group law and the uniqueness of the measure in Bochner's theorem that $\mu_{y, U(s) x} = e^{is\lambda} \mu_{y, x}$, then that $E(\Omega) U(s) = U(s) E(\Omega)$ and $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. So $E$ is a projection-valued measure.
4. Let $A = \int \lambda \, dE(\lambda)$. Show that $U(t) = e^{itA}$.

Compare with the proof of @thm:ston-stone: where does each route use the continuity of $U$?
:::

::: exercise exr:ston-ruelle {level=4 source=ruelle1969}
Let $H$ be self-adjoint in $L^2(\mathbb{R}^n)$, let $\chi_R$ be the indicator of $\{ |x| \le R \}$, and suppose that $\chi_R (H + i)^{-1}$ is compact for every $R$. Ruelle characterized the two spectral subspaces by the motion of their states [@ruelle1969]. Prove that
$$ \begin{gathered} \mathcal{H}_c = \Big\{ x : \lim_{T \to \infty} \frac1T \int_0^T \lVert \chi_R e^{-itH} x \rVert^2 \, dt = 0 \text{ for every } R \Big\} , \\ \mathcal{H}_{pp} = \Big\{ x : \lim_{R \to \infty} \sup_{t} \lVert (1 - \chi_R) e^{-itH} x \rVert = 0 \Big\} . \end{gathered} $$
For $\subset$, argue as in @ex:ston-sech-well and use @exr:ston-rage-pp. For $\supset$, write $x = x_{pp} + x_c$ and show that the condition on $x$ passes to $x_{pp}$ or to $x_c$.
:::

::: exercise exr:ston-harmonic-split {level=2 compute=true}
With the function `Evolve` of `examples/N12/stone`, solve $i u_t = -u_{xx} + 4\pi^2 x^2 u$ with $u(0, x) = e^{-\pi(x - 1)^2}$ on a box of length $L = 8$ with $N = 256$ points. By @exr:ston-oscillator-period, the exact solution at $t = \frac14$ is $-i e^{-\pi(x + 1)^2}$. Compute the relative errors of the Lie and Strang steps at $t = \frac14$ for $n = 50, 100, 200, 400, 800$ steps, and at $t = \frac18$ against the Strang step with $25600$ steps for $n = 50, 100, 200, 400$. Find the orders, and explain by @eq:ston-lie-strang why the Lie step has order $2$ at $t = \frac14$ and order $1$ at $t = \frac18$.
:::

::: exercise exr:ston-exp-unitary {level=2 lean=true}
For a bounded self-adjoint operator `a : H →L[ℂ] H` on a complex Hilbert space, prove in Lean with Mathlib that `NormedSpace.exp (Complex.I • a)` is unitary, with `selfAdjoint.expUnitary`. Then prove the group law $U(s + t) = U(s) U(t)$ where $U(t)$ is `selfAdjoint.expUnitary (t • ⟨a, ha⟩)`, with `Commute.expUnitary_add`.
:::

## Talk about it

- Explain why the generator is defined with the factor $i$, and what goes wrong for $e^{tA}$ with $A$ unbounded above.
- Do the two definitions of @exr:ston-ruelle match what a physicist means by bound and scattering states?
- Project: with `Evolve`, send the packet of @fig:ston-split-step at the barrier with mean momenta from $1$ to $4$, and plot the transmitted mass against the energy.
