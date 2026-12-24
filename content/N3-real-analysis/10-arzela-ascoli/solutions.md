---
title: Solutions
---

## Check yourself

::: answer chk:asc-equicontinuous
1. Yes. For constant functions $|f(x) - f(x')| = 0$, so each $\delta$ serves each $\varepsilon$, and the family is uniformly equicontinuous. It is not bounded, not even at one point, since the constants take all real values.
2. Yes for the first family, since $|cx - cx'| \le 3|x - x'|$ and $\delta = \varepsilon/3$ serves all $c$. The second family is not equicontinuous at $0$. For any $\delta > 0$, the point $x = \delta/2$ and $c = 4\varepsilon/\delta$ give $|cx - c \cdot 0| = 2\varepsilon$.
3. We have $|x/n - x'/n| \le |x - x'|$ for each $n$, so $\delta = \varepsilon$ serves the whole family. The function $f_1(x) = x$ is not bounded on $\mathbb{R}$.
:::

::: answer chk:asc-bounded
1. Both. Each value lies in $[-1, 1]$, so the family is uniformly bounded, and so pointwise bounded.
2. It is bounded only at $x = 0$, since $nx \to \infty$ for $x > 0$. So it is not pointwise bounded. It is not equicontinuous at $0$: for any $\delta > 0$, the point $x = 1/n < \delta$ gives $|f_n(x) - f_n(0)| = 1$.
3. The bounds $M_x = \sup_f |f(x)|$ exist at each point, but the supremum of infinitely many finite numbers $M_x$ can be infinite, as for the tents of @ex:asc-pointwise-not-uniform. The proof uses only finitely many points $x_i$, where the maximum of the $M_i$ is finite.
:::

::: answer chk:asc-theorem
1. Yes. The map $c \mapsto \sin(\cdot + c)$ from $[0, 2\pi]$ to $C[0, 2\pi]$ satisfies $\lVert \sin(\cdot + c) - \sin(\cdot + c') \rVert_\infty \le |c - c'|$, so it is continuous. Since $\sin(x + c)$ has the period $2\pi$ in $c$, the set is the image of the compact interval $[0, 2\pi]$, and it is compact. The Arzelà-Ascoli theorem also shows that it is relatively compact, since it is bounded by $1$ and has slopes at most $1$.
2. No. The function $\sin(cx)$ has the value $1$ at $x = \pi/(2c)$, which tends to $0$ as $c \to \infty$, while its value at $0$ is $0$. So the set is not equicontinuous at $0$, and by @thm:asc-arzela-ascoli it is not relatively compact.
3. In the choice of $N$. Each point $d_i$ gives its own $N_i$, and $N = \max_i N_i$ exists because there are finitely many points. For infinitely many points the numbers $N_i$ could be unbounded.
:::

::: answer chk:asc-peano
1. On $R = [0, 1] \times [-1, 1]$ we have $M = \max (1 + y^2) = 2$, so $h = \min(1, \tfrac12) = \tfrac12$. The solution $\tan t$ exists up to $\pi/2$, so the theorem gives less than the truth here.
2. The step is $\tau = 1$. Then $y_1 = 1 + \sqrt{1} = 2$ and $y_2 = 2 + \sqrt2 \approx 3.414$. The solution $(\tfrac{t}{2} + 1)^2$ has the value $4$ at $t = 2$.
3. Since $f(t, 0) = \sqrt{0} = 0$, each Euler step from $y_i = 0$ gives $y_{i+1} = 0$, and each polygon is the zero function. The theorem gives one solution, here $y = 0$, and does not claim to find all of them.
:::

::: answer chk:asc-compact-operators
1. Yes. Its range is the line of the multiples of $(1, 0, 0, \dots)$, so it has rank $1$, and a finite rank operator is compact (@ex:asc-compact-operators).
2. Here $(Tf)(x) = x \int_0^1 y f(y) \, dy$, so the range is the line of the multiples of the function $x$. The operator has rank $1$, and it is compact by part 1 of @ex:asc-compact-operators.
3. No. The right shift $S$ keeps norms, so the images $S e_n = e_{n+1}$ of the unit vectors satisfy $\lVert S e_n - S e_m \rVert_2 = \sqrt2$ for $n \ne m$. No subsequence converges, although $(e_n)$ is bounded.
:::

::: answer chk:asc-uses
1. The first set is relatively compact by @prop:asc-c0-compact: each of its sequences has $|x_n| \le 1/n$, so the set is bounded by $1$ and its tails beyond $N$ are less than $1/N$. It is not closed, since its members converge to $(1, \tfrac12, \tfrac13, \dots)$. The second set is bounded, but its member with entries $1$ at the places $k$ and $k + 1$ has a tail of size $1$ beyond each $N < k$. So it is not relatively compact.
2. Each step has a horizontal and a vertical piece of length $1/m$, so the length is $m \cdot 2/m = 2$. The points farthest from the diagonal are the corners off the diagonal, at the distance $1/(m\sqrt2)$.
3. In the proof that $\Gamma$ is closed: the values $\gamma(t) = \lim_j \gamma_j(t)$ of a uniform limit lie in $K$ because $K$ is closed. Without this, the limit curve could leave $K$ through a missing boundary point.
:::

## Exercises

::: solution exr:asc-equicontinuous-or-not
1. On $[0, \tfrac12]$ we have $|f_n'(x)| = n x^{n-1} \le n 2^{1-n} \le 1$. So the family has the Lipschitz constant $1$, and it is uniformly equicontinuous by @prop:asc-lipschitz-family. It is equicontinuous at each point.
2. Let $x \in [0, \pi]$ and $n \ge 2$, and suppose that $x \le \pi/2$. The points $x + \frac{\pi}{2n}$ and $x + \frac{\pi}{n}$ lie in $[0, \pi]$. With $s = \sin nx$ and $c = \cos nx$, the values of $f_n$ at $x$, $x + \frac{\pi}{2n}$ and $x + \frac{\pi}{n}$ are $s$, $c$ and $-s$. If $|s| \ge \tfrac12$, the first and the last values differ by $2|s| \ge 1$. Otherwise $|c| \ge \sqrt3/2$, and the first two values differ by at least $\sqrt3/2 - \tfrac12 > \tfrac13$. For $x > \pi/2$ use the points $x - \frac{\pi}{2n}$ and $x - \frac{\pi}{n}$, with the values $-c$ and $-s$. So within the distance $\pi/n$ of $x$, the function $f_n$ differs from $f_n(x)$ by more than $\tfrac13$. For $\varepsilon = \tfrac13$ no $\delta$ serves all $n$, and the family is equicontinuous at no point.
3. Let $x > 0$. For $t \ge x/2$ we have $f_n'(t) = n/(1 + n^2 t^2) \le 1/(n t^2) \le 4/x^2$. So on $[x/2, \infty)$ all $f_n$ have the Lipschitz constant $4/x^2$, and the family is equicontinuous at $x$. The case $x < 0$ is the same by symmetry. At $0$ the family is not equicontinuous, since $f_n(1/n) = \arctan 1 = \pi/4$ and $f_n(0) = 0$. So it is not uniformly equicontinuous.
:::

::: solution exr:asc-lipschitz-bound
1. We have $f_c'(x) = 1/(2\sqrt{x + c}) \le 1/(2\sqrt{c}) \le \tfrac12$, so by the mean value theorem all $f_c$ have the Lipschitz constant $\tfrac12$. No smaller constant works, since $(\sqrt{1 + t} - 1)/t \to \tfrac12$ as $t \to 0$.
2. Let $u \ge v \ge 0$. Then $(\sqrt{v} + \sqrt{u - v})^2 = u + 2\sqrt{v(u - v)} \ge u$, so $\sqrt{u} - \sqrt{v} \le \sqrt{u - v}$. Hence $|\sqrt{x + c} - \sqrt{x' + c}| \le \sqrt{|x - x'|}$, and $\delta = \varepsilon^2$ serves all $c > 0$. A Lipschitz constant $L$ for $\sqrt{x + c}$ on $[0, 1]$ must satisfy $L \ge 1/(2\sqrt{c})$, the slope at $0$. This is not bounded as $c \to 0$.
3. On $[0, 1]$ we have $|p'(x)| \le \sum_{k = 1}^{d} k |a_k| \le d(d + 1)/2$. So $d(d + 1)/2$ is a common Lipschitz constant.
:::

::: solution exr:asc-sin-nx
1. Expand the square. We have $\int_0^{2\pi} \sin^2 nx \, dx = \pi$, and $\int_0^{2\pi} \sin nx \sin mx \, dx = \tfrac12 \int_0^{2\pi} (\cos(n - m)x - \cos(n + m)x) \, dx = 0$ for $n \ne m$. So the integral is $\pi + \pi - 0 = 2\pi$.
2. The integral is at most $2\pi \lVert \sin nx - \sin mx \rVert_\infty^2$, so the norm is at least $1$. A uniformly convergent subsequence would be a Cauchy sequence for the sup norm, which is impossible.
3. The set is bounded by $1$. Let a sequence $(g_j)$ in the set converge in $C[0, 2\pi]$. It is a Cauchy sequence, so $\lVert g_j - g_k \rVert_\infty < 1$ for $j, k \ge N$. By part 2, $g_j = g_N$ for $j \ge N$, and the limit $g_N$ lies in the set. So the set is closed. The sequence $(\sin nx)$ has no convergent subsequence, so the set is not compact.
:::

::: solution exr:asc-convergent-equicontinuous
1. Let $\varepsilon > 0$, and take $N$ with $\lVert f_n - f \rVert_\infty < \varepsilon/3$ for $n \ge N$. The finitely many functions $f_1, \dots, f_{N-1}, f$ are uniformly continuous by @thm:mcont-heine-cantor, so there is one $\delta > 0$ with $|g(x) - g(y)| < \varepsilon/3$ for each of them when $d(x, y) < \delta$. For $n \ge N$ and $d(x, y) < \delta$,
$$ |f_n(x) - f_n(y)| \le |f_n(x) - f(x)| + |f(x) - f(y)| + |f(y) - f_n(y)| < \varepsilon . $$
2. Each sequence in $S = \{ f \} \cup \{ f_n : n \ge 1 \}$ either takes some value infinitely often or has a subsequence of the $f_n$ with indices that tend to infinity, which converges to $f$. So $S$ is compact, and it is equicontinuous by @thm:asc-arzela-ascoli. A subset of an equicontinuous family is equicontinuous, and on the compact space $K$ it is uniformly equicontinuous by @thm:asc-uniform-equicontinuity.
3. We have $f_n(0) = 0$, and for $x > 0$ we have $f_n(x) = 0$ as soon as $2/n < x$. So $f_n \to 0$ at each point. But $f_n(1/n) = 1$, so $\lVert f_n \rVert_\infty = 1$, and the convergence is not uniform. Since $1/n \to 0$ and $f_n(1/n) - f_n(0) = 1$, the family is not equicontinuous at $0$.
:::

::: solution exr:asc-unit-ball
1. The intervals $[\frac{1}{n+1}, \frac1n]$ for different $n$ meet at most in an end point, where both tents vanish. At the top of $f_n$ we have $f_n = 1$ and $f_m = 0$, so $\lVert f_n - f_m \rVert_\infty \ge 1$. All values lie in $[0, 1]$, so the distance is $1$. No subsequence of $(f_n)$ is a Cauchy sequence, so $B$ is not sequentially compact and not compact.
2. The tents $f_n$ vanish at $0$ and have the value $1$ at points closer than $1/n$ to $0$, so $B$ is not equicontinuous at $0$. The same holds at each point $x_0 \in [0, 1]$: the functions $\max(0, 1 - n|x - x_0|)$ lie in $B$, take the value $1$ at $x_0$, and the value $0$ at a point of $[0, 1]$ at the distance $1/n$. So $B$ is equicontinuous at no point.
3. Call the set $L$. Each $f \in L$ has $|f(x)| = |f(x) - f(0)| \le x \le 1$. The family has the Lipschitz constant $1$, so it is equicontinuous. A uniform limit of functions in $L$ vanishes at $0$ and satisfies $|f(x) - f(y)| \le |x - y|$, since both conditions pass to limits at each point. So $L$ is closed, bounded and equicontinuous, and it is compact by @thm:asc-arzela-ascoli.
:::

::: solution exr:asc-sqrt-solutions
1. Since $y' = \sqrt{|y|} \ge 0$, the mean value theorem gives $y(s) \le y(t)$ for $s \le t$. The set $Z$ is closed since $y$ is continuous, and $0 \in Z$. If $s < u < t$ with $s, t \in Z$, then $0 = y(s) \le y(u) \le y(t) = 0$, so $u \in Z$. So $Z$ is a closed interval $[c_1, c_2]$ with $-\infty \le c_1 \le 0 \le c_2 \le \infty$.
2. Where $y > 0$, the chain rule gives $(2\sqrt{y})' = y'/\sqrt{y} = \sqrt{y}/\sqrt{y} = 1$. Where $y < 0$, it gives $(2\sqrt{-y})' = -y'/\sqrt{-y} = -1$.
3. For $t > c_2$ we have $y(t) \ge 0$ and $t \notin Z$, so $y(t) > 0$. By part 2, $2\sqrt{y(t)} = t + C$ on $(c_2, \infty)$. Letting $t \to c_2$ gives $C = -c_2$, so $y(t) = \tfrac14 (t - c_2)^2$. In the same way $y(t) < 0$ and $2\sqrt{-y(t)} = c_1 - t$ for $t < c_1$, so $y(t) = -\tfrac14 (t - c_1)^2$. With $y = 0$ on $Z$, this is @eq:asc-sqrt-solutions.
:::

::: solution exr:asc-euler-compute
The program `examples/N3/peano` gives the following end values at $t = 2$, with the end value of the solution in the last column.

| $k$ | $m = 10$ | $m = 160$ | $m = 20480$ | solution |
| --- | --- | --- | --- | --- |
| 2 | 0.973525 | 1.193618 | 1.209871 | 1.21 |
| 4 | 0.649322 | 0.991332 | 1.019872 | 1.0201 |
| 6 | 0.530902 | 0.960634 | 1.001663 | 1.002001 |
| 8 | 0.462420 | 0.949274 | 0.999751 | 1.0002 |
| 10 | 0.415399 | 0.942457 | 0.999466 | 1.00002 |
| 12 | 0.380156 | 0.937580 | 0.999368 | 1.000002 |

1. The polygons converge to the solution for each $k$, but more slowly for larger $k$. With $20480$ steps the error is about $10^{-4}$ for $k = 2$ and about $6 \cdot 10^{-4}$ for $k = 12$.
2. The map $y \mapsto y + \tau \sqrt{y}$ is increasing on $[0, \infty)$, so the end value of the polygon with $m$ steps is an increasing continuous function of $y(0)$. From $y(0) = 0$ it is $0$. So for a fixed $m$, the end values decrease to $0$ as $k \to \infty$. In terms of the steps: the first step from $10^{-k}$ adds only $\tau \, 10^{-k/2}$, and the polygon stays near $0$ for several steps before it rises. The solution rises at once, since $\sqrt{y}$ grows by $\tfrac12$ per unit of time from the start.
3. The solutions $(10^{-k/2} + \tfrac{t}{2})^2$ converge to $\tfrac14 t^2$, the solution with $c_2 = 0$, which is the largest solution for $t \ge 0$.
:::

::: solution exr:asc-pointwise-uniform
1. Let $x \in K$ and $\varepsilon > 0$, and take $\delta$ with $|f_n(y) - f_n(x)| < \varepsilon$ for all $n$ when $d(x, y) < \delta$. Letting $n \to \infty$ gives $|f(y) - f(x)| \le \varepsilon$ for $d(x, y) < \delta$. So $f$ is continuous at $x$.
2. The tents of @exr:asc-convergent-equicontinuous converge to $0$ at each point of $[0, 1]$, a dense set, but not uniformly. They are not equicontinuous at $0$, so the lemma does not apply, and its conclusion fails.
3. The function $\arctan$ has the Lipschitz constant $1$, so the family is uniformly equicontinuous. For each $x$, $\arctan(x - n) \to -\pi/2$. But $f_n(n) = 0$, so $\sup_x |f_n(x) + \pi/2| \ge \pi/2$, and the convergence is not uniform. The space $\mathbb{R}$ is not compact.
4. By @prop:asc-uniform-bound and @thm:asc-arzela-ascoli, each subsequence of $(f_n)$ has a uniformly convergent subsequence, with the limit $f$ by hypothesis. Suppose that $f_n \not\to f$ uniformly. Then there are $\varepsilon > 0$ and a subsequence with $\lVert f_{n_k} - f \rVert_\infty \ge \varepsilon$ for all $k$. A further subsequence converges uniformly to $f$, which is a contradiction.
:::

::: solution exr:asc-lean
The lemma `LipschitzWith.uniformEquicontinuous` takes the family, the constant and the Lipschitz bound for each member.

```lean
import Mathlib

theorem lipschitz_family_uniformEquicontinuous {ι : Type*} (f : ι → ℝ → ℝ)
    (K : NNReal) (h : ∀ i, LipschitzWith K (f i)) : UniformEquicontinuous f :=
  LipschitzWith.uniformEquicontinuous f K h

example : UniformEquicontinuous (fun (_ : ℕ) => Real.sin) :=
  lipschitz_family_uniformEquicontinuous _ 1 fun _ => Real.lipschitzWith_sin

#check @BoundedContinuousFunction.arzela_ascoli
```

The theorem `BoundedContinuousFunction.arzela_ascoli` takes a compact topological space $\alpha$, a metric space $\beta$, a compact set $s \subseteq \beta$ and a set $A$ of bounded continuous maps $\alpha \to \beta$ with values in $s$. If $A$ is equicontinuous, then the closure of $A$ is compact. For $\beta = \mathbb{R}$ and $s = [-C, C]$ this is the step from (2) to (1) in @thm:asc-arzela-ascoli. Mathlib does not need a metric on $\alpha$, and its values may lie in any metric space, as in @exr:asc-compact-range.
:::

::: solution exr:asc-total-boundedness
1. Since $|f(d_i)| \le C$, each $j_i$ is an integer between $-C/\varepsilon - 1$ and $C/\varepsilon$. So at most $(2C/\varepsilon + 2)^p$ tuples occur.
2. Let $f, g \in A$ have the same tuple. Then $f(d_i)$ and $g(d_i)$ lie in the same interval $[j_i \varepsilon, (j_i + 1)\varepsilon)$, so $|f(d_i) - g(d_i)| < \varepsilon$. For $x \in K$ take $i$ with $d(x, d_i) < \delta$. Then
$$ |f(x) - g(x)| \le |f(x) - f(d_i)| + |f(d_i) - g(d_i)| + |g(d_i) - g(x)| < 3\varepsilon . $$
3. Choose one function of $A$ for each tuple that occurs. These finitely many functions form a $3\varepsilon$-net of $A$. Since $\varepsilon$ is arbitrary, $A$ is totally bounded, and since $C(K)$ is complete, $A$ is relatively compact by @prop:asc-relatively-compact.
:::

::: solution exr:asc-tonelli
1. On $[a, a + \tau]$ we have $y_m = y_0$. Suppose that $y_m$ is defined and continuous on $[a, a + j\tau]$ with values in $[y_0 - r, y_0 + r]$. For $t \in [a + j\tau, a + (j + 1)\tau]$ the integral uses only $s \le t - \tau \le a + j\tau$, so it defines $y_m(t)$. Since $|f| \le M$ on $R$, we get $|y_m(t) - y_0| \le M(t - \tau - a) \le Mh \le r$, so the values stay in the interval, and the induction goes on. For $s, t \in J$ the integrand is bounded by $M$, so $|y_m(t) - y_m(s)| \le M |t - s|$.
2. The functions $y_m$ are bounded by $|y_0| + r$ and have the Lipschitz constant $M$. By @thm:asc-arzela-ascoli a subsequence $y_{m_k}$ converges uniformly to some $y \in C(J)$. For all $t \in J$,
$$ \Big| y_m(t) - y_0 - \int_a^t f(s, y_m(s)) \, ds \Big| \le M\tau = \frac{Mh}{m} , $$
since the two integrals differ by an integral over an interval of length at most $\tau$. As in the proof of @thm:asc-peano, $f(s, y_{m_k}(s)) \to f(s, y(s))$ uniformly by the uniform continuity of $f$ on $R$. In the limit $y(t) = y_0 + \int_a^t f(s, y(s)) \, ds$, and $y$ solves the problem by @lem:ode-integral-equation.
3. Since $f(t, 0) = 0$, the integral of $f(s, 0)$ is $0$, and by induction each $y_m$ is $0$. The limit is the solution $y = 0$.
:::

::: solution exr:asc-volterra-compact
1. For $\lVert f \rVert_\infty \le 1$ we have $|Vf(x) - Vf(x')| \le |x - x'|$ and $Vf(0) = 0$, so $|Vf| \le 1$. So the image of the unit ball is bounded and equicontinuous, and it is relatively compact by @thm:asc-arzela-ascoli. So $V$ is compact.
2. Suppose that $|V^{n-1} f(t)| \le \frac{t^{n-1}}{(n-1)!} \lVert f \rVert_\infty$. Then $|V^n f(x)| \le \int_0^x \frac{t^{n-1}}{(n-1)!} \, dt \, \lVert f \rVert_\infty = \frac{x^n}{n!} \lVert f \rVert_\infty$. So $\lVert V^n \rVert \le 1/n!$, and $f = 1$ gives $V^n 1 = x^n/n!$ with the norm $1/n!$.
3. The range contains $V(x^k) = x^{k+1}/(k + 1)$ for each $k \ge 0$, and these functions are linearly independent. So $V$ does not have finite rank. The map $L_m$ is linear, its values are sums of $m + 1$ hat functions, and $\lVert L_m g \rVert_\infty \le \lVert g \rVert_\infty$. So $L_m V$ is a bounded operator of finite rank. Let $\lVert f \rVert_\infty \le 1$, so that $g = Vf$ has the Lipschitz constant $1$. For $x \in [j/m, (j + 1)/m]$ the value $L_m g(x)$ lies between $g(j/m)$ and $g((j + 1)/m)$, which are both within $1/m$ of $g(x)$. So $\lVert L_m V - V \rVert \le 1/m \to 0$.
:::

::: solution exr:asc-lp-compact
1. Let $\lVert x \rVert_p \le C$ for $x \in A$, and let $\varepsilon > 0$. Take $N$ with tails less than $\varepsilon^p$, and let $P_N x = (x_1, \dots, x_N, 0, 0, \dots)$. The set $P_N(A)$ is bounded in an $N$-dimensional subspace, so it is totally bounded by @cor:nsp-finite-dim. Take a finite $\varepsilon$-net $\{ z_1, \dots, z_q \}$ of it. For $x \in A$ choose $j$ with $\lVert P_N x - z_j \rVert_p < \varepsilon$. Then $\lVert x - z_j \rVert_p \le \lVert P_N x - z_j \rVert_p + \lVert x - P_N x \rVert_p < 2\varepsilon$. So $A$ is totally bounded. The space $\ell^p$ is complete, so $A$ is relatively compact by @prop:asc-relatively-compact.
2. A relatively compact set is totally bounded, so it is bounded. Take a finite $\varepsilon$-net $\{ y^1, \dots, y^q \}$ of $A$ in $\ell^p$. Each $y^j$ has $\sum_{n > N_j} |y^j_n|^p < \varepsilon^p$ for some $N_j$, and let $N = \max_j N_j$. For $x \in A$ take $j$ with $\lVert x - y^j \rVert_p < \varepsilon$. Minkowski's inequality on the entries beyond $N$ gives $(\sum_{n > N} |x_n|^p)^{1/p} < \varepsilon + \varepsilon = 2\varepsilon$.
3. It is compact. Call the set $E$. For $x \in E$ we have $\sum x_n^2 \le \sum n x_n^2 \le 1$ and $\sum_{n > N} x_n^2 \le \frac1N \sum_{n > N} n x_n^2 \le \frac1N$. So $E$ is bounded and has uniformly small tails, and it is relatively compact by part 1. If $x^{(j)} \to x$ in $\ell^2$ with $x^{(j)} \in E$, then each entry converges, so $\sum_{n \le N} n x_n^2 \le 1$ for each $N$, and $x \in E$. So $E$ is closed, and it is compact.
:::

::: solution exr:asc-no-inverse
1. Split the integral at $y = x$:
$$ u(x) = (1 - x) \int_0^x y f(y) \, dy + x \int_x^1 (1 - y) f(y) \, dy . $$
The product rule and the fundamental theorem of calculus give $u'(x) = -\int_0^x y f(y) \, dy + \int_x^1 (1 - y) f(y) \, dy$, since the terms with $f(x)$ cancel. Then $u''(x) = -x f(x) - (1 - x) f(x) = -f(x)$. Also $u(0) = u(1) = 0$. If $Tf = 0$, then $f = -(Tf)'' = 0$, so $T$ is injective.
2. The function $v = \sin(n\pi x)/(n\pi)^2$ satisfies $-v'' = f_n$ and $v(0) = v(1) = 0$. The difference $w = Tf_n - v$ has $w'' = 0$ and $w(0) = w(1) = 0$, so $w = 0$. Hence $T f_n = f_n/(n\pi)^2$.
3. Put $g_n = g + f_n/(n\pi)^2 = T(f + f_n)$. Then $\lVert g_n - g \rVert_\infty = 1/(n\pi)^2 \to 0$, but the solutions $f + f_n$ and $f$ of $T h = g_n$ and $T h = g$ have the distance $\lVert f_n \rVert_\infty = 1$. So the inverse map $Tf \mapsto f$ on the range of $T$ is not continuous at any point $g$, and it is not bounded.
:::

::: solution exr:asc-peano-rn
1. Use the Euclidean norm $|\cdot|$ on $\mathbb{R}^n$. The induction of @lem:asc-euler-polygons goes through word for word: if $|y_i - y_0| \le M(t_i - a) \le Mh \le r$, then $(t_i, y_i) \in R$, so $|f(t_i, y_i)| \le M$ and $|y_{i+1} - y_0| \le M(t_{i+1} - a)$. The polygons have values in the ball and satisfy $|\varphi_m(t) - \varphi_m(s)| \le M |t - s|$.
2. The polygons form a bounded set of $C([a, a + h], \mathbb{R}^n)$ with one Lipschitz constant. By @thm:asc-arzela-ascoli with values in $\mathbb{R}^n$, a subsequence converges uniformly to some $\varphi$. The proof of @thm:asc-peano then applies to each coordinate. The step functions $g_m$ converge uniformly to $f(s, \varphi(s))$ by the uniform continuity of $f$ on the compact set $R$, and $\varphi$ solves the integral equation. By @lem:ode-integral-equation applied to each coordinate, $\varphi$ solves the problem.
3. Let $|f| \le M$ on $[a, b] \times \mathbb{R}^n$, and take $\alpha = b - a$ and $r = M(b - a)$, or $r = 1$ if $M = 0$. Then $h = \min(\alpha, r/M) = b - a$ for $M > 0$ and $h = \alpha = b - a$ for $M = 0$, and part 2 gives a solution on all of $[a, b]$.
:::

::: solution exr:asc-compact-range
1. Let $(f_n)$ be a Cauchy sequence in $C(X, Y)$. For each $x$ the sequence $(f_n(x))$ is a Cauchy sequence in $Y$, and $Y$ is complete by @prop:cpt-sequential-complete. Let $f(x)$ be its limit. If $d(f_n, f_k) < \varepsilon$ for $n, k \ge N$, then letting $k \to \infty$ gives $d_Y(f_n(x), f(x)) \le \varepsilon$ for all $x$. So $f_n \to f$ uniformly, and $f$ is continuous by @thm:nsp-uniform-limit.
2. Suppose that $\overline{A}$ is compact. Let $\varepsilon > 0$, and take a finite $\varepsilon/3$-net $g_1, \dots, g_q$ of $A$. Each $g_j$ is uniformly continuous, so one $\delta$ gives $d_Y(g_j(x), g_j(x')) < \varepsilon/3$ for all $j$ when $d(x, x') < \delta$. For $f \in A$ choose $j$ with $d(f, g_j) < \varepsilon/3$. Three steps give $d_Y(f(x), f(x')) < \varepsilon$. So $A$ is equicontinuous. Conversely, let $A$ be equicontinuous, and let $(f_n)$ be a sequence in $A$. The space $X$ has a countable dense set $D$ by @prop:cpt-separable. Each sequence in $Y$ has a convergent subsequence, so the diagonal argument of @prop:asc-diagonal gives a subsequence that converges at each point of $D$. The proof of @lem:asc-dense-convergence, with $d_Y$ in place of $|\cdot|$, shows that this subsequence is a Cauchy sequence in $C(X, Y)$. By part 1 it converges, so $A$ is relatively compact by @prop:asc-relatively-compact.
3. Here $X = Y = [0, 1]$, and the set has the Lipschitz constant $1$, so it is equicontinuous and relatively compact by part 2. It is closed, since the Lipschitz bound passes to limits at each point. So it is compact, and a continuous function on it attains its largest value by @thm:mcont-extreme-value.
:::
