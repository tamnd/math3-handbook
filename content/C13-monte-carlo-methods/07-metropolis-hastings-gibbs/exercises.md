---
title: Exercises
---

::: exercise exr:mhgs-symmetric-alpha {level=1}
Let $q(x, y) = q(y, x)$. Show that $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$ wherever $\pi(x) q(x, y) > 0$, and that $\alpha(x, y) = 1$ or $\alpha(y, x) = 1$ if moreover $\pi(y) > 0$. On $\mathbb{Z}$, let $\pi(x) = (1 - \theta) \theta^x$ for $x \ge 0$ and $\pi(x) = 0$ for $x < 0$, with $0 < \theta < 1$, and propose $x \pm 1$ with the probability $1/2$ each. Find the kernel at $x = 0$ and at $x \ge 1$.
:::

::: exercise exr:mhgs-three-states {level=1}
On $\{0, 1, 2\}$, let $\pi = (1, 1, 2)/4$, and propose each of the two other points with the probability $1/2$. Write the Metropolis kernel $P$, check detailed balance at each pair, and compute $\mathbb{P}(X_2 = 0 \mid X_0 = 0)$.
:::

::: exercise exr:mhgs-bivariate-conditional {level=1}
Let $(X, Y)$ be normal with the means $0$, the variances $\sigma_1^2, \sigma_2^2 > 0$ and the correlation $\rho \in (-1, 1)$. Show by completing the square that $X$ given $Y = y$ is $\mathcal{N}(\rho \sigma_1 y / \sigma_2, \sigma_1^2 (1 - \rho^2))$. Check @eq:mhgs-gibbs-normal.
:::

::: exercise exr:mhgs-independence-rejection {level=1}
Let $\pi(x) = 2x$ on $(0, 1)$ and let $q$ be the uniform density on $(0, 1)$. Compute $r(x)$ for the independence sampler. Find $M = \sup w$, and give the bound of @thm:gssc-doeblin.
:::

::: exercise exr:mhgs-barker {level=2}
Show that $\pi(x) q(x, y) a_B(x, y)$ is symmetric for the Barker rule @eq:mhgs-barker, so that $P_{a_B}$ is reversible. Show that $\alpha/2 \le a_B \le \alpha$ where $\pi(x) q(x, y) > 0$, and deduce $\sigma^2(f, P_{a_B}) \ge \sigma^2(f, P)$ on a finite set with $P$ irreducible.
:::

::: exercise exr:mhgs-scan-not-reversible {level=2}
On $E = \{0, 1\}^2$, let $\pi(0, 0) = 1/2$ and $\pi = 1/6$ at the three other points. Compute the systematic scan $K = K_1 K_2$, which updates the first coordinate and then the second. Show that $\pi K = \pi$ but that $K$ is not reversible.
:::

::: exercise exr:mhgs-palindrome {level=2}
Let $R_1, \ldots, R_m$ be Markov kernels on $E$, each reversible with respect to $\pi$. Show that $R_1 \cdots R_m R_m \cdots R_1$ is reversible with respect to $\pi$. Hint: a kernel $R$ is reversible if and only if $\langle \varphi, R\psi \rangle_\pi = \langle R\varphi, \psi \rangle_\pi$ for all bounded measurable $\varphi, \psi$. For the Gibbs kernels, show $K_d K_d = K_d$.
:::

::: exercise exr:mhgs-da-mixture {level=2}
Let $Y \in \{0, 1\}$ with $\mathbb{P}(Y = 1) = 1/2$, and given $Y$, let $X \sim \mathcal{N}((2Y - 1)\mu, 1)$ with $\mu > 0$. Write the data augmentation kernel for the mixture $\pi_X$. Let $a$ be the probability that one sweep from $Y = 0$ ends with $Y = 1$. Show that $\Phi(-\mu) \le a \le 2\Phi(-\mu)$. Hint: $\frac12 \min(1, e^t) \le (1 + e^{-t})^{-1} \le \min(1, e^t)$, and the identity in the proof of @prop:mhgs-gaussian-acceptance.
:::

::: exercise exr:mhgs-slice-bimodal {level=2}
Let $f = \mathbf{1}_{(-3, -1)} + \mathbf{1}_{(1, 3)}$. (a) Show that the exact slice sampler moves to the other interval with the probability $1/2$ at each step. (b) Show that the slice sampler with stepping out and shrinkage, with $w = 1$ and any $m$, never leaves $(1, 3)$ from a start in $(1, 3)$. (c) Show that with $w = 3$ it can leave.
:::

::: exercise exr:mhgs-gibbs-variance {level=2}
For the marginal chain $X_{k+1} = \rho^2 X_k + \sqrt{1 - \rho^4} \, \zeta_{k+1}$ of @sec:mhgs-data-augmentation, check that $g(x) = x/(1 - \rho^2)$ solves $g - Pg = x$, and that $2 \langle x, g \rangle_\pi - \langle x, x \rangle_\pi$ equals the value $(1 + \rho^2)/(1 - \rho^2)$ of @eq:mhgs-gibbs-variance.
:::

::: exercise exr:mhgs-two-state-peskun {level=2}
Let $E = \{0, 1\}$ and $\pi = (p, 1 - p)$ with $0 < p \le 1/2$. Show that every $\pi$-reversible kernel has $P(0, 1) = a$ and $P(1, 0) = pa/(1 - p)$ with $0 \le a \le 1$. Compute $\sigma^2(\mathbf{1}_{\{1\}}, P)$ with @lem:mhgs-variance-formula, and show that it is least for $a = 1$, the Metropolis kernel.
:::

::: exercise exr:mhgs-acceptance-compute {level=2 compute=true}
Run random walk Metropolis on $\mathcal{N}(0, I_d)$ with the step $\ell / \sqrt{d}$ from a draw of $\pi$, for $d = 10, 100, 1000$ and $\ell = 1, 2.38, 4$. Compare the acceptance rates with the table of @sec:mhgs-scaling, and $d$ times the mean squared jump of the first coordinate with $\ell^2 a_d(\ell)$.
:::

::: exercise exr:mhgs-rwm-gap {level=3}
Let $\pi$ be the uniform density on $(-3, -1) \cup (1, 3)$ and $g$ the uniform density on $(-\delta, \delta)$. Show that for $\delta \le 2$, random walk Metropolis from $x \in (1, 3)$ stays in $(1, 3)$ forever, so it is not $\pi$-irreducible and has more than one invariant law. Show that for $\delta > 2$ it is $\pi$-irreducible.
:::

::: exercise exr:mhgs-two-block-spectrum {level=3}
Let $P$ be a data augmentation kernel. Show that $0 \le \langle \varphi, P\varphi \rangle_{\pi_X} \le \langle \varphi, \varphi \rangle_{\pi_X}$, and deduce that the spectrum of $P$ on $L^2(\pi_X)$ lies in $[0, 1]$.
:::

::: exercise exr:mhgs-tierney-peskun {level=4 source=tierney1998}
This is Tierney's proof of the Peskun order on a general space [@tierney1998, Lemma 3 and Theorem 4]. Let $P_1 \succeq P_2$ be $\pi$-reversible, and let $f \in L^2(\pi)$ with $\pi(f) = 0$. (a) Show that $\langle f, (P_2 - P_1) f \rangle_\pi \ge 0$. (b) For $0 \le \lambda < 1$ and a $\pi$-reversible $H$, let $v_\lambda(f, H) = \langle f, (I + \lambda H)(I - \lambda H)^{-1} f \rangle_\pi$. Show that $v_\lambda(f, P_1) \le v_\lambda(f, P_2)$. (c) Accept that $v(f, H) = \lim_{\lambda \uparrow 1} v_\lambda(f, H)$ in $[0, \infty]$, which Tierney gets from the spectral theorem. Conclude that $v(f, P_1) \le v(f, P_2)$.
:::

::: exercise exr:mhgs-lean-detailed-balance {level=2 lean=true}
Let $Q$ be a symmetric matrix on a finite set with $Q \ge 0$, and let $\pi > 0$. The Metropolis matrix $M$ has the entries $Q(i, j) \min(\pi_i, \pi_j)/\pi_i$ off the diagonal. Show on paper that $D_\pi M$ is symmetric, where $D_\pi$ is the diagonal matrix of $\pi$. Then prove it in Lean.

```lean
open Matrix

noncomputable def metropolis {n : Type*} [Fintype n] [DecidableEq n]
    (Q : Matrix n n ℝ) (π : n → ℝ) : Matrix n n ℝ :=
  Matrix.of fun i j =>
    if i = j then 1 - ∑ k ∈ Finset.univ.erase i, Q i k * min (π i) (π k) / π i
    else Q i j * min (π i) (π j) / π i

example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (hQ : Qᵀ = Q)
    (π : n → ℝ) (hπ : ∀ i, 0 < π i) :
    (diagonal π * metropolis Q π)ᵀ = diagonal π * metropolis Q π := by
  sorry
```
:::

## Talk about it

- A chain with the acceptance rate $0.99$ and a chain with the rate $0.01$ can both be poor. What does each one waste?
- Peskun's theorem says that moving more often never hurts a reversible chain. Can you think of a non-reversible chain for which it fails?
