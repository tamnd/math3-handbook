---
title: Exercises
---

::: exercise exr:cms-cap-bound {level=1}
Let $n = 10{,}000$ and $\varepsilon = \frac1{20}$.

1. Compute the bound of @prop:cms-cap for the cap $\langle \xi, u \rangle \ge \varepsilon$. The function `Cap` gives the measure $2.83 \cdot 10^{-7}$. By which factor is the bound too large?
2. Compare the bound for the two caps $\lvert \langle \xi, u \rangle \rvert \ge \varepsilon$ with the one from @eq:rvd-sphere-tail.
3. For which $\varepsilon$ is the bound for one cap equal to $10^{-6}$?
:::

::: exercise exr:cms-which-lipschitz {level=1}
Which of the functions $\lvert x \rvert$, $\lvert x \rvert^2$, $\max_i x_i$ and $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$ on $\mathbb{R}^n$ are $1$-Lipschitz? Find the least Lipschitz constant of each function that is Lipschitz.
:::

::: exercise exr:cms-archimedes {level=1}
Let $n = 3$.

1. Use @prop:rvd-coordinates to show that the zone $a \le \xi_1 \le b$ of $S^2$ has the measure $\frac{b-a}2$ for $-1 \le a \le b \le 1$. So the measure of the zone $\lvert \xi_1 \rvert \le \varepsilon$ is $\varepsilon$.
2. Which part of the surface of the Earth is north of the latitude $30^\circ$? Take the Earth as a ball.
3. Let $n \ge 5$ be odd and $0 < \varepsilon < 1$. Show with @alg:cms-cap that the zone $\lvert \xi_1 \rvert \le \varepsilon$ of $S^{n-1}$ has a measure larger than $\varepsilon$.
:::

::: exercise exr:cms-uniform-map {level=1}
1. Show that $\Phi : \mathbb{R} \to [0, 1]$ carries $\gamma^1$ to the uniform law and that its least Lipschitz constant is $\frac1{\sqrt{2\pi}}$.
2. Let $F : \mathbb{R} \to [0, 1]$ be any $L$-Lipschitz map that carries $\gamma^1$ to the uniform law. Show that $L \ge \frac1{\sqrt{2\pi}}$. Hint: compare the concentration functions for a small $t$ with part 1 of @prop:cms-lipschitz-image.
:::

::: exercise exr:cms-median-mean {level=2}
Prove @lem:cms-median-mean.

1. For part 1 integrate the tail to bound $\lvert \mathbb{E}Y - m \rvert$. Then use @thm:sgv-equivalence for the norm of $Y - m$ and @prop:sgv-norm for the change of the centre.
2. For part 2 show first that $\mathbb{P}(Y - \mathbb{E}Y \ge s) \ge \frac12$ if a median is at least $\mathbb{E}Y + s$.
:::

::: exercise exr:cms-sets-functions {level=2}
1. Write out the proof of the second and the third bound in @eq:cms-median-tail.
2. Let $f$ be $L$-Lipschitz with $L > 0$. Bound $\mu(\lvert f - Mf \rvert \ge t)$ by the concentration function.
3. Let $\alpha(t) < \frac12$. Show that two medians of an $L$-Lipschitz function differ by less than $Lt$.
:::

::: exercise exr:cms-great-subspheres {level=2}
Let $1 \le k < n$, and let $V$ be a subspace of $\mathbb{R}^n$ of dimension $n - k$. The set $S_V = V \cap S^{n-1}$ is a great subsphere of codimension $k$.

1. Show that $d(\xi, S_V) \le \sqrt2 \, d(\xi, V)$ for all $\xi \in S^{n-1}$.
2. Prove that $\sigma_{n-1}\big( d(\xi, S_V) \ge \sqrt2 (\sqrt{k/n} + t) \big) \le e^{-nt^2/(9\pi^2)}$ for all $t \ge 0$.
3. Let $n = 10^6$ and $k = 1{,}000$. Find a distance $\delta < 0.08$ such that at least $98$ percent of the sphere is within the distance $\delta$ of $S_V$.
:::

::: exercise exr:cms-psi2-lipschitz {level=2}
1. Let $f : \mathbb{R}^n \to \mathbb{R}$ be $L$-Lipschitz. Deduce from @eq:cms-gauss-mgf that $\lVert f(g) - \mathbb{E} f(g) \rVert_{\psi_2} \le CL$ with $C = \pi \sqrt{2/3}$.
2. Show that no constant $C < \sqrt{8/3}$ is possible in part 1.
3. Let $f$ be $1$-Lipschitz on $S^{n-1}$. Show that $\lVert f(\theta) - \mathbb{E} f(\theta) \rVert_{\psi_2} \le \frac{3\sqrt3 \, \pi}{\sqrt n}$.
:::

::: exercise exr:cms-l1-norm {level=2}
Let $Y = \lVert g \rVert_1 = \sum_{i=1}^n \lvert g_i \rvert$.

1. Compute $\mathbb{E}Y$ and $\operatorname{Var}Y$. What is the ratio of the standard deviation to the mean?
2. Find the least Lipschitz constant of $\lVert \cdot \rVert_1$ and prove @eq:cms-lp for $p = 1$.
3. The $\lvert g_i \rvert$ are independent. Which bound does @thm:sgv-hoeffding give for the event in @eq:cms-lp? Compare the exponents.
:::

::: exercise exr:cms-signs {level=3}
Let $R$ be an $m \times n$ matrix of independent random signs, and let $A = \frac1{\sqrt m} R$.

1. Let $x$ be a unit vector, and let $r_1, \ldots, r_m$ be the rows of $R$. Show that the variables $\langle r_i, x \rangle^2$ are independent, that they have the mean $1$, and that $\lVert \langle r_i, x \rangle^2 - 1 \rVert_{\psi_1} \le \frac{16}3$.
2. Show that $\mathbb{P}\big( \big\lvert \lvert Ax \rvert^2 - 1 \big\rvert \ge \varepsilon \big) \le 2 \exp(-\frac{9 \varepsilon^2 m}{1024})$ for $0 < \varepsilon < 1$.
3. Conclude that @eq:cms-distances holds for $A$ with a probability of at least $1 - \frac1N$ if $m \ge C \varepsilon^{-2} \log N$. Find a value of $C$. Is the condition $m \le n$ necessary here?
:::

::: exercise exr:cms-exponent {level=3}
Suppose that the number $a > 0$ has this property for a fixed $n$: for each $1$-Lipschitz function $f$ on $S^{n-1}$ and all $t \ge 0$, $\mathbb{P}(\lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t) \le 2e^{-at^2}$.

1. Use $f(\xi) = \xi_1$ to show that $a \le 2n$. So the exponent $n$ in @thm:cms-sphere has the right order.
2. For each $n$ let $a_n$ be a number with this property. Use @thm:rvd-maxwell to prove that $\limsup_{n \to \infty} \frac{a_n}n \le \frac12$.
:::

::: exercise exr:cms-two-sets {level=3}
Let $c$ be the constant of @thm:cms-sphere, let $\delta > 0$, and let $A, B \subseteq S^{n-1}$ be Borel sets.

1. Let $\sigma_{n-1}(A) > 2e^{-cn\delta^2}$ and $\sigma_{n-1}(B) > 2e^{-cn\delta^2}$. Prove that there are points $a \in A$ and $b \in B$ with $\lvert a - b \rvert < 2\delta$.
2. Let $\sigma_{n-1}(A) > 2e^{-cn\delta^2}$. Prove that $\sigma_{n-1}(A_{2\delta}) \ge 1 - 2e^{-cn\delta^2}$.
:::

::: exercise exr:cms-average-lipschitz {level=3}
Let $p \ge 1$, and let $f : \mathbb{R}^n \to \mathbb{R}$ have continuous partial derivatives with $\mathbb{E} \lvert \nabla f(g) \rvert^p < \infty$. The gradient can be unbounded. Let $Z$ have the law $N(0, 1)$.

1. Prove $\mathbb{E} \lvert f(g) - f(h) \rvert^p \le \big( \frac\pi2 \big)^p \, \mathbb{E} \lvert Z \rvert^p \, \mathbb{E} \lvert \nabla f(g) \rvert^p$ for an independent copy $h$ of $g$.
2. Show that $f(g)$ is integrable, and that for all $t > 0$
$$ \mathbb{P}\big( \lvert f(g) - \mathbb{E} f(g) \rvert \ge t \big) \le \Big( \frac\pi2 \Big)^p \, \mathbb{E} \lvert Z \rvert^p \; \frac{\mathbb{E} \lvert \nabla f(g) \rvert^p}{t^p} . $$
3. Apply this to $f(x) = \lvert x \rvert^2$ with $p = 4$ and $t = \delta n$. How does the bound depend on $n$?
:::

::: exercise exr:cms-second-moment {level=3}
1. Let $f : \mathbb{R}^n \to \mathbb{R}$ have continuous partial derivatives with $\mathbb{E} \lvert \nabla f(g) \rvert^2 < \infty$. Prove $\operatorname{Var} f(g) \le \frac{\pi^2}8 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$. Hint: $\mathbb{E}(f(g) - f(h))^2 = 2 \operatorname{Var} f(g)$ for an independent copy $h$.
2. Show that $\operatorname{Var} f(g) \le \frac{\pi^2}8 L^2$ for every $L$-Lipschitz function $f$, also without derivatives.
3. Compare the two sides of part 1 for $f(x) = x_1$ and for $f(x) = \lvert x \rvert^2$. Which constant would be possible?
:::

::: exercise exr:cms-extension-constant {level=3}
1. Let $\lvert x \rvert \ge \lvert y \rvert > 0$. Prove $\lvert y \rvert \, \big\lvert \frac x{\lvert x \rvert} - \frac y{\lvert y \rvert} \big\rvert \le \lvert x - y \rvert$. When is there equality?
2. Let $f$ be $1$-Lipschitz on $S^{n-1}$ with $\mathbb{E} f(\theta) = 0$. Prove $\lvert f \rvert \le \sqrt2$. Conclude that the extension @eq:cms-extension is $(1 + \sqrt2)$-Lipschitz.
3. Which constant $c$ does the proof of @thm:cms-sphere then give?
4. Now a radial map that keeps no lengths. Let $F$ be the map in part 3 of @prop:cms-lipschitz-image. Let $a = \omega_n (2\pi)^{-n/2}$ with the volume $\omega_n$ of the unit ball. Show that $a r^n e^{-r^2/2} \le w(r)^n \le ar^n$ and that $w'(r) \le a^{1/n}$ for $r > 0$. Conclude that $F$ is $\sqrt{e/n}$-Lipschitz.
:::

::: exercise exr:cms-two-point {level=4 source=benyamini1984}
This exercise proves @thm:cms-sphere-isoperimetry. We write $\sigma$ for $\sigma_{n-1}$ and $A_{\le t} = \{ \xi \in S^{n-1} : d(\xi, A) \le t \}$. For a unit vector $u$ let $\rho x = x - 2 \langle x, u \rangle u$ be the reflection that sends $u$ to $-u$, and let $S_+ = \{ \xi \in S^{n-1} : \langle \xi, u \rangle \ge 0 \}$. The two-point symmetrization of a closed set $A \subseteq S^{n-1}$ is
$$ A^u = (A \cap \rho A) \cup \big( S_+ \cap (A \cup \rho A) \big) . $$

1. Prove that $A^u$ is closed and $\sigma(A^u) = \sigma(A)$.
2. Prove that $\lvert x - y \rvert \le \lvert x - \rho y \rvert$ for $x, y \in S_+$. Then prove $(A^u)_{\le t} \subseteq (A_{\le t})^u$, so $\sigma((A^u)_{\le t}) \le \sigma(A_{\le t})$ for all $t \ge 0$.
3. Let $A$ be closed with $0 < \sigma(A) < 1$, and let $B = \{ \xi : \langle \xi, e \rangle \ge s \}$ with a unit vector $e$ have the same measure. Let $\mathcal{C}$ be the class of the nonempty closed sets $C$ with $\sigma(C) = \sigma(A)$ and $\sigma(C_{\le t}) \le \sigma(A_{\le t})$ for all $t \ge 0$. Prove that some $C \in \mathcal{C}$ has the largest value of $\sigma(C \cap B)$. Hint: use @thm:asc-arzela-ascoli for the functions $d(\cdot, C)$.
4. Prove that this $C$ contains $B$. Hint: if not, take points of density $x$ of $C \setminus B$ and $y$ of $B \setminus C$, and use $u = (y - x)/\lvert y - x \rvert$.
5. Conclude that $\sigma(A_t) \ge \sigma(B_t)$ for every Borel set $A$ with $0 < \sigma(A) < 1$ and every $t > 0$.
:::

::: exercise exr:cms-least-dimension {level=2 compute=true}
Take $N = 100$ independent standard Gaussian points in $\mathbb{R}^{1000}$ and $\varepsilon = \frac15$. The function `Keeps` projects the points to random subspaces. For each dimension $m$ of a list it returns the share of the projections for which @eq:cms-distances holds.

1. Find, up to a step of $20$, the least $m$ for which at least half of the projections keep all distances. Find also the least $m$ for which nearly all of them do.
2. Compare the result with the bound $24 \varepsilon^{-2} \log N$ of @ex:cms-million.
3. One projection has a relative error with the standard deviation near $\sqrt{(1 - m/n)/(2m)}$. Use this and @prop:sgv-maximum to predict the $m$ of part 1.
:::

::: exercise exr:cms-lean-direction {level=2 lean=true}
Prove in Lean that the map $x \mapsto x/\lvert x \rvert$ is $1$-Lipschitz outside the open unit ball. Useful names are `norm_sub_sq_real`, `real_inner_smul_left`, `real_inner_smul_right`, `real_inner_le_norm` and `norm_smul`.

```lean
open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {x y : E}
    (hx : 1 ≤ ‖x‖) (hy : 1 ≤ ‖y‖) :
    ‖‖x‖⁻¹ • x - ‖y‖⁻¹ • y‖ ≤ ‖x - y‖ := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain why almost all points of a sphere in dimension $1{,}000$ are near the equator, although every point is far from some equator.
- **Discuss.** A search engine describes each picture by $1{,}000$ numbers. These are not Gaussian vectors. Which methods of this chapter could still apply, and what would you check first?
- **Project.** Take a table of real data with at least $500$ columns. Project its rows to $m = 20$, $50$ and $200$ dimensions, and compare the ratios of the distances with @fig:cms-projection.
