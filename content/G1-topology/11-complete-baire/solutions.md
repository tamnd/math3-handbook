---
title: Solutions
---

## Check yourself

::: answer chk:cplt-recall
1. No: the sequence $1/n$ is a Cauchy sequence with no limit in $(0, \infty)$. The space is completely metrizable, since $\log$ is a homeomorphism onto $\mathbb{R}$.
2. Yes. The metric $|\arctan x - \arctan y|$ on $\mathbb{R}$ is not complete, and $\mathbb{R}$ is complete with its usual metric.
3. If $(x_k, f(x_k)) \to (x, y)$, then $y \, x (1 - x) = 1$ in the limit, so $0 < x < 1$ and $y = f(x)$. The graph of $1/x$ on $(0, 1)$ is not closed: its points $(x, 1/x)$ tend to $(1, 1)$ as $x \to 1$, so the end at $1$ stays incomplete.
:::

::: answer chk:cplt-gdelta
1. $[0, 1) = \bigcap_n (-1/n, 1)$.
2. Here $F = (-\infty, 0]$ and $d(x, F) = x$, so $\rho(x, y) = |x - y| + |1/x - 1/y|$.
3. The irrationals in $[0, 1]$ form the intersection of the open sets $[0, 1] \setminus \{ q \}$ of the complete space $[0, 1]$, so they are completely metrizable by @thm:cplt-alexandrov. The rationals in $[0, 1]$ are not: the sets obtained by removing one rational are countably many dense open sets with an empty intersection, against @cor:cplt-baire.
:::

::: answer chk:cplt-polish
1. The first difference is at index $2$, so $d(x, y) = 2^{-2} = 1/4$.
2. No. The points $(2, 5, m, 0, 0, \dots)$ for $m \in \mathbb{N}$ have distance $1/4$ from one another, so no subsequence converges.
3. $1/x = (7 + \sqrt{2})/3 \approx 2.80$, so $a_1 = 2$. Then $1/x - 2 = (1 + \sqrt{2})/3$, and its inverse is $3/(1 + \sqrt{2}) = 3 (\sqrt{2} - 1) \approx 1.24$, so $a_2 = 1$.
:::

::: answer chk:cplt-baire
1. Yes. It is a Hausdorff space, and each point $\alpha$ lies in the compact open set $[0, \alpha]$, so it is locally compact, and @thm:cplt-baire-lch applies. It is not metrizable, so @cor:cplt-baire does not apply.
2. In the choice of $V_{n + 1}$: the set $V_n \cap U_{n + 1}$ must be open to contain an open set with closure inside it.
3. The set $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ in $\mathbb{R}$. Each point $1/n$ is isolated, and $0$ is not.
:::

::: answer chk:cplt-uniform
1. It contains $U_1$, since $|x - y| < 1$ gives $|x - y| < 1 + |x|$, and a set that contains an entourage is an entourage.
2. $U_V = \{ (x, y) : |y - x| < 1 \}$, the set $U_1$ of the metric $|x - y|$.
3. Yes, for $X$ nonempty. The family is a filter on $X \times X$. Each member contains $\Delta_X$, the inverse of such a set contains $\Delta_X$, and $V = \Delta_X$ has $V \circ V = \Delta_X$. Since $\Delta_X[x] = \{ x \}$, the topology is discrete.
:::

## Exercises

::: solution exr:cplt-which-gdelta
1. $[0, 1) = \bigcap_n (-1/n, 1)$ is a $G_\delta$ set, so it is completely metrizable by @thm:cplt-alexandrov.
2. $\mathbb{Z}$ is closed, so it is a $G_\delta$ set, and it is complete.
3. The closure $K = \{ 0 \} \cup \{ 1/n \}$ is closed, and the set is $K \cap (\mathbb{R} \setminus \{ 0 \})$, an intersection of a $G_\delta$ set and an open set. So it is a $G_\delta$ set. Its topology is discrete, and the discrete metric is complete.
4. The set is countable, and none of its points is isolated. The proof of @prop:baire-rationals in the complete space $[0, 1]$ shows that it is not a $G_\delta$ set, and @thm:cplt-gdelta-converse then shows that it is not completely metrizable.
:::

::: solution exr:cplt-sqrt2
We have $(\sqrt{2} - 1)(\sqrt{2} + 1) = 1$, so $1/(\sqrt{2} - 1) = 2 + (\sqrt{2} - 1)$. So $a_1 = 2$, and the algorithm continues with the same number. All partial quotients are $2$, and $\Phi(x) = \sqrt{2} - 1$ for $x = (1, 1, 1, \dots)$.
:::

::: solution exr:cplt-discrete-uniformity
A filter $\mathcal{F}$ is a Cauchy filter when it contains a set $A$ with $A \times A \subseteq \Delta_X$, so a set $A = \{ x \}$. Then $\mathcal{F}$ is the filter of the sets that contain $x$. It converges to $x$, since the topology is discrete. So $X$ is complete.
:::

::: solution exr:cplt-interval-metric
Here $F = (-\infty, 0] \cup [1, \infty)$ and $d(x, F) = \min(x, 1 - x)$, so
$$ \rho(x, y) = |x - y| + \left| \frac{1}{\min(x, 1 - x)} - \frac{1}{\min(y, 1 - y)} \right| . $$
For $n \ge 1$ both points are at most $1/2$, so $\rho(2^{-n}, 2^{-n - 1}) = 2^{-n - 1} + |2^n - 2^{n + 1}| = 2^{-n - 1} + 2^n$. This is at least $2$, so the sequence is not a Cauchy sequence for $\rho$.
:::

::: solution exr:cplt-closed-polish
A closed subset of a complete metric space is complete, and an open subset is completely metrizable by @thm:cplt-open-subset. A subspace of a separable metric space is separable, since the space is second countable (@prop:metz-necessary). Let $X = \{ x_1, x_2, \dots \}$ be countable and nonempty with no isolated point. The sets $X \setminus \{ x_n \}$ are open and dense, and their intersection is empty, against @cor:cplt-baire.
:::

::: solution exr:cplt-product-polish
Let $(x^{(m)})$ be a Cauchy sequence for $D$. Since $D \ge 2^{-n} \min(d_n, 1)$, each sequence of coordinates $(x^{(m)}_n)_m$ is a Cauchy sequence for $d_n$, and converges to some $x_n$. So $x^{(m)} \to x$ in each coordinate, so in the product topology, and so for $D$ by @thm:metz-countable-product. For separability, take countable dense sets $Q_n \subseteq X_n$ and points $a_n \in X_n$. The points with $x_n \in Q_n$ for $n \le k$ and $x_n = a_n$ for $n > k$, for all $k$, form a countable set. It meets each basic open set, since such a set restricts finitely many coordinates.
:::

::: solution exr:cplt-open-baire
Let $V$ be open in a Baire space $X$, and let $U_n$ be dense open sets of $V$. Put $W_n = U_n \cup (X \setminus \overline{V})$. Each $W_n$ is open. It is dense: an open set $O$ that meets $V$ meets $U_n$, and an open set that misses $V$ misses $\overline{V}$, so it lies in $W_n$. So $\bigcap_n W_n$ is dense in $X$. A nonempty open $O \subseteq V$ meets it, and points of $V$ in $W_n$ lie in $U_n$. So $\bigcap_n U_n$ is dense in $V$.

A closed subspace need not be a Baire space. Let $X = (\mathbb{Q} \times \{ 0 \}) \cup (\mathbb{R} \times (0, 1))$. The open set $D = \mathbb{R} \times (0, 1)$ is completely metrizable and dense in $X$. If $U_n$ are dense open sets of $X$, then the sets $U_n \cap D$ are dense and open in $D$, so their intersection is dense in $D$, and so in $X$. So $X$ is a Baire space. Its closed subspace $\mathbb{Q} \times \{ 0 \}$ is a copy of $\mathbb{Q}$, which is not a Baire space.
:::

::: solution exr:cplt-lean
Mathlib has the Baire theorem for each `BaireSpace` as `dense_iInter_of_isOpen`, and the theorem on $G_\delta$ subsets of Polish spaces as `IsGδ.polishSpace`.

```lean
import Mathlib

open Topology

theorem cplt_baire {X : Type*} [TopologicalSpace X] [BaireSpace X] (U : ℕ → Set X)
    (ho : ∀ n, IsOpen (U n)) (hd : ∀ n, Dense (U n)) : Dense (⋂ n, U n) :=
  dense_iInter_of_isOpen ho hd

theorem cplt_gdelta_polish {X : Type*} [TopologicalSpace X] [PolishSpace X] {s : Set X}
    (hs : IsGδ s) : PolishSpace s :=
  hs.polishSpace

#print axioms cplt_baire
#print axioms cplt_gdelta_polish
```

The last two lines print:

```text
'cplt_baire' depends on axioms: [propext, Classical.choice, Quot.sound]
'cplt_gdelta_polish' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Both proofs use `Classical.choice`. The proof of the Baire theorem chooses an open set at each step, and the proof of @thm:cplt-alexandrov chooses the open sets $U_n$ with intersection $G$ and a complete metric $d$.
:::

::: solution exr:cplt-uniform-topology
1. The empty set and $X$ are open. A union of open sets is open. If $U_1[x] \subseteq O_1$ and $U_2[x] \subseteq O_2$, then $(U_1 \cap U_2)[x] \subseteq O_1 \cap O_2$, and $U_1 \cap U_2$ is an entourage.
2. Let $O$ be the set of the points $y$ with $W[y] \subseteq U[x]$ for some entourage $W$. Each $y \in O$ lies in $U[x]$, since $y \in W[y]$. The set $O$ is open: if $W[y] \subseteq U[x]$ and $W' \circ W' \subseteq W$, then each $z \in W'[y]$ has $W'[z] \subseteq W[y] \subseteq U[x]$, so $W'[y] \subseteq O$. Last, $x \in O$, with $W = U$. So $x$ lies in the open set $O \subseteq U[x]$.
3. An open set that contains $x$ contains some $U[x]$. Conversely, each set $N \supseteq U[x]$ contains the open set $O$ of part 2, which contains $x$. So the two kinds of neighbourhood agree.
:::

::: solution exr:cplt-nn-sigma-compact
1. Let $K$ be compact. It is closed, since $\mathcal{N}$ is a Hausdorff space. The projection to coordinate $n$ is continuous, so it maps $K$ onto a compact subset of the discrete space $\mathbb{N}$, which is finite; let $b_n$ be its largest element. Conversely, if $K$ is closed and bounded by $b$, then $K$ is a closed subset of $\prod_n \{ 0, \dots, b_n \}$, which is compact by @thm:tych-tychonoff. So $K$ is compact.
2. A nonempty open set contains a cylinder $N_s$ with $s$ of length $k$, and the coordinate $k$ is not bounded on $N_s$. So a compact set has empty interior, and since it is closed it is nowhere dense. If $\mathcal{N} = \bigcup_n K_n$ with each $K_n$ compact, the sets $\mathcal{N} \setminus K_n$ are dense and open with an empty intersection, against @cor:cplt-baire.
:::

::: solution exr:cplt-irrationals-nn
The sets $\mathbb{P} \cap (k, k + 1)$ with $k \in \mathbb{Z}$ are open in $\mathbb{P}$ and cover it. On each of them $\lfloor x \rfloor = k$ is constant, so $x \mapsto (\lfloor x \rfloor, x - \lfloor x \rfloor)$ is continuous. Its inverse $(k, t) \mapsto k + t$ is continuous. So $\mathbb{P} \cong \mathbb{Z} \times (\mathbb{P} \cap (0, 1)) \cong \mathbb{Z} \times \mathcal{N}$, by @thm:cplt-nn-irrationals. A bijection $\mathbb{Z} \to \mathbb{N}$ is a homeomorphism of discrete spaces, and $(k, x) \mapsto (k, x_0, x_1, \dots)$ is a homeomorphism $\mathbb{N} \times \mathcal{N} \to \mathcal{N}$: it maps the basic sets $\{ k \} \times N_s$ onto the cylinders $N_{k s}$.
:::

::: solution exr:cplt-cantor-nn
For each $N$ the set of the $y \in C$ with $y_n = 1$ for some $n \ge N$ is a union of cylinders, so it is open, and $C_\infty$ is the intersection of these sets. Call the map $\psi$. Each $y \in C_\infty$ splits in one way into blocks $0^{k} 1$, so $\psi$ is a bijection onto $C_\infty$. The first $k + 1$ terms of $x$ fix the first $x_0 + \dots + x_k + k + 1$ terms of $\psi(x)$. So $\psi$ is continuous. Conversely, the first $k + 1$ terms of $\psi^{-1}(y)$ depend only on the part of $y$ up to its $(k + 1)$-th term $1$. Each $z \in C_\infty$ that agrees with $y$ on this part has the same first $k + 1$ blocks. So $\psi^{-1}$ is continuous.
:::

::: solution exr:cplt-alexandroff-paper
The note shows that a $G_\delta$ subset of a complete separable metric space is homeomorphic to a complete metric space. In the terms of this chapter, a $G_\delta$ subset of a Polish space is Polish. The proof of @thm:cplt-alexandrov uses no separability, and its result is the general form of Hausdorff. The result fails for $F_\sigma$ sets. The set $\mathbb{Q}$ is the countable union of the closed sets $\{ q \}$, so it is an $F_\sigma$ set of $\mathbb{R}$, and it is not completely metrizable by @prop:cplt-rationals.
:::

::: solution exr:cplt-weil-paper
Let $F$ be closed in a complete uniform space $X$; its entourages are the sets $U \cap (F \times F)$. Let $\mathcal{G}$ be a Cauchy filter on $F$. The sets $A \subseteq X$ that contain a member of $\mathcal{G}$ form a Cauchy filter on $X$, which converges to some $x$. Each neighbourhood of $x$ contains a member of $\mathcal{G}$, so it meets $F$, and $x \in \overline{F} = F$. So $\mathcal{G} \to x$ in $F$.

Let $A$ be complete, in a space whose topology is Hausdorff, and let $x \in \overline{A}$. The sets $N \cap A$, for $N$ a neighbourhood of $x$, are not empty and form a filter base on $A$. Its filter is a Cauchy filter: for an entourage $U$, take a symmetric $V$ with $V \circ V \subseteq U$, and then $(V[x] \cap A)^2 \subseteq U$. So it converges to some $a \in A$. If $a \ne x$, take disjoint neighbourhoods $N_a$ of $a$ and $N_x$ of $x$. The filter contains a set inside $N_a$ and the set $N_x \cap A$, so it contains their intersection, which is empty. This is not possible, so $x = a \in A$.
:::

::: solution exr:cplt-baire-thesis
1. $F_N$ is the intersection of the closed sets $\{ x : |f_m(x) - f_n(x)| \le \varepsilon \}$ with $m, n \ge N$. For each $x$ the sequence $f_n(x)$ converges, so it is a Cauchy sequence, and $x \in F_N$ for some $N$.
2. The set $O_\varepsilon$ is open. Let $W$ be nonempty and open. By @exr:cplt-open-baire, $W$ is a Baire space, and it is the union of the sets $W \cap F_N$, closed in $W$. If none had interior points, their complements in $W$ would be dense open sets of $W$ with an empty intersection. So some $W \cap F_N$ contains a nonempty open set, which lies in the interior of $F_N$. So $W$ meets $O_\varepsilon$. Let $x$ lie in the interior $G$ of $F_N$. For $y \in G$ let $m \to \infty$ in $|f_m(y) - f_N(y)| \le \varepsilon$; then $|f(y) - f_N(y)| \le \varepsilon$. Since $f_N$ is continuous, there is a neighbourhood $G' \subseteq G$ of $x$ with $|f_N(y) - f_N(x)| < \varepsilon$ on $G'$. On $G'$ we get $|f(y) - f(x)| \le 3 \varepsilon$.
3. At a point of $\bigcap_k O_{1/k}$, for each $k$ the function $f$ varies by at most $3/k$ on a neighbourhood. So $f$ is continuous there. The set is a countable intersection of dense open sets, so it is dense.
:::
