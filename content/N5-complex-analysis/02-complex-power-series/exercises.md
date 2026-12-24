---
title: Exercises
---

::: exercise exr:cps-radii {level=1}
Find the radius of convergence of each series.

1. $\sum_{n \ge 1} \dfrac{(1 + i)^n}{n} z^n$.
2. $\sum_{n \ge 1} \dfrac{n!}{n^n} z^n$.
3. $\sum_{n \ge 0} 2^n z^{3n}$.
4. $\sum_{n \ge 0} \dfrac{z^n}{2^n + i^n}$.
:::

::: exercise exr:cps-values {level=1}
Write each number as $x + iy$, exactly and to three decimals.

1. $e^{-1 + 3\pi i/4}$ and $e^{i\pi/2} e^{-i\pi/6}$.
2. $\sin(i)$, $\cos(\pi + i)$ and $\sin(\frac{\pi}{2} + i \ln 2)$.
3. $\operatorname{Log}(1 - i)$ and $\operatorname{Log}(-3 - 4i)$.
:::

::: exercise exr:cps-all-values {level=1}
1. Find all values of $i^i$, and show that they are all real.
2. Find all values of $(-1)^{1/3}$, and mark the principal value.
3. Find the principal value of $(1 + i)^{1 + i}$ to three decimals.
:::

::: exercise exr:cps-modulus-exp {level=2}
1. Show that $|e^z| = e^{\operatorname{Re} z}$ and $\overline{e^z} = e^{\bar z}$.
2. Show that $|e^{z}| \le e^{|z|}$, with equality exactly when $z \ge 0$ is real.
3. Find all $z$ with $|e^{iz}| > 1$, and all $z$ with $|e^{z^2}| = 1$.
:::

::: exercise exr:cps-cos-zeros {level=2}
1. Show from the exponential form that $\cos z = 0$ exactly when $z = \frac{\pi}{2} + k\pi$, $k \in \mathbb{Z}$.
2. Show that $|\cos(x + iy)|^2 = \cos^2 x + \sinh^2 y$.
3. Solve $\cos z = -2$.
:::

::: exercise exr:cps-log-series {level=2}
1. Show that $\sum_{n \ge 1} (-1)^{n-1} z^n/n$ has the radius $1$ and converges on the unit circle except at $z = -1$.
2. Show that $\operatorname{Log} \frac{1 + z}{1 - z} = 2 \sum_{k \ge 0} \frac{z^{2k+1}}{2k + 1}$ for $|z| < 1$.
3. Use part 2 with $z = 1/3$ to compute $\ln 2$ to six decimals. How many terms do you need?
:::

::: exercise exr:cps-pythagoras {level=2}
1. Use the series @eq:cps-sin-cos and @thm:cauchy-product to show that the coefficient of $z^{2m}$ in $\cos^2 z + \sin^2 z$ is $\frac{(-1)^m}{(2m)!} \sum_{j=0}^{2m} (-1)^j \binom{2m}{j}$ for $m \ge 1$.
2. Deduce that $\cos^2 z + \sin^2 z = 1$ for all $z \in \mathbb{C}$.
3. Give a second proof from @eq:cps-sin-cos-exp.
:::

::: exercise exr:cps-sqrt-continuity {level=2}
1. Show that the principal square root is continuous on $\mathbb{C} \setminus (-\infty, 0)$, including $0$.
2. Show that it is not continuous at any point of $(-\infty, 0)$.
3. Show that the principal power $z \mapsto z^{1/2}$ is not holomorphic at $0$.
:::

::: exercise exr:cps-exp-compute {level=2 compute=true}
1. With `examples/N5/series` or your own program, compute $e^z$ for $z = 10i$, $100i$, $1000i$, $20 + 20i$ and $-30$ by @alg:cps-exp. Report the number of halvings, the number of terms, the error bound and the true relative error.
2. Sum the plain series $\sum z^n/n!$ in floating point for $z = 30i$, $100i$ and $-30$, and compare.
3. Explain why the bound grows like $|z|$.
:::

::: exercise exr:cps-lean {level=2 lean=true}
1. In Lean with Mathlib, state and prove that $e^{z + 2\pi i n} = e^z$ for each integer $n$, from `Complex.exp_periodic` and `Function.Periodic.int_mul`.
2. Find the statement of `Complex.exp_eq_one_iff`, and compare it with @thm:cps-exp-periodic.
3. Find the statement of `Complex.log_exp`. Which hypothesis corresponds to the strip of @prop:cps-exp-strip?
:::

::: lean exr:cps-lean
:::

::: exercise exr:cps-holomorphic-recentering {level=3}
A second proof of @thm:cps-holomorphic, from @thm:cps-recentering.

1. Let $f(z) = \sum_k b_k (z - b)^k$ for $|z - b| < \rho$. Show that $|f(z) - b_0 - b_1(z - b)| \le C |z - b|^2$ for $|z - b| \le \rho/2$, with a constant $C$.
2. Deduce that $f$ is complex differentiable at $b$ with $f'(b) = b_1$.
3. Use @eq:cps-recentering for $k = 1$ to show that $f'(b) = \sum_n n a_n (b - c)^{n-1}$.
:::

::: exercise exr:cps-periods-subgroup {level=3}
A second proof of the second claim of @thm:cps-exp-periodic. Let $P = \{ w \in \mathbb{C} : e^{z + w} = e^z \text{ for all } z \}$.

1. Show that $P = \{ w : e^w = 1 \}$, and that $P$ is a subgroup of $(\mathbb{C}, +)$.
2. Show that $|e^w - 1| \ge |w|/2$ for $|w| \le 1/2$, and deduce that $P \cap D(0, 1/2) = \{0\}$.
3. Show that $P \subseteq i\mathbb{R}$, and that a subgroup of $i\mathbb{R}$ whose only point in $D(0, 1/2)$ is $0$ has the form $i t \mathbb{Z}$ for a $t \ge 0$. Find $t$.
:::

::: exercise exr:cps-no-sqrt {level=3}
1. Suppose that $g$ is continuous on the unit circle $|z| = 1$ with $g(z)^2 = z$. Show that $h(t) = g(e^{it}) e^{-it/2}$ is continuous on $[0, 2\pi]$ with values in $\{1, -1\}$.
2. Deduce that $h$ is constant, and derive a contradiction from $h(0)$ and $h(2\pi)$.
3. Show that a branch $L$ of the logarithm on an open set gives the square root $e^{L/2}$. So part 2 gives a second proof of @prop:cps-no-global-log.
:::

::: exercise exr:cps-recentering-radius {level=3}
1. Find the series of $f(z) = 1/(1 - z)$ about a point $b$ with $|b| < 1$, and show that its radius is $|1 - b|$. For which $b$ is it equal to the radius $1 - |b|$ that @thm:cps-recentering promises?
2. Let $f(z) = \sum_{n \ge 0} z^{2^n}$, and let $\eta = e^{2\pi i j/2^m}$. Show that $f(t\eta) \to \infty$ as $t \to 1$ from below, and that the series of $f$ about $b = r\eta$, $0 \le r < 1$, has the radius $1 - r$.
3. Find the radius of the series of $\operatorname{Log}$ about $c$ for $c \in \mathbb{C}^-$, and show that the series differs from $\operatorname{Log}$ below the cut when $\operatorname{Re} c < 0$.
:::

::: exercise exr:cps-fejer {level=4 source=landau1929}
We build a power series with the radius $1$ that converges on the unit circle, but not uniformly. Put $L_n(w) = \sum_{k=1}^{n} w^k / k$ and $V_n(w) = (1 - w^n) L_n(w)$, a polynomial of degree $2n$.

1. Show that $\left| \sum_{k=1}^{p} w^k/k \right| \le 2/|1 - w|$ for $|w| = 1$, $w \ne 1$, and all $p$. Use @ex:cps-boundary.
2. Write $V_n(w) = \sum_{m=1}^{2n} v_m w^m$. Show that for $|w| = 1$, $w \ne 1$, each partial sum $\sum_{m \le p} v_m w^m$ has a modulus of at most $\min(2 H_n, 4/|1 - w|)$, with $H_n = \sum_{k \le n} 1/k$.
3. Put $\varepsilon_j = 1/j^2$, $n_j = \lceil e^{j^2} \rceil$ and $\alpha_j = j^{-1/2}$. Let $m_1 = 0$, $m_{j+1} = m_j + 2n_j$, and let $\sum c_m z^m$ be the sum of the $\varepsilon_j z^{m_j} V_{n_j}(z e^{-i \alpha_j})$, with disjoint ranges of degrees. Show that the series has the radius $1$ and converges at each point of the circle.
4. Show that the convergence is not uniform on the circle, by evaluating a partial sum at $z = e^{i \alpha_j}$.
:::

::: exercise exr:cps-exp-unique {level=4 source=steinshakarchi2003}
1. Let $f$ be holomorphic on $\mathbb{C}$ with $f' = f$ and $f(0) = 1$. Show that $f(z) = e^z$. Differentiate $f(z) e^{-z}$.
2. Show that $p_n(z) = \sum_{k=0}^{n} z^k / k!$ satisfies $|e^z - p_n(z)| \le \frac{|z|^{n+1}}{(n+1)!} e^{|z|}$.
3. Show that $p_n$ is the only polynomial $p$ of degree at most $n$ with $|e^z - p(z)| \le C |z|^{n+1}$ for small $|z|$.
4. Let $g$ be holomorphic on $\mathbb{C}$ with $g(z + w) = g(z) g(w)$ and $g'(0) = a$, and $g$ not identically $0$. Show that $g(z) = e^{az}$.
:::
