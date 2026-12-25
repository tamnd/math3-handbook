---
title: Exercises
---

::: exercise exr:chn-two-points {level=1}
Let $T$ have two points with the distance $a > 0$, and let $(X_t)$ be a centred Gaussian process with the canonical metric $d$. Compute $\mathbb{E} \sup_t X_t$ and both bounds of @thm:chn-dudley with the factor $4 \sqrt2$.
:::

::: exercise exr:chn-line {level=1}
1. Find the centres of the least number of balls in @eq:chn-line-cover for $\varepsilon = \frac12$.
2. Find $N([0, A], d, \varepsilon)$ for $d(s, t) = \lvert s - t \rvert^b$ with $A > 0$ and $0 < b \le 1$. Show that the entropy integral is finite for each $b$.
:::

::: exercise exr:chn-zero {level=1}
Let $(X_t)$ have sub-Gaussian increments for $d$.

1. Show that $X_s = X_t$ almost surely if $d(s, t) = 0$.
2. Let $d(s, t) = 0$ for all $s, t \in T$. Is it true that almost surely $X_s = X_t$ for all $s, t \in T$?
:::

::: exercise exr:chn-diameter {level=1}
Show that $\int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon \le 2 \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ if $T$ is bounded. Show also that this is an equality for every set $T$ with two points.
:::

::: exercise exr:chn-sum-integral {level=2}
Let $\varepsilon_k = 2^{-k} \Delta(T)$, $S = \sum_{k \ge 1} \varepsilon_k \sqrt{\log N(T, d, \varepsilon_k)}$ and $J = \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$.

1. Show that $J \le S \le 2J$.
2. Take nets with the radii $q^k \Delta(T)$ for a fixed $q \in (0, 1)$. Which factor replaces $4 \sqrt2$ in the proof of @thm:chn-dudley, and which $q$ is best?
:::

::: exercise exr:chn-separable {level=2}
Prove @prop:chn-separable. For $t \in T$ and an outcome $\omega$ let $C_t(\omega)$ be the set of all limits in $[-\infty, \infty]$ of sequences $X_{s_k}(\omega)$ with $s_k \in D$ and $s_k \to t$.

1. Show that $C_t(\omega)$ is closed and not empty, and that $X_t \in C_t$ almost surely.
2. Put $\tilde X_t = X_t$ if $X_t \in C_t$, and let $\tilde X_t$ be the largest element of $C_t$ otherwise. Show that this is a separable version.
3. Prove the claim about the mean of the supremum.
:::

::: exercise exr:chn-lipschitz-lower {level=2}
Prove the lower bound in @prop:chn-lipschitz-entropy. Put a tent of height $\frac{1}{2m}$ or no tent on each of $m = \lfloor \frac{1}{4 \varepsilon} \rfloor$ intervals of length $\frac1m$.
:::

::: exercise exr:chn-cross {level=2}
Let $K = \{ x \in \mathbb{R}^n : \sum_i \lvert x_i \rvert \le 1 \}$ and $n \ge 2$. Show that the entropy integral of $K$ is at most $C (\log n)^{3/2}$. Use @lem:gcp-maurey for $\varepsilon \ge \frac1n$ and @prop:rmn-volume for smaller $\varepsilon$. Compare the result with $w(K)$.
:::

::: exercise exr:chn-monotone {level=2}
Let $\mathcal{M}$ be the class of the functions $f : [0, 1] \to [0, 1]$ that do not decrease.

1. Show that $N(\mathcal{M}, \lVert \cdot \rVert_\infty, \varepsilon) = \infty$ for $\varepsilon \le \frac12$.
2. Write $f(x) = \int_0^1 \mathbf{1}\{f(x) > u\} \, du$, and prove $\mathbb{E} \sup_{f \in \mathcal{M}} \lvert P_N f - Pf \rvert \le 1.26/\sqrt N$ for every law $P$ on $[0, 1]$.
:::

::: exercise exr:chn-two-sided {level=3}
Prove the right inequality of @prop:chn-two-sided. Let $\Delta = \Delta(T) > 0$.

1. Show that $S \ge \frac12 \Delta \sqrt{\log 2}$.
2. Bound the entropy integral over $(0, \Delta/n)$ by a constant times $\Delta$, and the one over $(\Delta/n, \Delta/2)$ by $S \log n$.
:::

::: exercise exr:chn-cube {level=3}
Prove part 2 of @prop:chn-higher-dimension for $n = 3$.

1. Cut the cube into $m^3$ cells and round the values at their centres. Show that $\log N(\mathcal{F}_3, \lVert \cdot \rVert_\infty, \varepsilon) \le C \varepsilon^{-3}$ for $0 < \varepsilon \le \sqrt3$.
2. Prove @eq:chn-truncated, and deduce $E_N \le C N^{-1/3}$.
3. Let $P$ be the uniform law. Show that $E_N \ge \frac15 N^{-1/3}$.
:::

::: exercise exr:chn-psi1 {level=3}
Let $(X_t)_{t \in T}$ be a centred process with $\lVert X_s - X_t \rVert_{\psi_1} \le K d(s, t)$, and let $T$ be bounded.

1. Prove $\mathbb{E} \sup_t X_t \le 4 K \int_0^{\Delta(T)/2} \log ( 1 + N(T, d, \varepsilon) ) \, d\varepsilon$ with @prop:sgv-orlicz-maximum.
2. Let $\log N(T, d, \varepsilon) \le C \varepsilon^{-a}$. For which $a > 0$ is this integral finite?
3. Find an example which shows that $\log$ cannot be replaced by $\sqrt{\log}$.
:::

::: exercise exr:chn-moments {level=3}
Let $p \ge 1$ and $\mathbb{E} \lvert X_s - X_t \rvert^p \le d(s, t)^p$ for all $s, t \in T$. Let $T$ be bounded, and $N(T, d, \varepsilon) \le A \varepsilon^{-a}$ for $0 < \varepsilon \le \Delta(T)$ with $0 < a < p$.

1. Let $\mathbb{E} \lvert Z_i \rvert^p \le r^p$ for $i \le M$. Show that $\mathbb{E} \max_i \lvert Z_i \rvert \le M^{1/p} r$.
2. Let $F \subseteq T$ be finite and $0 < \eta \le \delta \le \Delta(T)$. Show with a constant $C$ that depends only on $A$, $a$ and $p$ that
$$ \mathbb{E} \max_{s, t \in F, \; d(s, t) < \eta} \lvert X_s - X_t \rvert \le C \big( \delta^{1 - a/p} + \eta \, \delta^{-2a/p} \big) . $$
Start the chains at a net of radius $\delta$. For each pair of ends that occurs, choose one pair $(s, t)$.
3. Deduce that there is a version with continuous paths.
:::

::: exercise exr:chn-cosines {level=3}
Let $\delta > 0$ and $\sum_{k \ge 2} a_k^2 (\log k)^{1+\delta} < \infty$, and let $X_t = \sum_{k \ge 1} a_k g_k \cos kt$ for $t \in [0, 2\pi]$.

1. Show that $\min(4, k^2 h^2) \le C_\delta \big( \frac{\log(k+1)}{\log(1/h)} \big)^{1+\delta}$ for $k \ge 1$ and $0 < h \le \frac12$.
2. Bound $d(s, t)$ and the covering numbers, and show that $(X_t)$ has a version with continuous paths.
3. For which $b \ge 0$ does this apply to $a_k = k^{-1/2} (\log k)^{-b}$, $k \ge 2$?
:::

::: exercise exr:chn-ellipsoid {level=3}
Let $\mathcal{E}$ be the ellipsoid of @eq:chn-ellipsoid and $n \ge 2$.

1. Show that $N(\mathcal{E}, \varepsilon) \ge \varepsilon^{-m} (m!)^{-1/2}$ for $1 \le m \le n$. Use the projection to the first $m$ coordinates.
2. Show that $\log N(\mathcal{E}, \frac{1}{2 \sqrt m}) \ge m \log 2$, and that the entropy integral is at least $\frac17 \log n$.
:::

::: exercise exr:chn-stationary {level=4 source=fernique1975}
Let $T$ be a finite commutative group, and let $(X_t)_{t \in T}$ be a centred Gaussian process with $d(s + v, t + v) = d(s, t)$ for all $s, t, v$. We show that the entropy integral of $T$ is at most $C \, \mathbb{E} \sup_t X_t$. Let $B(r) = \{ t : d(t, 0) < r \}$, $F(r) = \mathbb{E} \sup_{t \in B(r)} X_t$ and $L(r) = \log N(T, d, r)$.

1. Let $0 < \sigma \le \frac14$ and let $t_1, \ldots, t_M \in B(r/2)$ have distances of at least $a$ from each other, with $a \le r$. Show with @thm:gcp-sudakov and @thm:lsi-herbst that $F(r) \ge c \, a \sqrt{\log M} - 2 \sigma a \sqrt{\log M} + F(\sigma a)$.
2. Show that $\log N(B(r/2), d, a) \ge L(a) - L(r/2)$. Deduce for a universal $\sigma$ and a constant $c' > 0$ that $F(r) \ge c' a \sqrt{L(a) - L(r/2)} + F(\sigma a)$ for $a \le r/2$.
3. Take $a = \frac14 \sigma r$ and iterate. The differences $L(a) - L(r/2)$ leave gaps. Fill them with a second run, and prove the claim.
4. Let $X_t = \sum_k a_k ( g_k \cos kt + g_k' \sin kt )$ with finitely many terms. Show the claim for this process on $T = [0, 2\pi)$ with the same constant up to a factor of $2$.
:::

::: exercise exr:chn-compute {level=2 compute=true}
Let $T_n$ hold the first $n$ points of @prop:chn-gap, and put $a_k = (1 + \log k)^{-1/2}$.

1. Show that $N(T_n, d, \varepsilon) = 1 + \lvert \{ k < n : a_k^2 + a_n^2 \ge \varepsilon^2 \} \rvert$, and write the entropy integral as a finite sum.
2. Write $\mathbb{E} \max_{k \le n} X_k$ as an integral of products of the normal distribution function.
3. Compute both numbers for $n = 10, 10^2, \ldots, 10^6$.
:::

::: exercise exr:chn-lean-link {level=2 lean=true}
Prove one step of the chain in Lean: if $A$ is a net for the finite set $B$, then the maximum over $B$ is at most the maximum over $A$ plus the largest link.

```lean
example {α : Type*} [MetricSpace α] (x : α → ℝ) (A B : Finset α)
    (hA : A.Nonempty) (hB : B.Nonempty) (ε : ℝ)
    (h : ∀ s ∈ B, ∃ t ∈ A, dist s t < ε) :
    ∃ p : α → α, (∀ s ∈ B, p s ∈ A ∧ dist s (p s) < ε) ∧
      B.sup' hB x ≤ A.sup' hA x + B.sup' hB (fun s => x s - x (p s)) := by
  sorry
```
:::

## Talk about it

- **Discuss.** A company tests $1{,}000$ similar versions of a web page on the same visitors. What does chaining say about the largest error, and what is the distance?
- **Project.** Take $200$ points on a circle, in a square and in a ball of $\mathbb{R}^{10}$. Which scales give most of the sum in @alg:chn-dudley?
