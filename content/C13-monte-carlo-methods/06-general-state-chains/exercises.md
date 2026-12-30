---
title: Exercises
---

::: exercise exr:gssc-ar1-variance {level=1}
Let $X_{n+1} = \rho X_n + \sigma \xi_{n+1}$ with $|\rho| < 1$, $\sigma > 0$ and i.i.d. standard normal $\xi_n$. Show that $\mathcal{N}(0, \sigma^2/(1 - \rho^2))$ is invariant, and find the law of $X_n$ from $X_0 = x$.
:::

::: exercise exr:gssc-ar1-two-step {level=1}
For the AR(1) chain @eq:gssc-ar1 with $0 < |\rho| < 1$, show that $P^m(x, \cdot) = \mathcal{N}(\rho^m x, 1 - \rho^{2m})$. Deduce that $P^m(x, [-a, a]) \to 0$ as $|x| \to \infty$ for fixed $m$ and $a$, and that the chain does not satisfy Doeblin's condition. What changes for $\rho = 0$?
:::

::: exercise exr:gssc-ar1-reversible {level=1}
Let $X \sim \mathcal{N}(0, 1)$ and $Y = \rho X + \sqrt{1 - \rho^2} \, \xi$ with $\xi$ standard normal and independent of $X$. Show that $(X, Y)$ and $(Y, X)$ have the same law. Deduce that the AR(1) kernel is reversible with respect to $\mathcal{N}(0, 1)$.
:::

::: exercise exr:gssc-doeblin-half {level=1}
Let $P(x, dy) = p(x, y) \, dy$ on $[0, 1]$, with $p$ measurable and $p \ge \frac12$. Show that $d_{TV}(\mu P^n, \pi) \le 2^{-n}$ for every law $\mu$, where $\pi$ is the invariant law.
:::

::: exercise exr:gssc-split-marginal {level=2}
Without @thm:gssc-nummelin-split, compute $\check{\mathbb{P}}_{\check{\mu}}(X_1 \in A, X_2 \in B)$ from the definition of $\check{P}$, and show that it equals $\mathbb{P}_\mu(X_1 \in A, X_2 \in B)$. Then find the conditional law of $X_{n+1}$ given $\check{\mathcal{F}}_n$ on $\{X_n \in C, Y_n = 1\}$, and explain why $(X_n)$ is not a Markov chain with the kernel $P$ for the filtration $(\check{\mathcal{F}}_n)$.
:::

::: exercise exr:gssc-residual-kernel {level=2}
Assume @eq:gssc-one-step. Show that the residual kernel $R$ of @sec:gssc-splitting is a Markov kernel. Show also that $\varepsilon \le 1$, and that $\varepsilon = 1$ forces $P(x, \cdot) = \nu$ for all $x \in C$.
:::

::: exercise exr:gssc-cycle-length {level=2}
Under (H1), (H2) and (H3), show that the mean cycle length is $m = 1/(\varepsilon \pi(C))$. (Hint: count the visits of the split chain to $\alpha$ in one cycle in two ways.)
:::

::: exercise exr:gssc-ar1-cycle-formula {level=2 compute=true}
Write a program for the split AR(1) chain with $\rho = 0.9$ and $C = [-1, 1]$. Draw $10^4$ cycles from $X_0 = 0$, and estimate $\pi([1, \infty)) = 1 - \Phi(1)$ by the ratio estimate of @sec:gssc-harris, with its standard error. Compare the mean cycle length with $1/(\varepsilon \pi(C))$.
:::

::: exercise exr:gssc-rotation {level=2}
Let $\theta \in (0, 1)$ be irrational, $E = [0, 1)$, and $P(x, \cdot) = \delta_{x + \theta \bmod 1}$. Show that the Lebesgue measure is invariant, that every nonempty small set has exactly one point, and that $P$ is not φ-irreducible for the Lebesgue measure $\varphi$.
:::

::: exercise exr:gssc-uniqueness-direct {level=2}
(a) Assume (H1), (H2) and (H3), and let $\pi'$ be an invariant probability. Start the chain from $\pi'$, and use @thm:gssc-ergodic-theorem with $f = \mathbf{1}_A$ and bounded convergence to show that $\pi' = \pi$. (b) Let $E = [0, 1] \cup [2, 3]$, and let $P(x, \cdot)$ be the uniform law on the interval that contains $x$. Find two invariant laws. Which of (H1), (H2), (H3) fails for $C = [0, 1]$? Is $P$ φ-irreducible?
:::

::: exercise exr:gssc-independence-doeblin {level=2}
Let $\pi$ and $q$ be probability densities on $E \subseteq \mathbb{R}^d$ with $q > 0$ on $E$ and $w = \pi/q \le W$. The independence sampler moves from $x$ as follows: draw $Y$ from $q$, move to $Y$ with the probability $\min(1, w(Y)/w(x))$, and otherwise stay at $x$. Show that $P(x, B) \ge \pi(B)/W$ for all $x$ and $B$, and give the bound of @thm:gssc-doeblin.
:::

::: exercise exr:gssc-cycle-variance {level=2 compute=true}
For the split AR(1) chain with $\rho = 0.9$, $C = [-1, 1]$ and $f(x) = x$, draw $10^5$ cycles from $X_0 = 0$. Estimate $\pi(f)$ and $\mathbb{E} Z_1^2 / \mathbb{E} L_1$. Show that under $\pi$, $1 + 2 \sum_{k \ge 1} \operatorname{Cov}(X_0, X_k) = (1 + \rho)/(1 - \rho) = 19$, and compare.
:::

::: exercise exr:gssc-null-recurrent {level=3}
Let $P$ be the simple symmetric random walk on $\mathbb{Z}$ and $C = \{0\}$. (a) Show that (H1) and (H2) hold, and that $P$ has no invariant probability. (b) Deduce from @thm:cmc-invariant-measure that $\mathbb{E}_0 \tau_C^+ = \infty$. (c) Show that the fraction of the times $k < n$ with $X_k = 0$ tends to $0$ almost surely, although the walk visits $0$ infinitely often.
:::

::: exercise exr:gssc-quadratic-drift {level=3}
For the AR(1) chain and $V(x) = 1 + x^2$, show that $PV(x) - V(x) \le -3(1 - \rho^2)$ for $|x| > 2$. Use @lem:gssc-return-time to bound $\mathbb{E}_x \tau_C$ for $|x| > 2$ and $\mathbb{E}_x \tau_C^+$ for $x \in C = [-2, 2]$, and evaluate the second bound for $\rho = 0.9$.
:::

::: exercise exr:gssc-small-sets-exist {level=4 source=meyntweedie1993}
This is the step of the proof of @thm:gssc-small-sets-exist in [@meyntweedie1993, Theorem 5.2.1] that builds the small set, on $E = \mathbb{R}$ with the Lebesgue measure $|\cdot|$. Let $P(x, dy) \ge p(x, y) \, dy$ with $p \ge 0$ measurable, let $A$ be a Borel set, and let the set of $(x, y, z) \in A^3$ with $p(x, y) > 0$ and $p(y, z) > 0$ have positive measure. (a) Find $\eta > 0$ such that $G = \{(x, y, z) \in A^3 : p(x, y) \ge \eta, \, p(y, z) \ge \eta\}$ has positive measure. (b) Let $H = \{(x, y) \in A^2 : p(x, y) \ge \eta\}$. Use the density theorem for dyadic squares to find dyadic intervals $I, J, K$ of one length with $|H \cap (I \times J)| \ge \frac34 |I| |J|$ and $|H \cap (J \times K)| \ge \frac34 |J| |K|$. (c) Show that there are sets $I' \subseteq I \cap A$ and $K' \subseteq K$ with $|I'| \ge \frac14 |I|$ and $|K'| \ge \frac14 |K|$, such that $P^2(x, \cdot) \ge \frac13 \eta^2 |J| \, \mathbf{1}_{K'}(z) \, dz$ for all $x \in I'$. So $I'$ is a small set with $m = 2$.
:::

::: exercise exr:gssc-lean-reversible {level=2 lean=true}
Show on paper that a kernel reversible with respect to a probability $\pi$ leaves $\pi$ invariant: take $A = E$ in the definition. Then prove it in Lean with `ProbabilityTheory.Kernel.IsReversible.invariant`.

```lean
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] {κ : Kernel α α} [IsMarkovKernel κ]
    {π : Measure α} (h : Kernel.IsReversible κ π) : Kernel.Invariant κ π := by
  sorry
```
:::

## Talk about it

- The AR(1) chain never returns to a point. In what sense does the coin of the split chain make it return?
- Doeblin's bound holds from every start with one constant. Why can such a bound not hold for the AR(1) chain, and what kind of bound would you expect instead?
