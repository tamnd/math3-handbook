---
title: Solutions
---

## Check yourself

::: answer chk:nsp-normed
1. The function $x - x^2$ is at least $0$ on $[0, 1]$, with the maximum $\tfrac14$ at $x = \tfrac12$. So $\lVert f \rVert_\infty = \tfrac14$ and $\lVert f \rVert_1 = \tfrac12 - \tfrac13 = \tfrac16$.
2. The first is not a norm, since $\lVert (0, 1) \rVert = 0$. The second is a norm: it is $0$ only when $x_1 = x_2 = 0$, it is homogeneous, and the triangle inequality holds term by term.
3. The sequences $x^{(n)} = (1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$ lie in $c_{00}$, and $\lVert x^{(n)} - x \rVert_\infty = \tfrac{1}{n+1}$ for $x = (1/k)$. So $x^{(n)} \to x$ in $\ell^\infty$, and $x$ is not in $c_{00}$. By @thm:mtop-closure-limits, $x$ lies in the closure of $c_{00}$, so $c_{00}$ is not closed.
:::

::: answer chk:nsp-uniform
1. For $x > 0$ the derivative $(1 - n x^2)/(1 + n x^2)^2$ vanishes at $x = 1/\sqrt n$, and $f_n$ is odd. So $\lVert f_n \rVert_\infty = f_n(1/\sqrt n) = 1/(2\sqrt n) \to 0$, and $f_n \to 0$ uniformly on $\mathbb{R}$.
2. It converges uniformly to $\gamma(t) = (t, 0)$, since $d_2(\gamma_n(t), \gamma(t)) = |\sin nt|/n \le 1/n$.
3. No. For $m \ne n$ the bump $f_n$ has the value $1$ at $n + \tfrac12$, where $f_m$ is $0$. So $\sup |f_n - f_m| = 1$.
:::

::: answer chk:nsp-banach
1. Yes. If $f_n(0) = 0$ and $f_n \to f$ uniformly, then $f(0) = 0$. So the set is a closed subspace of the Banach space $C[0, 1]$. The second set is not a subspace: it does not contain $0$.
2. On $[-1, 1]$, $|x^k/k^2| \le 1/k^2 = M_k$, and $\sum M_k$ converges. The tail bound gives $\lVert f - s_{10} \rVert_\infty \le \sum_{k > 10} 1/k^2 < \int_{10}^\infty dx/x^2 = \tfrac{1}{10}$. The tail is $\pi^2/6 - \sum_{k \le 10} 1/k^2 \approx 0.0952$, reached at $x = 1$.
3. Yes. The norms $\lVert x_k \rVert_1 = 2^{-k}$ have a finite sum, and $\ell^1$ is complete. The partial sum $s_n = (\tfrac12, \dots, 2^{-n}, 0, \dots)$ has the distance $\sum_{k > n} 2^{-k} = 2^{-n}$ from $(2^{-k})$. So the sum is the sequence $(\tfrac12, \tfrac14, \tfrac18, \dots)$.
:::

::: answer chk:nsp-limits
1. In $C[0, 1]$, $\lVert x^n/n \rVert_\infty = 1/n \to 0$. In $C^1[0, 1]$ the sequence does not converge. A limit $h$ for $\lVert \cdot \rVert_{C^1}$ is also a uniform limit, so $h = 0$. But $\lVert x^n/n \rVert_{C^1} \ge \lVert x^{n-1} \rVert_\infty = 1$.
2. At $x = 1$ the value is $0$, and for $x < 1$, $n x^n \to 0$. So the limit is $0$. The derivative vanishes at $x = n/(n + 1)$, and $\lVert f_n \rVert_\infty = \big( n/(n + 1) \big)^{n+1} \to 1/e$. The convergence is not uniform. Still, $\int_0^1 f_n = n/\big( (n + 1)(n + 2) \big) \to 0$. Uniform convergence is enough for the limit of the integrals, and it is not necessary.
3. The grid is $0, \tfrac12, 1$, with the values $0, \tfrac14, 0$. So $m = \tfrac14$. Both cells give $(0 + \tfrac14 + \tfrac12)/2 = \tfrac38$, so $M = \tfrac38$. The true value is $\tfrac14$, and $M - m = \tfrac18 \le Lh/2 = \tfrac14$.
:::

::: answer chk:nsp-operators
1. The row sums are $3$ and $4$, so the norm is $4$. The vector $(1, 1)$ gives $|3 + 1| = 4$ in the second row.
2. With the sup norm it is not bounded: $f_n(x) = \sin(nx)$ has $\lVert f_n \rVert_\infty \le 1$ and $f_n'(0) = n$. With $\lVert \cdot \rVert_{C^1}$ it is bounded, since $|f'(0)| \le \lVert f' \rVert_\infty \le \lVert f \rVert_{C^1}$.
3. Here $T1 = x/2$ and $Tx = x \int_0^1 y^2 \, dy = x/3$. So $T^k 1 = (x/2)(1/3)^{k-1}$ for $k \ge 1$. By @sec:nsp-operators, $\lVert T \rVert = \tfrac12$, so $\lVert T^k \rVert \le 2^{-k}$. The series $\sum_k T^k$ converges absolutely in the Banach space $L(C[0, 1])$, so it converges by @thm:nsp-absolute-series.
:::

::: answer chk:nsp-finite-dim
1. The best constants are $a = \tfrac13$ and $b = 1$. The vector $(1, 1, 1)$ gives equality on the left, and $(1, 0, 0)$ on the right.
2. Yes. The space has the basis $1, x, x^2$, so it is finite-dimensional, and @cor:nsp-finite-dim applies.
3. Take $x = e_1 = (1, 0, 0, \dots)$. For $y \in Y$, the first term of $x - y$ is $1$, so $\lVert x - y \rVert_\infty \ge 1$.
:::

## Exercises

::: solution exr:nsp-norms-practice
1. For $f(x) = x^3 - x$: $|f|$ has the maximum $2/(3\sqrt3) \approx 0.385$ at $x = 1/\sqrt3$, and $\lVert f \rVert_1 = \int_0^1 (x - x^3) \, dx = \tfrac14$. The derivative $3x^2 - 1$ has the sup $2$, so $\lVert f \rVert_{C^1} = 2 + 2/(3\sqrt3)$. For $f(x) = \sin(\pi x)$: $\lVert f \rVert_\infty = 1$, $\lVert f \rVert_1 = 2/\pi$, and $\lVert f \rVert_{C^1} = 1 + \pi$.
2. $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = (\sum 4^{-k})^{1/2} = 1/\sqrt3$ and $\lVert x \rVert_\infty = \tfrac12$.
3. The sequence lies in $\ell^1$ for $p > 1$, in $\ell^2$ for $p > \tfrac12$, in $\ell^\infty$ for $p \ge 0$ and in $c_0$ for $p > 0$.
:::

::: solution exr:nsp-uniform-or-not
1. The limit is $0$. On $[0, 1]$, $\sup |x/n| = 1/n$, and the convergence is uniform. On $\mathbb{R}$ the sup is infinite, and it is not.
2. The limit is $0$. The value at $x = 1/n$ is $\tfrac12$, so the convergence is not uniform on $[0, 1]$. On $[1, 2]$, $f_n(x) \le nx/(n^2 x^2) \le 1/n$, and it is uniform.
3. The limit is $|x|$, and $0 \le f_n(x) - |x| \le 1/n$ as in the proof of @prop:nsp-derivative-limit. The convergence is uniform.
4. The limit is the circle $(\cos t, \sin t)$, and the distance is $1/n$ at each $t$. The convergence is uniform.
:::

::: solution exr:nsp-matrix-norms
1. The row sums are $3$ and $4$, so $\lVert A \rVert = 4$.
2. For $\lVert x \rVert_1 \le 1$, $\lVert Ax \rVert_1 \le \sum_i \sum_j |a_{ij}| |x_j| = \sum_j |x_j| \sum_i |a_{ij}|$, which is at most the largest column sum. The unit vector $e_j$ of a column with the largest sum gives equality. Here the column sums are $3$ and $4$, so $\lVert A \rVert = 4$.
3. The matrix $A^2$ has the rows $(3, -5)$ and $(5, 8)$. Its largest row sum and its largest column sum are both $13$, and $13 \le 16 = \lVert A \rVert^2$.
:::

::: solution exr:nsp-integral-operator-norm
1. For $f = 1$, $Tf(x) = \int_a^b k(x, y) \, dy$, so $\lVert T1 \rVert_\infty$ equals the bound of @sec:nsp-operators. The bound is at most $\lVert T \rVert$, and $\lVert T \rVert$ is at most the bound.
2. Here $\int_0^1 |x - y| \, dy = \tfrac12 (x^2 + (1 - x)^2)$, which has the maximum $\tfrac12$ at $x = 0$ and $x = 1$. The function $f = -1$ gives $Tf(0) = \int_0^1 y \, dy = \tfrac12$. So $\lVert T \rVert = \tfrac12$.
3. The function $f_\varepsilon$ is continuous with $|f_\varepsilon| \le 1$. Since $k^2/(|k| + \varepsilon) = |k| - \varepsilon |k|/(|k| + \varepsilon) \ge |k| - \varepsilon$,
$$ Tf_\varepsilon(x_0) = \int_a^b \frac{k(x_0, y)^2}{|k(x_0, y)| + \varepsilon} \, dy \ge \int_a^b |k(x_0, y)| \, dy - \varepsilon (b - a) . $$
So $\lVert T \rVert$ is at least the bound minus $\varepsilon (b - a)$ for each $\varepsilon > 0$.
:::

::: solution exr:nsp-c0-closed
1. Sums and multiples of sequences that tend to $0$ tend to $0$, so $c_0$ is a subspace. Let $x^{(n)} \in c_0$ tend to $x$ in $\ell^\infty$, and let $\varepsilon > 0$. Take $n$ with $\lVert x^{(n)} - x \rVert_\infty < \varepsilon/2$, and $K$ with $|x^{(n)}_k| < \varepsilon/2$ for $k \ge K$. Then $|x_k| < \varepsilon$ for $k \ge K$, so $x \in c_0$. By @thm:cmpl-closed-subspace and @thm:nsp-ck-banach, $c_0$ is a Banach space.
2. Let $x \in c_0$, and let $x^{(n)}$ keep the first $n$ terms of $x$ and replace the others by $0$. Then $\lVert x - x^{(n)} \rVert_\infty = \sup_{k > n} |x_k| \to 0$.
3. By parts 1 and 2 the closure of $c_{00}$ lies in $c_0$ and contains $c_0$. For $x \in c_0$, $|1 - x_k| \to 1$, so $\lVert (1, 1, \dots) - x \rVert_\infty \ge 1$. The sequence $0$ gives the distance $1$, so the distance is $1$.
:::

::: solution exr:nsp-dini-fails
1. $K$ not compact: $x^n$ on $[0, 1)$ decreases to the continuous limit $0$, with the sup $1$.
2. The $f_n$ not continuous: on $[0, 1]$ let $f_n = 1$ on $(0, 1/n)$ and $0$ elsewhere. The sequence decreases to $0$, and each $f_n$ has the sup $1$.
3. Not monotone: on $[0, 1]$ let $f_n$ be the tent of height $1$ on $[0, 2/n]$ with the peak at $1/n$. Then $f_n(0) = 0$, and $f_n(x) = 0$ for $n > 2/x$. So $f_n \to 0$ pointwise, and each $f_n$ has the sup $1$.
4. The limit not continuous: $x^n$ on $[0, 1]$ decreases, and its limit jumps at $1$. A uniform limit would be continuous by @thm:nsp-uniform-limit.
:::

::: solution exr:nsp-polynomials-incomplete
1. The polynomials $p_n$ converge uniformly to $e^x$ on $[0, 1]$, so they form a Cauchy sequence. If $p_n \to p$ in $P$, then $p = e^x$ on $[0, 1]$. Then $p^{(k)} = e^x$ on $(0, 1)$ for every $k$, but the derivative of order $\deg p + 1$ of $p$ is $0$.
2. The polynomials of degree at most $n$ form a subspace of dimension $n + 1$, with the basis $1, x, \dots, x^n$. It is closed by @cor:nsp-finite-dim.
3. The map is linear. The polynomials $x^n$ have the sup norm $1$ on $[0, 1]$, and $2^n$ at $2$. So no constant $M$ gives $|p(2)| \le M \lVert p \rVert_\infty$.
:::

::: solution exr:nsp-power-series-uniform
1. On $[-1, 1]$, $|x^n/n^2| \le 1/n^2$, so @prop:nsp-m-test applies, and the sum is continuous.
2. On $[-r, r]$, $|x^{n-1}/n| \le r^{n-1}$, and $\sum r^{n-1}$ converges. Apply @prop:nsp-m-test.
3. On $[-r, r]$ the partial sums of the series of part 1 have continuous derivatives, which converge uniformly by part 2. By @thm:uniform-limit-derivative, $f$ is differentiable on $[-r, r]$ with the stated derivative. Each $x \in (-1, 1)$ lies inside some $[-r, r]$.
:::

::: solution exr:nsp-volterra
1. By induction: $|V^0 f| \le \lVert f \rVert_\infty$, and if $|V^k f(t)| \le \lVert f \rVert_\infty t^k/k!$, then $|V^{k+1} f(x)| \le \int_0^x \lVert f \rVert_\infty t^k/k! \, dt = \lVert f \rVert_\infty x^{k+1}/(k + 1)!$. Take the sup over $x \in [0, 1]$.
2. The constant $1$ gives $V1 = x$, so $\lVert V \rVert = 1$ and $\lVert \lambda V \rVert = |\lambda|$. Still $\sum_k \lVert \lambda^k V^k \rVert \le \sum_k |\lambda|^k/k! = e^{|\lambda|}$. The space $L(C[0, 1])$ is complete by @thm:nsp-bounded-continuous, so the series converges by @thm:nsp-absolute-series.
3. Let $S_n = \sum_{k \le n} \lambda^k V^k$. Then $(I - \lambda V) S_n = S_n (I - \lambda V) = I - \lambda^{n+1} V^{n+1}$, and $\lVert \lambda^{n+1} V^{n+1} \rVert \le |\lambda|^{n+1}/(n + 1)! \to 0$. Composition with a fixed bounded map is continuous on $L(C[0, 1])$, by the bound $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$. So $(I - \lambda V) S = S (I - \lambda V) = I$. If $f - \lambda V f = g$, then $f = S(I - \lambda V) f = Sg$. Conversely $(I - \lambda V) S g = g$.
4. Here $V^k 1 = x^k/k!$, so $f = \sum_k \lambda^k x^k/k! = e^{\lambda x}$. Check: $e^{\lambda x} - \lambda \int_0^x e^{\lambda t} \, dt = 1$.
:::

::: solution exr:nsp-lean
The variables declare real normed spaces $E$, $F$ and $G$.

```lean
variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]

example (T : E →L[ℝ] F) (x : E) : ‖T x‖ ≤ ‖T‖ * ‖x‖ :=
  T.le_opNorm x

example (T : E →L[ℝ] F) {M : ℝ} (hM : 0 ≤ M) (h : ∀ x, ‖T x‖ ≤ M * ‖x‖) : ‖T‖ ≤ M :=
  T.opNorm_le_bound hM h

example (S : F →L[ℝ] G) (T : E →L[ℝ] F) : ‖S.comp T‖ ≤ ‖S‖ * ‖T‖ :=
  S.opNorm_comp_le T

example [CompleteSpace E] (x : ℕ → E) (h : Summable fun k => ‖x k‖) : Summable x :=
  h.of_norm
```
:::

::: solution exr:nsp-certified-sup-compute
1. The package `examples/N3/supnorm` does this. Its tests run the grid for $n = 1, 2, 5, 20$ and $10$, $100$ and $1000$ cells. They check that the exact maximum lies in $[m, M]$ and that $M - m \le Lh/2$.
2. For $n = 20$ the maximum is $0.017947\dots$ and $L = 41$. A gap of $10^{-6}$ needs $20.5$ million values on the grid, and the adaptive version uses $54441$. For $n = 1$ and $\tau = 10^{-3}$ the counts are $1500$ and $209$. The adaptive version splits cells only near the peak, where the bound is close to the best value.
3. The function $s_n - f$ has the Lipschitz constant $\sum_{k \le n} 1/k + \pi/2$. The program finds $0.3949341$, $0.1813230$ and $0.0951663$ for $n = 2, 5, 10$, with $73$, $161$ and $293$ values. These numbers equal the tails $t_n$, as @ex:nsp-cosine-series predicts.
:::

::: solution exr:nsp-absolute-series
1. Choose $n_1$ by the Cauchy condition with $\varepsilon = \tfrac12$, and then each $n_{j+1} > n_j$ with $\varepsilon = 2^{-(j+1)}$.
2. By part 1, $\lVert x_{n_{j+1}} - x_{n_j} \rVert < 2^{-j}$, so the series converges absolutely, and by the hypothesis it converges. Its partial sums are $x_{n_{j+1}} - x_{n_1}$, so $(x_{n_j})$ converges.
3. A Cauchy sequence with a convergent subsequence converges to the same limit, by @prop:cmpl-cauchy-bounded.
4. In $\ell^1$ let $\sum \lVert x^{(j)} \rVert_1 = S$ be finite. For each $k$, $\sum_j |x^{(j)}_k| \le S$, so the sum $y_k = \sum_j x^{(j)}_k$ exists. For each $K$, $\sum_{k \le K} |y_k - \sum_{j \le n} x^{(j)}_k| \le \sum_{j > n} \lVert x^{(j)} \rVert_1$. Let $K \to \infty$: then $y \in \ell^1$, and the partial sums tend to $y$.
:::

::: solution exr:nsp-norms-induction
1. On $Y$ the coordinates give the norm $\lVert \cdot \rVert_1$ of dimension $n - 1$. By the hypothesis it is equivalent to $\lVert \cdot \rVert$ on $Y$, so $Y$ is complete as $\mathbb{R}^{n-1}$ is. A complete subspace is closed by @thm:cmpl-closed-subspace.
2. If $\delta = 0$, points of $Y$ come arbitrarily close to $e_n$, and $e_n$ lies in the closed set $Y$, which is false. For $c \ne 0$, $\lVert y + c e_n \rVert = |c| \, \lVert e_n - (-y/c) \rVert \ge |c| \delta$.
3. Let $x = y + c e_n$. By part 2, $|c| \le \lVert x \rVert/\delta$, so $\lVert y \rVert \le \lVert x \rVert + |c| \, \lVert e_n \rVert \le (1 + \lVert e_n \rVert/\delta) \lVert x \rVert$. The hypothesis gives $a' > 0$ with $\lVert y \rVert \ge a' \lVert y \rVert_1$. So $\lVert x \rVert_1 = \lVert y \rVert_1 + |c| \le \big( (1 + \lVert e_n \rVert/\delta)/a' + 1/\delta \big) \lVert x \rVert$.
:::

::: solution exr:nsp-dual-c0
1. The series converges absolutely, with $|\varphi_a(x)| \le \sum |a_k| |x_k| \le \lVert a \rVert_1 \lVert x \rVert_\infty$. For the other bound, the sequence $s$ of the signs of $a_1, \dots, a_n$, followed by zeros, has $\lVert s \rVert_\infty \le 1$ and $\varphi_a(s) = \sum_{k \le n} |a_k|$.
2. With the same $s$, $\varphi(s) = \sum_{k \le n} \pm a_k = \sum_{k \le n} |a_k| \le \lVert \varphi \rVert$. Let $n \to \infty$: then $a \in \ell^1$ and $\lVert a \rVert_1 \le \lVert \varphi \rVert$.
3. The two maps $\varphi$ and $\varphi_a$ agree on each $e_k$, so on $c_{00}$ by linearity. Both are continuous, and $c_{00}$ is dense in $c_0$ by @exr:nsp-c0-closed. So they agree on $c_0$.
:::

::: solution exr:nsp-riesz-best
1. Let $d$ be the distance, and take $y_n \in Y$ with $\lVert v - y_n \rVert \to d$. The $y_n$ are bounded, and the closed balls of $Y$ are compact by @cor:nsp-finite-dim. A subsequence converges to some $y_0 \in Y$, and $\lVert v - y_0 \rVert = d$. Then the proof of Riesz's lemma with $\lVert v - y_0 \rVert = d$ gives $\lVert x - y \rVert \ge 1$.
2. The set $Y$ is the preimage of $\{ 0 \}$ under a continuous map, so it is closed. For $y \in Y$, $|\varphi(x)| = |\varphi(x - y)| \le \lVert \varphi \rVert \, \lVert x - y \rVert$, so the distance is at least $|\varphi(x)|/\lVert \varphi \rVert$. Conversely, take $z$ with $\lVert z \rVert \le 1$ and $\varphi(z) > \lVert \varphi \rVert - \varepsilon$. Then $y = x - (\varphi(x)/\varphi(z)) z$ lies in $Y$, and $\lVert x - y \rVert \le |\varphi(x)|/(\lVert \varphi \rVert - \varepsilon)$.
3. By @exr:nsp-dual-c0, $\lVert \varphi \rVert = \sum 2^{-k} = 1$. Let $x \in c_0$ with $\lVert x \rVert_\infty = 1$. Then $|x_k| < 1$ for large $k$, so $|\varphi(x)| \le \sum 2^{-k} |x_k| < 1$. By part 2 the distance from $x$ to $Y$ is less than $1$.
:::

::: solution exr:nsp-power-series-trace
1. Let $\varepsilon > 0$, and take $N$ with $|f_n(x) - f_m(x)| < \varepsilon$ for $m, n \ge N$ and $x \in (a, b)$. At $x = a$ the function $f_n - f_m$ is the limit of its values at points of $(a, b)$, so $|f_n(a) - f_m(a)| \le \varepsilon$. The same holds at $b$.
2. The partial sums are polynomials, so part 1 shows that they are uniformly Cauchy on $[-1, 1]$. By @prop:nsp-uniformly-cauchy they converge uniformly on $[-1, 1]$. In particular the series converges at $1$ and at $-1$.
3. The series $\sum 1/n$ diverges, so by part 2 the series $\sum x^n/n$ cannot converge uniformly on $(-1, 1)$. Part 1 on $[0, 1]$ shows the same for $[0, 1)$. For $\sum (-1)^n x^n/n$ and $0 \le x \le 1$, the terms decrease in size, and @thm:alternating-series-test bounds the tail after $n$ terms by $x^{n+1}/(n + 1) \le 1/(n + 1)$.
:::

::: solution exr:nsp-parallelogram
1. Expand $\langle x \pm y, x \pm y \rangle$ and add the two results.
2. In $\ell^1$, $\lVert e_1 + e_2 \rVert^2 + \lVert e_1 - e_2 \rVert^2 = 8$ and $2 \lVert e_1 \rVert^2 + 2 \lVert e_2 \rVert^2 = 4$. In $\ell^\infty$ the left side is $2$ and the right side is $4$. In $C[0, 1]$ take $f$ and $g$ of sup norm $1$, with $f = 0$ on $[\tfrac12, 1]$ and $g = 0$ on $[0, \tfrac12]$. Then $\lVert f \pm g \rVert_\infty = 1$, and the two sides are $2$ and $4$.
3. The form gives $\tfrac14 \lVert 2x \rVert^2 = \lVert x \rVert^2$. It is symmetric since $\lVert x - y \rVert = \lVert y - x \rVert$.
4. The law for $(x + y, z)$ gives $\lVert x + z + y \rVert^2 + \lVert x - z + y \rVert^2 = 2 \lVert x + y \rVert^2 + 2 \lVert z \rVert^2$. The law for $(x - y, z)$ gives the same with $-y$ in place of $y$. Subtract the second equation from the first. The left side becomes $4 \langle x + z, y \rangle + 4 \langle x - z, y \rangle$, and the right side becomes $8 \langle x, y \rangle$. With $z = x$ it gives $\langle 2x, y \rangle = 2 \langle x, y \rangle$, since $\langle 0, y \rangle = 0$. Now put $u = x + z$ and $u' = x - z$. Then $\langle u, y \rangle + \langle u', y \rangle = 2 \langle (u + u')/2, y \rangle = \langle u + u', y \rangle$.
5. Additivity gives the claim for positive integers, and $\langle -x, y \rangle = -\langle x, y \rangle$ by the definition. For $c = p/q$, $q \langle c x, y \rangle = \langle p x, y \rangle = p \langle x, y \rangle$. Both sides of $\langle cx, y \rangle = c \langle x, y \rangle$ are continuous in $c$, since the norm is continuous. The rationals are dense in $\mathbb{R}$, so the claim holds for real $c$.
:::

::: solution exr:nsp-riesz-compact
1. The set $N$ is the preimage of $\{ 0 \}$ under the continuous linear map $I - T$, so it is a closed subspace.
2. If $x \in N$ and $\lVert x \rVert \le 1$, then $x = Tx$ lies in the image of the unit ball. So the closed unit ball of $N$ is a closed subset of a compact set, and it is compact.
3. By @cor:nsp-compact-ball applied to the normed space $N$, the space $N$ is finite-dimensional.
4. The identity sends the unit ball to itself. The closed unit ball is compact only in finite dimension, by @cor:nsp-compact-ball.
:::
