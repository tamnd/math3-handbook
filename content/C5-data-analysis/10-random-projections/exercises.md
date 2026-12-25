---
title: Exercises
---

::: exercise exr:jll-mean-variance {level=1}
Let $f(x) = Gx/\sqrt{k}$ be a Gaussian random projection and $x \in \mathbb{R}^d$ fixed. Use @eq:jll-chi to show that $\operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$ and that the variance of $\lVert f(x) \rVert^2$ is $2 \lVert x \rVert^4 / k$. How many rows make the standard deviation of the ratio $\lVert f(x) \rVert^2 / \lVert x \rVert^2$ at most 0.1?
:::

::: exercise exr:jll-million {level=1}
Check that @eq:jll-bound asks for 11842 rows when $n = 10^6$ and $\varepsilon = 0.1$. How many rows does it ask for when $n = 10^6$ and $\varepsilon = 0.2$, and when $n = 10^9$ and $\varepsilon = 0.1$? Which change costs more rows: a thousand times as many points, or half the distortion?
:::

::: exercise exr:jll-sign-proxy {level=1}
Let $X$ be a random sign. Prove that $X \in \operatorname{subG}(1)$ without Hoeffding's lemma: compare the power series of $\cosh t$ and $e^{t^2/2}$ term by term.
:::

::: exercise exr:jll-uniform-proxy {level=1}
Let $U$ be uniform on $[-1, 1]$.

1. Show that $\operatorname{E} e^{tU} = \sinh(t)/t$ for $t \ne 0$.
2. Compare the power series of $\sinh(t)/t$ and $e^{t^2/6}$ term by term, and show that $U \in \operatorname{subG}(\frac13)$.
3. Show that no proxy smaller than $\frac13$ works.
:::

::: exercise exr:jll-coins {level=1}
Toss a fair coin 1000 times and let $S$ be the number of heads. Use @eq:jll-hoeffding to bound $P(\lvert S - 500 \rvert \ge 50)$. Find the least whole number $s$ for which the bound on $P(\lvert S - 500 \rvert \ge s)$ is at most 0.01. Compare $s$ with the standard deviation of $S$.
:::

::: exercise exr:jll-variance-proxy {level=2}
Let $X \in \operatorname{subG}(\sigma^2)$. Expand both sides of @eq:jll-subgaussian in powers of $t$ near $t = 0$, and show that $\operatorname{E} X^2 \le \sigma^2$. Show also that the inequality @eq:jll-subgaussian by itself forces $\operatorname{E} X = 0$.
:::

::: exercise exr:jll-tail-moments {level=2}
Let $X$ be a random variable with $P(\lvert X \rvert \ge s) \le 2 e^{-s^2/2}$ for every $s \ge 0$. Use $\operatorname{E} X^2 = \int_0^\infty 2s \, P(\lvert X \rvert \ge s) \, ds$ to show that $\operatorname{E} X^2 \le 4$. By @prop:jll-subgaussian-tail this holds for each $X \in \operatorname{subG}(1)$. Which better bound does @exr:jll-variance-proxy give?
:::

::: exercise exr:jll-independence {level=2}
Let $X$ and $X'$ be independent random signs.

1. Show that $X + X'$ lies in $\operatorname{subG}(2)$.
2. Show that $X + X = 2X$ has $\operatorname{E} e^{t \cdot 2X} = \cosh 2t$, and that $\cosh 2t > e^{t^2}$ for small $t \ne 0$. Conclude that $2X$ is not in $\operatorname{subG}(2)$.
3. Which is the least proxy of $2X$?
:::

::: exercise exr:jll-signs-mean {level=2}
Let $R$ be a $k \times d$ matrix of independent random signs, and let $x \in \mathbb{R}^d$. Show that $\operatorname{E} \lVert Rx \rVert^2 / k = \lVert x \rVert^2$ and that
$$ \operatorname{Var} \frac{\lVert Rx \rVert^2}{k} = \frac{2}{k} \Big( \lVert x \rVert^4 - \sum_{j=1}^d x_j^4 \Big) . $$
Compare this with the Gaussian variance of @exr:jll-mean-variance. For which $x$ does a sign projection keep $\lVert x \rVert^2$ exactly?
:::

::: exercise exr:jll-inner-products {level=2}
Let $f$ be a linear map with $(1 - \varepsilon) \lVert v \rVert^2 \le \lVert f(v) \rVert^2 \le (1 + \varepsilon) \lVert v \rVert^2$ for $v = x + y$ and $v = x - y$. Use the identity $4 x^{\mathsf T} y = \lVert x + y \rVert^2 - \lVert x - y \rVert^2$ to show that
$$ \lvert f(x)^{\mathsf T} f(y) - x^{\mathsf T} y \rvert \le \frac{\varepsilon}{2} \big( \lVert x \rVert^2 + \lVert y \rVert^2 \big) . $$
To which set of points must one apply @thm:jll-lemma so that the map keeps all inner products $x_i^{\mathsf T} x_j$ of $n$ unit vectors within $\varepsilon$?
:::

::: exercise exr:jll-lean-mgf {level=2 lean=true}
In Lean with Mathlib, `gaussianReal μ v` is the normal law on $\mathbb{R}$ with the mean $\mu$ and the variance $v \ge 0$. The term `mgf id P t` is the moment generating function of the law $P$ at $t$. Prove @prop:mgf-normal in this form, and then the case of the standard normal law, which is part 1 of @prop:jll-gaussian-bounded with equality. Use the lemma `mgf_id_gaussianReal` of Mathlib.

```lean
import Mathlib.Probability.Distributions.Gaussian.Real

open ProbabilityTheory

theorem jll_mgf_normal (μ : ℝ) (v : NNReal) (t : ℝ) :
    mgf id (gaussianReal μ v) t = Real.exp (μ * t + v * t ^ 2 / 2) := by
  sorry

theorem jll_mgf_std_normal (t : ℝ) :
    mgf id (gaussianReal 0 1) t = Real.exp (t ^ 2 / 2) := by
  sorry
```
:::

::: lean exr:jll-lean-mgf
:::

::: exercise exr:jll-chi-best {level=3}
Let $Q \sim \chi^2(k)$ and $0 < \varepsilon < 1$.

1. Show that the function $\lambda \mapsto e^{-\lambda (1 + \varepsilon) k} (1 - 2\lambda)^{-k/2}$ on $(0, \frac12)$ is least at $\lambda = \varepsilon / (2(1 + \varepsilon))$. So @eq:jll-chi-upper is the best bound that the method of Chernoff gives.
2. Do the same for the lower tail, and show that the best bound is $\exp\big( \frac{k}{2} (\varepsilon + \ln(1 - \varepsilon)) \big)$.
3. Show that the lower bound is the smaller one, and explain why the cubic term in @eq:jll-chi-tail comes from the upper tail.
:::

::: exercise exr:jll-beta {level=3}
Let $\beta > 0$ and $k \ge (4 + 2\beta) \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$. Change the proof of @thm:jll-lemma to show that the Gaussian random projection satisfies @eq:jll-keep for all pairs with probability at least $1 - n^{-\beta}$. How many rows does this ask for the bitmaps with $\varepsilon = 0.5$ and $\beta = 1$?
:::

::: exercise exr:jll-net-lower {level=3}
A $\rho$-net of the unit ball $B$ of $\mathbb{R}^d$ is a finite set $T \subseteq B$ such that each $y \in B$ has some $t \in T$ with $\lVert y - t \rVert < \rho$.

1. Compare volumes to show that each $\rho$-net of $B$ has at least $\rho^{-d}$ points.
2. Change the proof of @thm:jll-net to show that $B$ has a $\rho$-net with at most $(1 + 2/\rho)^d$ points.
3. Conclude that, for a fixed $\rho < 1$, the least size of a $\rho$-net of $B$ grows exponentially in $d$.
:::

::: exercise exr:jll-sketch-coefficients {level=3}
In the setting of @thm:jll-sketch, let $\hat r = X \hat b - y$.

1. Show that $X(\tilde b - \hat b)$ is orthogonal to $\hat r$, and that $\lVert X \tilde b - y \rVert^2 = \lVert X (\tilde b - \hat b) \rVert^2 + \lVert \hat r \rVert^2$.
2. Deduce that $\lVert X (\tilde b - \hat b) \rVert^2 \le \frac{2\varepsilon}{1 - \varepsilon} \lVert \hat r \rVert^2$.
3. Use the least singular value of $X$ to bound $\lVert \tilde b - \hat b \rVert$. Why can the coefficients move far when $X$ is badly conditioned, even when the residual is nearly the least one?
:::

::: exercise exr:jll-random-subspace {level=4 source=dasgupta2003}
Johnson and Lindenstrauss projected onto a random subspace. Take a fixed unit vector and a uniformly random subspace of dimension $k$. By symmetry, the squared length of the orthogonal projection of the vector onto the subspace has the same law as $L = y_1^2 + \dots + y_k^2$, where $y = g / \lVert g \rVert$ and $g \in \mathbb{R}^d$ has independent standard normal entries. Take this as given.

1. Show that $L = Q_1 / (Q_1 + Q_2)$, where $Q_1 \sim \chi^2(k)$ and $Q_2 \sim \chi^2(d - k)$ are independent, and that $\operatorname{E} L = k/d$.
2. Let $0 < a < 1$. Show that $Q_1 \le (1 + a) k$ and $Q_1 + Q_2 \ge (1 - a) d$ together give $L \le \frac{1 + a}{1 - a} \cdot \frac{k}{d}$.
3. Choose $a$ with $\frac{1 + a}{1 - a} = 1 + \varepsilon$, and use @thm:jll-chi-squared to bound $P\big( L > (1 + \varepsilon) k/d \big)$. Treat the lower tail in the same way.
4. Deduce a version of @thm:jll-lemma for the map $x \mapsto \sqrt{d/k} \, Px$, where $P$ is the orthogonal projection onto a random subspace of dimension $k$.
:::

::: exercise exr:jll-achlioptas {level=4 source=achlioptas2003}
Let $r \in \mathbb{R}^d$ have independent random signs as entries, let $g \in \mathbb{R}^d$ have independent standard normal entries, and let $\lVert x \rVert = 1$. Let $Y = (r^{\mathsf T} x)^2$.

1. Expand $(r^{\mathsf T} x)^{2q}$ and $(g^{\mathsf T} x)^{2q}$ by the multinomial theorem. Use $\operatorname{E} r_j^{2a} = 1 \le \operatorname{E} g_j^{2a}$ and the vanishing of the odd moments to show that $\operatorname{E} Y^q \le \operatorname{E} (g^{\mathsf T} x)^{2q}$ for each $q \ge 1$.
2. Deduce that $\operatorname{E} e^{tY} \le (1 - 2t)^{-1/2}$ for $0 \le t < \frac12$. Conclude that the upper tail of @thm:jll-chi-squared holds for $\lVert Rx \rVert^2$, where $R$ is a $k \times d$ sign matrix.
3. Show that $\operatorname{E} Y = 1$ and $\operatorname{E} Y^2 \le 3$. Use $e^{-u} \le 1 - u + u^2/2$ for $u \ge 0$ to show that $P(\lVert Rx \rVert^2 \le (1 - \varepsilon) k) \le \big( e^{\lambda (1 - \varepsilon)} (1 - \lambda + \frac32 \lambda^2) \big)^k$ for each $\lambda > 0$.
4. Achlioptas shows that the choice $\lambda = \varepsilon / (2(1 + \varepsilon))$ makes this at most $e^{-k(\varepsilon^2/2 - \varepsilon^3/3)/2}$. Take this as given, and prove @prop:jll-signs for signs.
:::

::: exercise exr:jll-bitmaps-draws {level=2 compute=true}
Repeat @fig:jll-distortion for 20 Gaussian and 20 sign matrices with different seeds, at $k = 40, 80, \dots, 400$. For each $k$ and each kind, plot the least, the middle and the largest distortion of the 20 draws, with the curve of @thm:jll-lemma. Does any draw with 360 rows have a distortion above 0.5? Is one kind of matrix better than the other?
:::

## Talk about it

- The lemma holds for any $n$ points in any dimension, but on the bitmaps the principal components keep the distances better. When would you choose a map that ignores the data over one that learns from them?
- A random projection gives a different answer for each seed. Is a result that depends on a random draw acceptable in a report, and what should the report say about the draw?
- The bound of the lemma is much larger than the rows that the bitmaps need. Is a guarantee for the worst set of points useful when the data are far from the worst case?
