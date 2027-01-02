---
title: The coincidence theorem
---

For separable metric spaces the three dimensions $\operatorname{ind}$, $\operatorname{Ind}$ and $\dim$ are equal. This section proves it in four steps, through compact spaces and a compactification that keeps $\dim$.

## Step 1: ind equals Ind

All spaces are separable metric, so they are normal and all three dimensions are defined.

::: lemma lem:indd-ind-eq-ind (ind equals Ind) {lean="none: (new) Mathlib has no large inductive dimension"}
Let $X$ be a separable metric space. Then $\operatorname{ind} X = \operatorname{Ind} X$.
:::

::: proof
By @prop:indd-ind-le-ind, $\operatorname{ind} X \le \operatorname{Ind} X$. We prove by induction on $n \ge -1$ that $\operatorname{ind} X \le n$ implies $\operatorname{Ind} X \le n$. For $n = -1$, $X$ is empty. Let $n \ge 0$, and let $A \subseteq V$ with $A$ closed and $V$ open. By @thm:indd-first-separation there is a partition $L$ between $A$ and $X \setminus V$ with $\operatorname{ind} L \le n - 1$, and $X \setminus L = U \cup W$ with $A \subseteq U$ and $X \setminus V \subseteq W$. Then $A \subseteq U \subseteq V$, and $\partial U \subseteq L$ by @lem:indd-boundary. So $\operatorname{ind} \partial U \le n - 1$ by @lem:indd-subspace, and the induction hypothesis for the separable metric space $\partial U$ gives $\operatorname{Ind} \partial U \le n - 1$. So $\operatorname{Ind} X \le n$.
:::

## Step 2: dim is at most ind

::: lemma lem:indd-dim-le-ind (dim is at most ind) {lean="none: (new) Mathlib has no covering dimension"}
Let $X$ be a separable metric space. Then $\dim X \le \operatorname{ind} X$.
:::

::: proof
Let $\operatorname{ind} X \le n$. If $n = -1$, then $X = \varnothing$ and $\dim X = -1$. Let $n \ge 0$. By @prop:indd-partitions with $k = n + 1$, each $n + 1$ pairs of disjoint closed sets have partitions with empty intersection. By @thm:covd-partitions, $\dim X \le n$.
:::

## Step 3: ind is at most dim for compact spaces

A partition is the zero set of a function with prescribed values on the two sets. We keep the convention $d(x, \varnothing) = 1$.

::: lemma lem:indd-partition-function (Partitions as zero sets) {lean="none: Mathlib has no partition between two sets; not yet tied"}
Let $X$ be a metric space, $C$ and $D$ disjoint closed sets, and $L$ a partition between them with $X \setminus L = U \cup W$ as in @def:indd-partition. Put $\sigma(y) = d(y, X \setminus W) - d(y, X \setminus U)$. Then $\sigma$ is continuous, $\sigma < 0$ on $U$, $\sigma > 0$ on $W$ and $\sigma = 0$ on $L$. The function
$$ g(y) = \frac{\sigma(y)}{\lvert \sigma(y) \rvert + d(y, C \cup D)} $$
is continuous with values in $[-1, 1]$, $g = -1$ on $C$, $g = 1$ on $D$ and $g^{-1}(0) = L$.
:::

::: proof
Let $y \in U$. Then $y \in X \setminus W$, so $d(y, X \setminus W) = 0$. Since $U$ is open, $y \notin \overline{X \setminus U}$, so $d(y, X \setminus U) > 0$. So $\sigma(y) < 0$. In the same way $\sigma > 0$ on $W$. A point of $L$ lies in $X \setminus W$ and in $X \setminus U$, so $\sigma = 0$ there. The denominator of $g$ is positive: off $L$ because $\sigma \ne 0$, and on $L$ because $L$ misses the closed set $C \cup D$. So $g$ is continuous, $\lvert g \rvert \le 1$, and $g$ has the sign of $\sigma$, so $g^{-1}(0) = L$. On $C \subseteq U$ we get $g = \sigma / \lvert \sigma \rvert = -1$, and on $D$ we get $g = 1$.
:::

The proof of the next lemma uses the Baire category theorem in a space of functions. Hurewicz and Wallman reach the result by another route [@hurewicz1941, Chapter V, Theorem V 8].

::: lemma lem:indd-compact (Compact spaces) {lean="none: (new) Mathlib has no covering dimension"}
Let $X$ be a compact metric space. Then $\operatorname{ind} X \le \dim X$.
:::

::: proof
We prove by induction on $n \ge -1$ that each compact metric space $X$ with $\dim X \le n$ has $\operatorname{ind} X \le n$. A nonempty space has $\dim X \ge 0$, so $n = -1$ is clear. For $n = 0$ this is @prop:indd-zero, part 2, with @prop:indd-ind-le-ind. Let $n \ge 1$, and assume the claim for $n - 1$.

Let $x \in X$ and $V \ni x$ open. If $V = X$, then $U = X$ has $\partial U = \varnothing$, so let $V \ne X$. Put $A = \{ x \}$ and $B = X \setminus V$. Let $\mathcal{F}$ be the set of the continuous $f \colon X \to [-1, 1]$ with $f(x) = -1$ and $f = 1$ on $B$, with the metric $\lVert f - g \rVert = \max_X \lvert f - g \rvert$. It is not empty: $\frac{d(y, A) - d(y, B)}{d(y, A) + d(y, B)}$ lies in it. It is complete: a Cauchy sequence converges uniformly, the limit is continuous by @thm:nsp-uniform-limit, and the conditions on $A$ and $B$ pass to the limit.

For $f \in \mathcal{F}$ put $U_f = \{ f < 0 \}$ and $L_f = f^{-1}(0)$. Then $x \in U_f$, $\overline{U_f} \subseteq \{ f \le 0 \} \subseteq V$, and $\partial U_f \subseteq L_f$. We find $f$ with $\dim L_f \le n - 1$. Then $L_f$ is compact, the induction hypothesis gives $\operatorname{ind} L_f \le n - 1$, and so $\operatorname{ind} \partial U_f \le n - 1$ by @lem:indd-subspace. As $x$ and $V$ are arbitrary, this proves $\operatorname{ind} X \le n$.

Basic pairs. The space $X$ is compact, so it is a Lindelöf space, and as a metric space it has a countable base $\mathcal{W}$ (@thm:sax-second-countable). A basic pair is a pair $(C, D)$ of disjoint sets, each the closure of a finite union of members of $\mathcal{W}$; the empty union is allowed. There are countably many basic pairs, so countably many $n$-tuples $\tau = ((C_1, D_1), \dots, (C_n, D_n))$ of them. For such $\tau$, let $\mathcal{G}_\tau$ be the set of the $f \in \mathcal{F}$ for which there are continuous $f_1, \dots, f_n \colon X \to [-1, 1]$ with $f_i = -1$ on $C_i$, $f_i = 1$ on $D_i$, and
$$ f^{-1}(0) \cap f_1^{-1}(0) \cap \dots \cap f_n^{-1}(0) = \varnothing . $$

$\mathcal{G}_\tau$ is open in $\mathcal{F}$. Let $f \in \mathcal{G}_\tau$ with $f_1, \dots, f_n$, and let $K = \bigcap_i f_i^{-1}(0)$. If $K = \varnothing$, then $\mathcal{G}_\tau = \mathcal{F}$. Otherwise $K$ is compact and $f \ne 0$ on $K$, so $m = \min_K \lvert f \rvert > 0$. Each $g \in \mathcal{F}$ with $\lVert g - f \rVert < m$ has $g \ne 0$ on $K$, so $g \in \mathcal{G}_\tau$ with the same $f_i$.

$\mathcal{G}_\tau$ is dense in $\mathcal{F}$. Let $f \in \mathcal{F}$ and $0 < \varepsilon \le 1$. The sets $P = \{ f \le -\varepsilon/2 \}$ and $Q = \{ f \ge \varepsilon/2 \}$ are closed and disjoint. Since $\dim X \le n$, @thm:covd-partitions gives partitions $L, L_1, \dots, L_n$ between $P$ and $Q$, $C_1$ and $D_1$, $\dots$, $C_n$ and $D_n$, with $L \cap L_1 \cap \dots \cap L_n = \varnothing$. By @lem:indd-partition-function there are $f_i$ with $f_i = -1$ on $C_i$, $f_i = 1$ on $D_i$ and $f_i^{-1}(0) = L_i$. Write $X \setminus L = U \cup W$ with $P \subseteq U$ and $Q \subseteq W$, let $\sigma$ be as in @lem:indd-partition-function, and $R = P \cup Q$. Put
$$ a(y) = \frac{\varepsilon \, \sigma(y)}{\lvert \sigma(y) \rvert + d(y, R)} , \qquad \lambda(y) = \min \Big( 1, \max \Big( 0, \frac{\lvert f(y) \rvert - \varepsilon/2}{\varepsilon/2} \Big) \Big) , $$
and $g = \lambda f + (1 - \lambda) a$. As in @lem:indd-partition-function, $a$ is continuous, $\lvert a \rvert \le \varepsilon$, $a^{-1}(0) = L$, $a = -\varepsilon$ on $P$ and $a = \varepsilon$ on $Q$. The function $\lambda$ is continuous, $\lambda = 0$ where $\lvert f \rvert \le \varepsilon/2$, and $\lambda = 1$ where $\lvert f \rvert \ge \varepsilon$.

1. $g \in \mathcal{F}$. It is continuous with values in $[-1, 1]$, as a convex combination of $f$ and $a$. At $x$ and on $B$, $\lvert f \rvert = 1 \ge \varepsilon$, so $\lambda = 1$ and $g = f$ there.
2. $\lVert g - f \rVert \le 2 \varepsilon$. We have $g - f = (1 - \lambda)(a - f)$. Where $\lambda < 1$, $\lvert f \rvert < \varepsilon$, so $\lvert a - f \rvert < 2 \varepsilon$.
3. $g^{-1}(0) = L$. Where $\lvert f \rvert \le \varepsilon/2$, $g = a$, which vanishes exactly on $L$. Where $\lvert f \rvert > \varepsilon/2$, the point lies in $P$ or in $Q$, and $f$ and $a$ are both negative or both positive. So $g \ne 0$ there, and such points are not in $L$, since $L \cap R = \varnothing$.

So $g^{-1}(0) \cap \bigcap_i f_i^{-1}(0) = L \cap L_1 \cap \dots \cap L_n = \varnothing$, and $g \in \mathcal{G}_\tau$.

The Baire category theorem. By @thm:baire-category, the countable intersection $\mathcal{G}$ of the sets $\mathcal{G}_\tau$ is dense in $\mathcal{F}$, so it is not empty. Let $f \in \mathcal{G}$. We show $\dim L_f \le n - 1$ by @thm:covd-partitions. Let $(E_1, F_1), \dots, (E_n, F_n)$ be pairs of disjoint closed sets of $L_f$. They are compact. Choose $\delta > 0$ with $d(E_i, F_i) > \delta$ when $E_i$ and $F_i$ are both nonempty. Cover $E_i$ by finitely many members of $\mathcal{W}$ that meet $E_i$ and have diameter less than $\delta/3$, and let $C_i$ be the closure of their union. Do the same for $F_i$ to get $D_i$. Each point of $C_i$ is within $\delta/3$ of $E_i$, and each point of $D_i$ within $\delta/3$ of $F_i$, so $C_i \cap D_i = \varnothing$. So $\tau = ((C_i, D_i))_i$ is an $n$-tuple of basic pairs, and $f \in \mathcal{G}_\tau$ with some $f_1, \dots, f_n$.

Put $M_i = L_f \cap f_i^{-1}(0)$. Then $L_f \setminus M_i$ is the union of the disjoint sets $L_f \cap \{ f_i < 0 \}$ and $L_f \cap \{ f_i > 0 \}$, open in $L_f$, which contain $E_i \subseteq C_i$ and $F_i \subseteq D_i$. So $M_i$ is a partition between $E_i$ and $F_i$ in $L_f$, and $M_1 \cap \dots \cap M_n = L_f \cap \bigcap_i f_i^{-1}(0) = \varnothing$. By @thm:covd-partitions, $\dim L_f \le n - 1$.
:::

## Step 4: a compactification with the same dim

A compactification in the sense of @def:stch-compactification is metric when the compact space is metrizable.

::: theorem thm:indd-compactification (A compactification that keeps dim) {lean="none: (new) Mathlib has no covering dimension"}
Let $X$ be a separable metric space with $\dim X \le n$. Then $X$ has a compactification $\widetilde{X}$ that is a compact metric space with $\dim \widetilde{X} \le n$.
:::

::: proof
Let $X \ne \varnothing$. A metric on $X$ is compatible when it gives the topology of $X$, and totally bounded when for each $\eta > 0$ the space is a finite union of sets of diameter less than $\eta$.

A first metric. By @thm:metz-urysohn, $X$ embeds in $[0, 1]^{\mathbb{N}}$, which has a compatible metric (@thm:metz-countable-product) and is compact (@thm:cpt-countable-product). A subspace of a compact metric space is totally bounded. So $X$ has a compatible totally bounded metric $d_0$.

Changing the metric. Let $k \ge 1$, and let $d_{k-1}$ be a compatible totally bounded metric. Then $X$ is a finite union of open $d_{k-1}$-balls of radius $2^{-k}$. Since $\dim X \le n$, this cover has a finite open refinement $\mathcal{V}_k = (V_1, \dots, V_r)$ of order at most $n$ (@def:covd-dim); write $r = r_k$. Put $\varphi_i(y) = d_{k-1}(y, X \setminus V_i)$. Each $y$ lies in some open $V_i$, so $s = \sum_i \varphi_i > 0$. Put $\psi_i = \varphi_i / s$ and
$$ d_k(y, z) = d_{k-1}(y, z) + 2^{-k} \max_i \lvert \psi_i(y) - \psi_i(z) \rvert . $$
This is a metric. It is compatible: $d_k \ge d_{k-1}$, and the $\psi_i$ are continuous. It is totally bounded. Let $\eta > 0$. Cut $X$ into finitely many sets of $d_{k-1}$-diameter less than $\eta/2$. Then cut each of them by the finitely many cubes of side $2^{k-2} \eta$ that cover $[0, 1]^r$, according to where $(\psi_1, \dots, \psi_r)$ lies.

Two properties of $\mathcal{V}_k$ follow. If $d_k(y, z) < 2^{-k} / r_k$, choose $i$ with $\psi_i(y) \ge 1/r_k$; then $\psi_i(z) > 0$, so $z \in V_i$. So each $d_k$-ball of radius $\lambda_k = 2^{-k} / r_k$ lies in a member of $\mathcal{V}_k$. Each $V_i$ lies in a $d_{k-1}$-ball of radius $2^{-k}$, so its $d_k$-diameter is at most $2 \cdot 2^{-k} + 2^{-k}$.

The limit metric. Put $d = \lim_k d_k$. The sequence increases and $d_k \le d_{k-1} + 2^{-k}$, so $d_k \le d \le d_k + 2^{-k}$ for each $k$, and $d$ is a metric. It is compatible: $d \ge d_0$, and if $y_m \to y$ in $X$, then $\limsup_m d(y_m, y) \le \limsup_m d_k(y_m, y) + 2^{-k} = 2^{-k}$ for each $k$. It is totally bounded, since $d \le d_k + 2^{-k}$. Each $d$-ball of radius $\lambda_k$ lies in a member of $\mathcal{V}_k$, and each member of $\mathcal{V}_k$ has $d$-diameter at most $2^{2-k}$.

The completion. Let $\widetilde{X}$ be the completion of $(X, d)$ (@def:cmpl-completion, @thm:cmpl-completion-exists). It is totally bounded, since $X$ is dense in it, and complete, so it is compact (@cor:cpt-closed-totally-bounded). So $\widetilde{X}$ is a metric compactification of $X$. For an open $V \subseteq X$ put $\operatorname{Ex}(V) = \widetilde{X} \setminus \overline{X \setminus V}$, with the closure in $\widetilde{X}$. It is open, and $\operatorname{Ex}(V) \cap X = V$, since $V$ is open in $X$. We have $\operatorname{Ex}(V \cap V') = \operatorname{Ex}(V) \cap \operatorname{Ex}(V')$, since the closure of a union of two sets is the union of the closures, and $\operatorname{Ex}(\varnothing) = \varnothing$, since $X$ is dense. Each point of the open set $\operatorname{Ex}(V)$ is a limit of points of $\operatorname{Ex}(V) \cap X = V$, so $\operatorname{Ex}(V)$ and $V$ have the same diameter.

The family $(\operatorname{Ex}(V_1), \dots, \operatorname{Ex}(V_{r_k}))$ has order at most $n$: an intersection of $n + 2$ of its members with distinct indices is $\operatorname{Ex}$ of the intersection of the matching $V_i$, which is empty. It covers $\widetilde{X}$: for $p \in \widetilde{X}$ choose $y \in X$ with $d(p, y) < \lambda_k/2$, and $V_i \supseteq B(y, \lambda_k)$. The ball $B(p, \lambda_k/2)$ of $\widetilde{X}$ meets $X$ only inside $B(y, \lambda_k) \subseteq V_i$, so it misses $X \setminus V_i$, and $p \in \operatorname{Ex}(V_i)$.

$\dim \widetilde{X} \le n$. Let $\mathcal{O}$ be a finite open cover of $\widetilde{X}$, and $\mu$ a Lebesgue number of it (@thm:cpt-lebesgue-number). Choose $k$ with $2^{2-k} < \mu$. Each nonempty $\operatorname{Ex}(V_i)$ has diameter at most $2^{2-k}$, so it lies in the ball $B(p, \mu)$ around any of its points $p$, and so in a member of $\mathcal{O}$. So the cover $(\operatorname{Ex}(V_i))_i$ is a finite open refinement of $\mathcal{O}$ of order at most $n$.
:::

## The theorem

::: theorem thm:indd-coincidence (The coincidence theorem) {lean="none: (new) Mathlib has no large inductive dimension and no covering dimension"}
For each separable metric space $X$,
$$ \operatorname{ind} X = \operatorname{Ind} X = \dim X . $$
:::

::: proof
By @lem:indd-ind-eq-ind, $\operatorname{ind} X = \operatorname{Ind} X$, and by @lem:indd-dim-le-ind, $\dim X \le \operatorname{ind} X$. It remains to show $\operatorname{ind} X \le \dim X$, and we may let $\dim X = n$ be finite. By @thm:indd-compactification, $X$ lies in a compact metric space $\widetilde{X}$ with $\dim \widetilde{X} \le n$. By @lem:indd-subspace and @lem:indd-compact,
$$ \operatorname{ind} X \le \operatorname{ind} \widetilde{X} \le \dim \widetilde{X} \le n . $$
:::

Separability enters at two places. It gives the countable bases behind @prop:indd-zero and the sum theorem, through the Lindelöf property. It gives the totally bounded metric of @thm:indd-compactification, through the embedding in $[0, 1]^{\mathbb{N}}$, and so brings the proof to compacta. The compacta of @lem:indd-compact are separable anyway. There separability gives the countably many basic pairs, so that the Baire category theorem applies.

::: corollary cor:indd-partitions-converse (Partitions characterize dimension) {lean="none: (new) Mathlib has no covering dimension"}
Let $n \ge 0$. A separable metric space $X$ has $\operatorname{ind} X \le n$ exactly when each $n + 1$ pairs of disjoint closed sets have partitions with empty intersection.
:::

::: proof
One direction is @prop:indd-partitions. For the other, @thm:covd-partitions gives $\dim X \le n$, and @thm:indd-coincidence gives $\operatorname{ind} X \le n$.
:::

::: example ex:indd-irrationals-compact (A compactification of the irrationals)
The set $\mathbb{P}$ of the irrationals has $\operatorname{ind} \mathbb{P} = 0$: the intervals with rational ends give a base of clopen sets. By @thm:indd-universal-zero, there is an embedding $e \colon \mathbb{P} \to C$. The closure $K$ of $e(\mathbb{P})$ in $C$ is compact, it has $\operatorname{ind} K \le 0$ as a subspace of $C$, and $e(\mathbb{P})$ is dense in it. So $K$ is a zero-dimensional metric compactification of $\mathbb{P}$, as @thm:indd-compactification promises. The compactification $[0, 1]$ of $\mathbb{P} \cap (0, 1)$ does not keep the dimension.
:::

@fig:indd-compare collects the results of the chapter.

::: figure fig:indd-compare {fig=g27-indd-compare width=0.9}
The three dimensions and the results that join them. For normal spaces, $\operatorname{ind} \le \operatorname{Ind}$, and $\operatorname{Ind} \le 0$ exactly when $\dim \le 0$. For separable metric spaces, all three are equal. Each arrow carries the inequality or the equivalence that it stands for.
:::

::: check chk:indd-coincidence
1. Why is $\dim \mathbb{Q}^2 = 0$?
2. In @lem:indd-compact, why is $\overline{U_f} \subseteq V$?
3. Where does the proof of @thm:indd-compactification use that $\dim X \le n$?
:::
