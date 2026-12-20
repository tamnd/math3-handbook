---
title: Exercises
---

::: exercise exr:nsp-norms-practice {level=1}
1. On $[0, 1]$ find $\lVert f \rVert_\infty$, $\lVert f \rVert_1$ and $\lVert f \rVert_{C^1}$ for $f(x) = x^3 - x$ and for $f(x) = \sin(\pi x)$.
2. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$ for the sequence $x_k = 2^{-k}$, $k \ge 1$.
3. For which real $p$ does the sequence $x_k = k^{-p}$ lie in $\ell^1$, in $\ell^2$, in $\ell^\infty$ and in $c_0$?
:::

::: exercise exr:nsp-uniform-or-not {level=1}
Decide whether $f_n$ converges uniformly on the given set, and find the pointwise limit.

1. $f_n(x) = x/n$ on $[0, 1]$, and on $\mathbb{R}$.
2. $f_n(x) = nx/(1 + n^2 x^2)$ on $[0, 1]$, and on $[1, 2]$.
3. $f_n(x) = \sqrt{x^2 + 1/n^2}$ on $\mathbb{R}$.
4. $\gamma_n(t) = (\cos t, \sin t) + \tfrac1n (\cos nt, \sin nt)$ on $[0, 2\pi]$, as maps into $\mathbb{R}^2$ with $d_2$.
:::

::: exercise exr:nsp-matrix-norms {level=1}
Let $A$ be the matrix with the rows $(2, -1)$ and $(1, 3)$.

1. Find $\lVert A \rVert$ for the norm $\lVert \cdot \rVert_\infty$ on $\mathbb{R}^2$, with @ex:nsp-operators.
2. Show that for the norm $\lVert \cdot \rVert_1$ on both sides, the norm of a matrix is its largest column sum $\max_j \sum_i |a_{ij}|$. Find $\lVert A \rVert$ for this norm.
3. Show that $\lVert A^2 \rVert \le \lVert A \rVert^2$ for both norms, and compare the two sides.
:::

::: exercise exr:nsp-integral-operator-norm {level=2}
Let $k$ be continuous on $[a, b]^2$, and let $T$ be the integral operator of @sec:nsp-operators on $C[a, b]$.

1. If $k \ge 0$, show that $\lVert T \rVert = \max_x \int_a^b k(x, y) \, dy$. Use $f = 1$.
2. Find $\lVert T \rVert$ for $k(x, y) = x - y$ on $[0, 1]^2$.
3. In general, let $x_0$ be a point where $\int_a^b |k(x, y)| \, dy$ is largest, and let $f_\varepsilon(y) = k(x_0, y)/(|k(x_0, y)| + \varepsilon)$. Show that $Tf_\varepsilon(x_0) \ge \int_a^b |k(x_0, y)| \, dy - \varepsilon (b - a)$, and deduce that $\lVert T \rVert = \max_x \int_a^b |k(x, y)| \, dy$.
:::

::: exercise exr:nsp-c0-closed {level=2}
1. Show that $c_0$ is a closed subspace of $\ell^\infty$. So $c_0$ is a Banach space.
2. Show that $c_{00}$ is dense in $c_0$: each $x \in c_0$ is a limit of sequences of $c_{00}$.
3. Show that the closure of $c_{00}$ in $\ell^\infty$ is $c_0$. Find the distance from $(1, 1, 1, \dots)$ to $c_0$.
:::

::: exercise exr:nsp-dini-fails {level=2}
Dini's theorem (@prop:nsp-dini) has four hypotheses: $K$ is compact, the $f_n$ are continuous, the sequence is monotone, and the limit is continuous. For each hypothesis, give an example where it fails, the other three hold, and the convergence is not uniform.
:::

::: exercise exr:nsp-polynomials-incomplete {level=2}
Let $P$ be the space of the polynomials on $[0, 1]$, with the sup norm.

1. Show that the Taylor polynomials $p_n(x) = \sum_{k \le n} x^k/k!$ form a Cauchy sequence of $P$ with no limit in $P$.
2. Show that for each $n$, the polynomials of degree at most $n$ form a closed subspace of $C[0, 1]$.
3. Show that the map $p \mapsto p(2)$ is linear on $P$ and not bounded.
:::

::: exercise exr:nsp-power-series-uniform {level=2}
1. Show that $\sum_{n \ge 1} x^n/n^2$ converges uniformly on $[-1, 1]$, and that its sum is continuous there.
2. Show that the series of derivatives $\sum_{n \ge 1} x^{n-1}/n$ converges uniformly on $[-r, r]$ for each $r < 1$.
3. Deduce that the sum $f$ of part 1 is differentiable on $(-1, 1)$, with $f'(x) = \sum_{n \ge 1} x^{n-1}/n$.
:::

::: exercise exr:nsp-volterra {level=2}
Let $V$ be the linear map on $C[0, 1]$ with $(Vf)(x) = \int_0^x f(t) \, dt$.

1. Show that $|V^k f(x)| \le \lVert f \rVert_\infty \, x^k/k!$, and deduce $\lVert V^k \rVert \le 1/k!$.
2. Show that the series $S = \sum_k \lambda^k V^k$ converges in $L(C[0, 1])$ for each real $\lambda$, although $\lVert \lambda V \rVert \ge 1$ for $|\lambda| \ge 1$.
3. Show that $(I - \lambda V) S = S (I - \lambda V) = I$, where $I$ is the identity map. So the equation $f - \lambda V f = g$ has exactly one solution $f = Sg$ in $C[0, 1]$.
4. Find $f$ for $g = 1$.
:::

::: exercise exr:nsp-lean {level=2 lean=true}
State these facts in Lean 4 with Mathlib, and prove each with a lemma of the library. Mathlib writes `E →L[ℝ] F` for the bounded linear maps, which it calls continuous linear maps, and `‖T‖` for the operator norm.

1. The bound $\lVert Tx \rVert \le \lVert T \rVert \, \lVert x \rVert$.
2. If $\lVert Tx \rVert \le M \lVert x \rVert$ for all $x$, with $M \ge 0$, then $\lVert T \rVert \le M$.
3. The bound $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$ of @thm:nsp-bounded-continuous.
4. In a Banach space, an absolutely convergent series converges (@thm:nsp-absolute-series).
:::

::: lean exr:nsp-lean
:::

::: exercise exr:nsp-certified-sup-compute {level=2 compute=true}
1. Write a program for @alg:nsp-certified-sup. Check it on $x^n (1 - x)$ on $[0, 1]$, whose maximum is $n^n/(n + 1)^{n+1}$, with the Lipschitz constant $2n + 1$.
2. Write an adaptive version, which splits a cell only while its bound exceeds the best value so far by more than a tolerance $\tau$. Compare the numbers of values of $f$ that the two versions need for $n = 20$ and $\tau = 10^{-6}$.
3. Use the program to find $\lVert s_n - f \rVert_\infty$ for the series of @ex:nsp-cosine-series and $n = 2, 5, 10$. Compare with the tail $t_n$.
:::

::: exercise exr:nsp-absolute-series {level=3}
Prove the converse in @thm:nsp-absolute-series. Let $V$ be a normed space in which each absolutely convergent series converges, and let $(x_n)$ be a Cauchy sequence of $V$.

1. Choose $n_1 < n_2 < \dots$ with $\lVert x_m - x_{n_j} \rVert < 2^{-j}$ for all $m \ge n_j$.
2. Show that the series $\sum_j (x_{n_{j+1}} - x_{n_j})$ converges absolutely, and deduce that the subsequence $(x_{n_j})$ converges.
3. Conclude with @prop:cmpl-cauchy-bounded that $(x_n)$ converges.
4. Use the result to give a second proof that $\ell^1$ is complete.
:::

::: exercise exr:nsp-norms-induction {level=3}
This exercise proves @prop:nsp-norms-equivalent by induction on the dimension, without compactness. Let $\lVert \cdot \rVert$ be a norm on a space $V$ with the basis $e_1, \dots, e_n$, and suppose that the claim holds in dimension $n - 1$.

1. Let $Y$ be the subspace of the sums of $e_1, \dots, e_{n-1}$. Show that $Y$ with the norm $\lVert \cdot \rVert$ is complete, and so closed in $V$.
2. Let $\delta$ be the distance from $e_n$ to $Y$. Show that $\delta > 0$, and that $\lVert y + c e_n \rVert \ge |c| \delta$ for $y \in Y$ and $c \in \mathbb{R}$.
3. Deduce that $\lVert y \rVert \le (1 + \lVert e_n \rVert/\delta) \lVert y + c e_n \rVert$, and finish the proof of $\lVert x \rVert \ge a \lVert x \rVert_1$.
:::

::: exercise exr:nsp-dual-c0 {level=3}
A bounded linear map $V \to \mathbb{R}$ is a bounded linear functional. Let $e_k$ be the sequence with $1$ in place $k$ and $0$ elsewhere.

1. For $a \in \ell^1$ let $\varphi_a(x) = \sum_k a_k x_k$ for $x \in c_0$. Show that $\varphi_a$ is a bounded linear functional on $c_0$ with $\lVert \varphi_a \rVert = \lVert a \rVert_1$.
2. Let $\varphi$ be a bounded linear functional on $c_0$, and let $a_k = \varphi(e_k)$. Test $\varphi$ on the sequence $(\pm 1, \dots, \pm 1, 0, 0, \dots)$ of the signs of $a_1, \dots, a_n$, and show that $\sum_k |a_k| \le \lVert \varphi \rVert$.
3. Show that $\varphi = \varphi_a$. Use @exr:nsp-c0-closed and the continuity of $\varphi$.
:::

::: exercise exr:nsp-riesz-best {level=3}
1. Let $Y$ be a finite-dimensional subspace of a normed space $V$, and let $v \in V$. Show that some $y_0 \in Y$ satisfies $\lVert v - y_0 \rVert = \inf_{y \in Y} \lVert v - y \rVert$. Deduce that Riesz's lemma holds with $\theta = 1$ when $Y$ is finite-dimensional and $Y \ne V$.
2. Let $\varphi$ be a bounded linear functional on $V$ with $\varphi \ne 0$, and let $Y = \{ x : \varphi(x) = 0 \}$. Show that $Y$ is closed and that the distance from $x$ to $Y$ is $|\varphi(x)|/\lVert \varphi \rVert$.
3. On $c_0$ let $\varphi(x) = \sum_k 2^{-k} x_k$. Use @exr:nsp-dual-c0 and part 2 to show that no $x \in c_0$ with $\lVert x \rVert_\infty = 1$ has the distance $1$ from $Y$. So Riesz's lemma fails with $\theta = 1$.
:::

::: exercise exr:nsp-power-series-trace {level=3}
1. Let $f_n$ be continuous on $[a, b]$, and let $(f_n)$ be uniformly Cauchy on $(a, b)$. Show that $(f_n)$ is uniformly Cauchy on $[a, b]$.
2. Let $\sum a_n x^n$ converge uniformly on $(-1, 1)$. Show that $\sum a_n$ and $\sum (-1)^n a_n$ converge, and that the series converges uniformly on $[-1, 1]$.
3. Show that $\sum x^n/n$ does not converge uniformly on $[0, 1)$, and that $\sum (-1)^n x^n/n$ does converge uniformly on $[0, 1]$.
:::

::: exercise exr:nsp-parallelogram {level=4 source=jordanvonneumann1935}
A norm comes from an inner product when $\lVert x \rVert^2 = \langle x, x \rangle$ for a symmetric bilinear form $\langle \cdot, \cdot \rangle$ with $\langle x, x \rangle > 0$ for $x \ne 0$. Jordan and von Neumann proved in 1935 that this holds exactly when the norm satisfies the parallelogram law
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 . $$

1. Show that a norm that comes from an inner product satisfies the law.
2. Show that the norms of $\ell^1$, $\ell^\infty$ and $C[0, 1]$ do not satisfy it. Test $e_1$ and $e_2$, and two functions with disjoint supports.
3. Let the law hold, and put $\langle x, y \rangle = \tfrac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$. Show that $\langle x, x \rangle = \lVert x \rVert^2$ and that the form is symmetric.
4. Apply the law to the pairs $(x + y, z)$ and $(x - y, z)$, subtract, and show that $\langle x + z, y \rangle + \langle x - z, y \rangle = 2 \langle x, y \rangle$. Deduce $\langle x + x', y \rangle = \langle x, y \rangle + \langle x', y \rangle$.
5. Deduce $\langle c x, y \rangle = c \langle x, y \rangle$ first for integers $c$, then for rational $c$, and then for real $c$ by continuity.
:::

::: exercise exr:nsp-riesz-compact {level=4 source=riesz1918}
Riesz proved his lemma in 1918 to study equations $x - Tx = y$ in $C[a, b]$, where $T$ sends the unit ball into a compact set. Let $V$ be a normed space and $T \in L(V)$, and let the closure of $T(\{ x : \lVert x \rVert \le 1 \})$ be compact.

1. Show that $N = \{ x : Tx = x \}$ is a closed subspace of $V$.
2. Show that the closed unit ball of $N$ lies in the closure of the image of the unit ball under $T$, and that it is compact.
3. Deduce that $N$ is finite-dimensional.
4. Show that on an infinite-dimensional normed space, the identity map does not send the unit ball into a compact set.
:::
