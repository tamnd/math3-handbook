---
title: Solutions
---

## Check yourself

::: answer chk:omeas-outer
1. The set contains $[2, 5]$, so its outer measure is at least $3$ by @thm:omeas-interval. The points $1/n$ form a countable set, of outer measure $0$ by @prop:omeas-countable-null, so subadditivity gives at most $0 + 3$.
2. The chain starts with an interval that contains $a$, then takes an interval that contains the right end of the last one, and so on. With $N$ intervals the chain uses a new interval at each step, so it passes $b$ after at most $N$ steps. With infinitely many intervals the right ends can increase to a point $c < b$, and the chain never reaches $b$.
3. No. It is monotone and $\mu^*(\emptyset) = 0$, but $\mathbb{N}$ is the union of the sets $\{n\}$, so countable subadditivity would give $1 \le 0$.
:::

::: answer chk:omeas-caratheodory
1. Every set. If $E = \emptyset$ the test is $0 = 0$. If $E \ne \emptyset$, then $\mu^*(E) = \infty$ and the inequality @eq:omeas-caratheodory-half holds.
2. Let $E$ be a test set. Since $E \cap B \subseteq (E \cap A) \cup (A \triangle B)$ and $E \setminus B \subseteq (E \setminus A) \cup (A \triangle B)$, subadditivity gives $\mu^*(E \cap B) + \mu^*(E \setminus B) \le \mu^*(E \cap A) + \mu^*(E \setminus A) = \mu^*(E)$.
3. In the identity $(E \cap B_n) \setminus A_n = E \cap B_{n-1}$. It needs $A_n \cap B_{n-1} = \emptyset$. The other identity $(E \cap B_n) \cap A_n = E \cap A_n$ holds for any sets.
:::

::: answer chk:omeas-lebesgue
1. The intervals meet at most in end points, and a finite set has measure $0$. So the measure is $\sum_n 1/n^2 = \pi^2/6$, as for the disjoint intervals $(n, n + \frac1{n^2}]$.
2. It is uncountable: the digit sequences of $0$ and $9$ give distinct numbers, and there are as many such sequences as binary sequences. At stage $k$ the set lies in $2^k$ intervals of length $10^{-k}$, of total length $0.2^k$. So its measure is $0$.
3. The pieces $I_k \cap (-\infty, a]$ are half open intervals $(c, a]$. To bound the outer measure of their union by the sum of their lengths, we need $m^*(I) = \ell(I)$ for such intervals.
:::

::: answer chk:omeas-regularity
1. $U = (-0.004, 1.004)$ and $K = [0.004, 0.996]$. Both differences have measure $0.008$.
2. List the rationals of $[0, 1]$ as $q_1, q_2, \dots$ and let $U$ be the union of the intervals $(q_j - 0.001 \cdot 2^{-j}, q_j + 0.001 \cdot 2^{-j})$. Then $m(U) \le 0.002$, and $F = [0, 1] \setminus U$ is closed, contains no rational and has $m(F) \ge 0.998$.
3. In the step $m(U \setminus E) = m(U) - m(E)$. If $m(E) = \infty$ the right side is $\infty - \infty$, so the proof cuts $E$ into pieces of finite measure.
:::

::: answer chk:omeas-extension
1. No. The complement of $(0, 1)$ is $(-\infty, 0] \cup [1, \infty)$, which is not a finite union of open intervals, since it is not open.
2. The $A_k$ may overlap and may stick out of $A$. A premeasure is only known to be additive on disjoint unions that lie in $\mathcal{A}$. The sets $B_k$ are disjoint, lie in $\mathcal{A}$ and have union $A$, so the definition applies to them.
3. A measure $\nu$ on the subsets of $X$ extends $\mu_0$ exactly when $\nu(\{1\}) = 1$, $\nu(\{2\}) = t$ and $\nu(\{3\}) = 2 - t$ for some $t \in [0, 2]$. The induced outer measure has $\mu^*(\{2\}) = \mu^*(\{3\}) = 2$, so $\{2\}$ fails the test with $E = \{2, 3\}$. Thus $\mathcal{M}_{\mu^*} = \mathcal{A} = \sigma(\mathcal{A})$ and $\mu = \mu_0$. Uniqueness holds on $\sigma(\mathcal{A})$, not on all subsets.
:::

::: answer chk:omeas-stieltjes
1. $\mu_F(\{1\}) = 0.3$, the jump. $\mu_F([1, 2)) = F(2-) - F(1-) = 0.25 + 0.3 = 0.55$. $\mu_F((2, \infty)) = 1 - F(2) = 1 - 0.875 = 0.125$.
2. The intervals $(a, b + \frac1n]$ decrease to $(a, b]$. Continuity from above gives $F(b + \frac1n) \to F(b)$, which is right continuity at $b$.
3. $F(x) = 0$ for $x < 0$, $F(x) = 1 + x$ for $0 \le x < 1$, and $F(x) = 3$ for $x \ge 1$. It jumps by $1$ at $0$ and at $1$ and has slope $1$ between.
:::

::: answer chk:omeas-rn
1. The three sides have content zero: $n$ squares of side $\frac1n$ cover the diagonal side, with total area $\frac1n$. So the triangle is Jordan measurable, and @prop:omeas-jordan gives $m_2 = \frac12$, its area. The same cover shows that the diagonal side has measure $0$.
2. Each square of side $\frac12$ in $[-1, 1]^2$ has a corner at distance at most $\sqrt{0.5^2 + 0.5^2} \approx 0.71 < 1$ from the centre.
3. Translation does not change measure and @eq:omeas-dilation gives the factor $|-2|^3 = 8$. So the measure is $40$.
:::

::: answer chk:omeas-link-p1
1. Both are $0$: the first set is countable, and the Cantor set has measure $0$ by @prop:omeas-cantor.
2. $G(u) = -\ln(1 - u)$. At $u = \frac12$, $G(\frac12) = \ln 2$, and $\ln 2 \le x$ holds exactly when $1 - e^{-x} \ge \frac12$.
3. By @eq:omeas-switch, $G(u) > 1$ means $u > F(1) = \frac34$, and $G(u) < 2$ means $u \le F(x)$ for some $x < 2$, that is $u \le \frac34$. So the set is empty and its measure is $0 = \mu_F((1, 2))$: $F$ is flat on $[1, 2)$.
:::

::: solution exr:omeas-rationals-cover
1. Cover $q_j$ by an interval of length $0.01 \cdot 2^{-j}$ centred at $q_j$. The first ten have total length $0.01 (1 - 2^{-10})$, and all of them together have total length $0.01$.
2. $[0, 1]$ is the union of its rationals and its irrationals $I$. So $1 \le 0 + m^*(I)$, and $m^*(I) \le m^*([0, 1]) = 1$.
:::

::: solution exr:omeas-no-seven
If $x = 0.d_1 d_2 \dots$ with no digit $7$, then $x$ lies in the interval $[0.d_1 \dots d_k, 0.d_1 \dots d_k + 10^{-k}]$. There are $9^k$ such intervals, of total length $0.9^k$. So $m^*(A) \le 0.9^k$ for each $k$, and $m^*(A) = 0$. For $k = 3$ there are $729$ intervals of total length $0.729$.
:::

::: solution exr:omeas-floor
$\mu_F((0, \frac52]) = F(\frac52) - F(0) = 2$. The intervals $(n - \frac1k, n]$ decrease to $\{n\}$, so $\mu_F(\{n\}) = n - (n - 1) = 1$. The intervals $(n, n + 1 - \frac1k]$ increase to $(n, n + 1)$ and have measure $0$, so $\mu_F((n, n+1)) = 0$. Hence $\mu_F([0, 1)) = 1$ and $\mu_F(\{3\}) = 1$. The complement of $\mathbb{Z}$ is a countable union of sets of measure $0$, so $\mu_F(B) = \mu_F(B \cap \mathbb{Z}) = \sum_{n \in B \cap \mathbb{Z}} 1$.
:::

::: solution exr:omeas-restrict-outer
1. $\nu^*(\emptyset) = 0$, and $\nu^*$ is monotone. Since $(\bigcup_j E_j) \cap Y = \bigcup_j (E_j \cap Y)$, countable subadditivity carries over. If $A$ is $\mu^*$-measurable, test it with $E \cap Y$: $\nu^*(E \cap A) + \nu^*(E \setminus A) = \mu^*((E \cap Y) \cap A) + \mu^*((E \cap Y) \setminus A) = \mu^*(E \cap Y) = \nu^*(E)$.
2. Let $V$ be a Vitali set in $[0, 1)$. Then $V + 2$ is not Lebesgue measurable, by @rem:omeas-vitali-fails and translation, but $\nu^*(V + 2) = 0$, so it is $\nu^*$-measurable by @prop:omeas-null-measurable.
:::

::: solution exr:omeas-g-delta
List $\mathbb{Q}$ as $q_1, q_2, \dots$, let $U_n = \bigcup_j (q_j - 2^{-j-n}, q_j + 2^{-j-n})$ and $G = \bigcap_n U_n$. Then $G$ is a $G_\delta$ set that contains $\mathbb{Q}$, and $m(G) \le m(U_n) \le 2^{1-n}$ for every $n$, so $m(G) = 0$. Let $H = \bigcup_n ([0, 1] \setminus U_n)$, an $F_\sigma$ set inside $[0, 1] \setminus \mathbb{Q}$ with $m(H) \ge 1 - 2^{1-n}$ for each $n$, so $m(H) = 1$.

$G$ is not countable. Each $U_n$ is open and dense. If $G = \{g_1, g_2, \dots\}$, then the open dense sets $U_n$ and $\mathbb{R} \setminus \{g_k\}$ would have an empty intersection, against the Baire category theorem of N3.
:::

::: solution exr:omeas-simple-outer
All three are monotone with $\mu^*(\emptyset) = 0$. For subadditivity in 1: if a union is nonempty, one of the sets is nonempty, so the sum is at least $1$. In 2: if a union is $X$, then one of the sets is $X$, or at least two of the sets are nonempty, so the sum is at least $2$. In 3, $\mu^*$ is the Dirac measure at $1$ on all subsets.

1. Only $\emptyset$ and $X$. For any other $A$ test with $E = X$: $1 + 1 > 1$.
2. Only $\emptyset$ and $X$. If $A$ has one point, say $A = \{1\}$, test with $E = \{1, 2\}$: $\mu^*(\{1\}) + \mu^*(\{2\}) = 2 > 1$. A set of two points has a complement of one point, and the test is symmetric in $A$ and its complement.
3. All eight subsets. Of $E \cap A$ and $E \setminus A$, at most one contains $1$, and one does exactly when $1 \in E$.
:::

::: solution exr:omeas-stieltjes-points
1. The sets $(a - \frac1n, a]$ have finite measure and decrease to $\{a\}$, so $\mu_F(\{a\}) = \lim_n (F(a) - F(a - \frac1n)) = F(a) - F(a-)$. The sets $(a, b - \frac1n]$ increase to $(a, b)$, so $\mu_F((a, b)) = F(b-) - F(a)$. Finally $[a, b] = \{a\} \cup (a, b]$.
2. $F$ is right continuous, so it is continuous at $a$ exactly when $F(a-) = F(a)$, that is when $\mu_F(\{a\}) = 0$.
3. For atoms $a < a'$ we have $F(a) \le F(a'-)$, so the intervals $(F(a-), F(a))$ are pairwise disjoint. Each contains a rational, so there are at most countably many.
:::

::: solution exr:omeas-left-continuous
1. $(0, 1] = \bigcup_{n \ge 1} (\frac1{n+1}, \frac1n]$. Each piece has $\mu_0 = 1 - 1 = 0$, but $\mu_0((0, 1]) = F(1) - F(0) = 1$.
2. $\tilde F(x) = 1$ for $x \ge 0$ and $0$ for $x < 0$, so $\mu_{\tilde F} = \delta_0$, and $\mu_{\tilde F}((0, 1]) = 0$. The mass that $\mu_0$ gave to $(0, 1]$ sits at $0$, which $(0, 1]$ does not contain.
:::

::: solution exr:omeas-finite-union
By @thm:omeas-regularity there is an open $U \supseteq E$ with $m(U \setminus E) < \varepsilon / 2$. Write $U$ as a disjoint union of open intervals $I_1, I_2, \dots$. Then $\sum_j m(I_j) = m(U) < \infty$, so there is $N$ with $\sum_{j > N} m(I_j) < \varepsilon / 2$. Let $J = I_1 \cup \dots \cup I_N$. Then $E \triangle J \subseteq (U \setminus E) \cup (U \setminus J)$, which has measure less than $\varepsilon$.
:::

::: solution exr:omeas-quantile-examples
1. $G(u) = k$ for $\frac{k-1}{6} < u \le \frac k6$, that is $G(u) = \lceil 6u \rceil$. For $B = \{k\}$, $m(G^{-1}(B)) = \frac16 = \mu_F(\{k\})$.
2. $c = \frac12$ on $[\frac13, \frac23]$ and $c < \frac12$ to the left, so $G(\frac12) = \frac13$. In the same way $G(\frac14) = \frac19$. Since $c$ is continuous, $c(G(u)) = u$ and $c(x) < u$ for $x < G(u)$. If $G(u)$ lay in a removed open interval, $c$ would be constant near $G(u)$, so $c(x) = u$ for some $x < G(u)$. Hence $G(u) \in C$. With $B = C$, @eq:omeas-quantile gives $\mu_c(C) = m((0, 1)) = 1$, as in @prop:omeas-cantor-measure.
:::

::: solution exr:omeas-dyadic-counts
1. The squares of generation $k$ meet only in edges, which have area $0$, so $A_k(K)$ is the measure of their union. That union contains $K$ and lies in $K_\delta = \{ x : d(x, K) \le \delta \}$ with $\delta = \sqrt2 \cdot 2^{-k}$. The sets $K_\delta$ are compact and decrease to $K$, since $K$ is closed. By continuity from above, $m(K) \le A_k(K) \le m(K_\delta) \to m(K)$. No inner count is needed.
2. The program gives the gap $3.149094 - 3.133484 \approx 0.0156$ at $k = 9$ and $3.145397 - 3.137589 \approx 0.0078$ at $k = 10$. So $k = 10$.
3. The outer areas at $k = 4, 6, 8, 10$ are $0.8750$, $0.7188$, $0.6172$, $0.5605$, with the errors $0.375$, $0.219$, $0.117$, $0.061$. The error is about halved when $k$ grows by $2$, so it falls like $2^{-k/2}$. For the disc the gap is halved when $k$ grows by $1$. The gaps of stage $j$ of $S$ have length $4^{-j}$, so a square of side $2^{-k}$ fits into them only for $j \le k/2$.
:::

::: solution exr:omeas-lean
The first and third parts use the formula for the length of an interval, and the second uses that Lebesgue measure has no atoms. For the union, the two intervals are disjoint and the second is measurable.

```lean
import Mathlib

open MeasureTheory Set

theorem vol_Icc_one_three : volume (Icc (1 : ℝ) 3) = 2 := by
  rw [Real.volume_Icc]; norm_num

theorem vol_singleton (a : ℝ) : volume ({a} : Set ℝ) = 0 :=
  measure_singleton a

theorem vol_union : volume (Ioc (0 : ℝ) 1 ∪ Ioc 2 4) = 3 := by
  have hd : Disjoint (Ioc (0 : ℝ) 1) (Ioc 2 4) := by
    rw [Set.disjoint_left]
    intro x hx hx'
    linarith [hx.2, hx'.1]
  rw [measure_union hd measurableSet_Ioc, Real.volume_Ioc, Real.volume_Ioc,
    ← ENNReal.ofReal_add (by norm_num) (by norm_num)]
  norm_num
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:omeas-lebesgue-original
If $A$ is measurable, test it with $E = [a, b]$. Conversely, assume @eq:omeas-lebesgue-original. By @lem:omeas-outer-regular there are open sets $U_k \supseteq A$ with $m(U_k) < m^*(A) + \frac1k$. Then $G = [a, b] \cap \bigcap_k U_k$ is a Borel set with $A \subseteq G \subseteq [a, b]$ and $m(G) = m^*(A)$. In the same way take $H$ for $[a, b] \setminus A$. Then $G \cup H = [a, b]$, so
$$ m(G \cap H) = m(G) + m(H) - (b - a) = 0. $$
A point of $G$ that is not in $A$ lies in $[a, b] \setminus A \subseteq H$, so $G \setminus A \subseteq G \cap H$ has outer measure $0$. It is measurable by @prop:omeas-null-measurable, and so is $A = G \setminus (G \setminus A)$.
:::

::: solution exr:omeas-completion
1. By @eq:omeas-induced-outer, for each $k$ there are $A_{k, j} \in \mathcal{A}$ that cover $E$ with $\sum_j \mu_0(A_{k,j}) < \mu(E) + \frac1k$. Let $B_k = \bigcup_j A_{k, j}$ and $B = \bigcap_k B_k$. Then $B \in \sigma(\mathcal{A})$, $E \subseteq B$, and $\mu(B) \le \mu(B_k) < \mu(E) + \frac1k$ by subadditivity and part 1 of @thm:omeas-extension. So $\mu(B) = \mu(E)$, and $\mu(B \setminus E) = \mu(B) - \mu(E) = 0$, since $\mu(E)$ is finite.
2. Let $X = \bigcup_n X_n$ with $X_n \in \mathcal{A}$ and $\mu_0(X_n) < \infty$. Part 1 gives $B_n \supseteq E \cap X_n$ in $\sigma(\mathcal{A})$ with $\mu(B_n \setminus (E \cap X_n)) = 0$. Let $B = \bigcup_n B_n$ and $N = B \setminus E$. Then $N \subseteq \bigcup_n (B_n \setminus (E \cap X_n))$, so $\mu(N) = 0$, and part 1 applied to $N$ gives $Z \supseteq N$ in $\sigma(\mathcal{A})$ with $\mu(Z) = 0$. Finally $E = B \setminus N$.
3. Every Lebesgue measurable set is a Borel set minus a subset of a Borel null set. This is @cor:omeas-borel-modulo-null again, now for any $\sigma$-finite premeasure. In words: $\mathcal{M}_{\mu^*}$ is the completion of $\sigma(\mathcal{A})$.
:::

::: solution exr:omeas-non-borel
1. $c$ is continuous and increasing and $x$ is strictly increasing, so $\varphi$ is continuous and strictly increasing, with $\varphi(0) = 0$ and $\varphi(1) = 2$. It is onto $[0, 2]$ by the intermediate value theorem. The complement $[0, 1] \setminus C$ is a disjoint union of open intervals of total length $1$, and $c$ is constant on each, so $\varphi$ maps each to an interval of the same length. These images are disjoint, so $m(\varphi([0, 1] \setminus C)) = 1$ and $m(\varphi(C)) = 2 - 1 = 1$.
2. The sets $V + q$, $q \in \mathbb{Q}$, cover $\mathbb{R}$, so $m^*(P \cap (V + q)) > 0$ for some $q$. Let $M \subseteq V + q$ be measurable. The sets $M - q + r$ for rational $r \in [-1, 1]$ are pairwise disjoint, measurable, have the measure $m(M)$, and lie in $[-1, 2)$. Infinitely many equal measures with sum at most $3$ are $0$. So $m(M) = 0$, and $P \cap (V + q)$, of positive outer measure, is not measurable.
3. $A \subseteq C$ has outer measure $0$, so $A \in \mathcal{L}$. The inverse $\psi = \varphi^{-1}$ is continuous. The sets $B$ with $\psi^{-1}(B)$ Borel form a $\sigma$-algebra that contains the open sets, so it contains the Borel sets. If $A$ were Borel, then $W = \varphi(A) = \psi^{-1}(A)$ would be Borel and so measurable, which it is not.
:::

::: solution exr:omeas-steinhaus
By inner regularity there is a compact $K \subseteq E$ with $0 < m(K) < \infty$, and by @lem:omeas-outer-regular an open $U \supseteq K$ with $m(U) < 2 m(K)$. Then $U \ne \mathbb{R}$, and the distance $\delta$ from the compact set $K$ to the closed set $\mathbb{R} \setminus U$ is positive. Let $|t| < \delta$. Then $K + t \subseteq U$. If $K$ and $K + t$ were disjoint, then $m(U) \ge m(K) + m(K + t) = 2 m(K)$. So some $x \in K$ has $x = y + t$ with $y \in K$, and $t = x - y \in E - E$.
:::

::: solution exr:omeas-metric-outer
Let $F$ be closed and $E$ a test set with $\mu^*(E) < \infty$. Let $E_k = \{ x \in E : d(x, F) \ge \frac1k \}$. Its distance from $E \cap F$ is at least $\frac1k$, so
$$ \mu^*(E \cap F) + \mu^*(E_k) = \mu^*((E \cap F) \cup E_k) \le \mu^*(E). $$
Since $F$ is closed, $d(x, F) > 0$ off $F$, so $E \setminus F = E_k \cup \bigcup_{j \ge k} R_j$. If $j \ge i + 2$, $x \in R_i$ and $y \in R_j$, then $d(x, y) \ge d(x, F) - d(y, F) \ge \frac1{i+1} - \frac1{i+2} > 0$. So by induction $\sum_{i \le N} \mu^*(R_{2i}) = \mu^*(\bigcup_{i \le N} R_{2i}) \le \mu^*(E)$, and the same for odd indices. Thus $\sum_j \mu^*(R_j) \le 2 \mu^*(E) < \infty$ and
$$ \mu^*(E \cap F) + \mu^*(E \setminus F) \le \mu^*(E) + \sum_{j \ge k} \mu^*(R_j). $$
The tail tends to $0$. So $F$ is measurable. By @thm:omeas-caratheodory the measurable sets form a $\sigma$-algebra, and it contains the open sets, so it contains the Borel sets.
:::

::: solution exr:omeas-caratheodory-linear
1. Each $\Lambda_\delta$ is an outer measure, by the proof of @prop:omeas-outer-properties with $\operatorname{diam}$ in place of length. As $\delta$ decreases there are fewer covers, so $\Lambda_\delta$ increases and $\Lambda = \sup_\delta \Lambda_\delta$. Then $\Lambda_\delta(\bigcup_j E_j) \le \sum_j \Lambda_\delta(E_j) \le \sum_j \Lambda(E_j)$, so $\Lambda$ is countably subadditive. If $d(A, B) > \delta$, a set of diameter less than $\delta$ meets at most one of $A$ and $B$, so a cover of $A \cup B$ splits into a cover of $A$ and a cover of $B$, and $\Lambda_\delta(A \cup B) \ge \Lambda_\delta(A) + \Lambda_\delta(B)$. Let $\delta \to 0$.
2. For $\frac1n < \delta$, the segment is covered by $n$ segments of length $\frac1n$, so $\Lambda_\delta \le 1$. Conversely, let $p(x, y) = x$. A set $U$ has $p(U)$ inside a closed interval of length at most $\operatorname{diam} U$. So a cover of the segment gives a cover of $[0, 1]$ by intervals of total length at most $\sum_j \operatorname{diam} U_j$, and this sum is at least $1$ by @thm:omeas-interval.
3. The square contains the segments $[0, 1] \times \{ \frac in \}$ for $i = 0, \dots, n$, at distance $\frac1n$ from each other. By part 1 and part 2 its $\Lambda$ is at least $n + 1$, for every $n$.
:::
