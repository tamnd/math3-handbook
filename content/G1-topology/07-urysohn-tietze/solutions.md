---
title: Solutions
---

## Check yourself

::: answer chk:ury-metric
1. Here $g(x) = |x|/(|x| + |x - 1|)$. On $[0, 1]$ this is $x$. For $x < 0$ it is $-x/(1 - 2x) < \tfrac12$, and for $x > 1$ it is $x/(2x - 1) > \tfrac12$. So $U_r = \{ x < 0 : -x < r(1 - 2x) \} \cup [0, r)$. For $r < \tfrac12$ the condition $-x(1 - 2r) < r$ gives $U_r = (-r/(1 - 2r), r)$, and $U_{1/2} = (-\infty, \tfrac12)$. For $\tfrac12 < r < 1$ the points $x > 1$ with $x < r(2x - 1)$ are those with $x > r/(2r - 1)$, so $U_r = (-\infty, r) \cup (r/(2r - 1), \infty)$, and $U_1 = \mathbb{R} \setminus \{ 1 \}$.
2. A point $x < 1$ lies in $U_r$ exactly when $r > x$, so $f(x) = \max(x, 0)$ for $x < 1$, and $f(x) = 1$ for $x \ge 1$. The closure condition $\overline{U_r} = (-\infty, r] \subseteq U_s$ holds for $r < s$.
3. The point $s$ gives $x \notin U_s$. The point $r$ is needed so that the open set $X \setminus \overline{U_r}$ holds $x$: the condition $\overline{U_r} \subseteq U_s$ turns $x \notin U_s$ into $x \notin \overline{U_r}$. With one point we would only know $x \notin U_s$, and the complement of $U_s$ need not be open.
:::

::: answer chk:ury-lemma
1. The sets $U_{1/4}$ and $U_{3/4}$, with $\overline{U_0} \subseteq U_{1/4} \subseteq \overline{U_{1/4}} \subseteq U_{1/2}$ and $\overline{U_{1/2}} \subseteq U_{3/4} \subseteq \overline{U_{3/4}} \subseteq U_1$.
2. Take $U_r = [0, \tfrac54 + \tfrac34 r)$. Then $U_0 = [0, \tfrac54)$ contains $A$, $U_1 = [0, 2) = X \setminus B$, and $\overline{U_r} = [0, \tfrac54 + \tfrac34 r]$ lies in $U_s$ for $r < s$. They define $f = 0$ on $[0, \tfrac54]$, $f(x) = (4x - 5)/3$ on $[\tfrac54, 2]$ and $f = 1$ on $[2, 3]$.
3. Each $U_{k+1}$ contains the closure of $U_k$, so when $U_k$ is not the whole grid it has at least one more pixel than $U_k$. The $2^n$ steps from $U_0$ to $U_{2^n}$ need at least $2^n$ pixels between $A$ and $B$, and a finite grid has finitely many.
:::

::: answer chk:ury-tietze
1. The function $F = 1$ on $(-\infty, 0]$, $F(x) = 1 - 2x$ on $[0, 1]$ and $F = -1$ on $[1, \infty)$.
2. In the step: the sets $A_-$ and $A_+$ are closed in $A$, and they must be closed in $X$ for @thm:ury-urysohn to apply.
3. On $A$ the error $|f - S_N|$ is only at most $(\tfrac23)^N$, and it need not be $0$. The sum $F$ is the limit of $S_N$, and on $A$ the errors tend to $0$, so $F = f$ there.
:::

::: answer chk:ury-partitions
1. The set where the function is not $0$ is $(0, \pi)$, so the support is $[0, \pi]$.
2. The sets $W_1, \dots, W_n$ cover $X$, so a point $x$ lies in some $W_i$. There $\psi_i(x) = 1$, and the other terms are at least $0$.
3. The quotient map is injective on each copy of $\mathbb{R}$ and open, so it maps each copy homeomorphically onto an open set, and these two sets cover the line with two origins.
:::

::: answer chk:ury-completely-regular
1. To use @thm:ury-urysohn on $\{ x \}$ and $F$, the set $\{ x \}$ must be closed.
2. No. It is not regular by @ex:sax-k-line, and a completely regular space is regular by @prop:ury-hierarchy.
3. The set $\{ y \}$ is closed and misses $x$, so there is a continuous $f \colon X \to [0, 1]$ with $f(x) = 0$ and $f(y) = 1$. The coordinate $f$ of $e(x)$ is $0$, and that of $e(y)$ is $1$.
:::

## Exercises

::: solution exr:ury-metric-formula
The distances are $d(x, A) = \max(x, 0)$, and $d(x, B) = 2 - x$ for $x \le 2$, $0$ on $[2, 3]$ and $x - 3$ for $x \ge 3$. So $g = 0$ on $(-\infty, 0]$, $g(x) = x/2$ on $[0, 2]$, $g = 1$ on $[2, 3]$ and $g(x) = x/(2x - 3)$ for $x \ge 3$. On $[3, \infty)$ the function falls from $1$ towards $\tfrac12$ and stays above $\tfrac12$. So $\{ g < \tfrac14 \} = (-\infty, \tfrac12)$ and $\{ g < \tfrac12 \} = (-\infty, 1)$. For $x > 3$, $x/(2x - 3) < \tfrac34$ exactly when $x > \tfrac92$, so $\{ g < \tfrac34 \} = (-\infty, \tfrac32) \cup (\tfrac92, \infty)$.
:::

::: solution exr:ury-partition-03
Let $\varphi_1 = 1$ on $[0, \tfrac54]$, $\varphi_1(x) = \tfrac72 - 2x$ on $[\tfrac54, \tfrac74]$ and $\varphi_1 = 0$ on $[\tfrac74, 3]$, and let $\varphi_2 = 1 - \varphi_1$. Both are continuous with values in $[0, 1]$. The support of $\varphi_1$ is $[0, \tfrac74] \subseteq [0, 2)$, and that of $\varphi_2$ is $[\tfrac54, 3] \subseteq (1, 3]$.
:::

::: solution exr:ury-supports
1. The function is not $0$ exactly on $(-1, 1)$, so the support is $[-1, 1]$.
2. The function is $0$ at $0$ and at the points $1/(k\pi)$ with $k$ a nonzero integer. The set where it is not $0$ is dense in $\mathbb{R}$, so the support is $\mathbb{R}$.
3. The function is not $0$ exactly on $(0, \infty)$, so the support is $[0, \infty)$.
:::

::: solution exr:ury-converse-proof
Let $A$ and $B$ be disjoint closed sets, and let $f$ be as in the statement. The sets $U = f^{-1}([0, \tfrac12))$ and $V = f^{-1}((\tfrac12, 1])$ are open, since $f$ is continuous. They are disjoint, $A \subseteq U$ since $f = 0$ on $A$, and $B \subseteq V$ since $f = 1$ on $B$. With the $T_1$ property, $X$ is normal.
:::

::: solution exr:ury-cr-regular
Let $X$ be completely regular, $F$ closed and $x \notin F$. Take $f$ with $f(x) = 0$ and $f = 1$ on $F$. Then $f^{-1}([0, \tfrac12))$ and $f^{-1}((\tfrac12, 1])$ are disjoint open sets that contain $x$ and $F$. With the $T_1$ property, $X$ is regular.
:::

::: solution exr:ury-extend-gap
The gaps are $(-\infty, 0)$, $(0, 1)$, $(1, 2)$ and $(3, \infty)$. The method gives $F = 1$ on $(-\infty, 0]$, $F(x) = 1 - 2x$ on $[0, 1]$, $F = -1$ on $[1, 2]$, since $f(2) = -1$, then $F(x) = 2x - 5$ on $[2, 3]$ and $F = 1$ on $[3, \infty)$. The pieces agree at the ends, so $F$ is continuous by @thm:tmap-pasting, and $|F| \le 1$. A second extension replaces $1 - 2x$ on $[0, 1]$ by $\cos \pi x$, which also runs from $1$ to $-1$ and stays in $[-1, 1]$.
:::

::: solution exr:ury-tietze-normal
Let $A$ and $B$ be disjoint closed sets. The function $f$ with $f = 0$ on $A$ and $f = 1$ on $B$ is continuous on the closed set $A \cup B$, by @thm:tmap-pasting, since $A$ and $B$ are closed in $A \cup B$. By the assumption it extends to a continuous $F \colon X \to [0, 1]$. Then $X$ is normal by @prop:ury-converse.
:::

::: solution exr:ury-sorgenfrey-cr
The Sorgenfrey line is a $T_1$ space, since it is regular. Let $F$ be closed and $x \notin F$. A basic set $[x, b)$ lies in the open set $X \setminus F$. Let $f = 0$ on $[x, b)$ and $f = 1$ elsewhere. The set $[x, b)$ is open, and it is closed since its complement $(-\infty, x) \cup [b, \infty)$ is open. So the preimage of each set under $f$ is one of $\varnothing$, $[x, b)$, its complement and $\mathbb{R}$, all open, and $f$ is continuous. On $\mathbb{R}$ the set $[x, b)$ is not open, so $f$ is not continuous there: it jumps at $x$.
:::

::: solution exr:ury-dyadic-compute
1. The two sets are unions of whole columns. The closure and the step distance of a union of columns are again unions of columns, so each $U_k$ is a union of columns, and the function depends only on $x$. At depth $3$ the values change at the columns $7, 20, 33, 46, 60, 73, 87$ and $100$, about $13$ columns apart, and at depth $6$ about every $1.7$ columns.
2. The set $U_0$ is the closure of $A$, the columns $x \le 6$, and $U_{128}$ is the complement of $B$, the columns $x \le 113$. Each of the $128$ steps adds at least one column, but there are only $107$ columns from $7$ to $113$.
3. In steps, $d(x, A) = x - 5$ and $d(x, B) = 114 - x$ between the strips, so the metric function is $(x - 5)/109$. At depth $6$ the two functions differ by less than $0.03$ at each column, and by about $0.13$ at depth $3$. The difference comes from the rounding to multiples of $1/2^n$ and from the closures in the construction.
:::

::: solution exr:ury-lean
The preimages of $(-\infty, \tfrac12)$ and $(\tfrac12, \infty)$ under the Urysohn function are the open sets.

```lean
example {X : Type*} [TopologicalSpace X] [NormalSpace X] {s t : Set X}
    (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ U V : Set X, IsOpen U ∧ IsOpen V ∧ s ⊆ U ∧ t ⊆ V ∧ Disjoint U V := by
  obtain ⟨f, hfs, hft, -⟩ := exists_continuous_zero_one_of_isClosed hs ht hd
  refine ⟨f ⁻¹' Set.Iio (1 / 2), f ⁻¹' Set.Ioi (1 / 2),
    isOpen_Iio.preimage f.continuous, isOpen_Ioi.preimage f.continuous, ?_, ?_, ?_⟩
  · intro x hx
    have h0 : f x = 0 := by simpa using hfs hx
    show f x < 1 / 2
    rw [h0]
    norm_num
  · intro x hx
    have h1 : f x = 1 := by simpa using hft hx
    show (1 : ℝ) / 2 < f x
    rw [h1]
    norm_num
  · rw [Set.disjoint_left]
    intro x hx hx'
    exact lt_asymm (show f x < 1 / 2 from hx) (show (1 : ℝ) / 2 < f x from hx')
```
:::

::: solution exr:ury-manifold-proof
1. Let $g_i = \varphi_i h_i$ on $U_i$ and $g_i = 0$ on $X \setminus \operatorname{supp} \varphi_i$. On the overlap $\varphi_i = 0$, so the two rules agree. The two sets are open and cover $X$, since $\operatorname{supp} \varphi_i \subseteq U_i$. Each rule is continuous on its set, so $g_i$ is continuous by @thm:tmap-pasting.
2. Let $F(x) = F(y)$. Since $\sum_i \varphi_i(x) = 1$, some $\varphi_i(x) > 0$, and then $\varphi_i(y) = \varphi_i(x) > 0$. So $x$ and $y$ lie in $\operatorname{supp} \varphi_i \subseteq U_i$, and $\varphi_i(x) h_i(x) = \varphi_i(y) h_i(y)$ gives $h_i(x) = h_i(y)$. The chart $h_i$ is injective, so $x = y$.
3. The map $F$ is a continuous bijection from the compact space $X$ onto its image, a Hausdorff space. By @thm:tcpt-homeomorphism it is a homeomorphism onto the image, so it is an embedding.
:::

::: solution exr:ury-cube-proof
1. The interval $[0, 1]$ is a metric space, so it is normal by @thm:sax-metric-normal and completely regular by @prop:ury-hierarchy. The product $[0, 1]^J$ and each of its subspaces are completely regular by part 3 of the proposition. A space homeomorphic to one of them is too.
2. Let $x \ne y$. The set $\{ y \}$ is closed, so some $f \in J$ has $f(x) = 0$ and $f(y) = 1$. Then $e(x)$ and $e(y)$ differ at the coordinate $f$.
3. Let $y \in X$ with $p_f(e(y)) = f(y) < 1$. Then $y \in U$, since $f = 1$ off $U$. So $e(U)$ contains the set $e(X) \cap p_f^{-1}([0, 1))$, which is open in $e(X)$ and contains $e(x)$. So $e(U)$ is open in $e(X)$. The map $e$ is continuous, injective, and open onto its image, so it is an embedding.
:::

::: solution exr:ury-moore-cr
The Moore plane is a $T_1$ space, since it is regular. The disc $D$ is the set of points with $(u - a)^2 + (v - \varepsilon)^2 < \varepsilon^2$, that is $(u - a)^2 + v^2 < 2 \varepsilon v$. So for $v > 0$ the quotient $q(u, v) = ((u - a)^2 + v^2)/(2 \varepsilon v)$ is less than $1$ exactly on $D$, and $f < 1$ exactly on $\{ p \} \cup D$.

The function is continuous at the points with $v > 0$, where $q$ is continuous and the topology is the usual one. At $p$: the basic set of radius $\delta$ at $p$ is the set where $(u - a)^2 + v^2 < 2 \delta v$, and there $q < \delta/\varepsilon$. So $f < \delta/\varepsilon$ on it, and $f$ is continuous at $p$. At another point $(b, 0)$ of the axis, take $\delta = |b - a|/2$. On the basic set of radius $\delta$ at $(b, 0)$ we have $|u - a| > \delta$ and $v < 2\delta$, so $q > \delta^2/(4 \varepsilon \delta) = \delta/(4\varepsilon)$. Shrink the radius to $\eta \le \delta$: then $v < 2\eta$ and $q > \delta^2/(4 \varepsilon \eta)$, which is at least $1$ when $\eta \le \delta^2/(4\varepsilon)$. So $f = 1$ near $(b, 0)$.

So for each closed $F$ with $p \notin F$, a basic set $\{ p \} \cup D$ misses $F$, and $f$ is $0$ at $p$ and $1$ on $F$. For a point $x$ above the axis and a closed $F \not\ni x$, take a disc $B(x, s)$ that lies above the axis and misses $F$, and put $f(y) = \min(1, |y - x|/s)$. It is continuous for the usual topology of the closed half plane, so for the finer Moore topology, and it is $1$ on $F$.
:::

::: solution exr:ury-urysohn-paper
1. Let $f$ be a Urysohn function for the closed sets $\{ x \}$ and $\{ y \}$. The image $f(X)$ is connected and holds $0$ and $1$, so it is $[0, 1]$. Choose a point of $X$ over each $t \in [0, 1]$. These points are distinct, so $|X| \ge \mathfrak{c}$.
2. A countable space $X$ is a Lindelöf space: from an open cover choose one set for each point. A regular Lindelöf space is normal by @thm:sax-lindelof-normal. If $X$ were connected with two points, part 1 would give $\mathfrak{c}$ points.
3. Urysohn's space is a Hausdorff space that is not regular. A Hausdorff space need not have Urysohn functions, and part 1 needs normality.
:::

::: solution exr:ury-tietze-paper
1. For $a \in A$ we have $d(x, a) \ge d(x, A) > 0$ and $f(a) \ge 1$, so each term is at least $1$, and $F(x) \ge 1$. Each term is at most $2 d(x, a)/d(x, A)$, and the infimum of $d(x, a)$ over $a \in A$ is $d(x, A)$, so $F(x) \le 2$.
2. Let $x_0 \notin A$ and $\rho = d(x_0, A) > 0$, and let $d(x, x_0) < \delta \le \rho/4$. Then $d(x, a)$ is within $\delta$ of $d(x_0, a)$ for each $a$, and $d(x, A)$ is within $\delta$ of $\rho$, so $d(x, A) \ge \tfrac34 \rho$. Call $a \in A$ far when $d(x_0, a) > 3\rho$. For a far $a$ the term at $x$ is at least $(3\rho - \delta)/(\rho + \delta) > 2$, and so is the term at $x_0$. Since $F \le 2$ at both points, the infimum at both points is the infimum over the other $a$. For these $a$,
$$ \Big| \frac{d(x, a)}{d(x, A)} - \frac{d(x_0, a)}{d(x_0, A)} \Big| \le \frac{|d(x, a) - d(x_0, a)|}{d(x, A)} + d(x_0, a) \frac{|d(x_0, A) - d(x, A)|}{d(x, A)\, d(x_0, A)} \le \frac{4\delta}{3\rho} + \frac{4\delta}{\rho} , $$
so the terms at $x$ and $x_0$ differ by at most $C\delta$ with $C = 32/(3\rho)$, since $f \le 2$. Two infima of families that differ term by term by at most $C\delta$ differ by at most $C\delta$. So $|F(x) - F(x_0)| \le C\delta$, and $F$ is continuous at $x_0$.
3. Choose $\eta > 0$ with $|f(a) - f(a_0)| < \varepsilon/2$ for $a \in A$ with $d(a, a_0) < \eta$, and let $\delta \le \eta/3$. Points $x \in A$ with $d(x, a_0) < \delta$ satisfy $|F(x) - f(a_0)| < \varepsilon/2$. Let $x \notin A$ with $d(x, a_0) < \delta$, so that $d(x, A) < \delta$. Lower bound: a term with $d(a, a_0) < \eta$ is at least $f(a) > f(a_0) - \varepsilon/2$, and a term with $d(a, a_0) \ge \eta$ has $d(x, a) \ge \eta - \delta \ge 2\delta$, so it is at least $2 \ge f(a_0)$. So $F(x) \ge f(a_0) - \varepsilon/2$. Upper bound: take $a \in A$ with $d(x, a) < (1 + \varepsilon/8)\, d(x, A)$, which is less than $2\delta$ when $\varepsilon < 8$. Then $d(a, a_0) < 3\delta \le \eta$, so $f(a) < f(a_0) + \varepsilon/2$, and the term at $a$ is less than $(f(a_0) + \varepsilon/2)(1 + \varepsilon/8) \le f(a_0) + \varepsilon/2 + \varepsilon/4 + \varepsilon^2/16$, which is less than $f(a_0) + \varepsilon$ for $\varepsilon < 4$. So $|F(x) - F(a_0)| < \varepsilon$.
:::
