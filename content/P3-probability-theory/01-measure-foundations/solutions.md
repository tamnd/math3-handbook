---
title: Solutions
---

## Check yourself

::: answer chk:pspace-three-models
1. The points with the digits $1, 0, 1$ first are the points of $[0.101_2, 0.110_2) = [5/8, 3/4)$. The length is $1/8$.
2. As cylinders: $C(0, 1) \cup C(1, 1)$. As intervals: $[1/4, 1/2) \cup [3/4, 1)$.
3. The first head comes at place $3m$ with probability $2^{-3m}$. The sum over $m \ge 1$ is $(1/8)/(1 - 1/8) = 1/7$.
:::

::: answer chk:pspace-recall
1. The intersection of $[a, b)$ and $[c, d)$ is $[\max(a, c), \min(b, d))$. It is empty when $\max(a, c) \ge \min(b, d)$, and the empty set is in the family as $[a, a)$.
2. The set $\{ X \ne Z \}$ lies in $\{ X \ne Y \} \cup \{ Y \ne Z \}$, a union of two null events. So it is in a null event, and $X = Z$ a.s.
3. Take $Q = (1/2, 0, 1/2, 0)$. Then $Q(\{1, 2\}) = 1/2$ and $Q(\{2, 3\}) = 1/2$, as for the uniform law. The set to add is $\{1, 2\} \cap \{2, 3\} = \{2\}$, where the uniform law gives $1/4$ and $Q$ gives $0$.
:::

::: answer chk:pspace-laws
1. For $c \ge 0$, $\{ X^2 \le c \} = \{ -\sqrt{c} \le X \le \sqrt{c} \}$, and for $c < 0$ the set is empty. Both are events, and the half-lines $(-\infty, c]$ generate the Borel sets, so $X^2$ is a random variable by @prop:pspace-measurable-generator. For $|X|$, use $\{ |X| \le c \} = \{ -c \le X \le c \}$ in the same way.
2. $T(U) \ge 3$ exactly when $U < 1/4$, so $\mathbb{P}(T(U) \ge 3) = 1/4$.
3. No. Let $X$ be uniform on $[0, 1)$ and $Y = 1 - X$. They have the same law, but $X = Y$ only when $X = 1/2$, an event of probability $0$.
:::

::: answer chk:pspace-generated
1. The cells are $\{ X = k \}$ for $k = 0, 1, 2, 3$. So $\sigma(X)$ has $4$ cells and $2^4 = 16$ events.
2. $\{ d_2 = 1 \} = [1/4, 1/2) \cup [3/4, 1)$, the union of the cells with $(d_1, d_2) = (0, 1)$ and $(1, 1)$.
3. $X$ is not a function of $X^2$: the values $X = 1/2$ and $X = -1/2$ give the same $X^2$, so the event $\{ X > 0 \}$ is not in $\sigma(X^2)$. $X^2$ is a function of $X$, with $g(x) = x^2$.
:::

::: answer chk:pspace-line
1. $\mathbb{P}(X < 1) = F(1-) = 0.2$ and $\mathbb{P}(X \le 1) = F(1) = 0.5$. Since $F$ is continuous at $2$, $\mathbb{P}(2 \le X \le 2.25) = F(2.25) - F(2) = 0.8 - 0.7 = 0.1$.
2. The digits $2, 0, 2, 0, \ldots$ add $1/2 + 1/8 + 1/32 + \cdots = (1/2)/(1 - 1/4) = 2/3$. So the Cantor function is $2/3$ at $3/4$.
3. Both are singular continuous. The law of $C/2$ has no atoms and lives on $K/2$, which has length $0$. The law of $1 - C$ lives on $1 - K = K$, and it is the Cantor law again, since $1 - C = \sum_j 2 (1 - b_j) 3^{-j}$.
:::

::: answer chk:pspace-quantile
1. The cumulative sums are $1/8, 1/2, 7/8, 1$. For $u = 0.5$ the first sum that reaches $u$ is $1/2$, so the value is $1$. For $u = 0.51$ it is $7/8$, so the value is $2$.
2. $F^{-1}(u) = \sqrt{u}$, so $\sqrt{U}$ has the distribution function $F$.
3. $W$ gets the even digits $d_2, d_4, \ldots$. For $U = 0.375 = 0.011_2$, $V = 0.d_1 d_3 = 0.01_2 = 1/4$ and $W = 0.d_2 = 0.1_2 = 1/2$.
:::

::: answer chk:pspace-plan
1. No. The weak law of P1 needs $\mathbb{E}[X_1^2] < \infty$, and here $\mathbb{E}[X_1^2] = \infty$.
2. Chapter 7, under Lindeberg's condition.
3. They are not equal: $X(\omega) = Y(\omega)$ only for $\omega = 1/2$. They are equal in law, since $\mathbb{P}(Y \le y) = \mathbb{P}(\omega \ge 1 - y) = y$ for $0 \le y \le 1$, and both are uniform.
:::

## Exercises

::: solution exr:pspace-two-tosses
In the product model, the event $\{ d_1 = a, d_2 = b \}$ is the cylinder $C(a, b)$, with probability $1/4$. In the model of binary digits, it is the interval $[a/2 + b/4, \, a/2 + b/4 + 1/4)$: the four intervals are $[0, 1/4)$, $[1/4, 1/2)$, $[1/2, 3/4)$ and $[3/4, 1)$, each of length $1/4$. In the simulation, the four frequencies tend to $1/4$ by the strong law. So in all three models the pair is uniform on $\{0, 1\}^2$. The sum $d_1 + d_2$ takes the values $0, 1, 2$ with the probabilities $1/4, 1/2, 1/4$.
:::

::: solution exr:pspace-sigma-heads
The cells are $\{TT\}$, $\{HT, TH\}$ and $\{HH\}$. The $8$ events are $\emptyset$, the three cells, the three unions of two cells, and $\Omega$. The event "the first toss is a head" is $\{HH, HT\}$. It splits the cell $\{HT, TH\}$, so it is not in $\sigma(X)$. The variable $\mathbf{1}\{X = 1\}$ is $g(X)$ with $g = \mathbf{1}_{\{1\}}$, so it is a function of $X$.
:::

::: solution exr:pspace-mixture-cdf
1. $F$ is nondecreasing and right-continuous, and it tends to $0$ and $1$, because each $F_i$ does and the weights add up to $1$. The measure $\mu = \sum_i p_i \mu_i$, with $\mu_i$ the law of $F_i$, has the distribution function $F$, so it is the law of $X$ by @thm:pspace-law-unique. For $g = \mathbf{1}_B$ the formula is the definition of $\mu$. It extends to simple $g$ by linearity, to $g \ge 0$ by monotone limits, and to bounded $g$ by $g = g^+ - g^-$.
2. $F(1.5) = 0.3 + 0.4 \cdot 0.75 = 0.6$ and $F(2.5) = 0.7 + 0.3 \, G(1/2) = 0.7 + 0.15 = 0.85$. The mean is $0.3 \cdot 1 + 0.4 \cdot 1 + 0.3 \cdot 2.5 = 1.45$. For the second moment, $\mathbb{E}[U^2] = 4/3$ for $U$ uniform on $[0, 2]$, and $\mathbb{E}[(2 + C)^2] = 4 + 4 \cdot \tfrac12 + \tfrac38 = 6.375$. So $\mathbb{E}[X^2] = 0.3 + 0.4 \cdot \tfrac43 + 0.3 \cdot 6.375 = 2.74583\ldots$, and $\operatorname{Var}(X) = 2.74583\ldots - 1.45^2 = 0.64333\ldots$.
:::

::: solution exr:pspace-function-measurable
1. $\{ g(X) \in B \} = \{ X \in g^{-1}(B) \}$, and $g^{-1}(B)$ is Borel, so the event is in $\sigma(X)$.
2. Let $R$ be the range of $g$ and $h \colon R \to \mathbb{R}$ the inverse, Borel on $R$. Then $X = h(g(X))$. For a Borel $B$, $h^{-1}(B) = R \cap B'$ for a Borel $B'$, and $\{ X \in B \} = \{ g(X) \in B' \}$, since $g(X)$ always lies in $R$. So $\sigma(X) \subseteq \sigma(g(X))$.
3. Take $g(x) = x^2$ and $X$ uniform on $[0, 1]$. Then $X = \sqrt{X^2}$, so $\sigma(X) = \sigma(X^2)$, although $g$ is not one to one on $\mathbb{R}$.
:::

::: solution exr:pspace-intervals
The intervals $(a, b]$ with the empty set form a π-system, since $(a, b] \cap (c, d] = (\max(a, c), \min(b, d)]$ or $\emptyset$. They generate the Borel sets, since each open set is a countable union of them. So $\mu = \nu$ by @thm:pspace-law-unique. The same holds with rational $a$ and $b$: these intervals are also closed under intersection, and they also give each open set as a countable union.

The intervals $(a, a + 1]$ are also enough. Let $H = F_\mu - F_\nu$. The hypothesis says $H(a + 1) = H(a)$ for all $a$, so $H$ has period $1$. Since $H(x) \to 0$ as $x \to -\infty$, we get $H(x) = H(x - n) \to 0$ as $n \to \infty$, so $H = 0$. The two distribution functions agree, and $\mu = \nu$.
:::

::: solution exr:pspace-exp-quantile
1. $F(x) = u$ gives $F^{-1}(u) = -\lambda^{-1} \log(1 - u)$. The variable $1 - U$ is uniform on $(0, 1)$ too, so $-\lambda^{-1} \log U$ has the same law as $F^{-1}(U)$, which is $F$.
2. Let $E$ be exponential and $N = \lceil E \rceil$. For $k = 0, 1, 2, \ldots$, $\mathbb{P}(N > k) = \mathbb{P}(E > k) = e^{-\lambda k}$. So $\mathbb{P}(N = k) = e^{-\lambda (k - 1)} (1 - e^{-\lambda})$ for $k \ge 1$, the geometric law with the parameter $p = 1 - e^{-\lambda}$.
3. With $U$ in $[0, 1)$, $1 - U$ lies in $(0, 1]$, and $-\log(1 - U)$ is finite, $0$ at $U = 0$. The formula $-\log U$ gives $+\infty$ at $U = 0$. So $-\log(1 - U)$ is the safe one.
:::

::: solution exr:pspace-cantor-no-density
1. At stage $k$ the Cantor set lies in $2^k$ intervals of length $3^{-k}$, with total length $(2/3)^k$, which is less than $\varepsilon$ for large $k$. Their union $I_k$ has $\mathbb{P}(C \in I_k) = 1$. Their intersection over $k$ contains $K$ and has length $0$, but probability $1$. An absolutely continuous law gives probability $0$ to a set of length $0$, so the Cantor law is not absolutely continuous.
2. In base $3$, $3^{-k}$ has the digits $0, \ldots, 0, 1$, with $k - 1$ zeros. @alg:pspace-cantor halves the weight $k - 1$ times and stops at the digit $1$ with the output $2^{-k}$. So $(G(3^{-k}) - G(0))/3^{-k} = (3/2)^k \to \infty$, and no $L$ works. A density $f \le L$ would give $G(y) - G(x) = \int_x^y f \, d\lambda \le L (y - x)$.
3. $\mathbb{P}(C = x) = G(x) - G(x-)$, by the continuity of probability (P1, @thm:continuity-of-probability), and this is $0$ since $G$ is continuous.
:::

::: solution exr:pspace-limits-measurable
1. $\{ \sup_n X_n \le c \} = \bigcap_n \{ X_n \le c \}$ is an event for each $c$, and the sets $[-\infty, c]$ generate the Borel sets of $[-\infty, \infty]$. So $\sup_n X_n$ is a random variable by @prop:pspace-measurable-generator, and so is $\inf_n X_n$, as $-\sup_n (-X_n)$. Then $\limsup_n X_n = \inf_m \sup_{n \ge m} X_n$.
2. $\{ T = n \} = \{ X_1 \le 0, \ldots, X_{n-1} \le 0, X_n > 0 \}$ and $\{ T = \infty \} = \bigcap_n \{ X_n \le 0 \}$ are events. On a countable set with all subsets as events, this is enough.
3. $\{ X_T \in B \} = \bigcup_n \big( \{ T = n \} \cap \{ X_n \in B \} \big) \cup \big( \{ T = \infty \} \cap \{ 0 \in B \} \big)$, a countable union of events. The last set is $\{ T = \infty \}$ or $\emptyset$.
:::

::: solution exr:pspace-cantor-self-similar
1. As in the proof of @prop:pspace-cantor-law, $C = (2 b_1 + C')/3$, with $C'$ independent of $b_1$ and with the law of $C$. So $\mathbb{P}(C \in B) = \tfrac12 \mathbb{P}(C'/3 \in B) + \tfrac12 \mathbb{P}((2 + C')/3 \in B)$, by the law of total probability.
2. Let $m = \mathbb{E}[C]$ and $s = \mathbb{E}[C^2]$. Part 1 gives $m = \tfrac12 \cdot \tfrac{m}{3} + \tfrac12 \cdot \tfrac{2 + m}{3} = \tfrac{m + 1}{3}$, so $m = 1/2$. It also gives $s = \tfrac{s}{18} + \tfrac{4 + 4m + s}{18} = \tfrac{s}{9} + \tfrac13$, so $s = 3/8$, and $\operatorname{Var}(C) = 3/8 - 1/4 = 1/8$.
3. Let $t = \mathbb{E}[C^3]$. Then $t = \tfrac{t}{54} + \tfrac{8 + 12 m + 6 s + t}{54} = \tfrac{t}{27} + \tfrac{65}{216}$, so $t = 5/16$. The symmetry $1 - C \stackrel{d}{=} C$ checks this: $\mathbb{E}[(1 - C)^3] = 1 - 3m + 3s - t = 5/8 - t$ must equal $t$.
:::

::: solution exr:pspace-completion
Let $N$ be a null event with $X = Y$ outside $N$. Then $\{ Y \in B \} = (\{ X \in B \} \setminus N) \cup (\{ Y \in B \} \cap N)$. The first set is an event. The second is a subset of the null event $N$, so it is an event because the space is complete. In the example, $\{2, 3\}$ is a null event. The map $Y = \mathbf{1}_{\{2\}}$ equals $X = 0$ outside it, but $\{ Y = 1 \} = \{2\}$ is not in $\mathcal{F}$.
:::

::: solution exr:pspace-doob-dynkin-vector
Each coordinate $Y_i$ is a $\sigma(X)$-measurable random variable, so $Y_i = g_i(X)$ with $g_i \colon E \to \mathbb{R}$ measurable, by @thm:pspace-doob-dynkin. Put $g = (g_1, \ldots, g_n)$. For a box, $g^{-1}(B_1 \times \cdots \times B_n) = \bigcap_i g_i^{-1}(B_i)$ is in $\mathcal{E}$. The boxes generate the Borel sets of $\mathbb{R}^n$, so $g$ is measurable by @prop:pspace-measurable-generator, and $Y = g(X)$.

If $\sigma(Y) = \sigma(X)$, the lemma gives $Y = g(X)$ and $X = h(Y)$ with Borel $g$ and $h$. The map $g$ is one to one on the range of $X$: if $g(X(\omega)) = g(X(\omega'))$, then $Y(\omega) = Y(\omega')$, and $h$ gives $X(\omega) = X(\omega')$. Off the range it need not be one to one. For $X$ uniform on $[0, 1]$ and $Y = X$, the function $g(x) = |x|$ works.
:::

::: solution exr:pspace-decomposition-unique
1. The parts $\mu_{ac}$ and $\mu_{sc}$ have no atoms, since $\lambda(\{x\}) = 0$. So $\mu_d(\{x\}) = \mu(\{x\}) = \mu_d'(\{x\})$ for each $x$. A discrete measure is the sum of its atoms: $\mu_d(B) = \sum_{x \in A \cap B} \mu_d(\{x\})$ for the countable set $A$ of its atoms. So $\mu_d = \mu_d'$. Since all the measures are finite, we can subtract: $\nu = \mu_{ac} + \mu_{sc} = \mu_{ac}' + \mu_{sc}'$.
2. Let $M = N \cup N'$, a null set. For a Borel $B$, the parts $\mu_{ac}$ and $\mu_{ac}'$ vanish on $B \cap M$, and $\mu_{sc}$ and $\mu_{sc}'$ vanish on $B \setminus M$. So $\mu_{sc}(B) = \mu_{sc}(B \cap M) = \nu(B \cap M) = \mu_{sc}'(B)$, and $\mu_{ac}(B) = \nu(B \setminus M) = \mu_{ac}'(B)$.
:::

::: solution exr:pspace-cylinder-sigma
1. If $n \le m$, the cylinders $C(a_1, \ldots, a_n)$ and $C(b_1, \ldots, b_m)$ meet in $C(b_1, \ldots, b_m)$ when $a_i = b_i$ for $i \le n$, and in $\emptyset$ otherwise.
2. The cylinders with $\emptyset$ form a π-system that generates $\mathcal{C}$, so $\mathbb{P} = \mathbb{Q}$ by @thm:pspace-law-unique.
3. Let $\mathcal{D}$ be the family of the $A$ with $D^{-1}(A)$ Borel. It is a σ-algebra, and it contains the cylinders, whose preimages are dyadic intervals. So $\mathcal{C} \subseteq \mathcal{D}$. For the converse, each single point of $\Omega$ is the intersection of the cylinders that contain it, so it is in $\mathcal{C}$. So each subset of the countable set $\Omega \setminus \Omega'$ is in $\mathcal{C}$, and so is $\Omega'$. Let $\mathcal{G}$ be the family of the Borel $B \subseteq [0, 1)$ with $D(B) \in \mathcal{C}$. Since $D$ is a bijection onto $\Omega'$, $D(B^c) = \Omega' \setminus D(B)$ and $D(\bigcup B_n) = \bigcup D(B_n)$. So $\mathcal{G}$ is a σ-algebra. It contains the dyadic intervals, whose images are cylinders intersected with $\Omega'$. So $\mathcal{G}$ has all the Borel sets. Finally, for $A \in \mathcal{D}$, $A = D(D^{-1}(A)) \cup (A \setminus \Omega')$ is in $\mathcal{C}$.
:::

::: solution exr:pspace-flip-vitali
Call $\omega$ and $\omega'$ equivalent when they differ in finitely many places, that is, $\omega' = \phi_J(\omega)$ for a finite $J$. There are countably many finite sets $J$, so each class is countable. Choose one point from each class, and let $V$ be the set of these points. Then the sets $\phi_J(V)$, for the finite sets $J$, cover $\Omega$. They are disjoint: if $\phi_J(v) = \phi_{J'}(v')$, then $v$ and $v'$ are equivalent, so $v = v'$ and $J = J'$. If $\mathbb{P}$ were invariant, countable additivity would give $1 = \sum_J \mathbb{P}(\phi_J(V)) = \sum_J \mathbb{P}(V)$, which is $0$ or $\infty$. The product probability on $\mathcal{C}$ is invariant, so $V$ is not in $\mathcal{C}$.
:::

::: solution exr:pspace-kolmogorov-grundbegriffe
Kolmogorov's axiom of continuity says: if $A_1 \supseteq A_2 \supseteq \cdots$ are events with an empty intersection, then $\mathbb{P}(A_n) \to 0$. Assume finite additivity. If $\mathbb{P}$ is countably additive, write $A_1$ as the disjoint union of the sets $A_n \setminus A_{n+1}$. Then $\mathbb{P}(A_n)$ is the tail of a convergent series, so it tends to $0$. Conversely, let $A_k$ be disjoint, with the union $A$ in the field. The sets $B_n = A \setminus (A_1 \cup \cdots \cup A_n)$ decrease to $\emptyset$. So $\mathbb{P}(A) - \sum_{k \le n} \mathbb{P}(A_k) = \mathbb{P}(B_n) \to 0$.

For an infinite sequence of trials, the field of the events that depend on finitely many trials does not contain "the frequency of heads tends to $1/2$", which takes countably many operations. Kolmogorov's extension theorem extends a countably additive probability from a field to the σ-algebra that it generates, his "Borel field". Only on this σ-algebra are limits of random variables again random variables.
:::

::: solution exr:pspace-borel-block
Let $Y_j = d_j - \tfrac12$, which is $\pm \tfrac12$, and $S_n = Y_1 + \cdots + Y_n$. Independence and $\mathbb{E}[Y_j] = 0$ give $\mathbb{E}[S_n^4] = n \, \mathbb{E}[Y_1^4] + 3 n (n - 1) \, \mathbb{E}[Y_1^2]^2 \le 3 n^2 / 16$. By Markov's inequality, $\mathbb{P}(|S_n / n| > \varepsilon) \le 3 / (16 n^2 \varepsilon^4)$, a convergent series. By the first lemma of Borel and Cantelli, $|S_n / n| > \varepsilon$ only finitely often, a.s. Take $\varepsilon = 1/m$ for all $m$: $S_n / n \to 0$ a.s., so the frequency of the digit $1$ tends to $1/2$.

For the block $11$, let $I_j = d_j d_{j+1}$, with mean $1/4$. The variables $I_2, I_4, I_6, \ldots$ use the disjoint pairs of digits $(2, 3), (4, 5), \ldots$, so they are independent and bounded. The same holds for $I_1, I_3, \ldots$. The argument above works for any i.i.d. bounded variables, so the averages over the even and over the odd places both tend to $1/4$ a.s. The average over all $j \le n$ is a weighted mean of the two, with weights near $1/2$, so it tends to $1/4$ outside the union of two null events.
:::

::: solution exr:pspace-cantor-compute
The test `TestCantorCoarse` of `examples/P3/laws` draws $n = 100000$ values with seed $7$:

| $k$ | mean | variance | $D_n$ | $2^{-k}$ |
| --- | --- | --- | --- | --- |
| $3$ | $0.4820$ | $0.1251$ | $0.1258$ | $0.1250$ |
| $5$ | $0.4984$ | $0.1248$ | $0.0322$ | $0.0312$ |
| $8$ | $0.5009$ | $0.1245$ | $0.0053$ | $0.0039$ |
| $30$ | $0.4970$ | $0.1250$ | $0.0056$ | $0.0000$ |

With $k$ tosses the sampler puts the mass $2^{-k}$ at the left end $a$ of each of the $2^k$ intervals of stage $k$. Its distribution function at $a$ is $G(a) + 2^{-k}$, so it differs from $G$ by $2^{-k}$ at these points. As $n$ grows, $D_n$ tends to this gap, not to $0$. The exact mean is $(1 - 3^{-k})/2$, which is $0.4815$ for $k = 3$. The random part of $D_n$ is about $1/\sqrt{n} \approx 0.0032$. So $k$ must make $2^{-k}$ much smaller than $1/\sqrt{n}$, that is $k > \tfrac12 \log_2 n$ by a few units. For $n = 10^5$ this is $k \ge 12$ or so. At $k = 8$ the two errors are of the same size, and at $k = 30$ only the random part is left.
:::

::: solution exr:pspace-lean
The first direction is the Doob-Dynkin lemma of Mathlib, `Measurable.exists_eq_measurable_comp`, which needs the target to be a standard Borel space, as $\mathbb{R}$ is. The second direction composes a measurable $g$ with $X$, which is measurable for $\sigma(X)$ by `comap_measurable`.

```lean
open MeasureTheory

example {Ω : Type*} (X Y : Ω → ℝ)
    (hY : Measurable[MeasurableSpace.comap X inferInstance] Y) :
    ∃ g : ℝ → ℝ, Measurable g ∧ Y = g ∘ X := by
  exact hY.exists_eq_measurable_comp

example {Ω : Type*} (X : Ω → ℝ) {g : ℝ → ℝ} (hg : Measurable g) :
    Measurable[MeasurableSpace.comap X inferInstance] (g ∘ X) := by
  exact hg.comp (comap_measurable X)
```

Mathlib proves the first direction through `StronglyMeasurable.exists_eq_measurable_comp`, by an induction close to the three steps of the proof of @thm:pspace-doob-dynkin: constants, functions pieced together on a set, and limits.
:::

::: hint exr:pspace-intervals
For the intervals $(a, a + 1]$, look at the difference of the two distribution functions. What does the hypothesis say about it?
:::

::: hint exr:pspace-cantor-self-similar
Condition on the first toss $b_1$. The rest of the tosses build a copy of $C$.
:::

::: hint exr:pspace-decomposition-unique
First compare the atoms of the two sides. Then compare the two sides on the null set $N \cup N'$ and on its complement.
:::
