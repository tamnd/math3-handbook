---
title: Exercises
---

::: exercise exr:gcp-segment {level=1}
Let $x, y \in \mathbb{R}^n$ and let $T$ be the segment from $x$ to $y$. Compute $w(T)$. What changes if $T$ holds only the two end points?
:::

::: exercise exr:gcp-opposite {level=1}
Compute $w(\{x, -x\})$ and $\mathbb{E} \sup_{t \in \{x, -x\}} \lvert \langle g, t \rangle \rvert$.
:::

::: exercise exr:gcp-two {level=1}
Show that $\max(a, b) = \frac12(a + b) + \frac12 \lvert a - b \rvert$, and compute $\mathbb{E} \max(g_1, g_2)$ with it.
:::

::: exercise exr:gcp-sum {level=1}
1. Show that $w(S + T) = w(S) + w(T)$ for nonempty $S, T \subseteq \mathbb{R}^n$.
2. Let $v_1, \ldots, v_k \in \mathbb{R}^n$. Compute the width of $\{ \sum_i b_i v_i : -1 \le b_i \le 1 \}$. Which $v_i$ give the cube?
:::

::: exercise exr:gcp-parts {level=2}
Prove @lem:gcp-parts.

1. Show that $\mathbb{E} g f(g) = \mathbb{E} f'(g)$ for $n = 1$ and $\Sigma = 1$.
2. Show that $\mathbb{E} g_i f(g) = \mathbb{E} \, \partial_i f(g)$ for the standard Gaussian vector $g$ in $\mathbb{R}^n$.
3. Write $X$ as $Ag$ in law with $A = \Sigma^{1/2}$, and apply part 2 to $z \mapsto f(Az)$.
:::

::: exercise exr:gcp-mean-length {level=2}
Let $a_k = \mathbb{E} \lvert g^{(k)} \rvert$. We show that $\sqrt k - a_k$ falls.

1. Show that $a_k a_{k+1} = k$ with @eq:rvd-mean-length, and that $\sqrt{k-1} \le a_k \le \sqrt k$.
2. Let $b_k = k - \frac12 + \frac1{8k-4}$. Show that $b_k b_{k+1} = k^2 + \frac9{64k^2 - 16}$. Use $q_k = a_k^2/b_k$ and the product $q_k q_{k+1}$ to show $q_k < q_{k+2}$ and then $a_k^2 < b_k$.
3. Show that $a_{k+1} - a_k > \sqrt{k+1} - \sqrt k$ for $k \ge 3$. Check $k = 1$ and $k = 2$ with numbers.
:::

::: exercise exr:gcp-width-rules {level=2}
Prove @prop:gcp-width. The rule for sums is @exr:gcp-sum.
:::

::: exercise exr:gcp-sparse {level=2}
Let $T_s$ be the set in part 4 of @prop:gcp-width-table.

1. Show that $w(T_s) = \mathbb{E} \max_J \lvert g_J \rvert$, where $J$ runs over the sets of $s$ coordinates and $g_J$ is the part of $g$ in $J$.
2. Show that $\binom ns \le (en/s)^s$, and prove the bound for $w(T_s)$ with @thm:lsi-herbst and @prop:sgv-maximum.
3. Deduce that $w(T_s) \le C \sqrt{s \log(en/s)}$.
:::

::: exercise exr:gcp-cross-cover {level=2}
Let $K = \{ x \in \mathbb{R}^n : \sum_i \lvert x_i \rvert \le 1 \}$ and $0 < \varepsilon \le 1$.

1. Bound $\log N(K, \varepsilon)$ from above with @thm:gcp-sudakov and also with @lem:gcp-maurey.
2. Show that $N(K, \varepsilon) \ge 2n$ for $\varepsilon \le \frac1{\sqrt2}$.
:::

::: exercise exr:gcp-maurey {level=2}
Prove @lem:gcp-maurey. For independent copies $Z$ and $Z'$ of the random vertex with mean $x$ show first that $\mathbb{E} \lvert Z - x \rvert^2 = \frac12 \mathbb{E} \lvert Z - Z' \rvert^2$.
:::

::: exercise exr:gcp-variances {level=3}
Suppose that we know only $\mathbb{E} X_i X_j \ge \mathbb{E} Y_i Y_j$ for $i \ne j$.

1. Find an example with $n = 1$ where @eq:gcp-slepian fails, and one with $n = 2$ where $\mathbb{E} \max_i X_i > \mathbb{E} \max_i Y_i$.
2. Show that $\mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i$ if also $\mathbb{E} X_i^2 \le \mathbb{E} Y_i^2$ for all $i$.
:::

::: exercise exr:gcp-absolute {level=3}
For a nonempty $T \subseteq \mathbb{R}^n$ let $\overline w(T) = \mathbb{E} \sup_{t \in T} \lvert \langle g, t \rangle \rvert$.

1. Show that $w(T) \le \overline w(T)$, and that $\overline w(T) \le 2 w(T)$ if $0 \in T$.
2. Show that $\overline w(T) \le 2 w(T) + \sqrt{2/\pi} \, \lvert t_0 \rvert$ for each $t_0 \in T$.
3. Find a set with $0 \in T$, $\overline w(T) = 2 w(T)$ and $w(T) > 0$.
:::

::: exercise exr:gcp-chevet-norms {level=3}
Let $G$ be an $m \times n$ matrix with independent $N(0, 1)$ entries. Use @thm:gcp-chevet.

1. Prove $\mathbb{E} s_1(G) \le \sqrt m + \sqrt n$.
2. Show that the mean of the largest length of a column of $G$ is at most $\sqrt m + \sqrt{2 \log(2n)}$.
3. Bound $\mathbb{E} \max \{ \sum_{i,j} G_{ij} x_j y_i : \lvert x_j \rvert \le 1, \lvert y_i \rvert \le 1 \}$.
:::

::: exercise exr:gcp-polytope-volume {level=3}
Let $K$ be the convex hull of $V \ge 2$ points of the unit ball $B$ of $\mathbb{R}^n$, and let $4 \log V \le n$. Prove @eq:gcp-polytope-volume. Cover $\frac12 K$ with @lem:gcp-maurey, and choose the radius in a good way.
:::

::: exercise exr:gcp-section {level=3}
Let $K$ be the unit ball of $\ell^1$ in $\mathbb{R}^n$ and $E = \ker G$ for an $m \times n$ Gaussian matrix, $m \le n$. Put $\rho = 2 \sqrt{2 \log(2n)}/a_m$. Show that with a probability of at least $1 - e^{-a_m^2/8}$ each $x \in K \cap E$ has $\lvert x \rvert \le \rho$. So the diameter of $K \cap E$ is at most $2 \rho$, while that of $K$ is $2$. Apply @thm:gcp-escape to the set of the unit vectors with $\sum_i \lvert x_i \rvert \le 1/\rho$.
:::

::: exercise exr:gcp-dvoretzky {level=4 source=gordon1985}
Let $\lVert \cdot \rVert$ be a norm on $\mathbb{R}^n$ with $\lVert x \rVert \le b \lvert x \rvert$ for all $x$, let $M = \mathbb{E} \lVert g \rVert$, and let $G$ be an $n \times k$ matrix with independent $N(0, 1)$ entries. We use without proof that $\lVert x \rVert = \max_{y \in L} \langle x, y \rangle$ for $L = \{ y : \langle x, y \rangle \le \lVert x \rVert \text{ for all } x \}$.

1. Show that $L$ is compact, $0 \in L$ and $\lvert y \rvert \le b$ for $y \in L$.
2. Show with @lem:gcp-product that
$$ M - 2 b \sqrt k \le \mathbb{E} \min_{\lvert x \rvert = 1} \lVert Gx \rVert \le \mathbb{E} \max_{\lvert x \rvert = 1} \lVert Gx \rVert \le M + b \sqrt k . $$
3. Let $0 < \varepsilon < 1$ and $3 \le k \le (\varepsilon M/(3b))^2$. Show that $\mathbb{R}^n$ has a subspace $E$ of dimension $k$ with
$$ \frac{1 - \varepsilon}{1 + \varepsilon} \, \frac{M}{\sqrt n} \lvert z \rvert \le \lVert z \rVert \le \frac{1 + \varepsilon}{1 - \varepsilon} \, \frac{M}{\sqrt n} \lvert z \rvert \qquad \text{for all } z \in E . $$
The section of the unit ball with $E$ is almost round. This is a form of Dvoretzky's theorem.
4. Which $k$ does part 3 allow for the norm $\sum_i \lvert x_i \rvert$?
:::

::: exercise exr:gcp-compute {level=2 compute=true}
1. For which $\rho$ is there a centred Gaussian vector in $\mathbb{R}^{10}$ with the variances $1$ and the correlation $\rho$ for each pair? Show that $\mathbb{E} \max_i X_i = \sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$ holds for each of them.
2. Estimate the mean of the maximum for $\rho = -\frac19, 0, \frac14, \frac12, \frac34, 1$ from $100{,}000$ samples each, and compare it with the formula.
:::

::: exercise exr:gcp-lean-smooth {level=2 lean=true}
Prove the two bounds in @eq:gcp-smooth in Lean.

```lean
example {n : ℕ} (x : Fin n → ℝ) (β M : ℝ) (hβ : 0 < β)
    (hM : IsGreatest (Set.range x) M) :
    M ≤ 1 / β * Real.log (∑ i, Real.exp (β * x i)) ∧
      1 / β * Real.log (∑ i, Real.exp (β * x i)) ≤ M + Real.log n / β := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with two sets of three points why a set that is more spread out has a larger mean of the maximum.
- **Discuss.** A sensor measures $m$ random linear functions of a signal in $\mathbb{R}^n$. What does @thm:gcp-escape say about the signals that the sensor cannot see, and which signals should be in $T$?
- **Project.** Draw random points in a square, and compare for each $\varepsilon$ the bound of @eq:gcp-separated with the width from @alg:gcp-width. Which $\varepsilon$ gives the best bound? Repeat this in $\mathbb{R}^{10}$.
