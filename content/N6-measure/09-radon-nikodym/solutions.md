---
title: Solutions
---

## Check yourself

::: answer chk:radn-signed
1. The set $P = \mathbb{R} \setminus \{1\}$ is positive, since a subset gets $1$ or $0$. The set $N = \{1\}$ is negative.
2. $\nu([2, 3]) = F(3) - F(2) = \frac32 - 1 = \frac12$. It is not a positive set: $f < 0$ on $(2 + x_0, 3]$, so this subset has a negative value.
3. For disjoint $A_1, \dots, A_n$, put $A_k = \emptyset$ for $k > n$. Countable additivity and $\nu(\emptyset) = 0$ give $\nu(A_1 \cup \dots \cup A_n) = \sum_{k \le n} \nu(A_k)$.
:::

::: answer chk:radn-hahn
1. $P = \mathbb{R} \setminus \{1\}$ and $N = \{1\}$. The largest value is $\nu(P) = 1 + \frac12 = \frac32$.
2. The positive set $P = [0, x_0] \cup [2 - x_0, 2 + x_0]$, with $\nu(P) = 3 \sin \pi x_0 + \frac32 x_0 \approx 3.788$.
3. In continuity from above, for $\nu(B_n)$, and in continuity from below, for $\nu(P)$. Both rest on countable additivity. The bound $s < \infty$ of @exr:radn-hahn-proof uses it too.
:::

::: answer chk:radn-jordan
1. With $P = \mathbb{R} \setminus \{1\}$, $\nu^+ = \delta_0$, $\nu^- = 2\delta_1$ and $|\nu| = \delta_0 + 2\delta_1$.
2. Yes. If $|\nu|(X) = 0$, then $\nu^+ = \nu^- = 0$. For $c < 0$ the sets $P$ and $N$ change roles, so $|c\nu| = |c| \, |\nu|$. Since $\nu_1 + \nu_2 = (\nu_1^+ + \nu_2^+) - (\nu_1^- + \nu_2^-)$, the last part of @thm:radn-jordan gives $|\nu_1 + \nu_2| \le |\nu_1| + |\nu_2|$.
3. By @prop:radn-density-parts, $|\nu|([0, 1]) = \int_0^1 |2x - 1| \, dx = \frac12$.
:::

::: answer chk:radn-absolute
1. No: $\delta_0([1, 2]) = 0$ but $m([1, 2]) = 1$. No again: $m(\{0\}) = 0$ but the counting measure gives $\{0\}$ the value $1$.
2. If $m(A) = 0$, then $\int_A f \, dm = 0$ by @prop:lint-zero-ae, so $\nu \ll m$. Since $f \ge 0$, $\nu$ is a measure. With $E = C$, $\nu(C) = 0$ since $m(C) = 0$, and $\mu_c(\mathbb{R} \setminus C) = 0$. So $\nu \perp \mu_c$.
3. The Cantor set $C$ carries $\mu_c$, and $m(C) = 0$. Its complement carries $m$, and $\mu_c(\mathbb{R} \setminus C) = 0$.
:::

::: answer chk:radn-theorem
1. $\frac{d\nu}{dm} = e^{-x}$. Since $e^{-x} > 0$, $m \ll \nu$, and $\frac{dm}{d\nu} = e^x$ by the chain rule with $1 = \frac{dm}{d\nu} \frac{d\nu}{dm}$.
2. If $f = f'$ outside a $\rho$-null set, that set is also $\nu$-null, since $\nu \le \rho$. So $\int f \, d\nu = \int f' \, d\nu$.
3. Let $g = \frac{d\nu}{d\mu} \ge 0$ and $A = \{g > 1\}$. Then $\int_A g \, d\mu = \nu(A) \le \mu(A)$, so $\int_A (g - 1) \, d\mu \le 0$ with $g - 1 > 0$ on $A$. By @prop:lint-zero-ae, $\mu(A) = 0$.
:::

::: answer chk:radn-lebesgue-decomposition
1. A $\mu$-null set does not contain $0$, so $\delta_0 \ll \mu$. Also $\mu(\{1\}) = 0$ and $\delta_1$ lives on $\{1\}$, so $\delta_1 \perp \mu$. Hence $\nu_a = \delta_0$ and $\nu_s = \delta_1$.
2. $\nu_{ac}([0, \frac12]) = 0.4 \cdot \frac14 = 0.1$, $\nu_{sc}([0, \frac12]) = 0.35 \, c(\frac12) = 0.175$ and $\nu_d([0, \frac12]) = 0.15$.
3. Because $\nu(A) \le \mu(A) + \nu(A) = \rho(A)$ for every $A$.
:::

::: answer chk:radn-conditional
1. It is $2 \int_0^{1/2} x^2 \, dx = \frac{1}{12}$ on $[0, \frac12)$ and $2 \int_{1/2}^1 x^2 \, dx = \frac{7}{12}$ on $[\frac12, 1]$.
2. $\mathbb{E}[f \mid \mathcal{A}] = f$, by @prop:radn-tower. For $\mathcal{G} = \{\emptyset, X\}$ it is the constant $\int f \, d\mu$.
3. Take $G = X$ in @eq:radn-conditional.
:::

::: answer chk:radn-link-p1
1. $\nu(\{1\}) = \mathbb{E}[3 \cdot \mathbf{1}_{\{X = 1\}}] = \frac32$. Since $\mu_X(\{1\}) = \frac12$, $g(1) = 3$, and in the same way $g(0) = 1$. So $g(x) = 2x + 1$ and $Z = Y$.
2. $F_X(t) = \mathbb{P}(U \ge e^{-t}) = 1 - e^{-t}$ for $t \ge 0$, so $\frac{d\mu_X}{dm} = e^{-t}$ on $[0, \infty)$ and $0$ elsewhere.
3. No. $\mu_X(\{0\}) = \frac12$ while $m(\{0\}) = 0$, so $\mu_X$ is not absolutely continuous with respect to $m$.
:::

## Exercises

::: solution exr:radn-hahn-line
$P = [1, 3]$ and $N = [0, 1)$. By @prop:radn-density-parts, $\nu^+([0, 3]) = \int_1^3 (x - 1) \, dx = 2$, $\nu^-([0, 3]) = \int_0^1 (1 - x) \, dx = \frac12$ and $|\nu|([0, 3]) = \frac52$. As a check, $\nu([0, 3]) = 2 - \frac12 = \frac32$.
:::

::: solution exr:radn-dirac-lebesgue
No: $m(\{0\}) = 0 < \delta_0(\{0\})$. No: $\delta_0((1, 2)) = 0 < m((1, 2))$. Yes: with $E = \{0\}$, $m(E) = 0$ and $\delta_0(\mathbb{R} \setminus E) = 0$.
:::

::: solution exr:radn-twice
$2\mu(A) = \int_A 2 \, d\mu$, so $\frac{d(2\mu)}{d\mu} = 2$, and by the uniqueness in @thm:radn-radon-nikodym every other version is $2$ almost everywhere. In the same way $\mu(A) = \int_A \frac12 \, d(2\mu)$, so $\frac{d\mu}{d(2\mu)} = \frac12$.
:::

::: solution exr:radn-variation-sup
For a partition $A_1, \dots, A_k$ of $A$, $\sum_i |\nu(A_i)| \le \sum_i |\nu|(A_i) = |\nu|(A)$. The partition $A \cap P$, $A \cap N$ gives $\nu^+(A) + \nu^-(A) = |\nu|(A)$, so the bound is reached. For $\nu = f \cdot \mu$, @prop:radn-density-parts gives $|\nu|(A) = \int_A |f| \, d\mu$.
:::

::: solution exr:radn-chain-three
All three measures are σ-finite, and $\frac{d\nu}{d\mu} = e^{-x}$, $\frac{d\lambda}{d\mu} = x e^{-x}$. Since $e^{-x} > 0$, the $\nu$-null sets are the $m$-null sets, so $\lambda \ll \nu$. By @prop:radn-chain-rule, $x e^{-x} = \frac{d\lambda}{d\nu} e^{-x}$ almost everywhere, so $\frac{d\lambda}{d\nu} = x$.

Also $\mu \ll \nu$. The chain rule for $\mu \ll \nu \ll \mu$ gives $1 = \frac{d\mu}{d\mu} = \frac{d\mu}{d\nu} \frac{d\nu}{d\mu}$ almost everywhere, so $\frac{d\mu}{d\nu} = e^x = 1 / \frac{d\nu}{d\mu}$.
:::

::: solution exr:radn-dirac-plus-lebesgue
Let $\nu = \delta_0 + m$. Then $m \ll m$ and $\delta_0 \perp m$, since $m(\{0\}) = 0$ and $\delta_0(\mathbb{R} \setminus \{0\}) = 0$. By the uniqueness in @thm:radn-lebesgue-decomposition, $\nu_a = m$, with the density $1$, and $\nu_s = \delta_0$.

If $\delta_0(A) + m(A) = 0$, then $m(A) = 0$, so $m \ll \delta_0 + m$. Let $g = \mathbf{1}_{\mathbb{R} \setminus \{0\}}$. Then $\int_A g \, d(\delta_0 + m) = \delta_0(A \setminus \{0\}) + m(A \setminus \{0\}) = 0 + m(A)$. So $\frac{dm}{d(\delta_0 + m)} = g$. It is $0$ at the atom of $\delta_0$.
:::

::: solution exr:radn-partition
A $\mathcal{G}$-measurable function is constant on $\{1, 2, 3\}$ and on $\{4, 5, 6\}$. The averages give $\mathbb{E}[f \mid \mathcal{G}] = \frac{1 + 4 + 9}{3} = \frac{14}{3}$ on $\{1, 2, 3\}$ and $\frac{16 + 25 + 36}{3} = \frac{77}{3}$ on $\{4, 5, 6\}$. With $\mathcal{H} = \{\emptyset, \Omega\}$, $\mathbb{E}[\, \cdot \mid \mathcal{H}]$ is the mean. Both sides of @prop:radn-tower are $\frac12 \big( \frac{14}{3} + \frac{77}{3} \big) = \frac{91}{6} = \frac{1 + 4 + 9 + 16 + 25 + 36}{6}$.
:::

::: solution exr:radn-hahn-proof
Call $E \in \mathcal{A}$ big if $\sup \{\nu(F) : F \subseteq E\} = \infty$. Suppose $X$ is big. For a big $E$, choose $F \subseteq E$ with $\nu(F) \ge |\nu(E)| + 1$. Then $|\nu(F)| \ge 1$ and $\nu(E \setminus F) = \nu(E) - \nu(F) \le -1$. Every $G \subseteq E$ has $\nu(G) = \nu(G \cap F) + \nu(G \setminus F)$, so one of $F$ and $E \setminus F$ is big.

Start with $E_0 = X$. Given a big $E_{k-1}$, split it as above, let $E_k$ be a big piece and $D_k$ the other piece. The sets $D_1, D_2, \dots$ are disjoint, since $D_j$ and $E_j$ are disjoint and $D_k \subseteq E_{k-1} \subseteq E_j$ for $k > j$. Each has $|\nu(D_k)| \ge 1$, so the series $\sum_k \nu(D_k)$ does not converge. This contradicts @def:radn-signed. So $\sup \nu < \infty$, and with $-\nu$ in place of $\nu$, $\inf \nu > -\infty$.
:::

::: solution exr:radn-jordan-proof
Let $\lambda_1(E) = 0$ and $\lambda_2(X \setminus E) = 0$, and put $P' = X \setminus E$ and $N' = E$. For $A \subseteq P'$, $\nu(A) = \lambda_1(A) \ge 0$, and for $A \subseteq N'$, $\nu(A) = -\lambda_2(A) \le 0$. So $(P', N')$ is a Hahn decomposition, and $\lambda_1(A) = \lambda_1(A \cap P') = \nu(A \cap P')$.

By @thm:radn-hahn, the sets $P \setminus P'$ and $P' \setminus P$ are null for $\nu$. So $\nu(A \cap P') - \nu(A \cap P) = \nu(A \cap (P' \setminus P)) - \nu(A \cap (P \setminus P')) = 0$, and $\lambda_1 = \nu^+$. Then $\lambda_2 = \lambda_1 - \nu = \nu^-$.
:::

::: solution exr:radn-rn-proof
Uniqueness: let $g, g' \ge 0$ both satisfy @eq:radn-rn, and let $X_k$ be sets of finite $\nu$-measure with union $X$. For $A = X_k \cap \{g > g'\}$, $\int_A g \, d\mu = \nu(A) = \int_A g' \, d\mu \le \nu(X_k) < \infty$. So $\int_A (g - g') \, d\mu = 0$ with $g - g' > 0$ on $A$, and $\mu(A) = 0$ by @prop:lint-zero-ae. The union over $k$ gives $\mu\{g > g'\} = 0$, and in the same way $\mu\{g' > g\} = 0$.

The signed case: $\nu \ll \mu$ gives $\nu^\pm \ll \mu$ (@sec:radn-absolute). These are finite measures, so they have derivatives $g_\pm \ge 0$ with $\int g_\pm \, d\mu = \nu^\pm(X) < \infty$. Then $g = g_+ - g_-$ is integrable and $\int_A g \, d\mu = \nu^+(A) - \nu^-(A) = \nu(A)$. If $g'$ is another, then for $A = \{g > g'\}$, $\int_A (g - g') \, d\mu = \nu(A) - \nu(A) = 0$, so $\mu(A) = 0$ as before.
:::

::: solution exr:radn-epsilon-delta-proof
Suppose that the claim fails for some $\varepsilon > 0$. Then for each $n$ there is an $A_n$ with $\mu(A_n) < 2^{-n}$ and $|\nu|(A_n) \ge \varepsilon$. Let $U_n = \bigcup_{k \ge n} A_k$ and $B = \bigcap_n U_n = \limsup_n A_n$. Since $\sum_n \mu(A_n) < \infty$, @prop:mct-borel-cantelli gives $\mu(B) = 0$, so $|\nu|(B) = 0$, because $|\nu| \ll \mu$. But $U_n$ decrease to $B$, $|\nu|(U_n) \ge |\nu|(A_n) \ge \varepsilon$ and $|\nu|$ is finite. So continuity from above gives $|\nu|(B) \ge \varepsilon$, a contradiction.

The measure $\nu(A) = \int_A \frac{dx}{x}$ is absolutely continuous with respect to $m$ by @prop:mct-density-measure. But $\nu((0, \delta)) = \infty$ while $m((0, \delta)) = \delta$, for every $\delta$. The proof breaks at continuity from above, which needs $|\nu|(U_1) < \infty$.
:::

::: solution exr:radn-radon1913
If $\nu = g \cdot m$ with $0 \le g \le K$, then $\nu(I) = \int_I g \, dm \le K m(I)$.

Conversely, an open set of $\mathbb{R}$ is a disjoint countable union of open intervals. So for each relatively open $U \subseteq [0, 1]$, adding over these intervals gives $\nu(U) \le K m(U)$. For a Borel set $A$ and $\varepsilon > 0$, @thm:omeas-regularity gives an open $U \supseteq A$ with $m(U \cap [0, 1]) < m(A) + \varepsilon$. Then $\nu(A) \le \nu(U \cap [0, 1]) \le K m(A) + K \varepsilon$. So $\nu(A) \le K m(A)$ for all Borel $A$, and $\nu \ll m$.

Let $g = \frac{d\nu}{dm}$, and $A = \{g > K\}$. Then $\int_A g \, dm = \nu(A) \le K m(A)$, so $\int_A (g - K) \, dm \le 0$ with $g - K > 0$ on $A$. Hence $m(A) = 0$, and we may take $0 \le g \le K$.
:::

::: solution exr:radn-nikodym1930
Let $\mathcal{C}$ be the class of the sets $C \in \mathcal{A}$ that are countable unions of sets of finite $\nu$-measure. It is closed under countable unions. Let $s = \sup \{\mu(C) : C \in \mathcal{C}\} \le \mu(X)$. Take $C_j \in \mathcal{C}$ with $\mu(C_j) \to s$. Then $C_0 = \bigcup_j C_j \in \mathcal{C}$ and $\mu(C_0) = s$.

If $A \subseteq X \setminus C_0$ has $\nu(A) < \infty$, then $C_0 \cup A \in \mathcal{C}$, so $s + \mu(A) \le s$ and $\mu(A) = 0$. So each measurable $A \subseteq X \setminus C_0$ has $\nu(A) = \infty$ or $\mu(A) = 0$, and in the second case $\nu(A) = 0$.

On $C_0$ the restrictions of $\mu$ and $\nu$ are σ-finite, so @thm:radn-radon-nikodym gives a density $g_0$ there. Put $g = g_0$ on $C_0$ and $g = \infty$ on $X \setminus C_0$. For $A \subseteq X \setminus C_0$, $\int_A \infty \, d\mu$ is $\infty$ if $\mu(A) > 0$ and $0$ if $\mu(A) = 0$, which is $\nu(A)$ in both cases. Adding the parts in $C_0$ and outside it gives $\nu = g \cdot \mu$. For instance, the measure that is $\infty$ on every set of positive length and $0$ on the null sets of $m$ is $\infty \cdot m$.
:::

::: solution exr:radn-compute
For $F(x) = x^2$ the ratio on $(s, s + w]$ is $\frac{(s + w)^2 - s^2}{w} = 2s + w$. At $0.3$ the ratios were $0.5625$, $0.5977$, $0.599991$ and $0.59999996$ for $n = 4$, $8$, $16$ and $24$. They tend to $2 \cdot 0.3 = 0.6$. The point $0.5$ is the right end of its interval, so the ratio is $1 - 2^{-n}$: $0.9375$, $0.99609$, $0.999985$ and $0.99999994$. They tend to $1$, the density at $0.5$.

For the Cantor measure at $0.5$, every ratio was $0$: the intervals of level $n \ge 3$ that hold $0.5$ lie in $(\frac13, \frac23)$, where $c$ is flat. At $\frac14$, which lies in $C$, the ratios were $1.333$, $5.333$, $21.33$ and $341.3$. Up to a bounded factor they grow like $2^{n (1 - \log 2 / \log 3)}$, because $c(\frac14) - c(\frac14 - h)$ falls by a factor of $4$ when $h$ falls by a factor of $9$. So the derivative is $\infty$ there, as $\mu_c \perp m$ suggests.
:::

::: solution exr:radn-lean
The measure with density $f$ is `μ.withDensity f`, with `(μ.withDensity f) s = ∫⁻ a in s, f a ∂μ`. The constant density $2$ uses `MeasureTheory.withDensity_const`.

```lean
import Mathlib.MeasureTheory.Measure.WithDensity

open MeasureTheory
open scoped ENNReal

theorem withDensity_one_eq {α : Type*} [MeasurableSpace α] (μ : Measure α) :
    μ.withDensity 1 = μ :=
  withDensity_one

theorem withDensity_two_eq {α : Type*} [MeasurableSpace α] (μ : Measure α) :
    μ.withDensity (fun _ ↦ (2 : ℝ≥0∞)) = (2 : ℝ≥0∞) • μ :=
  withDensity_const 2
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
