---
title: Solutions
---

## Check yourself

::: answer chk:kkc-opening
1. The minimal elements are the $4$ sets of size $3$, so $\ell(\mathcal{F}) = 3$. A random set lies in $\mathcal{F}$ when it has $3$ or $4$ points, so $\mu_p(\mathcal{F}) = 4 p^3 (1 - p) + p^4 = 4 p^3 - 3 p^4$.
2. For $\mathcal{F} = \emptyset$ we have $\mu_p(\mathcal{F}) = 0$ for each $p$, and for $\mathcal{F} = \mathcal{P}(X)$ we have $\mu_p(\mathcal{F}) = 1$. In both cases no $p$ gives the value $1/2$.
3. Here $\mu_p(\mathcal{F}) = p^N$ with $N = |X|$, so $p_c(\mathcal{F}) = 2^{-1/N}$. The only minimal element is $X$, so $\ell(\mathcal{F}) = N$.
:::

::: answer chk:kkc-expectation
1. The minimal elements are the $3$ pairs. A cover must have a member inside each pair. The cover by the $3$ pairs costs $3 p^2$, the cover $\{\{1\}, \{2\}\}$ costs $2p$, and the mixed cover $\{\{1\}, \{2, 3\}\}$ costs $p + p^2$. For $p$ near $0.4$ the cheapest is $3 p^2$, and $3 p^2 = 1/2$ gives $q(\mathcal{F}) = 1/\sqrt{6} \approx 0.4082$. Also $\mu_p(\mathcal{F}) = 3 p^2 - 2 p^3$, and $p_c(\mathcal{F}) = 1/2$.
2. The empty set has cost $p^0 = 1 > 1/2$ at each $p$. So a cover with $\emptyset$ as a member costs more than $1/2$.
3. Each minimal element is nonempty, so it contains a point. The $N$ singletons form a cover of cost $N p$, which is at most $1/2$ for $p = 1/(2N)$.
:::

::: answer chk:kkc-conjecture
1. A point lies in $3$ of the $6$ pairs, so a set $T$ of size $1$ has measure $1/2$, and $\tau \ge 1/2$. A pair has measure $1/6 \le \tau^2$ for $\tau \ge 6^{-1/2} \approx 0.408$. Larger sets have measure $0$. So the least $\tau$ is $1/2$.
2. Let $g = 1/2$ on each of the $6$ edges of $K_4$ and $0$ elsewhere. Each perfect matching has $2$ edges, so its sum is $1$. The cost at $p$ is $3 p$. The function takes the value $1/2$, so it is not the indicator of a cover.
3. For $T \subseteq S$ the measure of $\{ S' \in \mathcal{H} : T \subseteq S' \}$ is $1$, so $\tau^{|T|} \ge 1$ for $|T| = 1, \dots, s$, and the least $\tau$ is $1$. The proposition gives $q < 1$ and $q_f \le 1$, which says nothing new. In fact $q = 2^{-1/s}$.
:::

::: answer chk:kkc-park-pham
1. For $\ell = 1$, $r = \lfloor \log_2 1 \rfloor + 1 = 1$, with $\ell_0 = 1$ and $\ell_1 = 0$. In the single round, a fragment of size $1$ goes to $\mathcal{G}_1$. A fragment of size $0$ means that $W_1$ contains a member of $\mathcal{H}$.
2. Since $T \cap W = \emptyset$, we get $W = Z \setminus T$. So the pair $(Z, T)$ gives back $W$.
3. It uses it in the first display of the proof of the theorem. If $W \notin \mathcal{F}$, then $\mathcal{G}$ is a cover, and since $\mathcal{F}$ is not $p$-small, its cost $C$ is more than $1/2$. This gives $\mathbb{P}(W \notin \mathcal{F}) \le \mathbb{P}(C > 1/2)$.
:::

::: answer chk:kkc-consequences
1. $K_4$ has $3$ Hamilton cycles, and each edge lies in $2$ of them. The formula with $s = 1$ and $c = 1$ gives $2^0 \cdot (4 - 1 - 1)! = 2$.
2. It gives $16 (2e/4)(\lfloor \log_2 2 \rfloor + 1) = 16 e \approx 43.5$. This is more than $1$, so it is of no use. The true value is $p_c = \sqrt{1 - 2^{-1/3}} \approx 0.4542$, from @ex:kkc-three-families.
3. The last step uses $e^{s + c} \le e^{2s}$, which needs $c \le s$. It holds since each of the $c$ components has an edge.
:::

::: answer chk:kkc-sunflowers
1. Yes. The first three sets all contain $1$, and their pairwise intersections are $\{1\}$. The kernel is $\{1\}$ and the petals are $\{2, 3\}$, $\{4, 5\}$ and $\{6, 7\}$.
2. They are distinct and all contain $x$. If $S \setminus \{x\} = S' \setminus \{x\}$, then $S = S'$, since both contain $x$.
3. A family of more than $r - 1$ distinct singletons holds $r$ disjoint ones, a sunflower with the empty kernel. The $r - 1$ singletons of a set of $r - 1$ points hold none. So the bound $r - 1$ is best possible.
:::

## Solutions and hints

::: solution exr:kkc-two-or-one
A random set lies in $\mathcal{F}$ if it contains $3$, or if it misses $3$ and contains $1$ and $2$. So $\mu_p(\mathcal{F}) = p + (1 - p) p^2 = p + p^2 - p^3$, and $p_c(\mathcal{F}) \approx 0.4030$. A cover must have a member inside $\{3\}$ and a member inside $\{1, 2\}$. The empty set costs $1$, so the cheap covers are $\{\{3\}, \{1\}\}$ with cost $2p$ and $\{\{3\}, \{1, 2\}\}$ with cost $p + p^2$. For $0 < p < 1$ the second is cheaper. When $p + p^2 > 1$, that is for $p > (\sqrt{5} - 1)/2$, the cover $\{\emptyset\}$ of cost $1$ is cheaper than both. The cost $1/2$ is below this range, so $p + p^2 = 1/2$ gives $q(\mathcal{F}) = (\sqrt{3} - 1)/2 \approx 0.3660$.
:::

::: solution exr:kkc-triangles
The minimal elements are the $4$ triangles. The cover by the $4$ triangles costs $4 p^3 = 1/2$ at $p = 1/2$, so $q(\mathcal{F}) \ge 1/2$. The two edges $\{1, 2\}$ and $\{3, 4\}$ form a cover, since each triangle misses one vertex and so contains $\{1, 2\}$ or $\{3, 4\}$. It costs $2p = 1/2$ at $p = 1/4$. The program of @alg:kkc-expectation-threshold gives $q(\mathcal{F}) = 1/2$ exactly. The sets of each size give $\mu_p(\mathcal{F}) = 4 p^3 (1 - p)^3 + 12 p^4 (1 - p)^2 + 6 p^5 (1 - p) + p^6$, and $p_c(\mathcal{F}) \approx 0.5795$.
:::

::: solution exr:kkc-find-sunflower
The sets $\{1, 3, 6\}$, $\{2, 5, 7\}$ and $\{4, 8, 9\}$ are pairwise disjoint, so they form a sunflower with the empty kernel. A search over the $35$ triples, as in @alg:kkc-sunflower, finds no other. The theorem needs more than $3! \cdot 2^3 = 48$ sets, so it says nothing for $7$ sets.
:::

::: solution exr:kkc-pm-four
These are the minimal elements of $\mathcal{F}_3$ in @ex:kkc-three-families. An edge lies in $1$ of the $3$ matchings, so a set $T$ of one edge has measure $1/3$. A set of two edges has measure $1/3$ if it is a matching and $0$ otherwise. Larger sets have measure $0$. The conditions are $1/3 \le \tau$ and $1/3 \le \tau^2$, so the least $\tau$ is $1/\sqrt{3} \approx 0.5774$. The proposition gives $q < 0.5774$ and $q_f \le 0.5774$. The true value $q = 1/\sqrt{6} \approx 0.4082$ is smaller by the factor $\sqrt{2}$.
:::

::: solution exr:kkc-rounds-ten
The bounds are $10, 5, 2, 1, 0$, so $r = 4$, and indeed $2^3 \le 10 < 2^4$. The bound is $(2^{-10} + 2^{-5} + 2^{-2} + 2^{-1})/4 \approx 0.1956$. For $\rho = 0.1$, $p' = 1 - 0.9^4 = 0.3439$, and $r \rho = 0.4$.
:::

::: solution exr:kkc-cover-cost
Let $\mathcal{G}$ be a cover. As in the proof of @thm:kkc-q-le-pc, the union bound gives $\mu_p(\mathcal{F}) \le \sum_{T \in \mathcal{G}} p^{|T|}$. Take the least cost over the covers. If $\mathcal{F}$ is $p$-small, then $c(p) \le 1/2$, so $\mu_p(\mathcal{F}) \le 1/2$, which is the theorem. For the sets that contain $A$, nonempty since $\mathcal{F}$ is nontrivial, $\mu_p(\mathcal{F}) = p^{|A|}$. A cover has a member $T \subseteq A$, which costs $p^{|T|} \ge p^{|A|}$, and the cover $\{A\}$ costs $p^{|A|}$. So $c(p) = p^{|A|} = \mu_p(\mathcal{F})$.
:::

::: solution exr:kkc-rows-m
The minimal elements are the $n^m$ transversals, with $m$ points each, so $\ell(\mathcal{F}) = m$. The first row is a cover of cost $n p$, so $q \ge 1/(2n)$. The uniform random transversal gives, as in the proof of @prop:kkc-log-gap, cost at least $1$ for each cover at $p = 1/n$, so $q < 1/n$.

The rows are disjoint, so $\mu_p(\mathcal{F}) = \big( 1 - (1 - p)^n \big)^m$, and $p = p_c$ solves $(1 - p)^n = a$ with $a = 1 - 2^{-1/m} \le (\ln 2)/m$. From $\ln(1 - p) \ge -p/(1 - p)$ we get $a \ge e^{-n p_c/(1 - p_c)}$. So $n p_c / (1 - p_c) \ge \ln(1/a) \ge L$, and $p_c \ge L/(n + L)$.

For $m = n^3$, $\ell = n^3$ and $L = 3 \ln n - \ln \ln 2$. Then $p_c / q > n L/(n + L)$, which is about $3 \ln n = \ln \ell$ for large $n$. So the ratio grows like $\ln \ell$, as the Park-Pham theorem allows.
:::

::: solution exr:kkc-erdos-rado-most
For each set $S$ of the family $\mathcal{A}$, add $w - |S|$ new points, with different new points for different sets. The new sets $S^+$ are distinct and have size $w$, so by @thm:kkc-erdos-rado some $S_1^+, \dots, S_r^+$ form a sunflower with a kernel $K$. The new points of $S_i^+$ lie in no other set, so $S_i^+ \cap S_j^+ = S_i \cap S_j$. So $S_1, \dots, S_r$ are distinct sets with all pairwise intersections equal to $K$.
:::

::: solution exr:kkc-sunflower-graph
Take a largest matching $M$. If it has $r$ edges, we are done. Otherwise it has at most $r - 1$ edges, and its at most $2(r - 1)$ vertices meet every edge, since otherwise $M$ would not be largest. So some vertex meets more than $2(r - 1)^2 / (2(r - 1)) = r - 1$ edges, that is, at least $r$. In $K_{r-1, r-1}$ each vertex has degree $r - 1$, and each matching has at most $r - 1$ edges, one at each vertex of a part.
:::

::: solution exr:kkc-fixed-set
Let $Y = \sum_{T \subseteq X_p} g(T)$. If $X_p \in \mathcal{F}$, then $Y \ge 1$. Markov's inequality gives $\mu_p(\mathcal{F}) \le \mathbb{E}[Y] = c$, as in the proof of @prop:kkc-fractional. If $\mathcal{F}$ is weakly $p$-small, then $\mu_p(\mathcal{F}) \le 1/2$, so $p \le p_c$, and $q_f \le p_c$. A cover gives a weak cover of the same cost, so $q \le q_f$.

For the sets that contain $A$, a weak cover has $\sum_{T \subseteq A} g(T) \ge 1$. Its cost is at least $\sum_{T \subseteq A} g(T) \, p^{|T|} \ge p^a$, and the $g$ that is $1$ at $A$ and $0$ elsewhere costs $p^a$. So the least cost of a cover and of a weak cover are both $p^a$, and $\mu_p = p^a$. Hence $q = q_f = p_c = 2^{-1/a}$.
:::

::: solution exr:kkc-lean-upset
```lean
import Mathlib.Order.UpperLower.Basic
import Mathlib.Data.Fintype.Basic

/-- The family of the subsets of `Fin 3` that contain `{0, 1}` or `2`. -/
def kkcFamily : Set (Finset (Fin 3)) := {S | ({0, 1} : Finset (Fin 3)) ⊆ S ∨ (2 : Fin 3) ∈ S}

theorem kkcFamily_upper : IsUpperSet kkcFamily := by
  intro S T hST hS
  have h : S ⊆ T := hST
  rcases hS with h1 | h2
  · exact Or.inl (h1.trans h)
  · exact Or.inr (h h2)

theorem kkcFamily_compl_lower : IsLowerSet kkcFamilyᶜ := kkcFamily_upper.compl

/-- The same for the family generated by any finite family `G` of finite sets. -/
theorem upperClosure_isUpper {α : Type*} (G : Finset (Finset α)) :
    IsUpperSet {S : Finset α | ∃ A ∈ G, A ⊆ S} := by
  rintro S T hST ⟨A, hA, hAS⟩
  exact ⟨A, hA, hAS.trans (hST)⟩

example {α : Type*} (G : Finset (Finset α)) :
    IsLowerSet {S : Finset α | ∃ A ∈ G, A ⊆ S}ᶜ := (upperClosure_isUpper G).compl
```

The code was checked with Lean 4.36.0 and Mathlib. On `Finset`, the order `S ≤ T` is the relation `S ⊆ T`, so the hypothesis `hST` of `IsUpperSet` is an inclusion.
:::

::: solution exr:kkc-compute-ratio
The test `TestQBelowPc` of `examples/D4/thresholds/` does this, with the generator PCG seeded with $(5, 6)$ and $4$ to $8$ points. On its $50$ families the largest ratio $p_c / (q \ln \ell)$ is $1.72$, more than $26$ times below $46.2$. Other seeds give other numbers. The family of the sets that contain $\{1, 2\}$ gives $1/\ln 2 \approx 1.44$, by the table of @sec:kkc-expectation.
:::

::: hint exr:kkc-fragment-uniform
Follow the proof of @lem:kkc-fragment. Now $\mathbb{E}[M_t] = |A| / \binom{N}{w}$, where $A$ is the set of the pairs $(W, T)$ with $|W| = w$. The map $(W, T) \mapsto (W \cup T, T)$ is still injective, and its image lies among the pairs $(Z, T)$ with $|Z| = w + t$ and $T \subseteq S^*(Z)$. There are at most $\binom{N}{w + t} \binom{m}{t}$ such pairs.
:::

::: hint exr:kkc-thirds
Let $r = \lfloor \log_3 \ell \rfloor + 1$, so that $3^{r-1} \le \ell < 3^r$, $\ell_{r-1} \ge 1$ and $\ell_r = 0$. A large fragment in round $i$ has size $t > \lfloor m/3 \rfloor$, so $t \ge (m + 1)/3$, with $m = \ell_{i-1}$. Since $(1 - \rho) p/\rho \le 1/64$,
$$ \sum_{t \ge (m + 1)/3} \binom{m}{t} 64^{-t} \le 64^{-(m + 1)/3} \, 2^m = \frac{2^{-m}}{4} . $$
The rest of the proof is unchanged, with $p' \le r \rho = 64 r p$. For large $\ell$ the first bound is about $16 \log_2 \ell \approx 23.1 \ln \ell$ times $q$, and the new one about $64 \log_3 \ell \approx 58.3 \ln \ell$ times $q$, so halving is better.
:::

::: hint exr:kkc-hamilton-path
There are $n!/2$ Hamilton paths, each with $\ell = n - 1$ edges. Let $T$ be a linear forest with $s \ge 1$ edges and $c$ paths. Contract each path to a unit, which leaves $n - s$ units. Order the units and choose a direction for each path. This gives $2^c (n - s)!$ orders of the vertices, and each Hamilton path comes from $2$ of them. So
$$ \mathbb{P}(T \subseteq P) = \frac{2^{c-1} (n - s)!}{n!/2} = \frac{2^c}{n^{\underline{s}}} \le \Big( \frac{2e}{n} \Big)^s , $$
by $c \le s$ and @lem:kkc-falling with $m = n$. Then use @cor:kkc-fknp.
:::

::: hint exr:kkc-partite-matching
A perfect matching has $\ell = n$ edges. It is given by $k - 1$ bijections from $V_1$ to $V_2, \dots, V_k$, so there are $(n!)^{k-1}$ of them. If $T$ is a matching with $s$ edges, the perfect matchings that contain it number $((n - s)!)^{k-1}$. So the uniform random perfect matching $M$ has $\mathbb{P}(T \subseteq M) = (n^{\underline{s}})^{-(k-1)} \le (e/n)^{(k-1)s}$, by @lem:kkc-falling. Then use @cor:kkc-fknp with $\tau = (e/n)^{k-1}$.
:::

::: hint exr:kkc-epsilon
Fix $p_0 > q(\mathcal{F})$ and let $\rho = 16 p_0 / \varepsilon^2$, with $16 r p_0 < \varepsilon^2$. Then $(1 - \rho) p_0/\rho \le \varepsilon^2/16$, and the cost of round $i$ has mean at most
$$ \Big( \frac{\varepsilon^2}{16} \Big)^{(m + 1)/2} 2^m = \frac{\varepsilon}{4} \Big( \frac{\varepsilon}{2} \Big)^m , \qquad m = \ell_{i-1} . $$
The sum over distinct $m \ge 1$ is less than $(\varepsilon/4)(\varepsilon/2)/(1 - \varepsilon/2) \le \varepsilon/4$. So $\mathbb{P}(W \notin \mathcal{F}) < \varepsilon/2$, and $\mu_{p'}(\mathcal{F}) > 1 - \varepsilon/2$ with $p' \le 16 r p_0/\varepsilon^2$. Let $p_0$ decrease to $q(\mathcal{F})$, and use that $\mu_p(\mathcal{F})$ is continuous and increasing in $p$. If $p = 1$, then $\mu_1(\mathcal{F}) = 1$.
:::

::: hint exr:kkc-duality
The least cost of a weak cover at $p$ is the value of the linear program: minimize $\sum_T g(T) \, p^{|T|}$ subject to $\sum_{T \subseteq S} g(T) \ge 1$ for $S \in \mathcal{H}$ and $g \ge 0$. Its dual is: maximize $\sum_{S \in \mathcal{H}} \lambda_S$ subject to $\sum_{S \supseteq T} \lambda_S \le p^{|T|}$ for each $T$ and $\lambda \ge 0$. Both are feasible, so they have the same value, which is more than $1/2$. Let $\nu = \lambda / \sum_S \lambda_S$. Then $\nu(\{ S : T \subseteq S \}) < 2 p^{|T|} \le (2p)^{|T|}$ for $|T| \ge 1$, and the case $T = \emptyset$ is clear. So $\nu$ is $(2p)$-spread.

The up-set is not weakly $p$-small for each $p > q_f(\mathcal{F})$, so $\tau^* \le 2p$ for each such $p$, and $\tau^* \le 2 q_f(\mathcal{F})$. @prop:kkc-spread-bound gives $q_f(\mathcal{F}) \le \tau$ for each $\tau$ that occurs, so $q_f(\mathcal{F}) \le \tau^*$ [@frankston2021].
:::
