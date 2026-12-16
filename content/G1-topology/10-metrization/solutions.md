---
title: Solutions
---

## Check yourself

::: answer chk:metz-question
1. Yes. In a $T_1$ space each point is closed, so in a finite $T_1$ space each set is a finite union of closed points and is closed. Then each set is open, and the space is discrete. The discrete metric, with $d(x, y) = 1$ for $x \ne y$, is compatible.
2. No. A separable metrizable space is second countable by @prop:metz-necessary.
3. Yes. The subspace is regular by @prop:sax-products and first countable, with the basis $[q, q + 2^{-n}) \cap \mathbb{Q}$ at $q$. The union of these countable neighbourhood bases over the countably many points is a countable basis, so @thm:metz-urysohn applies.
:::

::: answer chk:metz-urysohn
1. The injectivity of $F$ in @lem:metz-embedding: the set $X \setminus \{ y \}$ must be open.
2. The discs $B$ of radius $1$ and $B'$ of radius $2$ about the origin form a good pair. The function $g(x) = \min(1, \max(0, 2 - |x|))$ is $1$ on $\overline{B}$ and $0$ outside $B'$, and it falls linearly between the two circles.
3. The Sorgenfrey line is not second countable (@prop:sax-sorgenfrey). A countable dense set does not give a countable basis outside metric spaces.
:::

::: answer chk:metz-products
1. The points differ only at coordinate $1$, so $D(x, y) = 2^{-1} = 1/2$.
2. Without it the series can diverge: in $\mathbb{R}^{\mathbb{N}}$ take $x = 0$ and $y_n = 4^n$. The bound $1$ also controls the tail of the series in the proof.
3. Yes. It is a one-point space, with the only metric.
:::

::: answer chk:metz-paracompact
1. Not in $\mathbb{R}$: each neighbourhood of $0$ meets all the intervals. In $\mathbb{R} \setminus \{ 0 \}$ the sets are $(-1/n, 1/n) \setminus \{ 0 \}$, and the neighbourhood of $x$ of radius $|x|/2$ meets the set for $n$ only when $1/n > |x|/2$. So the family is locally finite there.
2. Yes. The disc of radius $1$ about a point meets only the discs with centres at distance less than $2$, and there are finitely many such centres in $\mathbb{Z}^2$.
3. Part (b) needs, for two indices $\beta \ne \gamma$, that a centre for one index lies outside the set of the other. With the order, the centre $c'$ for the later index $\gamma$ is not in $U_\beta$, since $\gamma$ is its least index.
:::

::: answer chk:metz-nagata-smirnov
1. It is not discrete: each neighbourhood of a point meets infinitely many singletons. It is not σ-locally finite either. A locally finite family of singletons meets each compact interval $[-k, k]$ in finitely many points, so it is countable. A countable union of such families is countable, and $\mathbb{R}$ is not.
2. The family of all singletons. Each point has the neighbourhood $\{ x \}$, which meets one singleton, so the family is discrete and so locally finite. It is a basis.
3. The Hausdorff property. The two origins have no disjoint neighbourhoods.
:::

## Exercises

::: solution exr:metz-which
1. Not metrizable: two nonempty open sets of the cofinite topology on $\mathbb{R}$ meet, so the space is not Hausdorff.
2. Metrizable, by the discrete metric.
3. Metrizable, as a subspace of $\mathbb{R}$ (@ex:metz-first).
4. Not metrizable: it is not first countable at $\omega_1$ (@ex:metz-not-metrizable).
5. Metrizable, by the metric $D$ of @ex:metz-products.
:::

::: solution exr:metz-intervals
1. Locally finite. The neighbourhood $(x - 1/2, x + 1/2)$ meets $[n, n + 1]$ only when $x - 3/2 < n < x + 1/2$, which holds for at most two integers $n$.
2. Not locally finite. Each point $x$ lies in $(-n, n)$ for all $n > |x|$.
3. In $\mathbb{R}$ it is not locally finite, since each neighbourhood of $0$ holds infinitely many points $1/n$. In $\mathbb{R} \setminus \{ 0 \}$ it is: the neighbourhood of $x$ of radius $|x|/2$ holds $1/n$ only when $1/n > |x|/2$.
:::

::: solution exr:metz-cantor-metric
If $x$ and $y$ agree at the coordinates $0, \dots, k + 1$, then $D(x, y) \le \sum_{n \ge k + 2} 2^{-n} = 2^{-k-1} \le 2^{-k}$. If they differ at some coordinate $n \le k$, then $D(x, y) \ge 2^{-n} \ge 2^{-k}$. So $D(x, y) < 2^{-k}$ forces agreement at $0, \dots, k$. Then the ball $B_D(x, 2^{-k})$ contains the basic open set of the points that agree with $x$ at $0, \dots, k + 1$, and it lies in the basic open set of the points that agree with $x$ at $0, \dots, k$.
:::

::: solution exr:metz-compact
Let $X$ be compact Hausdorff. If $X$ is second countable, it is normal by @thm:sax-compact-normal, so regular, and @thm:metz-urysohn shows that it is metrizable. If $X$ is metrizable, it is a compact metric space, so it is separable by @prop:cpt-separable, and second countable by @prop:metz-necessary.
:::

::: solution exr:metz-manifold
A manifold $X$ is Hausdorff and second countable, so by @thm:metz-urysohn it is enough to show that it is regular. A Hausdorff space is a $T_1$ space. Let $W$ be open and $x \in W$. Take a chart $h \colon U \to h(U)$ with $x \in U$. The set $h(U \cap W)$ is open in $\mathbb{R}^n$, so it contains a closed ball $\overline{B}$ about $h(x)$. The set $K = h^{-1}(\overline{B})$ is compact, so it is closed in $X$ by @thm:tcpt-compact-closed. The set $V = h^{-1}(B)$, for the open ball $B$, is open in $U$, so open in $X$. Then $x \in V \subseteq \overline{V} \subseteq K \subseteq W$, and $X$ is regular by @prop:sax-regular-nbhd.
:::

::: solution exr:metz-two-origins
Let $q$ be the quotient map, and let $L_i = q(\mathbb{R} \times \{ i \})$. For an open $O \subseteq \mathbb{R}$, the preimage of $q(O \times \{ i \})$ is $(O \times \{ i \}) \cup ((O \setminus \{ 0 \}) \times \{ 1 - i \})$, which is open. So $q$ maps $O \times \{ i \}$ to an open set. Then $L_i$ is open, and $q$ restricted to $\mathbb{R} \times \{ i \}$ is a continuous open bijection onto $L_i$, so a homeomorphism. So the space is locally metrizable, and the images of the rational intervals in both copies form a countable basis. The two origins $q(0, 0)$ and $q(0, 1)$ have no disjoint neighbourhoods: neighbourhoods contain sets $q((-\varepsilon, \varepsilon) \times \{ 0 \})$ and $q((-\varepsilon', \varepsilon') \times \{ 1 \})$, and both contain $q(\delta, 0)$ for small $\delta > 0$. So the space is not Hausdorff and not metrizable. It is a $T_1$ space and second countable, and it is not regular, which is the condition of @thm:metz-urysohn that fails.
:::

::: solution exr:metz-sup-metric
Each term $\min(d_n, 1)/(n + 1)$ is symmetric and satisfies the triangle inequality, and so does their supremum, which is at most $1$. If $D'(x, y) = 0$, then $x_n = y_n$ for all $n$. So $D'$ is a metric.

Let $r > 0$, and choose $N$ with $1/(N + 1) < r$. If $d_n(x_n, y_n) < r/2$ for $n < N$, then the terms with $n < N$ are less than $r/2$, and the terms with $n \ge N$ are at most $1/(N + 1)$. So $D'(x, y) \le \max(r/2, 1/(N + 1)) < r$, and the ball $B_{D'}(x, r)$ contains a basic open set about $x$. Conversely, let $x \in \prod_n U_n$ with $U_n = X_n$ outside a finite set $F$. Choose $0 < \varepsilon_n < 1$ with $B_{d_n}(x_n, \varepsilon_n) \subseteq U_n$ for $n \in F$, and let $r$ be the least of the numbers $\varepsilon_n / (n + 1)$. If $D'(x, y) < r$, then $\min(d_n(x_n, y_n), 1) < \varepsilon_n < 1$ for $n \in F$, so $y_n \in U_n$. The two topologies are equal, as in the proof of @thm:metz-countable-product.
:::

::: solution exr:metz-closed-paracompact
Let $A$ be closed in a paracompact space $X$, and let $(O_i \cap A)_i$ be a cover of $A$ by open sets of $A$, with each $O_i$ open in $X$. The sets $O_i$ and $X \setminus A$ form an open cover of $X$. Let $\mathcal{V}$ be a locally finite open refinement. A set $V \in \mathcal{V}$ that meets $A$ is not inside $X \setminus A$, so it lies in some $O_i$, and $V \cap A \subseteq O_i \cap A$. The sets $V \cap A$ with $V \in \mathcal{V}$ meeting $A$ are open in $A$ and cover $A$. A neighbourhood in $X$ that meets finitely many sets of $\mathcal{V}$ gives a neighbourhood in $A$ that meets finitely many sets $V \cap A$. So this refinement is locally finite.
:::

::: solution exr:metz-lean
Each theorem is an instance or a named theorem of Mathlib. Stone's theorem holds for every metric space, and Dieudonné's theorem for every paracompact Hausdorff space, so type class search finds them.

```lean
theorem metz_urysohn (X : Type*) [TopologicalSpace X] [T3Space X]
    [SecondCountableTopology X] : TopologicalSpace.MetrizableSpace X :=
  TopologicalSpace.metrizableSpace_of_t3_secondCountable X

theorem metz_stone (X : Type*) [MetricSpace X] : ParacompactSpace X :=
  inferInstance

theorem metz_dieudonne (X : Type*) [TopologicalSpace X] [ParacompactSpace X]
    [T2Space X] : NormalSpace X :=
  inferInstance

#print axioms metz_urysohn
#print axioms metz_stone
#print axioms metz_dieudonne
```

The last three lines print:

```text
'metz_urysohn' depends on axioms: [propext, Classical.choice, Quot.sound]
'metz_stone' depends on axioms: [propext, Classical.choice, Quot.sound]
'metz_dieudonne' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The proofs use `Classical.choice`. Rudin's proof of Stone's theorem uses a well-ordering of the index set, and so it uses the axiom of choice.
:::

::: solution exr:metz-partition
1. For each $x$ choose $i$ with $x \in U_i$. The space is regular by @thm:metz-paracompact-normal, so there is an open $W_x \ni x$ with $\overline{W_x} \subseteq U_i$. Let $\mathcal{W}$ be a locally finite open refinement of the cover $(W_x)$. For each $W \in \mathcal{W}$ choose an index $i(W)$ with $\overline{W} \subseteq U_{i(W)}$, and let $V_i$ be the union of the sets $W$ with $i(W) = i$. The sets $V_i$ are open and cover $X$. A neighbourhood that meets finitely many sets of $\mathcal{W}$ meets finitely many sets $V_i$, so $(V_i)$ is locally finite. By @lem:metz-closure-union, $\overline{V_i}$ is the union of the sets $\overline{W}$ with $i(W) = i$, so $\overline{V_i} \subseteq U_i$.
2. Step 1 gives $(V_i)$ with $\overline{V_i} \subseteq U_i$. Applied to $(V_i)$, it gives a locally finite open cover $(W_i)$ with $\overline{W_i} \subseteq V_i$. By @thm:ury-urysohn there is a continuous $\psi_i \colon X \to [0, 1]$ with $\psi_i = 1$ on $\overline{W_i}$ and $\psi_i = 0$ outside $V_i$. Then $\operatorname{supp} \psi_i \subseteq \overline{V_i} \subseteq U_i$, and the supports form a locally finite family by @lem:metz-closure-union. Near each point, $\psi = \sum_i \psi_i$ is a finite sum of continuous functions, so $\psi$ is continuous, and $\psi \ge 1$ since the sets $W_i$ cover $X$. The functions $\varphi_i = \psi_i / \psi$ form a partition of unity dominated by $(U_i)$.
:::

::: solution exr:metz-sigma-compact
Let $X = C_1 \cup C_2 \cup \dots$ with each $C_n$ compact. Each point $x$ has an open $W_x$ inside a compact set, and the closure of $W_x$ is compact. Indeed, a compact set is closed in a Hausdorff space, and a closed subset of a compact set is compact. Put $K_1 = C_1$. Given $K_n$, finitely many sets $W_x$ cover the compact set $K_n \cup C_{n + 1}$, and we let $K_{n + 1}$ be the union of their closures. Then $K_n$ lies in the interior of $K_{n + 1}$, and $C_{n + 1} \subseteq K_{n + 1}$, so the sets $K_n$ cover $X$.

Put $K_0 = K_{-1} = \emptyset$. Let $\mathcal{U}$ be an open cover. For $n \ge 1$, the set $A_n = K_n \setminus \operatorname{int} K_{n - 1}$ is compact, and it lies in the open set $O_n = \operatorname{int} K_{n + 1} \setminus K_{n - 2}$. Cover $A_n$ by finitely many sets $U \cap O_n$ with $U \in \mathcal{U}$. All these sets for all $n$ form an open refinement of $\mathcal{U}$, and they cover $X$, since each point lies in $A_n$ for the least $n$ with $x \in K_n$. Each $x$ lies in some $\operatorname{int} K_m$, and this open set misses $O_n$ when $n - 2 \ge m$. So it meets only the sets chosen for $n \le m + 1$, which are finitely many.
:::

::: solution exr:metz-long-line
The set $L_\alpha$ is the open ray below $(\alpha + 1, 0)$, so it is open in $L$, and its subspace topology is its order topology. It has the least element $(0, 0)$. It has no largest element and it is dense: above $(\beta, s)$ lies $(\beta, (1 + s)/2)$, and between $(\beta, s) < (\gamma, t)$ lies the midpoint of $s$ and $t$ if $\beta = \gamma$, and $(\beta, (1 + s)/2)$ if $\beta < \gamma$. The set $D$ of the points $(\beta, q)$ with $\beta \le \alpha$ and $q$ rational is countable, since $\alpha + 1$ is countable, and the same argument puts a point of $D$ between any two points. Least upper bounds exist: for a nonempty set $A$ with an upper bound, let $\gamma$ be the supremum of the first coordinates of the points of $A$. If no point of $A$ has first coordinate $\gamma$, the least upper bound is $(\gamma, 0)$. If some do, it is $(\gamma, s)$ with $s$ the supremum of their second coordinates, or $(\gamma + 1, 0)$ when this supremum is $1$; the upper bound of $A$ keeps $\gamma + 1 \le \alpha$ in that case.

The set $D \setminus \{ (0, 0) \}$ is a countable dense order without endpoints, and so is $\mathbb{Q} \cap (0, 1)$. By @thm:dfn-cantor there is an order isomorphism between them, and we extend it by $(0, 0) \mapsto 0$ to $\varphi \colon D \to \mathbb{Q} \cap [0, 1)$. Put $\Phi(p) = \sup \{ \varphi(d) : d \in D, d \le p \}$. Density of $D$ and of $\mathbb{Q}$, with least upper bounds on both sides, make $\Phi$ an order isomorphism of $L_\alpha$ onto $[0, 1)$. An order isomorphism maps open intervals to open intervals, so it is a homeomorphism of the order topologies. Each point $(\beta, s)$ of $L$ lies in $L_\beta$, so $L$ is locally metrizable.
:::

::: solution exr:metz-urysohn-paper
Urysohn assumes that the space is normal and has a countable basis. He takes the pairs of basis sets in which the closure of the first lies in the second. For each pair he takes the function of his lemma, which is $1$ on one set and $0$ outside the other. These are the good pairs of @thm:metz-urysohn. The countably many functions are the coordinates of a map into the Hilbert cube, and the separation of points from closed sets makes it an embedding. Regularity is enough because of the first step of the proof in Section 2. A second countable space is a Lindelöf space, and a regular Lindelöf space is normal (@thm:sax-lindelof-normal). Tychonoff made this remark in 1926.
:::

::: solution exr:metz-rudin-paper
Fix $n$, and let $\beta \ne \gamma$. Part (b) of the proof of @thm:metz-stone shows that each point of $V_{\beta, n}$ has distance more than $2^{-n}$ from each point of $V_{\gamma, n}$. Two points of the ball $B(x, 2^{-n-1})$ have distance less than $2^{-n}$, so this ball meets at most one set $V_{\alpha, n}$. So the family $\{ V_{\alpha, n} \}_\alpha$ is discrete. For each $m \ge 1$, apply the construction to the cover by balls of radius $1/m$. It gives a refinement that is the union of the discrete families $\{ V^{(m)}_{\alpha, n} \}_\alpha$ with $n \ge 1$. The proof of @prop:metz-metric-basis uses only that the refinement for $m$ covers $X$ and has sets inside balls of radius $1/m$. So the sets $V^{(m)}_{\alpha, n}$ form a basis, and it is the union of the countably many discrete families indexed by $m$ and $n$.
:::

::: solution exr:metz-bing-paper
Let $(F_s)_{s \in S}$ be a discrete family of closed sets in a metric space. A discrete family is locally finite, so for each $s$ the union $G_s$ of the sets $F_t$ with $t \ne s$ is closed by @lem:metz-closure-union. Also $F_s \cap G_s = \emptyset$, since a point of $F_s$ that lay in some $F_t$ would have no neighbourhood that meets only one set. For $x \in F_s$ put $r(x) = d(x, G_s)/3 > 0$, or $r(x) = 1$ when $G_s$ is empty, and let $U_s$ be the union of the balls $B(x, r(x))$ with $x \in F_s$. Suppose that $y \in U_s \cap U_t$ with $s \ne t$. Then $y \in B(x, r(x))$ for some $x \in F_s$ and $y \in B(x', r(x'))$ for some $x' \in F_t$; let $r(x) \ge r(x')$. Then $d(x, x') < 2 r(x)$. But $x' \in G_s$, so $d(x, x') \ge 3 r(x)$, which is false. So the sets $U_s$ are disjoint.

For normality, let $F$ and $G$ be disjoint closed sets. The family $\{ F, G \}$ is discrete: a point outside $F \cup G$ has the neighbourhood $X \setminus (F \cup G)$, a point of $F$ has $X \setminus G$, and a point of $G$ has $X \setminus F$. So there are disjoint open sets about $F$ and about $G$.
:::
