---
title: Exercises
---

::: exercise exr:mcont-epsilon-delta {level=1}
Prove with $\varepsilon$ and $\delta$, without @prop:mcont-composition, that these maps are continuous.

1. The product $(x, y) \mapsto xy$ from $\mathbb{R}^2$ with $d_\infty$ to $\mathbb{R}$, at the point $(a, b)$. Use $xy - ab = (x - a) y + a (y - b)$.
2. The map $x \mapsto 1/x$ on $(0, \infty)$, at the point $a$. Show that $\delta = \min(a/2, a^2 \varepsilon / 2)$ works.
3. The map $(x, y) \mapsto \max(x, y)$ from $\mathbb{R}^2$ with $d_\infty$ to $\mathbb{R}$. Show that it is a Lipschitz map with the constant $1$.
:::

::: exercise exr:mcont-evaluation-lipschitz {level=1}
Let $C[0, 1]$ carry the uniform distance $d_\infty$.

1. Show that $f \mapsto f(0) + f(1)$ is a Lipschitz map with the constant $2$, and that no smaller constant works.
2. Show that $f \mapsto \max_{[0, 1]} f$ is a Lipschitz map with the constant $1$.
3. Show that $f \mapsto \int_0^1 f(t)^2\, dt$ is continuous, and that it is not a Lipschitz map. Use the constant functions $f = c$.
:::

::: exercise exr:mcont-half-line {level=1}
1. Show that $x \mapsto x/(1 - x)$ is a homeomorphism from $(0, 1)$ onto $(0, \infty)$, and find its inverse.
2. Find a homeomorphism from $(0, 1)$ onto $\mathbb{R}$ built from the map of part 1 and the logarithm.
3. Show that the open unit disc of $\mathbb{R}^2$ is homeomorphic to $\mathbb{R}^2$, with the map $x \mapsto x/(1 - d_2(x, 0))$.
:::

::: exercise exr:mcont-distance-continuous {level=2}
Let $X$ be a metric space, and give $X \times X$ the product metric $d_1((x, y), (x', y')) = d(x, x') + d(y, y')$ (@def:ms-product-metric).

1. Show that $|d(x, y) - d(x', y')| \le d(x, x') + d(y, y')$. Deduce that the distance $d \colon X \times X \to \mathbb{R}$ is a Lipschitz map with the constant $1$.
2. Deduce that $x_n \to x$ and $y_n \to y$ imply $d(x_n, y_n) \to d(x, y)$.
3. Show that the diagonal $\{ (x, x) : x \in X \}$ is closed in $X \times X$.
:::

::: exercise exr:mcont-lipschitz-uniform {level=2}
1. Show that the composition of a Lipschitz map with the constant $L_1$ and one with the constant $L_2$ is a Lipschitz map with the constant $L_1 L_2$.
2. Show that a map that is Hölder continuous with some exponent $\alpha$ is uniformly continuous.
3. Let $f \colon [a, b] \to \mathbb{R}$ satisfy $|f(x) - f(y)| \le C |x - y|^\alpha$ with $\alpha > 1$. Show that $f$ is differentiable with $f' = 0$, and deduce that $f$ is constant.
4. Show that a Hölder continuous map with exponent $\alpha$ on a bounded metric space is Hölder continuous with each exponent $\beta < \alpha$.
:::

::: exercise exr:mcont-square-not-uniform {level=2}
1. Show that $f(x) = x^2$ is not uniformly continuous on $\mathbb{R}$, with the points $n$ and $n + 1/n$.
2. Find the modulus of continuity of $x^2$ on $[-R, R]$, and check that it tends to $0$.
3. Show that $\sin(1/x)$ is not uniformly continuous on $(0, 1]$, and that $x \sin(1/x)$ is.
4. Show that $\sqrt{x}$ is uniformly continuous on $[0, \infty)$ and is not a Lipschitz function there.
:::

::: exercise exr:mcont-closed-graph {level=2}
The graph of a map $f \colon X \to Y$ is the set $G = \{ (x, f(x)) : x \in X \}$ of $X \times Y$, with the product metric $d_1$.

1. Show that the graph of a continuous map is closed.
2. Let $f(x) = 1/x$ for $x \ne 0$ and $f(0) = 0$. Show that the graph of $f$ is closed in $\mathbb{R}^2$ and that $f$ is not continuous.
3. Let $Y$ be compact and let the graph of $f$ be closed. Show that $f$ is continuous. Take $x_n \to x$, and show that each subsequence of $f(x_n)$ has a further subsequence that converges to $f(x)$.
:::

::: exercise exr:mcont-pasting {level=2}
1. Let $X = A \cup B$ with $A$ and $B$ closed, and let $f \colon X \to Y$ be continuous on $A$ and on $B$. Show that $f$ is continuous, with (3) of @thm:mcont-open-preimage.
2. Show that the same holds when $A$ and $B$ are open.
3. Show by an example with $X = \mathbb{R}$ that the claim fails when $A$ is closed and $B$ is open.
4. Show that the map that is $x \mapsto x$ on $[0, 1]$ and $x \mapsto 2 - x$ on $[1, 2]$ is continuous.
:::

::: exercise exr:mcont-lean {level=2 lean=true}
In Mathlib, `Continuous f` says that `f` is continuous, and `LipschitzWith K f` says that `f` is a Lipschitz map with the constant `K`. Prove in Lean that $x \mapsto d(x, p)$ is continuous on a metric space, with `Continuous.dist`, and that the distance is continuous on $X \times X$, with `continuous_dist`. Show that a Lipschitz map is continuous, with `LipschitzWith.continuous`. Then derive the $\varepsilon$ and $\delta$ form of continuity from `Metric.continuous_iff`.
:::

::: lean exr:mcont-lean
:::

::: exercise exr:mcont-closed-map {level=3}
A map $f \colon X \to Y$ is closed when $f(F)$ is closed in $Y$ for each closed set $F$ of $X$.

1. Show that a continuous map from a compact space to a metric space is closed.
2. Show that a closed continuous bijection is a homeomorphism. Deduce @thm:mcont-compact-bijection again.
3. Show that the map $f$ of @ex:mcont-circle-bijection is not closed, with the closed set $[\pi, 2\pi)$ of $[0, 2\pi)$.
4. Show that the projection $(x, y) \mapsto x$ from $\mathbb{R}^2$ to $\mathbb{R}$ is not closed, with the hyperbola $xy = 1$. Show that its restriction to $\mathbb{R} \times K$ is closed when $K$ is compact.
:::

::: exercise exr:mcont-heine-cantor-lebesgue {level=3}
Prove @thm:mcont-heine-cantor with a Lebesgue number. Let $f \colon K \to Y$ be continuous on the compact space $K$, and let $\varepsilon > 0$.

1. Show that the sets $U_x = f^{-1}(B(f(x), \varepsilon/2))$, for $x \in K$, form an open cover of $K$.
2. Let $\delta$ be a Lebesgue number of this cover (@thm:cpt-lebesgue-number). Show that $d(y, z) < \delta$ implies $d(f(y), f(z)) < \varepsilon$.
3. Explain why the proof fails on $(0, 1]$ for $f(x) = 1/x$.
:::

::: exercise exr:mcont-circle-interval {level=3}
Let $S$ be the unit circle of $\mathbb{R}^2$. This exercise shows that $S$ and $[0, 1]$ are not homeomorphic, although both are compact, by removing a point.

1. Suppose that $h \colon S \to [0, 1]$ is a homeomorphism, and let $p \in S$ with $h(p) = \tfrac12$. Show that there is a continuous map $\gamma \colon [0, 1] \to S$ with $p$ not in its image, $h(\gamma(0)) < \tfrac12$ and $h(\gamma(1)) > \tfrac12$. Use an arc of the circle.
2. Apply the intermediate value theorem (@thm:intermediate-value) to $h \circ \gamma$, and reach a contradiction.
3. Show in the same way that $\mathbb{R}^2$ and $\mathbb{R}$ are not homeomorphic.
4. Show that $[0, 1]$ and $[0, 1)$ are not homeomorphic, and that $(0, 1)$ and $[0, 1)$ are not homeomorphic.
:::

::: exercise exr:mcont-totally-bounded-image {level=3}
1. Let $f \colon X \to Y$ be uniformly continuous and let $A \subseteq X$ be totally bounded. Show that $f(A)$ is totally bounded.
2. Show that a continuous map need not send a totally bounded set to a totally bounded set.
3. Deduce that a uniformly continuous function on a bounded set of $\mathbb{R}^m$ is bounded.
4. Let $f \colon (0, 1) \to \mathbb{R}$ be uniformly continuous. Show that $f$ extends to a continuous function on $[0, 1]$, with @thm:cmpl-extension.
:::

::: exercise exr:mcont-distance-compact-closed {level=3}
For nonempty sets $A$ and $B$ of a metric space, let $d(A, B) = \inf \{ d(a, b) : a \in A, b \in B \}$.

1. Let $K$ and $L$ be nonempty compact sets. Show that there are points $a \in K$ and $b \in L$ with $d(a, b) = d(K, L)$.
2. Let $K$ be compact and $F$ closed in $\mathbb{R}^m$, both nonempty. Show that there are points $a \in K$ and $b \in F$ with $d(a, b) = d(K, F)$. Use the closed bounded set of the points of $F$ within distance $d(K, F) + 1$ of $K$.
3. Show that part 2 fails in $\ell^2$. Use the set $K = \{ 0 \}$ and the points $(1 + 1/n) e^{(n)}$.
:::

::: exercise exr:mcont-tietze {level=4 source=tietze1915}
Tietze proved in 1915 that a continuous function on a closed set of a metric space extends to the whole space, with the same bounds when it is bounded. Let $A$ be a nonempty closed set of a metric space $X$ and let $f \colon A \to [-1, 1]$ be continuous.

1. Let $u \colon A \to [-c, c]$ be continuous, with $c > 0$. Show that there is a continuous $v \colon X \to [-c/3, c/3]$ with $|u(x) - v(x)| \le 2c/3$ for all $x \in A$. Use @prop:mcont-urysohn for the sets where $u \le -c/3$ and where $u \ge c/3$, and treat the case where one of them is empty.
2. Apply part 1 again and again, to $f$ and then to the errors, and get continuous $v_n \colon X \to \mathbb{R}$ with $|v_n| \le \tfrac13 (\tfrac23)^{n-1}$ and $|f - (v_1 + \dots + v_n)| \le (\tfrac23)^n$ on $A$.
3. Show that $F = \sum_n v_n$ is a continuous function on $X$ with values in $[-1, 1]$ and with $F = f$ on $A$. For the continuity, compare $F$ with a partial sum on a ball and use an argument with $\varepsilon/3$.
4. Let $f \colon A \to \mathbb{R}$ be continuous and not bounded. Show that $f$ extends to a continuous function on $X$. Apply part 3 to a homeomorphism of $\mathbb{R}$ onto $(-1, 1)$ composed with $f$, and correct the extension on the closed set where it takes the values $\pm 1$.
:::

::: exercise exr:mcont-hilbert-curve {level=4 source=hilbert1891}
Hilbert gave in 1891 a continuous map from $[0, 1]$ onto the square $Q = [0, 1]^2$. For $n \ge 0$, cut $Q$ into $4^n$ closed squares of side $2^{-n}$ and cut $[0, 1]$ into the $4^n$ intervals $I_{n,k} = [k 4^{-n}, (k + 1) 4^{-n}]$. Hilbert lists the squares as $Q_{n,0}, \dots, Q_{n,4^n - 1}$, so that two squares with consecutive numbers share a side, and so that $Q_{n,k}$ is the union of $Q_{n+1,4k}, \dots, Q_{n+1,4k+3}$. Take such a list as given.

1. For each $n$, let $h_n \colon [0, 1] \to Q$ be a continuous map with $h_n(I_{n,k}) \subseteq Q_{n,k}$ for each $k$, for example the polygon through the centres of the squares. Show that $d_2(h_m(t), h_n(t)) \le \sqrt 2 \cdot 2^{-n}$ for $m \ge n$ and all $t$.
2. Deduce that $h_n$ converges uniformly to a continuous map $h \colon [0, 1] \to Q$, and that $h(I_{n,k}) \subseteq Q_{n,k}$.
3. Show that $h$ is onto. Use @thm:mcont-compact-image, and show that $h([0, 1])$ is closed and meets each square $Q_{n,k}$.
4. Show that $d_2(h(s), h(t)) \le \sqrt 5 \cdot 2^{-n}$ when $|s - t| \le 4^{-n}$. Deduce that $h$ is Hölder continuous with exponent $\tfrac12$.
5. Show that $h$ is not injective, with @thm:mcont-compact-bijection and the method of @exr:mcont-circle-interval.
:::

::: exercise exr:mcont-modulus-compute {level=2 compute=true}
1. Write a program for @alg:mcont-modulus. Check it on $\sqrt{x}$ at the points $i/1024$, $i = 0, \dots, 1024$, against $\omega(\delta) = \sqrt{\delta}$, and against a check of all pairs on random data.
2. Let $f(x) = x \log x$ on $[0, 1]$, with $f(0) = 0$. Compute the modulus of the samples at the points $i/4096$ for the steps $\delta = 2^{-k}$, $k = 2, \dots, 10$. Compare it with $\delta \log(1/\delta)$, and fit a line to the points $(\log \delta, \log \omega(\delta))$. Is $f$ a Lipschitz function? Is it Hölder continuous with exponent $\tfrac12$?
3. Let $W(x) = \sum_{k=0}^{11} 2^{-k/2} \cos(2^k \pi x)$. Repeat part 2 for $W$, and compare the slope with $\tfrac12$.
:::
