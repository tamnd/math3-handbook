---
title: Solutions
---

## Check yourself

::: answer chk:baire-meagre
1. Yes. The numbers $m + 1/n$ accumulate only at the integers, and the integers lie in the set, since $m + 1 = m + 1/1$. So the set is closed. It is countable, so it contains no interval, and its interior is empty.
2. The $x$-axis is closed and contains no disc, so it is nowhere dense in $\mathbb{R}^2$. A nowhere dense set is meagre, so it is also meagre.
3. The interval $(0, 1)$ is the union of the closed intervals $[\tfrac1n, 1 - \tfrac1n]$ for $n \ge 3$, and $[0, 1]$ is the intersection of the open intervals $(-\tfrac1n, 1 + \tfrac1n)$ for $n \ge 1$.
:::

::: answer chk:baire-theorem
1. The proof uses Cantor's intersection theorem, which needs closed sets. Nested open balls with radii that tend to $0$ can have an empty intersection, as the intervals $(0, \tfrac1n)$ show. The open ball $B(c_n, 2r_n)$ in $U_n$ makes the closed ball $B_n$ lie in $U_n$ as well.
2. In the space $[0, 1]$ the interior of $[\tfrac1n, 1]$ is $(\tfrac1n, 1]$ for $n \ge 2$. The sets $F_0 = \{0\}$ and $F_1 = \{1\}$ have an empty interior. So $F_n$ has a nonempty interior exactly when $n \ge 2$.
3. Yes. A Cauchy sequence of integers is constant from some term on, so the space is complete. Also each point is isolated, so the only dense set is $\mathbb{N}$ itself, and each intersection of dense sets is $\mathbb{N}$.
:::

::: answer chk:baire-first-uses
1. It is complete, as a closed subset of $\mathbb{R}$. But each point $1/n$ is isolated, since the ball of radius $\tfrac{1}{n(n+1)}$ about it contains no other point of the set. Only $0$ is not isolated. This agrees with @prop:baire-perfect-uncountable, since the set is countable.
2. Each ball about $0$ contains points with the values $0$ and $1$, which differ by $1$. At $x \ne 0$ the function is constant on the ball of radius $|x|$. So $G_1 = G_2 = \mathbb{R} \setminus \{0\}$, and the function is continuous exactly at the points $x \ne 0$.
3. Yes. The set $\mathbb{Z}$ is closed, so it is a $G_\delta$ set by part 2 of @ex:baire-g-delta: $\mathbb{Z} = \bigcap_n \{ x : d(x, \mathbb{Z}) < \tfrac1n \}$.
:::

::: answer chk:baire-nowhere
1. The expansion is $\tfrac58 = 0.1010000\ldots_2$, with the first four digits $1, 0, 1, 0$. The slopes count the digits $0$ minus the digits $1$, so $D_1 = -1$, $D_2 = 0$, $D_3 = -1$ and $D_4 = 0$.
2. The condition is $\tfrac{b}{4} > 1 + \tfrac{3\pi}{2} \approx 5.712$, that is, $b > 22.85$. So the odd integers $b \ge 23$ satisfy it.
3. Yes. The reverse triangle inequality gives $\big| |t - \tfrac12| - |x - \tfrac12| \big| \le |t - x|$ for each $x$. For $\sqrt{x}$ take the point $1$: $|\sqrt{t} - 1| = |t - 1|/(\sqrt{t} + 1) \le |t - 1|$. So $\sqrt{x}$ lies in $E_1$, and in each $E_n$, since $E_1 \subseteq E_n$. A function in $E_n$ can still have an infinite slope at a point, here at $0$.
:::

::: answer chk:baire-class-one
1. Let $f_n(x) = \max(0, 1 - n|x|)$. Then $f_n(0) = 1$ for each $n$, and for $x \ne 0$, $f_n(x) = 0$ once $n > 1/|x|$.
2. The set $\{ x : |f_m(x) - f_k(x)| \le \delta \}$ is the preimage of the closed set $[-\delta, \delta]$ under the continuous function $f_m - f_k$, so it is closed. The set $F_N$ is the intersection of these sets over all $m, k \ge N$, and an intersection of closed sets is closed.
3. No. The function takes the values $0$ and $1$ on $[0, 1]$, but not the value $\tfrac12$. By @prop:darboux a derivative on an interval takes all values between two of its values. Note that $\mathbf{1}_{\mathbb{Z}}$ is of Baire class one, since $\mathbb{Z}$ is closed (@ex:baire-class-one). So @cor:baire-derivative does not decide this question.
:::

::: answer chk:baire-uniform-boundedness
1. No. At $x = 0$ all the values are $0$, but at $x \ne 0$ the values $n x$ are unbounded. The norms $\lVert T_n \rVert = n$ are unbounded, and by part 2 of @thm:baire-uniform-boundedness the bad points form a residual set. Here it is $\mathbb{R} \setminus \{0\}$.
2. Its distance from $x_0$ is $\lVert s u \rVert = s \lVert u \rVert \le s < r$.
3. Here $D_1(t) = 1 + 2 \cos t$, which is at least $0$ exactly for $|t| \le \tfrac{2\pi}{3}$. By the evenness,
$$ \int_{-\pi}^{\pi} |D_1| = 2 \Big( \int_0^{2\pi/3} (1 + 2 \cos t) \, dt - \int_{2\pi/3}^{\pi} (1 + 2 \cos t) \, dt \Big) = 2 \Big( \tfrac{2\pi}{3} + \sqrt3 - \tfrac{\pi}{3} + \sqrt3 \Big) = \tfrac{2\pi}{3} + 4\sqrt3 . $$
So $L_1 = \tfrac13 + \tfrac{2\sqrt3}{\pi} \approx 1.436$, above the bound $\tfrac{4}{\pi^2} \log 2 \approx 0.281$ of @eq:baire-lebesgue-constants.
:::

## Exercises

::: solution exr:baire-nowhere-dense-sets
1. Nowhere dense. The set is closed, since its only limit point $0$ lies in it, and it is countable, so it contains no interval.
2. Not nowhere dense. Its closure is $[0, 1]$, whose interior $(0, 1)$ is not empty.
3. Nowhere dense. We use part 1 of @prop:baire-nowhere-dense-balls. Let $U$ be a nonempty open set, and choose an interval $[k/10^n, (k + 1)/10^n]$ inside $U$. Each number of the open interval $V$ from $k/10^n + 5/10^{n+1}$ to $k/10^n + 6/10^{n+1}$ has the digit $5$ at the place $n + 1$ of each of its decimal expansions. So $V \subseteq U$ misses the set.
4. Nowhere dense. The graph is closed, as the zero set of the continuous function $(x, y) \mapsto y - f(x)$. Each disc about a point $(x, f(x))$ of the graph contains points $(x, y)$ with $y \ne f(x)$, which are not on the graph. So the graph contains no disc.
5. In $\mathbb{R}^2$ the circle is closed and contains no disc, so it is nowhere dense. In itself it is the whole space, whose interior is the whole circle, so it is not nowhere dense.
:::

::: solution exr:baire-meagre-sets
1. The set $\mathbb{Q}$ is the countable union of the nowhere dense sets $\{q\}$, and the Cantor set $C$ is nowhere dense (@ex:baire-nowhere-dense). So $\mathbb{Q} \cup C$ is a countable union of nowhere dense sets, and it is meagre. It is dense, since it contains $\mathbb{Q}$, and uncountable, since it contains $C$.
2. If $[0, 1]$ were meagre in $\mathbb{R}$, its subset $(0, 1)$ would be meagre. It is a nonempty open set of the complete space $\mathbb{R}$, which contradicts part 2 of @cor:baire-category.
3. The set $\mathbb{R} \times \{0\}$ is a line, so it is nowhere dense in $\mathbb{R}^2$ (@ex:baire-nowhere-dense), and meagre. The set $\mathbb{Q} \times \mathbb{R}$ is the union of the countably many vertical lines $\{q\} \times \mathbb{R}$, so it is meagre in $\mathbb{R}^2$, though it is dense.
:::

::: solution exr:baire-g-delta-forms
1. The interval is closed, so it is its own union of closed sets, and $[0, 1] = \bigcap_n (-\tfrac1n, 1 + \tfrac1n)$.
2. The interval is open, so it is its own intersection of open sets, and $(0, 1) = \bigcup_{n \ge 3} [\tfrac1n, 1 - \tfrac1n]$.
3. Let $A = \{ 1/n : n \ge 1 \}$. It is the union of the closed sets $\{1/n\}$. It is not closed, but $A \cup \{0\}$ is. So the open sets $U_k = \{ x : d(x, A \cup \{0\}) < \tfrac1k \} \setminus \{0\}$ have the intersection $(A \cup \{0\}) \setminus \{0\} = A$.
4. By de Morgan, $\mathbb{R} \setminus A = \bigcap_n (\mathbb{R} \setminus \{1/n\})$, an intersection of open sets, and $\mathbb{R} \setminus A = \bigcup_k (\mathbb{R} \setminus U_k)$, a union of closed sets. So all four sets are both $G_\delta$ and $F_\sigma$.
:::

::: solution exr:baire-continuity-points-examples
1. At $0$, $|f(x)| \le |x|$, so $f$ is continuous there. At $a \ne 0$, each ball about $a$ contains rationals, where $f$ is near $a$, and irrationals, where $f$ is $0$. So $f$ is not continuous at $a$. The set is $\{0\} = \bigcap_n (-\tfrac1n, \tfrac1n)$.
2. At $x \ne 0$ the function is a composition of continuous functions near $x$, so it is continuous. Each ball about $0$ contains points where $\sin(1/x)$ is $1$ and $-1$, so it is not continuous at $0$. The set is the open set $\mathbb{R} \setminus \{0\}$, a $G_\delta$ set with one open set.
3. The function is locally constant at each point except $0$ and $1$, and it jumps at these two points. The set is the open set $\mathbb{R} \setminus \{0, 1\}$.
:::

::: solution exr:baire-closed-sets
1. For a closed set $A$, $\overline{A} = A$, so $\operatorname{int} \overline{A} = \operatorname{int} A$.
2. The set $A = \overline{U} \setminus U$ is closed, as the intersection of $\overline{U}$ with the closed set $X \setminus U$. Let $V$ be an open set inside $A$. If $V$ had a point $x$, then $x \in \overline{U}$, and the open set $V$ about $x$ would meet $U$. But $V \subseteq A$ misses $U$. So $V = \varnothing$, and by part 1 the set $A$ is nowhere dense.
3. The closure of $\overline{A}$ is $\overline{A}$, so both conditions say $\operatorname{int} \overline{A} = \varnothing$. The set $\mathbb{Q}$ has an empty interior in $\mathbb{R}$, but it is not nowhere dense (@ex:baire-nowhere-dense).
:::

::: solution exr:baire-real-line
Let $A_1, A_2, \dots$ be nowhere dense sets of $\mathbb{R}$, and let $I_0 = [0, 1]$. Suppose that the closed interval $I_{n-1}$ of positive length is chosen. Its interior is a nonempty open set, so by part 1 of @prop:baire-nowhere-dense-balls it contains a nonempty open set that misses $A_n$, and this open set contains an open interval $(c, d)$ with $c < d$. Let $I_n = [c + \tfrac{d - c}{3}, d - \tfrac{d - c}{3}]$. Then $I_n \subseteq I_{n-1}$, $I_n \cap A_n = \varnothing$, and $I_n$ has a positive length.

By @prop:reals-nested-intervals the intervals $I_n$ have a common point $x$. For each $n$, $x \in I_n$, so $x \notin A_n$. So $x$ lies in no $A_n$, and the sets $A_n$ do not cover $\mathbb{R}$.
:::

::: solution exr:baire-irrationals
1. The set of the irrationals is the intersection of the open sets $\mathbb{R} \setminus \{q\}$ over the countably many $q \in \mathbb{Q}$, so it is $G_\delta$. Suppose that it is the union of closed sets $F_1, F_2, \dots$. Each $F_n$ contains no rational, so it contains no interval, and it is nowhere dense by part 1 of @exr:baire-closed-sets. Then $\mathbb{R} = \bigcup_{q \in \mathbb{Q}} \{q\} \cup \bigcup_n F_n$ is meagre in itself, which contradicts part 2 of @cor:baire-category.
2. The number $x \sqrt2$ is rational exactly when $x = q/\sqrt2$ with $q \in \mathbb{Q}$. So the set is the intersection of the open sets $\mathbb{R} \setminus \{ q/\sqrt2 \}$ over $q \in \mathbb{Q}$. Each of them is dense, so the intersection is a dense $G_\delta$ set by @thm:baire-category.
3. Let $D = \{ d_1, d_2, \dots \}$ be a countable dense set of $X$, and suppose that $D = \bigcap_n U_n$ with each $U_n$ open. Each $U_n$ contains the dense set $D$, so it is dense. The sets $V_k = X \setminus \{d_k\}$ are open, and dense since no point of $X$ is isolated. The countable family of all the $U_n$ and all the $V_k$ has the intersection $D \setminus D = \varnothing$. This contradicts @thm:baire-category, since $X$ is nonempty and complete.
:::

::: solution exr:baire-dense-g-delta
1. Let $G = \bigcap_n U_n$ with each $U_n$ open. Each $U_n$ contains $G$, so it is dense. Suppose that $G = \{ g_1, g_2, \dots \}$ is countable, with a finite list if $G$ is finite. The sets $X \setminus \{g_k\}$ are open, and dense since no point is isolated. The intersection of all the $U_n$ and all the sets $X \setminus \{g_k\}$ is $G \setminus G = \varnothing$. This contradicts @thm:baire-category. So $G$ is uncountable.
2. Let $G = \bigcap_n U_n$ and $H = \bigcap_n V_n$ with all the $U_n$ and $V_n$ open. As in part 1 they are dense. The set $G \cap H$ is the intersection of the countable family of all the $U_n$ and $V_n$. So it is a $G_\delta$ set, and dense by @thm:baire-category.
3. The space $\mathbb{R}$ is complete and has no isolated points, so by part 1 a dense $G_\delta$ set of $\mathbb{R}$ is uncountable. Let $J$ be an open interval and let $G = \bigcap_n U_n$ be a dense $G_\delta$ set of $\mathbb{R}$. Choose $c < d$ with $[c, d] \subseteq J$. The space $[c, d]$ is complete and has no isolated points. The set $G \cap (c, d)$ is the intersection of the sets $U_n \cap (c, d)$, which are open in $[c, d]$. It is dense in $[c, d]$: a nonempty open set of $[c, d]$ contains an open interval inside $(c, d)$, which meets $G$. By part 1 the set $G \cap (c, d)$ is uncountable, and so is $G \cap J$.
:::

::: solution exr:baire-quotients-compute
1. For $b = 3$ the program gives $Q_4 \approx 18.95$ and $Q_{40} \approx 141631$, and the slope of $\log_2 Q_k$ over $k = 4, \dots, 40$ is about $0.364$, close to $1 - \log 2/\log 3 \approx 0.369$. For $b = 13$ it gives $Q_4 \approx 33$ and $Q_{40} \approx 2.78 \cdot 10^9$, with the slope about $0.726$, close to $1 - \log 2/\log 13 \approx 0.730$. The larger $b$, the faster the quotients grow. Here $ab = 6.5$, so @prop:baire-weierstrass-function applies to $b = 13$.
2. At $0$ the program gives $Q_k = k + \tfrac{10}{9}$ for each $k$, from the step $h = 9/2^{k+4}$. All the binary digits of $0$ are $0$, so $D_n = n$. In fact $s(2^j h) = 2^{j-n}$ for $h = 2^{-n}$ and $j < n$, and $s(2^j h) = 0$ for $j \ge n$, so $T(h)/h = n$. The quotients grow like $k$, without a limit. At the dyadic point near $\tfrac{3}{10}$ the values repeat $1.6, 1.6, 2.52, 1.92$ with the period $4$ of the digits. They stay bounded, as the slopes $D_n$ do, and they do not converge, so $T$ has no derivative there.
3. The exact quotients are $|(\tfrac12 + h)^2 - \tfrac14|/|h| = |1 + h|$, with the largest value $1 + 2^{-k}$ at $h = 2^{-k}$. The program agrees with this for $k \le 25$, differs from it at $k = 26$ and $k = 27$, and gives exactly $1$ for $k \ge 28$. A floating point number has $53$ binary digits, so $f(x + h)$ near $\tfrac14$ carries a rounding error up to $2^{-55}$. Division by $|h| \ge 2^{-k-1}$ makes it up to $2^{k-54}$, which passes $2^{-k}$ near $k = 27$. The error bounds $E_k$ of @alg:baire-difference-quotients show this.
:::

::: solution exr:baire-lean
The first statement is `dense_iInter_of_isOpen_nat`. A complete metric space is a Baire space by an instance of Mathlib, so the statement needs only `CompleteSpace X`. The second and third statements are `IsGδ.setOfPred_irrational` and `IsGδ.setOfPred_continuousAt`. The fourth is `banach_steinhaus`, for continuous linear maps `E →L[ℝ] F`.

```lean
example {X : Type*} [MetricSpace X] [CompleteSpace X] {U : ℕ → Set X}
    (ho : ∀ n, IsOpen (U n)) (hd : ∀ n, Dense (U n)) : Dense (⋂ n, U n) :=
  dense_iInter_of_isOpen_nat ho hd

example : IsGδ {x : ℝ | Irrational x} :=
  IsGδ.setOfPred_irrational

example (f : ℝ → ℝ) : IsGδ {x | ContinuousAt f x} :=
  IsGδ.setOfPred_continuousAt f

example {E F ι : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] (T : ι → E →L[ℝ] F)
    (h : ∀ x, ∃ C, ∀ i, ‖T i x‖ ≤ C) : ∃ C', ∀ i, ‖T i‖ ≤ C' :=
  banach_steinhaus h
```
:::

::: solution exr:baire-hamel
1. The space $V_n$ has finite dimension, so it is closed by @cor:nsp-finite-dim. Let a subspace $Y$ contain a ball $B(x, r)$. For $v \ne 0$ the point $x + \tfrac{r}{2} v/\lVert v \rVert$ lies in the ball, so it lies in $Y$. Subtract $x \in Y$ and multiply by $2\lVert v \rVert/r$: then $v \in Y$. So $Y = V$. The vector $e_{n+1}$ is not in $V_n$, since the expansion in the basis is unique. So $V_n \ne V$, and $V_n$ has an empty interior.
2. Suppose that the basis is infinite. Each vector is a finite combination of the $e_k$, so $V = \bigcup_n V_n$. Each $V_n$ is closed with an empty interior by part 1, so it is nowhere dense (@exr:baire-closed-sets), and $V$ is meagre in itself. This contradicts part 2 of @cor:baire-category. So the basis is finite, and $V$ has finite dimension.
3. The polynomials $1, x, x^2, \dots$ form a countable Hamel basis of the space of the polynomials, and the space has infinite dimension. By part 2 no norm makes it a Banach space.
:::

::: solution exr:baire-monotone
1. For $s < t$ in $[c, d]$ the map $f \mapsto f(t) - f(s)$ is continuous on $C[0, 1]$, since $|f(t) - g(t)| \le \lVert f - g \rVert_\infty$. So $\{ f : f(s) \le f(t) \}$ is closed, and $M_{c,d}$ is the intersection of these sets over all $s < t$ in $[c, d]$.
2. Let $f \in M_{c,d}$ and $\varepsilon > 0$. By uniform continuity there are $t_0 < t_1$ in $[c, d]$ with $f(t_1) - f(t_0) < \tfrac{\varepsilon}{4}$. Let $\psi$ be a single tooth: the continuous function that is $\tfrac{\varepsilon}{2}$ at $t_0$, linear on $[t_0 - \eta, t_0]$ and on $[t_0, t_0 + \eta]$, and $0$ outside $(t_0 - \eta, t_0 + \eta)$, with $0 < \eta < t_1 - t_0$. Let $g = f + \psi$. Then $\lVert g - f \rVert_\infty = \tfrac{\varepsilon}{2}$, and $g(t_1) - g(t_0) < \tfrac{\varepsilon}{4} - \tfrac{\varepsilon}{2} < 0$. So $g \notin M_{c,d}$, and no ball about $f$ lies in $M_{c,d}$.
3. Let $f$ be monotone on an interval of positive length. The interval contains $[c, d]$ with rational $c < d$. Then $f \in M_{c,d}$ or $-f \in M_{c,d}$. The map $f \mapsto -f$ is an isometry of $C[0, 1]$, so the sets $-M_{c,d}$ are also closed with an empty interior. So these functions lie in the union of the countably many nowhere dense sets $M_{c,d}$ and $-M_{c,d}$, which is meagre.
:::

::: solution exr:baire-c-one-meagre
1. The set $L_n$ is the intersection of the sets $\{ f : |f(t) - f(s)| \le n |t - s| \}$, which are closed as in @exr:baire-monotone. Let $f \in C[0, 1]$ and $\varepsilon > 0$. Choose a polynomial $p$ with $\lVert f - p \rVert_\infty < \tfrac{\varepsilon}{2}$, let $M = \max |p'|$, and choose $m$ with $\varepsilon m > n + M$. Let $g = p + \varepsilon s(mt)$. Then $\lVert g - f \rVert_\infty < \varepsilon$. For $s < t$ in the interval $[0, \tfrac{1}{2m}]$, where the sawtooth has the slope $\varepsilon m$, we get $|g(t) - g(s)| \ge (\varepsilon m - M)(t - s) > n (t - s)$. So $g \notin L_n$, and $L_n$ has an empty interior.
2. Let $f \in C^1[0, 1]$. The function $f'$ is continuous on the compact interval $[0, 1]$, so $|f'| \le M$ for some $M$. By the mean value theorem $|f(t) - f(s)| \le M |t - s|$, so $f \in L_n$ for each $n \ge M$. So $C^1[0, 1] \subseteq \bigcup_n L_n$, a meagre set.
3. Yes. The polynomials lie in $C^1[0, 1]$, and they are dense by @thm:weierstrass-approximation. So $C^1[0, 1]$ is a dense meagre set.
:::

::: solution exr:baire-smooth
1. The function $f^{(n)}$ is differentiable, so it is continuous, and $A_n$ is the preimage of the closed set $\{0\}$. So $A_n$ is closed. By the hypothesis each $x$ lies in some $A_n$.
2. The space $\mathbb{R}$ is complete, so by part 3 of @cor:baire-category some $A_n$ has a nonempty interior, which contains an interval $(c, d)$ with $c < d$. On $(c, d)$ the function $f^{(n)}$ is $0$. A function with the derivative $0$ on an interval is constant there. So $f^{(n-1)}$ is constant on $(c, d)$, and by induction $f$ is a polynomial of degree less than $n$ on $(c, d)$.
3. By part 3 of @cor:baire-category the open set $\bigcup_n \operatorname{int} A_n$ is dense in $\mathbb{R}$. So each open interval $J$ meets some $\operatorname{int} A_n$, and the open set $J \cap \operatorname{int} A_n$ contains an interval of positive length. On this interval $f$ is a polynomial by part 2.
:::

::: solution exr:baire-one-sided
1. The set $R_n$ is closed. Let $f_k \in R_n$ with $f_k \to f$ uniformly, and let $x_k \in [0, 1 - \tfrac1n]$ be a point for $f_k$. A subsequence of $(x_k)$ converges to some $x \in [0, 1 - \tfrac1n]$. For $h \in (0, \tfrac1n]$,
$$ |f(x + h) - f(x)| \le |f(x + h) - f(x_k + h)| + 2 \lVert f - f_k \rVert_\infty + n h + |f(x_k) - f(x)| . $$
Along the subsequence the first, second and fourth terms tend to $0$, by the continuity of $f$. So $f \in R_n$ with the point $x$.

The set $R_n$ has an empty interior. Let $f \in C[0, 1]$ and $\varepsilon > 0$. Choose $p$, $M$ and $g = p + \varepsilon s(mt)$ as in the proof of @thm:baire-nowhere-differentiable, now with $\varepsilon m > n + M$ and $m \ge n$. Let $x \in [0, 1 - \tfrac1n]$, and let $\tfrac{i+1}{2m}$ be the smallest multiple of $\tfrac{1}{2m}$ above $x$. Let $h = \tfrac{i+1}{2m} - x$. Then $0 < h \le \tfrac{1}{2m} \le \tfrac1n$, and $g$ is linear on $[x, x + h]$ with a sawtooth slope $\pm \varepsilon m$. So $|g(x + h) - g(x)| \ge (\varepsilon m - M) h > n h$, and $g \notin R_n$.

2. Let $f$ have the finite right derivative $L$ at $x \in [0, 1)$. There is a $\delta > 0$ with $|f(x + h) - f(x)| \le (|L| + 1) h$ for $0 < h < \delta$. For $h \ge \delta$, $|f(x + h) - f(x)| \le 2 \lVert f \rVert_\infty \le (2 \lVert f \rVert_\infty/\delta) h$. Choose an integer $n$ with $n \ge |L| + 1$, $n \ge 2 \lVert f \rVert_\infty / \delta$ and $n \ge 1/(1 - x)$. Then $x \le 1 - \tfrac1n$, and $f \in R_n$.
3. By part 1 each $R_n$ is nowhere dense, so $\bigcup_n R_n$ is meagre, and its complement is residual. By part 2 each function outside $\bigcup_n R_n$ has a finite right derivative at no point of $[0, 1)$. A set that contains a residual set is residual.
:::

::: solution exr:baire-holder
1. Since $0 < |h| \le 1$, there is an integer $m \ge 0$ with $b^{-m} \le |h| < b^{1-m}$. Note that $a = b^{-\alpha}$, so $a^m = (b^{-m})^\alpha \le |h|^\alpha$. For $k < m$ the mean value theorem gives $|\cos(b^k \pi (x + h)) - \cos(b^k \pi x)| \le b^k \pi |h|$. For $k \ge m$ the difference is at most $2$. So
$$ |W(x + h) - W(x)| \le \pi |h| \sum_{k < m} (ab)^k + 2 \sum_{k \ge m} a^k \le \frac{\pi (ab)^m |h|}{ab - 1} + \frac{2 a^m}{1 - a} . $$
Here $b^m |h| < b$, so $(ab)^m |h| < b a^m$. Both terms are at most a constant times $a^m$, and $a^m \le |h|^\alpha$. So the bound holds with $C = \pi b/(ab - 1) + 2/(1 - a)$.
2. By @eq:baire-weierstrass-quotients, $|W(y_m) - W(x)| > c (ab)^m |y_m - x|$ with $c > 0$, and $|y_m - x| \ge 1/(2b^m)$. So $|W(y_m) - W(x)| > \tfrac{c}{2} a^m = \tfrac{c}{2} b^{-m\alpha}$. Suppose that $|W(t) - W(x)| \le C |t - x|^\beta$ for $t$ near $x$, with $\beta > \alpha$. Since $|y_m - x| \le 3/(2b^m)$, for all large $m$
$$ \tfrac{c}{2} b^{-m\alpha} < C \big( \tfrac32 \big)^\beta b^{-m\beta} , \qquad \text{so} \qquad b^{m(\beta - \alpha)} < \tfrac{2C}{c} \big( \tfrac32 \big)^\beta . $$
The left side tends to $\infty$, a contradiction. So the exponent $\alpha$ of part 1 cannot be raised at any point.
:::

::: solution exr:baire-class-one-closed
1. Let $f_n \to f$ at each point with each $f_n$ continuous. The restrictions of the $f_n$ to $F$ are continuous and converge to the restriction of $f$, so this restriction is of Baire class one on $F$. The set $F$ is closed in a complete space, so it is complete (@thm:cmpl-closed-subspace). By @thm:baire-class-one the restriction is continuous at the points of a dense set of $F$, which is nonempty since $F$ is nonempty.
2. Let $C$ be the Cantor set, a nonempty closed set with $E \subseteq C$. Let $x \in C$ and $r > 0$, and choose $n$ with $3^{-n} < r$. The point $x$ lies in an interval $I$ of $C_n$ of length $3^{-n}$, so $I \subseteq B(x, r)$. The ends of $I$ lie in $E$. The set $C \cap I$ is a copy of $C$ scaled by $3^{-n}$, so it is uncountable, and it contains points outside the countable set $E$. So each ball about a point of $C$ contains points of $C$ where $\mathbf{1}_E$ is $1$ and points of $C$ where it is $0$. The restriction of $\mathbf{1}_E$ to $C$ is continuous at no point, and by part 1, $\mathbf{1}_E$ is not of Baire class one.
3. Let $F$ be a nonempty closed set of $\mathbb{R}$. If $F$ contains an irrational point $x$, then Thomae's function is continuous at $x$ (@ex:baire-continuity-sets), and so is its restriction to $F$. Otherwise $F$ is a countable complete space, and by @prop:baire-perfect-uncountable it has an isolated point. Each function on $F$ is continuous at an isolated point. So the restriction to each nonempty closed set has a point of continuity, and by the converse of part 1, Thomae's function is of Baire class one.
:::
