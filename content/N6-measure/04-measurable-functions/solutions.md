---
title: Solutions
---

## Check yourself

::: answer chk:mfn-measurable
1. The set $\{f > \frac12\} = \{1\}$ is not in the σ-algebra, so $f$ is not measurable. The sets $\{g > t\}$ are $X$, $\{3, 4\}$ or $\emptyset$, so $g$ is measurable. The set $\{h > 1.5\} = \{2, 3, 4\}$ is not in the σ-algebra, so $h$ is not measurable.
2. $\{x^2 > t\}$ is $\mathbb{R}$ for $t < 0$, $\mathbb{R} \setminus \{0\}$ for $t = 0$, and $(-\infty, -\sqrt t) \cup (\sqrt t, \infty)$ for $t > 0$. Each is open, so it is a Borel set.
3. No, since $\{\mathbf{1}_E > \frac12\} = E$. But $\mathbf{1}_E - \mathbf{1}_E = 0$ is Borel measurable. A sum can be measurable when its terms are not.
:::

::: answer chk:mfn-operations
1. For $x > 0$, $\sup_n n x = \infty$ and $\inf_n n x = x$. For $x = 0$ both are $0$. For $x < 0$, $\sup_n n x = x$ and $\inf_n n x = -\infty$.
2. If $f(x) \ge 0$ then $\frac12(|f(x)| + f(x)) = f(x)$, and if $f(x) < 0$ it is $0$. So $f^+ = \frac12(|f| + f)$, which is measurable by @thm:mfn-operations.
3. Yes. The floor function is increasing, so it is Borel measurable by @prop:mfn-continuous-borel, and @prop:mfn-composition applies.
:::

::: answer chk:mfn-simple
1. $\varphi = 3 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{[1, 2]} - \mathbf{1}_{(2, 4]} + 0 \cdot \mathbf{1}_{(-\infty, 0) \cup (4, \infty)}$.
2. $\varphi_1$ is $0$ on $[0, \frac12)$, $\frac12$ on $[\frac12, 1)$ and $1$ on $[1, 3]$. $\varphi_2$ is $\frac{k}{4}$ on $[\frac{k}{4}, \frac{k + 1}{4})$ for $k = 0, \dots, 7$ and $2$ on $[2, 3]$.
3. Chapter 5 defines the integral of $f$ as the limit of the integrals of the $\varphi_n$. Since $\varphi_n$ increases and stays below $f$, this limit cannot overshoot. Pointwise convergence by itself is not enough: $n \mathbf{1}_{(0, 1/n)} \to 0$ at each point, but each of these functions has the area $1$.
:::

::: answer chk:mfn-ae
1. $f \ne g$ exactly on $(\mathbb{Q} \setminus [0, 1]) \cup \{\sqrt 2\}$, a countable set. So $f = g$ Lebesgue almost everywhere. But $f(\sqrt 2) = 0 \ne 2 = g(\sqrt 2)$, and $\delta_{\sqrt 2}(\{\sqrt 2\}) = 1$, so they are not equal $\delta_{\sqrt 2}$-almost everywhere.
2. The constant $0$. We have $x^n \to 0$ for $x < 1$, and the exception $\{1\}$ is a null set.
:::

::: answer chk:mfn-egorov
1. We need $0.95^N < 0.01$, that is $N > \ln 100 / \ln(1/0.95) \approx 89.8$. So $N = 90$: $0.95^{90} \approx 0.0099$, while $0.95^{89} \approx 0.0104$.
2. $f_n(0) = 0$, and for $x > 0$ we have $f_n(x) = 0$ once $n \ge 1/x$. Off $E = [0, \delta)$ we have $f_n = 0$ for all $n \ge 1/\delta$, so the convergence is uniform there, and $m(E) = \delta$.
:::

::: answer chk:mfn-lusin
1. Let $F = \mathbb{R} \setminus \big((-0.002, 0.002) \cup (0.998, 1.002)\big)$, with $m(\mathbb{R} \setminus F) = 0.008$. On $F$, $f$ is $1$ on $[0.002, 0.998]$ and $0$ on the rest, and these two closed pieces are apart, so $f$ is continuous on $F$. Let $g$ be $0$ off $(-0.002, 1.002)$, $1$ on $[0.002, 0.998]$, and linear on the two gaps.
2. No. A closed set $F$ with $m(\mathbb{R} \setminus F) = 0$ has a null open complement, and the only null open set is $\emptyset$. So $F = \mathbb{R}$, and $f$ would be continuous. But $\mathbf{1}_{[0, \infty)}$ jumps at $0$.
:::

::: answer chk:mfn-image
1. $T_*m([0, 1]) = m([0, \frac12]) = \frac12$ and $T_*m([1, 2]) = m([\frac12, 1]) = \frac12$.
2. $T(0) = T(1) = 0$, so $T_*\mu = 2 \delta_0$.
3. $\lambda_f(t) = 4$ for $0 \le t < 1$, $\lambda_f(t) = 3$ for $1 \le t < 2$, and $\lambda_f(t) = 0$ for $t \ge 2$. The value $f(1) = 3$ is taken at one point only.
:::

::: answer chk:mfn-link-p1
1. $\mu_X = T_*m$ with $T(x) = 2x$ on $[0, 1]$, and $\mu_X([0, 1]) = m([0, \frac12]) = \frac12$.
2. $\mu_X = \frac12 \delta_{-1} + \frac12 \delta_1$, and the law of $X^2$ is its image under $x \mapsto x^2$, which is $\delta_1$.
:::

## Exercises

::: solution exr:mfn-three-values
1. $\{f > t\}$ is $\mathbb{R}$ for $t < -1$, $\mathbb{R} \setminus [1, 2)$ for $-1 \le t < 0$, $[0, 1)$ for $0 \le t < 2$, and $\emptyset$ for $t \ge 2$.
2. Let $A = [0, 1)$, $B = [1, 2)$ and $C = \mathbb{R} \setminus [0, 2)$. Each $f^{-1}(B')$ is the union of those of $A$, $B$, $C$ whose value lies in $B'$. So there are $8$ sets: $\emptyset$, $A$, $B$, $C$, $A \cup B$, $A \cup C$, $B \cup C$ and $\mathbb{R}$.
:::

::: solution exr:mfn-cantor-indicator
$C$ is closed, so it is a Borel set, and $\{\mathbf{1}_C > t\}$ is $\mathbb{R}$, $C$ or $\emptyset$. Since $m(C) = 0$, $\mathbf{1}_C = 0$ almost everywhere. The function is $0$ near each point of the open set $\mathbb{R} \setminus C$, so it is continuous there. A set of measure $0$ contains no interval, so each neighbourhood of a point of $C$ meets $\mathbb{R} \setminus C$, and $\mathbf{1}_C$ is not continuous at the points of $C$. The set of continuity is $\mathbb{R} \setminus C$.
:::

::: solution exr:mfn-standard-form
The function is $1$ on $[0, 1)$, $0$ on $[1, 2)$, $2$ at $2$, $3$ on $(2, 3]$, $2$ on $(3, 4]$, and $0$ elsewhere. So
$$ \varphi = 0 \cdot \mathbf{1}_{(-\infty, 0) \cup [1, 2) \cup (4, \infty)} + 1 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{\{2\} \cup (3, 4]} + 3 \cdot \mathbf{1}_{(2, 3]} . $$
:::

::: solution exr:mfn-rational-test
1. $f(x) > t$ exactly when $f(x) > q$ for some rational $q > t$. So $\{f > t\} = \bigcup_{q > t} \{f > q\}$, a countable union, and @prop:mfn-test-sets applies.
2. $\{f > t\} = \bigcup_{n \ge 1} \{f \ge t + \frac1n\}$.
:::

::: solution exr:mfn-abs-not-enough
$|f| = f^2 = 1$ is constant, so it is Borel measurable. But $\{f > 0\} = A$ is not Lebesgue measurable, so $f$ is not.
:::

::: solution exr:mfn-convergence-set
1. Let $g = \limsup_n f_n$ and $h = \liminf_n f_n$, measurable by @thm:mfn-limits. The limit exists in $\mathbb{R}$ exactly when $g = h$ and the common value is finite. So the set is $\{h > -\infty\} \cap \{g < \infty\} \cap \{g \le h\}$. Here $\{g \le h\}$ is the complement of $\{h < g\} = \bigcup_{q \in \mathbb{Q}} (\{h < q\} \cap \{q < g\})$, so all three sets are measurable.
2. A real sequence converges exactly when it is a Cauchy sequence: for each $k$ there is an $N$ with $|f_m(x) - f_n(x)| \le \frac1k$ for all $m, n \ge N$. That is the formula. Each set $\{|f_m - f_n| \le \frac1k\}$ is measurable by @thm:mfn-operations, and the formula uses countably many unions and intersections.
:::

::: solution exr:mfn-exp-image
$T^{-1}([1, t]) = [0, \ln t]$, so $T_*m([1, t]) = \ln t$. Then $T_*m([a, b]) = \ln b - \ln a = \int_a^b \frac{dy}{y}$, and $h(y) = 1/y$ on $[1, e]$.
:::

::: solution exr:mfn-distribution-jumps
For $n > 1/t$ the sets $\{|f| > t - \frac1n\}$ decrease to $\{|f| \ge t\}$. The measure is finite, so continuity from above (@thm:salg-continuity) gives $\lambda_f(t - \frac1n) \to \mu\{|f| \ge t\}$. As $\lambda_f$ is decreasing, this limit is $\lambda_f(t-)$. So $\lambda_f(t-) - \lambda_f(t) = \mu\{|f| \ge t\} - \mu\{|f| > t\} = \mu\{|f| = t\}$. The sets $\{|f| = t\}$ are disjoint, so for each $k$ at most $k \mu(X)$ of them have measure more than $\frac1k$. The jumps are a countable union of finite sets.
:::

::: solution exr:mfn-egorov-sharp
1. Let $Z$ be null. For each $\delta > 0$ the interval $(1 - \delta, 1)$ has positive measure, so it has a point outside $Z$. So there are points $x_j \notin Z$ with $x_j < 1$ and $x_j \to 1$. At these points the limit is $0$ and $\sup_j x_j^n = 1$ for each $n$. So $\sup_{[0, 1] \setminus Z} |x^n - \mathbf{1}_{\{1\}}(x)| = 1$ for each $n$, and the convergence is not uniform.
2. For each $x$, $f_n(x) = 0$ once $n > x$. If $f_n \to 0$ uniformly on $E$, then $f_n = 0$ on $E$ for some $n$, so $E \cap [n, \infty) = \emptyset$ and $m(\mathbb{R} \setminus E) \ge m([n, \infty)) = \infty$.
:::

::: solution exr:mfn-staircase-compute
1. `CheckStaircase` in `examples/N6/simple` runs both checks at the grid points and reports no failure for $n \le 12$.
2. Where $f < n$ we have $f - \varphi_n < 2^{-n}$, by the choice of $\varphi_n$. Where $f \ge n$ we have $\varphi_n = n$, and $f - n > 2^{-n}$ exactly when $1/x > n + 2^{-n}$. So the set is $(0, 1/(n + 2^{-n}))$, of measure $1/(n + 2^{-n})$. This is $0.44444$ for $n = 2$, $0.24615$ for $n = 4$ and $0.12494$ for $n = 8$. The test `TestStaircaseUniform` finds these values on $10^5$ midpoints to within $10^{-3}$.
:::

::: solution exr:mfn-lean
The square of the identity is measurable, the sine is continuous and so measurable, and a sum of measurable functions is measurable. The tactic `fun_prop` finds the same proof.

```lean
import Mathlib

open MeasureTheory

theorem measurable_sq_add_sin : Measurable (fun x : ℝ => x ^ 2 + Real.sin x) :=
  (measurable_id.pow_const 2).add Real.measurable_sin

theorem measurable_sq_add_sin' : Measurable (fun x : ℝ => x ^ 2 + Real.sin x) := by
  fun_prop
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:mfn-composition-lebesgue
$A \subseteq C$ has outer measure $0$, so $A$ is Lebesgue measurable and so is $\mathbf{1}_A$. The map $\varphi$ is continuous and strictly increasing from $[0, 1]$ onto $[0, 2]$, so its inverse $\psi$ is continuous. Now $\mathbf{1}_A(\psi(y)) = 1$ exactly when $\psi(y) \in A$, that is $y \in \varphi(A) = W$. So $\mathbf{1}_A \circ \psi = \mathbf{1}_W$, and $\{\mathbf{1}_W > \frac12\} = W$ is not measurable.
:::

::: solution exr:mfn-incomplete-limit
Let $A$ be the set of @exr:omeas-non-borel: a subset of the Cantor set $C$ that is not a Borel set. Let $f_n = 0$ and $f = \mathbf{1}_A$. Then $f_n \to f$ off the Borel null set $C$, so almost everywhere, and $f$ is not Borel measurable since $\{f > \frac12\} = A$.
:::

::: solution exr:mfn-lusin-converse
For each $k$ take a closed $F_k$ with $m(\mathbb{R} \setminus F_k) < \frac1k$ on which $f$ is continuous. Fix $t$. The set $\{f > t\} \cap F_k$ is open in $F_k$, so it is $U_k \cap F_k$ for an open $U_k$, a Borel set. Let $Z = \bigcap_k (\mathbb{R} \setminus F_k)$, a null set. Then
$$ \{f > t\} = \bigcup_k (U_k \cap F_k) \cup (\{f > t\} \cap Z) . $$
The last set lies in the null set $Z$, so it is Lebesgue measurable, since Lebesgue measure is complete.
:::

::: solution exr:mfn-egoroff-1911
Lebesgue measure on $[a, b]$ is finite, so @thm:mfn-egorov gives a measurable $E \subseteq [a, b]$ with $m([a, b] \setminus E) < \frac{\varepsilon}{2}$ on which $f_n \to f$ uniformly. By statement 4 of @thm:omeas-regularity there is a closed $F \subseteq E$ with $m(E \setminus F) < \frac{\varepsilon}{2}$. Convergence that is uniform on $E$ is uniform on $F$, and $m([a, b] \setminus F) < \varepsilon$.
:::

::: solution exr:mfn-lusin-1912
1. Let $g_n(x) = d(x, \mathbb{R} \setminus U_n) / \big(d(x, \mathbb{R} \setminus U_n) + d(x, F_n)\big)$. It is continuous, $1$ on $F_n$ and $0$ off $U_n$, so $g_n \ne \mathbf{1}_A$ only on $E_n = U_n \setminus F_n$. A point in infinitely many $E_n$ lies in $\bigcup_{n \ge K} E_n$ for each $K$, a set of measure less than $2^{1 - K}$. So almost every point lies in only finitely many $E_n$, and there $g_n = \mathbf{1}_A$ for all large $n$.
2. By part 1 and linearity, each simple function $\psi$ is an almost everywhere limit of continuous functions. By @thm:mfn-egorov there is then a continuous $h$ with $m\{|h - \psi| \ge \eta\} < \eta$ for any $\eta > 0$. Take simple $\psi_k \to f$ at each point (@thm:mfn-simple-approx for $f^+$ and $f^-$), and continuous $h_k$ with $m\{|h_k - \psi_k| \ge 2^{-k}\} < 2^{-k}$. As in part 1, almost every point lies in only finitely many of these sets, so $h_k - \psi_k \to 0$ and $h_k \to f$ almost everywhere.
3. By @exr:mfn-egoroff-1911 there is a closed $F \subseteq [0, 1]$ with $m([0, 1] \setminus F) < \varepsilon$ on which $h_k \to f$ uniformly. A uniform limit of continuous functions is continuous, so $f$ is continuous on $F$.
:::
