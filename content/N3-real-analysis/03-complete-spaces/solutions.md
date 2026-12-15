---
title: Solutions
---

## Check yourself

::: answer chk:cmpl-cauchy
1. No. For $m = 4n$ we get $\sqrt{4n} - \sqrt n = \sqrt n$, which is not small. Small steps do not make a Cauchy sequence.
2. The sequence $3^n$ is a Cauchy sequence, since $|3^m - 3^n|_3 = 3^{-n}$ for $m > n$, and it tends to $0$. The sequence $3^{-n}$ is not one, since $|3^{-n-1} - 3^{-n}|_3 = |2 \cdot 3^{-n-1}|_3 = 3^{n+1}$ grows.
3. The steps are $d_\infty(f_n, f_{n+1}) = \sup_{[0, 1]} x^{n+1}/(n+1)! = 1/(n+1)!$. Since $(n+1)! \ge 2^n$, the steps are at most $(\tfrac12)^n$, and @prop:cmpl-geometric-steps applies with $C = 1$ and $r = \tfrac12$.
:::

::: answer chk:cmpl-complete
1. The sets $[1, \infty)$ and $\mathbb{N}$ are closed in $\mathbb{R}$, so they are complete. The set $\{ 1 + 1/n \}$ misses its limit point $1$, and $\mathbb{Q} \cap [0, 1]$ misses $\tfrac{1}{\sqrt 2}$, so neither is closed or complete.
2. The hyperbola $xy = 1$ is closed, as the set where the continuous function $xy$ takes the value $1$, so it is complete. The open disc is not closed, so it is not complete: the points $(1 - 1/n, 0)$ form a Cauchy sequence without a limit in it.
3. A finite set is closed in each metric space, so it is complete when the space is. Without that: a Cauchy sequence in a finite set $Y$ has $d(y_m, y_n) < \delta$ from some place on, where $\delta$ is the least distance between two different points of $Y$. So it is constant from some place on, and it converges.
:::

::: answer chk:cmpl-function-spaces
1. Yes. For $m > n$, $d_2(x^{(n)}, x^{(m)})^2 = \sum_{k=n+1}^m 1/k^2 < 1/n$. The limit is the sequence $(1/k)$, which lies in $\ell^2$.
2. $d_1(f_n, 0) = \tfrac{1}{n+1}$ and $d_\infty(f_n, 0) = 1$. So $(f_n)$ tends to $0$ for $d_1$ and is a Cauchy sequence for it. For $d_\infty$ it is not: $d_\infty(f_n, f_{2n}) = \max_x (x^n - x^{2n}) = \tfrac14$.
3. A bounded function on a set with one point is one real number, and $d_\infty$ is the distance of the two numbers. So $B(X)$ is a copy of $\mathbb{R}$.
:::

::: answer chk:cmpl-nested
1. $F_n = (0, \tfrac1n]$. These sets are closed in $(0, 1)$, since their complement $(\tfrac1n, 1)$ is open there. Their diameters are $\tfrac1n$, and their intersection is empty.
2. Each $F_n$ is closed, as an intersection of the closed sets $\{ |x_k| \le 1 \}$ and $\{ x_k = 1 \}$, and $F_{n+1} \subseteq F_n$. The intersection is the one point $(1, 1, 1, \dots)$. Each diameter is $2$, as the distance from $(1, \dots, 1, 1, 1, \dots)$ to $(1, \dots, 1, -1, -1, \dots)$ shows. So a nested sequence can have a common point even when the diameters do not shrink.
3. The proof uses that $x_m \in F_n$ for $m \ge n$. This gives the bound $d(x_m, x_n) \le \operatorname{diam} F_n$ and puts the limit in each $F_n$.
:::

::: answer chk:cmpl-completion
1. The interval $[0, 1]$, the closure of $\mathbb{Q} \cap [0, 1]$ in $\mathbb{R}$. The set $\{ 2^{-n} \} \cup \{0\}$.
2. $\widehat{d}(\iota(x), \iota(y)) = d(x, y)$, which is $0$ only for $x = y$.
3. Let $\varepsilon > 0$ and choose $N$ with $d(x_m, x_n) < \varepsilon$ for $m, n \ge N$. For $k \ge N$ we have $n_k \ge k \ge N$, so $d(x_{n_k}, x_k) < \varepsilon$. So $d(x_{n_k}, x_k) \to 0$, and the two sequences are equivalent.
:::

::: answer chk:cmpl-extension
1. No. A continuous extension to $\mathbb{R}$ must be $x^2$, since $\mathbb{Q}$ is dense and limits are unique. The function $x^2$ is not uniformly continuous on $\mathbb{R}$, since $(x + \delta)^2 - x^2 = 2x\delta + \delta^2$ is large for large $x$. On $\mathbb{Q} \cap [0, 1]$ we have $|q^2 - r^2| \le 2|q - r|$, so the function is uniformly continuous and extends to $x^2$ on $[0, 1]$.
2. The points $a_n = 1/(2\pi n + \pi/2)$ and $b_n = 1/(2\pi n)$ tend to $0$, while $\sin(1/a_n) = 1$ and $\sin(1/b_n) = 0$. A continuous extension would need both limits to equal its value at $0$.
3. Let $x, x' \in X$ with $a_n \to x$ and $a'_n \to x'$ in $A$. Then $d_Y(g(x), g(x')) = \lim d_Y(f(a_n), f(a'_n)) = \lim d(a_n, a'_n) = d(x, x')$, since the distance is the limit of the distances of the terms.
:::

::: answer chk:cmpl-reals-padics
1. $|182 - 57|_5 = |125|_5 = 5^{-3}$. The root $\xi$ agrees with $57$ in the first three digits $2, 1, 2$, and its next digit is $1$, so $\xi - 57 = 5^3 + \cdots$ and $|\xi - 57|_5 = 5^{-3}$.
2. The digits $2, 2, 2, \dots$ give $s_n = 3^n - 1 \to -1$. The digits $1, 0, 1, 0, \dots$ give $\sum_k 9^k$, a geometric series with $|9|_3 < 1$ whose sum is $1/(1 - 9) = -\tfrac18$.
3. $x_1 = 3$: $c = 2$ and $2x \equiv 1$, so $t = -2 \equiv 3$ and $x_2 = 18$. Then $18^2 + 1 = 325 = 25 \cdot 13$, $2 \cdot 18 \equiv 1$, $t = -13 \equiv 2$ and $x_3 = 68$. Indeed $68 = 125 - 57$.
:::

## Exercises

::: solution exr:cmpl-cauchy-practice
1. In $\mathbb{R}$ it is a Cauchy sequence with the limit $0$. In $(0, 1]$ it is a Cauchy sequence without a limit. In the discrete metric it is not a Cauchy sequence, since its terms are all different.
2. In $\mathbb{R}$ it converges to $e$, so it is a Cauchy sequence there, and so also in $\mathbb{Q}$, since the distances are the same. It has no limit in $\mathbb{Q}$, since $e$ is irrational.
3. The steps are $1/(n+1)^2$ and $x_m - x_n < \sum_{k > n} 1/k^2 < 1/n$. It is a Cauchy sequence, with the limit $\pi^2/6$.
4. The sequence $(-1)^n$ is not a Cauchy sequence, since consecutive terms are at distance $2$. The sequence $3^n$ is a Cauchy sequence with the 3-adic limit $0$.
:::

::: solution exr:cmpl-complete-subsets
By @thm:cmpl-closed-subspace a subset of $\mathbb{R}$ is complete exactly when it is closed. The sets $[0, \infty)$, $\{0\} \cup \{1/n\}$ and $\mathbb{Z}$ are closed. The set $\{ \sqrt n \}$ is closed too: a bounded interval contains finitely many of its points, so it has no limit point. The sets $\mathbb{Q} \cap [0, 1]$, $\{1/n\}$ and $(0, 1)$ are not closed, so they are not complete.
:::

::: solution exr:cmpl-ramps-distance
1. $d_1(f_n, f_m) = \tfrac12 (\tfrac1n - \tfrac1m)$, the area of the triangle. The largest gap between the graphs is at $x = \tfrac12 + \tfrac1m$, where $f_m = 1$ and $f_n = \tfrac{n}{m}$. So $d_\infty(f_n, f_m) = 1 - \tfrac nm$.
2. For $m = 2n$, $d_\infty(f_n, f_{2n}) = \tfrac12$ for each $n$.
3. $d_1(f_n, h)$ is the area of the triangle between the ramp and the step, $\tfrac{1}{2n}$. So $f_n \to h$ in the $L^1$ distance on the bounded integrable functions, but $h$ is not continuous.
:::

::: solution exr:cmpl-open-interval
1. The sequence $1/n$ is a Cauchy sequence of $(0, 1)$ without a limit there, since its limit $0$ in $\mathbb{R}$ is outside.
2. The function $\varphi$ is increasing, so it is injective, and $d'$ is a metric as in @ex:ms-metric-from-injection. It is a bijection onto $\mathbb{R}$, and $\varphi$ is an isometry from $((0, 1), d')$ onto $\mathbb{R}$. If $(x_n)$ is a Cauchy sequence for $d'$, then $(\varphi(x_n))$ is a Cauchy sequence of $\mathbb{R}$ with a limit $y$, and $x_n \to \varphi^{-1}(y)$ for $d'$.
3. Let $x_n \to x$ in $(0, 1)$ for the usual metric. Then $\varphi(x_n) \to \varphi(x)$ since $\varphi$ is continuous, so $x_n \to x$ for $d'$. Conversely, if $\varphi(x_n) \to \varphi(x)$, then $x_n = \varphi^{-1}(\varphi(x_n)) \to x$ since the inverse $\varphi^{-1}(y) = \tfrac12 + \tfrac1\pi \arctan y$ is continuous. The two metrics have the same convergent sequences, so they are equivalent by @prop:mtop-equivalent-same-open.
:::

::: solution exr:cmpl-l1-complete
Let $(x^{(n)})$ be a Cauchy sequence of $\ell^1$. Since $|x^{(n)}_k - x^{(m)}_k| \le d_1(x^{(n)}, x^{(m)})$, each coordinate converges to some $y_k$. Given $\varepsilon > 0$, choose $N$ with $d_1(x^{(n)}, x^{(m)}) < \varepsilon$ for $m, n \ge N$. For $n \ge N$ and each $K$, $\sum_{k \le K} |x^{(n)}_k - x^{(m)}_k| < \varepsilon$, and letting $m \to \infty$ gives $\sum_{k \le K} |x^{(n)}_k - y_k| \le \varepsilon$. Let $K \to \infty$: the series $\sum_k |x^{(n)}_k - y_k|$ converges with sum at most $\varepsilon$. So $x^{(n)} - y \in \ell^1$, and $y = x^{(n)} - (x^{(n)} - y) \in \ell^1$ by the triangle inequality for absolute values. Finally $d_1(x^{(n)}, y) \le \varepsilon$ for $n \ge N$.
:::

::: solution exr:cmpl-nested-intervals
1. The intervals are nonempty and closed in the complete space $\mathbb{R}$, and $\operatorname{diam}\, [a_n, b_n] = b_n - a_n \to 0$. So @thm:cmpl-cantor-intersection gives one common point.
2. Choose a point $x$ of $A$, put $a_0 = x - 1$, and let $b_0$ be an upper bound of $A$. Given $[a_n, b_n]$ with $a_n$ not an upper bound and $b_n$ an upper bound, let $c$ be the midpoint. If $c$ is an upper bound, put $[a_{n+1}, b_{n+1}] = [a_n, c]$, and otherwise $[c, b_n]$. Then $b_n - a_n = (b_0 - a_0)/2^n$, which tends to $0$ by the Archimedean property, since $2^n \ge n$. For $m \ge n$ both $a_m$ and $b_m$ lie in $[a_n, b_n]$, so $(a_n)$ and $(b_n)$ are Cauchy sequences, and they have a common limit $s$. Each $x \in A$ has $x \le b_n$, so $x \le s$, and $s$ is an upper bound. If $u < s$, then $u < a_n$ for some $n$, and $a_n$ is not an upper bound, so neither is $u$. So $s$ is the supremum of $A$.
:::

::: solution exr:cmpl-c0-closed
1. Let $x^{(n)} \in c_0$ with $x^{(n)} \to x$ in $\ell^\infty$, and let $\varepsilon > 0$. Choose $n$ with $d_\infty(x^{(n)}, x) < \varepsilon/2$, and then $K$ with $|x^{(n)}_k| < \varepsilon/2$ for $k \ge K$. Then $|x_k| < \varepsilon$ for $k \ge K$, so $x \in c_0$. So $c_0$ is closed in the complete space $\ell^\infty$, and it is complete.
2. For $x \in c_0$, cut it off after $n$ terms to get $x^{(n)} \in c_{00}$. Then $d_\infty(x^{(n)}, x) = \sup_{k > n} |x_k| \to 0$. So $c_{00}$ is dense in $c_0$, and $c_0$ with the inclusion is a completion of $c_{00}$. The sequence $(1, \tfrac12, \tfrac13, \dots)$ lies in $c_0$ and not in $c_{00}$, so $c_{00}$ is not closed in $\ell^\infty$ and not complete.
:::

::: solution exr:cmpl-cauchy-metric-dependence
1. The map $n \mapsto 1/n$ is injective, so $d$ is a metric. The ball about $n$ of radius $\tfrac1n - \tfrac{1}{n+1}$ is $\{n\}$. So each set is a union of open balls, and each set is open.
2. $d(m, n) = |1/m - 1/n| < 1/N$ for $m, n \ge N$, so $(n)$ is a Cauchy sequence. A limit $k$ would need $|1/n - 1/k| \to 0$, but this tends to $1/k > 0$. The discrete metric makes $\mathbb{N}$ complete by part 2 of @ex:cmpl-cauchy-examples.
3. The map $n \mapsto 1/n$ is an isometric embedding of $(\mathbb{N}, d)$ onto the set $\{ 1/n \}$, which is dense in the complete space $\{0\} \cup \{ 1/n \}$. So this space is a completion, with one new point $0$.
:::

::: solution exr:cmpl-closed-lean
The first two facts are the two lemmas of Mathlib, and the third applies the second to the closed interval:

```lean
example {X : Type*} [MetricSpace X] [CompleteSpace X] {s : Set X}
    (hs : IsClosed s) : IsComplete s :=
  hs.isComplete

example {X : Type*} [MetricSpace X] [CompleteSpace X] {s : Set X}
    (hs : IsClosed s) : CompleteSpace s :=
  hs.completeSpace_coe

example : CompleteSpace (Set.Icc (0 : ℝ) 1) :=
  isClosed_Icc.completeSpace_coe
```
:::

::: solution exr:cmpl-hensel-compute
1. The root that starts with $2$ has the digits $2, 1, 2, 1, 3, 4, 2, 3, 0, 3, 2, 2, 0, 4, 1, 3, 2, 4, 0, 4$, lowest first. The other root has the digits $3, 3, 2, 3, 1, 0, 2, 1, 4, 1, 2, 2, 4, 0, 3, 1, 2, 0, 4, 0$.
2. The first digits add to $5$, which leaves $0$ and carries $1$. At each later place the two digits and the carry add to $5$, as $1 + 3 + 1$ and $2 + 2 + 1$ show. So the sum is $0$ modulo $5^{20}$, as it must be for $\xi + (-\xi)$.
3. From $x_1 = 3$ the digits in base 7 are $3, 1, 2, 6, 1, 2, 1, 2, 4, 6, 6, 2, 1, 1, 0$. From $x_1 = 4$ they are $4, 5, 4, 0, 5, 4, 5, 4, 2, 0, 0, 4, 5, 5, 6$.
:::

::: solution exr:cmpl-completion-details
1. If $d(x_n, y_n) \to 0$ and $d(y_n, z_n) \to 0$, then $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n) \to 0$. For the triangle inequality, $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n)$ holds for each $n$, and limits keep the inequality.
2. $\widehat{d}([x_n], [y_n]) = \lim d(x_n, y_n) = 0$ is the definition of $(x_n) \sim (y_n)$.
3. If $X$ is complete and $\xi = [x_n]$, then $x_n \to x$ for some $x \in X$, so $d(x_n, x) \to 0$ and $\xi = \iota(x)$. Conversely, if $\iota$ is onto and $(x_n)$ is a Cauchy sequence, then $[x_n] = \iota(x)$ for some $x$, so $d(x_n, x) \to 0$ and $x_n \to x$.
4. The space $\widehat{X}$ is complete, so it is closed in itself and dense in itself, and the identity is an isometry. So $\widehat{X}$ with the identity is a completion of itself.
:::

::: solution exr:cmpl-nested-converse
Let $(x_n)$ be a Cauchy sequence, and let $F_n$ be the closure of $T_n = \{ x_m : m \ge n \}$. The sets $F_n$ are nonempty, closed and nested. The diameter of a closure equals the diameter of the set, by @thm:mtop-closure-limits and the continuity of the distance, so $\operatorname{diam} F_n = \operatorname{diam} T_n$, which tends to $0$ since the sequence is a Cauchy sequence. By hypothesis there is a point $x$ in all $F_n$. For each $n$, the point $x$ lies in the closure of $T_n$, so $d(x, x_m) < 1/n$ for some $m \ge n$. Choosing such $m = m_n$ increasing gives a subsequence that converges to $x$. By part 3 of @prop:cmpl-cauchy-bounded the whole sequence converges to $x$.
:::

::: solution exr:cmpl-squares-qp
1. Let $\xi^2 = -1$ in $\mathbb{Q}_3$. Then $|\xi|_3^2 = 1$, so $|\xi|_3 = 1$. Choose a rational $q$ with $|q - \xi|_3 < \tfrac13$. Then $|q|_3 = 1$, so $q = a/b$ with $3 \nmid a$ and $3 \nmid b$, and $|q^2 + 1|_3 = |(q - \xi)(q + \xi)|_3 < \tfrac13$. Let $x$ be an integer with $xb \equiv a \pmod 3$. Then $3$ divides $a^2 + b^2$ and so $x^2 + 1$. But $x^2 \equiv 0$ or $1$ modulo $3$, so $x^2 + 1 \equiv 1$ or $2$, a contradiction.
2. $6 \equiv 1 = 1^2 \pmod 5$ and $5 \nmid 2$, so the lifting of @prop:cmpl-hensel-five works. From $x_1 = 1$ it gives $x_2 = 16$ and $x_3 = 16$, so the first digits are $1, 3, 0$.
3. Let $\eta^2 = -1$. Then $(\eta - \xi)(\eta + \xi) = \eta^2 - \xi^2 = 0$, and $\mathbb{Q}_5$ is a field, so $\eta = \xi$ or $\eta = -\xi$. The two roots differ, since $\xi \ne 0$ and $2 \xi \ne 0$.
4. $1 - p \equiv 1 = 1^2 \pmod p$, and $p \nmid 2$. Lifting as in @prop:cmpl-hensel-five, with $t$ chosen from $c + 2x t \equiv 0 \pmod p$, gives a root $\eta$ of $x^2 = 1 - p$ in $\mathbb{Q}_p$. In an ordered field each square is at least $0$. Also $1 > 0$, so each positive integer is positive, and $1 - p = -(p - 1) < 0$. So no order on $\mathbb{Q}_p$ makes it an ordered field.
:::

::: solution exr:cmpl-qp-field
1. Let $(x_n)$ and $(y_n)$ be Cauchy sequences, bounded by $M$ in $|\cdot|_p$. Then $|x_n y_n - x_m y_m|_p \le \max\big(|x_n|_p |y_n - y_m|_p, |y_m|_p |x_n - x_m|_p\big) \le M \max(|y_n - y_m|_p, |x_n - x_m|_p)$, and sums are easier. If $(x'_n) \sim (x_n)$, the same bound with $y_n$ in place of $y_m$ shows $x'_n y_n - x_n y_n \to 0$.
2. $|\xi|_p = \widehat{d}(\xi, 0) = \lim |x_n - 0|_p$. If $\xi \ne 0$, this limit $c$ is positive, and for large $m$ and $n$ we have $|x_n - x_m|_p < c/2 < |x_m|_p$. The case of equality in the ultrametric rule then gives $|x_n|_p = |x_m|_p$.
3. By part 2, $|x_n|_p = c > 0$ for $n \ge N$. For such $m$ and $n$, $|1/x_n - 1/x_m|_p = |x_m - x_n|_p / c^2$, so $(1/x_n)$ is a Cauchy sequence. Its class times $\xi$ is the class of the constant sequence $1$.
4. The rules of a field hold for the rational terms, so they hold for the classes. The rule $|x_n y_n|_p = |x_n|_p |y_n|_p$ passes to the limit.
:::

::: solution exr:cmpl-completion-examples
1. The set $\mathbb{Z}_2$ is closed in $\mathbb{Q}_2$ as a closed ball, so it is complete. Each element $\xi$ of it is a limit of rationals $q$ with $|q|_2 \le 1$, that is with odd denominators $b$. For such $q = a/b$ and each $k$, there is an integer $x$ with $xb \equiv a \pmod{2^k}$, and $|q - x|_2 \le 2^{-k}$. So $\mathbb{Z}$ is dense in $\mathbb{Z}_2$, and $\mathbb{Z}_2$ is the completion of $\mathbb{Z}$. For the digits, the integers that approximate $\xi$ to within $2^{-k}$ form one class modulo $2^k$, and the digits $c_0, \dots, c_{k-1}$ are the binary digits of its least nonnegative member. These agree for different $k$, so they define one series with sum $\xi$. Two different digit series differ first at some place $k$, so their sums differ by an element of absolute value $2^{-k}$.
2. $3 \cdot 11 = 33 \equiv 1 \pmod{32}$ and $3 \cdot 43 = 129 \equiv 1 \pmod{128}$. The digits are $1, 1, 0, 1, 0, 1, 0, 1, \dots$, and indeed $1 + 2 + 2^3 + 2^5 + \cdots = 1 + 2/(1 - 4) = \tfrac13$. The denominator $3$ is odd, so $|\tfrac13|_2 = 1$.
3. $\mathbb{Q} \cap [0, 1]$ is dense in the complete space $[0, 1]$. A polynomial with real coefficients is a uniform limit on $[0, 1]$ of polynomials with rational coefficients, since $|\sum (a_k - q_k) x^k| \le \sum |a_k - q_k|$. With @thm:weierstrass-approximation, the polynomials with rational coefficients are dense in the complete space $C[0, 1]$.
:::

::: solution exr:cmpl-kuratowski-embedding
1. By the reverse triangle inequality $|f_x(y)| = |d(x, y) - d(a, y)| \le d(x, a)$, so $f_x$ is bounded. Also $|f_x(y) - f_{x'}(y)| = |d(x, y) - d(x', y)| \le d(x, x')$, with equality at $y = x'$. So $d_\infty(f_x, f_{x'}) = d(x, x')$.
2. Part 1 says that the map preserves distances.
3. The space $B(X)$ is complete by @thm:cmpl-bounded-functions. The closure of the image is a closed subset of it, so it is complete, and the image is dense in it. With the map $x \mapsto f_x$ it is a completion of $X$.
:::

::: solution exr:cmpl-hensel-lemma
1. By the expansion of a polynomial at $x$, $P(x + h) = P(x) + h P'(x) + h^2 Q(x, h)$ with a polynomial $Q$ with integer coefficients. With $h = t p^k$ the last term is divisible by $p^{2k}$, and $2k \ge k + 1$.
2. Let $P(x_k) = p^k c$ and $x_k \equiv x_1 \pmod p$, so $P'(x_k) \equiv P'(x_1) \not\equiv 0 \pmod p$. Choose $t$ with $c + t P'(x_k) \equiv 0 \pmod p$ and put $x_{k+1} = x_k + t p^k$. By part 1, $P(x_{k+1}) \equiv p^k (c + t P'(x_k)) \equiv 0 \pmod{p^{k+1}}$. The sequence is a Cauchy sequence by @prop:cmpl-geometric-steps, and $P(\xi)$ is the limit of $P(x_k)$, which tends to $0$.
3. Let $\eta \equiv x_1 \pmod p$ be another root in $\mathbb{Z}_p$, and suppose $\eta \ne \xi$. Write $P(\eta) - P(\xi) = (\eta - \xi)\big(P'(\xi) + (\eta - \xi) R\big)$ with $|R|_p \le 1$. The left side is $0$. The second factor has absolute value $1$, since $|P'(\xi)|_p = 1$ and $|\eta - \xi|_p < 1$. So $\eta - \xi = 0$, a contradiction.
4. By Fermat's little theorem, each $x_1 \in \{1, \dots, p - 1\}$ is a root of $x^{p-1} - 1$ modulo $p$, and $P'(x_1) = (p - 1) x_1^{p-2} \not\equiv 0$. So each lifts to a root in $\mathbb{Z}_p$, and the $p - 1$ roots differ, since their first digits differ.
:::
