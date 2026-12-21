---
title: Solutions
---

## Check yourself

::: answer chk:corr-opening
1. Yes. A larger set holds at least the same points of $1, 2, 3$. The sets that miss $4$ form a down-set, since a subset of a set that misses $4$ also misses $4$.
2. Let $n = 2$, $\mathcal{U} = \{S : 1 \in S\}$ and $\mathcal{D} = \{S : 2 \notin S\}$. Then $\mathcal{U} \cap \mathcal{D} = \{\{1\}\}$. It is not an up-set, since it misses $[2]$, and not a down-set, since it misses $\emptyset$.
3. $A$ is increasing and $B$ is decreasing. $\mathbb{P}_p(A) = 1 - (1 - p)^3$, $\mathbb{P}_p(B) = 1 - p$ and $\mathbb{P}_p(A \cap B) = (1 - p)\big(1 - (1 - p)^2\big)$. The gap is $(1 - p)\big((1 - p)^3 - (1 - p)^2\big) = -p (1 - p)^3 \le 0$, so they are negatively correlated, strictly for $0 < p < 1$.
:::

::: answer chk:corr-harris
1. In the two equations $\mu_p(S) = (1 - q) \, \mu_{p'}(S)$ and $\mu_p(S \cup \{n\}) = q \, \mu_{p'}(S)$. Both halves of the cube carry the same measure $\mu_{p'}$. So the induction hypothesis applies to each half, and $a_0 \le a_1$ and $b_0 \le b_1$ compare means under one measure.
2. $|\mathcal{A}| = |\mathcal{B}| = 2$ and $\mathcal{A} \cap \mathcal{B} = \{[2]\}$, so $4 \cdot 1 \ge 2 \cdot 2$. It is an equality: the two events depend on different points, and they are independent under the uniform measure.
3. Connectivity is increasing and "no triangle" is decreasing, so by @prop:corr-decreasing they are negatively correlated.
:::

::: answer chk:corr-four-functions
1. $\mathcal{A} \vee \mathcal{B} = \mathcal{B}$, and $\mathcal{A} \wedge \mathcal{B} = \{\emptyset\}$ if $\mathcal{B}$ is not empty. Then @eq:corr-daykin reads $|\mathcal{B}| \le |\mathcal{B}|$, an equality.
2. The last one: $\alpha_1 \beta_1 = 1 > 0 = \gamma_1 \delta_1$. The other three hold, since $\gamma_0 \delta_0 = \gamma_1 \delta_0 = 2$. The conclusion $(1 + 1)(1 + 1) \le (1 + 1)(2 + 0)$ holds with equality, so the lemma gives a sufficient condition only.
3. Yes. Let $a = |S \cap T|$, $s = |S|$ and $t = |T|$, so $|S \cup T| = s + t - a$. Then $(s + t - a)^2 + a^2 - s^2 - t^2 = 2 (s - a)(t - a) \ge 0$, and this is @eq:corr-lsm after the logarithm to base $2$.
:::

::: answer chk:corr-fkg
1. The uniform measure on $\mathcal{P}([2])$ is $\mu_p$ with $p = (1/2, 1/2)$, so it is log-supermodular. The uniform measure on $\{1\}$ and $\{2\}$ is not: $\mu(\{1\}) \, \mu(\{2\}) = 1/4$, but $\mu([2]) \, \mu(\emptyset) = 0$.
2. The product of two inequalities $a \le b$ and $c \le d$ gives $ac \le bd$ only for numbers at least $0$. For example $-2 \le 1$ twice gives $4 \le 1$, which is false.
3. The event $2 \in S$ has the weight $1 + 2 + 2 + 4 = 9$, the event $1 \notin S$ has $1 + 1 + 1 + 2 = 5$, and both together have $1 + 2 = 3$. So $\mu(\text{both}) = 3/13 = 39/169 < 45/169$, and they are negatively correlated, as @thm:corr-fkg for $f$ and $-g$ says.
:::

::: answer chk:corr-random-graphs
1. Negatively. Connectivity is increasing, and planarity is decreasing, since a subgraph of a planar graph is planar. Apply @prop:corr-decreasing.
2. Two sets of size at least $3$ in $[4]$ have at least $3 + 3 - 4 = 2$ common points. The family has $5$ sets, and a maximal intersecting family has $2^3 = 8$, so it is not maximal. For example $\{1, 2\}$ meets each of its sets.
3. Yes. $\mu(S) \, \mu(T) = 1/16$, but $\mu(S \cup T) \, \mu(S \cap T) = \mu([3]) \, \mu(\{1\}) = 0$.
:::

::: answer chk:corr-bk
1. Always $\mathcal{A} \square \mathcal{D} \subseteq \mathcal{A} \cap \mathcal{D}$. Let $S \in \mathcal{A} \cap \mathcal{D}$, $K = S$ and $L = [n] \setminus S$. A set $T$ with $T \cap K = S \cap K$ holds $S$, so $T \in \mathcal{A}$. A set $T$ with $T \cap L = S \cap L = \emptyset$ lies in $S$, so $T \in \mathcal{D}$.
2. $S$ must hold disjoint sets $K \ni 1$ and $L \ni 2$, so $\mathcal{A} \square \mathcal{B} = \{S : 1, 2 \in S\} = \mathcal{A} \cap \mathcal{B}$. Both sides of @eq:corr-bk are $p_1 p_2$.
3. Exactly for $\mathcal{A} = \emptyset$ and $\mathcal{A} = \mathcal{P}([n])$. For the second take $K = L = \emptyset$. Otherwise $\emptyset \notin \mathcal{A} \ne \emptyset$. Let $S$ be a minimal set of $\mathcal{A}$. Two disjoint sets of $\mathcal{A}$ inside $S$ would both equal $S$, and $S \ne \emptyset$, so $S \notin \mathcal{A} \square \mathcal{A}$.
:::

::: answer chk:corr-limits
1. The trees that hold $ac$ are $6 - 2 = 4$ of the sets $\{ac, x, y\}$, so $\mathbb{P}(ac \in T) = 1/2$. With $ab$ and $ac$, the third edge is $cd$ or $da$, so the joint probability is $2/8 = 1/4 < 5/16$.
2. The three pairs of disjoint edges, $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$, with $1/3 > 1/9$. Two edges with a common vertex have the joint probability $0$.
3. Two distinct trees $S, T$ give $\mu(S) \, \mu(T) = 1/64$. The union $S \cup T$ has at least $4$ edges, so it is not a tree, and $\mu(S \cup T) = 0$.
:::

## Solutions and hints

::: solution exr:corr-list-upsets
There are six: $\emptyset$, $\{[2]\}$, $\{\{1\}, [2]\}$, $\{\{2\}, [2]\}$, $\{\{1\}, \{2\}, [2]\}$ and $\mathcal{P}([2])$. Only $\emptyset$ and $\mathcal{P}([2])$ are also down-sets. A nonempty down-set holds $\emptyset$, and an up-set with $\emptyset$ holds every set.
:::

::: solution exr:corr-harris-g3
$\mathbb{P}_p(A) = 1 - (1 - p)^3$ and $\mathbb{P}_p(B) = 3p^2 (1 - p) + p^3 = 3p^2 - 2p^3$. Since $B \subseteq A$, $\mathbb{P}_p(A \cap B) = \mathbb{P}_p(B)$. The gap is $\mathbb{P}_p(B) \big(1 - \mathbb{P}_p(A)\big) = (3p^2 - 2p^3)(1 - p)^3 \ge 0$. It is $0$ exactly for $p = 0$ and $p = 1$.
:::

::: solution exr:corr-daykin-check
The joins are $\{1\}$ and $[2]$, and the meets are $\{1\}$, $\emptyset$ and $\{2\}$. So $|\mathcal{A}| \, |\mathcal{B}| = 4 \le 2 \cdot 3 = 6$. For $\mathcal{A} = \mathcal{B} = \{S\}$ both sides are $1$.
:::

::: solution exr:corr-tree-edges
Each tree has $3$ of the $6$ edges, and the symmetries of $K_4$ map each edge to each other edge. So $\mathbb{P}(e \in T) = 1/2$. Let $e = 12$. With $f = 13$, the third edge is one of $14$, $24$, $34$, since $23$ closes a triangle, so the probability is $3/16 < 1/4$. With $f = 34$, each of the $4$ other edges joins the two, so the probability is $4/16 = 1/4$, an equality in @eq:corr-spanning-tree.
:::

::: solution exr:corr-conditioning
By @prop:corr-decreasing, $\mathbb{P}_p(Q \cap R) \le \mathbb{P}_p(Q) \, \mathbb{P}_p(R)$. Divide by $\mathbb{P}_p(R)$. Connectivity is increasing, and planarity is decreasing. For $p < 1$ the empty graph gives $\mathbb{P}_p(\text{planar}) > 0$. So $\mathbb{P}_p(\text{connected} \mid \text{planar}) \le \mathbb{P}_p(\text{connected})$.
:::

::: solution exr:corr-product-mixed
Let $n = 1$, $p_1 = 1/2$, $k = 2$, $\mathcal{U}_1 = \mathcal{U}_2 = \{\{1\}\}$ and $l = 1$, $\mathcal{D}_1 = \mathcal{P}([1])$. The left side is $1/2$, and the product is $1/4$. The intersection of up-sets is an up-set, and the intersection of down-sets is a down-set. So @prop:corr-decreasing for $\bigcap_i \mathcal{U}_i$ and $\bigcap_j \mathcal{D}_j$ gives the true bound.
:::

::: solution exr:corr-daykin-downsets
If $S \in \mathcal{A}$ and $T \in \mathcal{B}$, then $S \cap T$ lies in $S$ and in $T$, so it lies in both down-sets. Conversely, $S \in \mathcal{A} \cap \mathcal{B}$ is $S \cap S$. So $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} \cap \mathcal{B}$. Then @eq:corr-daykin and $|\mathcal{A} \vee \mathcal{B}| \le 2^n$ give the bound, which is @eq:corr-kleitman.
:::

::: solution exr:corr-product-lsm
Let $\psi = \mu / \mu(\emptyset)$. For disjoint $S$ and $T$ the equality reads $\psi(S) \, \psi(T) = \psi(S \cup T)$. By induction on $|S|$, $\psi(S) = \prod_{i \in S} r_i$ with $r_i = \psi(\{i\}) > 0$. Put $p_i = r_i/(1 + r_i)$, which lies in $(0, 1)$. The total mass is $1 = \mu(\emptyset) \prod_i (1 + r_i)$, so $\mu(\emptyset) = \prod_i (1 - p_i)$. Then $\mu(S) = \prod_{i \in S} p_i \prod_{i \notin S} (1 - p_i)$.
:::

::: solution exr:corr-holley-monotone
Both sides of @eq:corr-holley are products over the points $i$. If $i$ lies in both $S$ and $T$ or in neither, the two factors are equal. If $i \in T \setminus S$, both factors are $(1 - p_i) \, q_i$. If $i \in S \setminus T$, the left factor is $p_i (1 - q_i)$ and the right factor is $(1 - p_i) \, q_i$, and $p_i (1 - q_i) \le (1 - p_i) \, q_i$ is $p_i \le q_i$. All factors are at least $0$, so the product of the inequalities is @eq:corr-holley. Then apply @thm:corr-holley.
:::

::: solution exr:corr-bk-example
Both families are up-sets. A set lies in $\mathcal{A} \square \mathcal{B}$ when it holds $x \in \{1, 2\}$ and $y \in \{2, 3\}$ with $x \ne y$. So $\mathcal{A} \square \mathcal{B}$ is the family of the sets with at least $2$ elements, with $\mu_p = 3p^2 - 2p^3$. Next $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) = (2p - p^2)^2$, and $\mathcal{A} \cap \mathcal{B}$ is the family of the sets that hold $2$ or both $1$ and $3$, with $\mu_p = p + (1 - p) \, p^2$. The differences are $(2p - p^2)^2 - (3p^2 - 2p^3) = p^2 (1 - p)^2$ and $p + (1 - p) \, p^2 - (2p - p^2)^2 = p (1 - p)^3$. So $\mu_p(\mathcal{A} \square \mathcal{B}) \le \mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) \le \mu_p(\mathcal{A} \cap \mathcal{B})$, as @thm:corr-bk and @thm:corr-harris say.
:::

::: solution exr:corr-compute
The test `TestComputeScan` in `examples/D4/correlation/correlation_test.go` does this computation with the generator `rand.NewPCG(13, 14)`. Each random function is a sum of three up-sets from @alg:corr-random-upset with weights uniform in $[0, 1)$. Each $p_i$ is $0$ or $1$ with probability $1/10$ each, and otherwise uniform in $[0, 1)$. The test checks that each function is increasing and that each gap is at least $-10^{-12}$. The output is as follows.

| $n$ | least gap | largest gap | gaps within $10^{-12}$ of $0$ |
| --- | --- | --- | --- |
| 2 | $-2.2 \cdot 10^{-16}$ | 0.4603 | 36 |
| 4 | $-1.1 \cdot 10^{-16}$ | 0.3746 | 17 |
| 6 | $-3.3 \cdot 10^{-16}$ | 0.1712 | 24 |
| 8 | $-1.1 \cdot 10^{-16}$ | 0.2920 | 23 |
| 10 | $-2.2 \cdot 10^{-16}$ | 0.1825 | 29 |
| 12 | $-7.8 \cdot 10^{-16}$ | 0.0799 | 35 |

The odd $n$ are similar. The negative values are rounding errors of gaps that are $0$. Then for each $n$ from $1$ to $6$ the test draws $100$ random measures from `RandomIsing`, which are log-supermodular, and two random families. It checks the hypothesis of @thm:corr-four-functions with $\alpha = \beta = \gamma = \delta = \mu$ and the conclusion $\mu(\mathcal{A}) \, \mu(\mathcal{B}) \le \mu(\mathcal{A} \vee \mathcal{B}) \, \mu(\mathcal{A} \wedge \mathcal{B})$, and all $600$ cases pass.
:::

::: solution exr:corr-lean
Mathlib states the counting form of @thm:corr-harris for down-sets as `IsLowerSet.le_card_inter_finset`, with `2 ^ Fintype.card (Fin n)` in place of $2^n$. The tactic `simpa` rewrites `Fintype.card (Fin n)` to `n`.

```lean
import Mathlib.Combinatorics.SetFamily.HarrisKleitman

open Finset

example (n : ℕ) (𝒜 ℬ : Finset (Finset (Fin n)))
    (h𝒜 : IsLowerSet (𝒜 : Set (Finset (Fin n))))
    (hℬ : IsLowerSet (ℬ : Set (Finset (Fin n)))) :
    #𝒜 * #ℬ ≤ 2 ^ n * #(𝒜 ∩ ℬ) := by
  simpa using h𝒜.le_card_inter_finset hℬ
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: hint exr:corr-harris-chains
For $n = 1$ with the law $\nu$ of $X_1$, $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g] = \frac12 \sum_{x, y} \nu(x) \, \nu(y) \big(f(x) - f(y)\big)\big(g(x) - g(y)\big)$, and each term is at least $0$. For the step, fix $X_n = x$, apply the hypothesis to $f(\cdot, x)$ and $g(\cdot, x)$, and use the case $n = 1$ for the means $F(x) = \mathbb{E}[f(X_1, \dots, X_{n-1}, x)]$ and $G(x)$, which are increasing in $x$.
:::

::: hint exr:corr-four-sublattice
Extend the four functions by $0$ outside $\mathcal{L}$. If $S \notin \mathcal{L}$ or $T \notin \mathcal{L}$, the left side of @eq:corr-four-hyp is $0$. Otherwise $S \cup T$ and $S \cap T$ lie in $\mathcal{L}$. For FKG, extend $\mu$ by $0$ and an increasing $f$ by $\tilde f(S) = \max\{f(T) : T \in \mathcal{L}, \, T \subseteq S\}$, or by the least value of $f$ if there is no such $T$. Then $\tilde f$ is increasing and agrees with $f$ on $\mathcal{L}$.
:::

::: hint exr:corr-holley-to-fkg
The hypothesis @eq:corr-holley follows from @eq:corr-lsm and $0 \le g(T) \le g(S \cup T)$. The conclusion for $f$ reads $\mathbb{E}[f] \le \mathbb{E}[fg] / \mathbb{E}[g]$. For a general increasing $g$, apply this to $g + c$ with $c$ large, and for decreasing $f, g$ to $-f$ and $-g$.
:::

::: hint exr:corr-kleitman-sharp
The answer is $2^n - 1$. No intersecting family holds $\emptyset$. The $n$ families $\{S : i \in S\}$, with one of them repeated $k - n$ times, cover all nonempty sets.
:::

::: hint exr:corr-fkg-paper
Birkhoff's theorem maps the lattice to the down-sets of its poset of join-irreducible elements, with the join to the union and the meet to the intersection. A log-supermodular measure and increasing functions on the lattice become the same on this family of sets.
:::

::: hint exr:corr-ahlswede-paper
Let $\mathcal{B} = \{[n] \setminus T : T \in \mathcal{A}\}$, so $|\mathcal{B}| = |\mathcal{A}|$. Then $S \cap ([n] \setminus T) = S \setminus T$, so $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} - \mathcal{A}$. The complement of $S \cup ([n] \setminus T)$ is $T \setminus S$, so $|\mathcal{A} \vee \mathcal{B}| = |\mathcal{A} - \mathcal{A}|$. Apply @cor:corr-daykin.
:::
