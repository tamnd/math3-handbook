---
title: Solutions
---

## Check yourself

::: answer chk:fil-sequences
1. Yes, to the first infinite ordinal $\omega$. A neighbourhood of $\omega$ contains an interval $(\beta, \omega]$ with $\beta$ finite, and it holds each $n > \beta$.
2. Yes. It is first countable by @exr:sax-well-ordered-1c, and so it is sequential by @prop:fil-first-countable-sequential.
3. In $X$ each sequence converges to each point, since $X$ is the only nonempty open set. So a sequentially closed set that holds a point $a$ holds each limit of the constant sequence $a$, and that is each point. The sequentially closed sets are $\emptyset$ and $X$, which are the closed sets, so $X$ is sequential.
:::

::: answer chk:fil-nets
1. Yes: two open intervals about $0$ meet in an open interval about $0$, which is an upper bound. It is not totally ordered, since $(-1, 2)$ and $(-2, 1)$ do not contain each other.
2. Yes. For $n_0 \ge 1$, each $t \ge n_0$ has $\lfloor t \rfloor \ge n_0$. The subnet does not converge, since $y_t = \lfloor t \rfloor$ is not bounded.
3. The point $x_{d_0}$ lies in $X$, and $X$ is a neighbourhood of $x$.
:::

::: answer chk:fil-filters
1. Yes: $[x, x + \varepsilon) \cap [x, x + \delta) = [x, x + \min(\varepsilon, \delta))$. These sets form a neighbourhood basis at $x$ in the Sorgenfrey line, so they generate the neighbourhood filter of $x$ in $\mathbb{R}_{\ell}$.
2. No to both. For a point $x$, the neighbourhood $(x - 1, x + 1)$ misses the member $(x + 1, \infty)$ of $\mathcal{F}$. So $x$ is not a cluster point, and so not a limit.
3. The intervals $[0, \delta)$ with $\delta > 0$. Each is in $f(\mathcal{N}(0))$, since $f^{-1}([0, \delta)) = (-\sqrt{\delta}, \sqrt{\delta})$. A member $B$ has $f^{-1}(B) \supseteq (-\varepsilon, \varepsilon)$ for some $\varepsilon$, so $B \supseteq [0, \varepsilon^2)$.
:::

::: answer chk:fil-nets-filters
1. The tails are the sets $[\beta, \omega_1)$ with $\beta < \omega_1$, so the filter of tails is the family of the sets $A \subseteq [0, \omega_1]$ that contain some $[\beta, \omega_1)$. It converges to $\omega_1$, since a neighbourhood of $\omega_1$ contains an interval $(\gamma, \omega_1] \supseteq [\gamma + 1, \omega_1)$.
2. The tails from that index on are $\{ a \}$, and each tail holds $a$. So the filter of tails is the principal ultrafilter at $a$, the family of the sets that hold $a$.
3. For example $(0, (-1, 1))$, since $(-1, 1)$ is a neighbourhood of $0$ that lies in $(-2, 2)$.
:::

::: answer chk:fil-ultrafilters
1. No. View $\mathcal{U}$ as the filter of the sets $B \subseteq \mathbb{R}$ with $B \cap \mathbb{N} \in \mathcal{U}$, the image of $\mathcal{U}$ under the inclusion. A point $x$ has a neighbourhood $N$ with $N \cap \mathbb{N}$ finite, and a nonprincipal ultrafilter contains no finite set. So $N \notin \mathcal{U}$. Statement 3 fails, as it must, since $\mathbb{R}$ is not compact.
2. The principal ones. In a discrete space $\{ x \}$ is a neighbourhood of $x$, so $\mathcal{U} \to x$ exactly when $\{ x \} \in \mathcal{U}$, that is, when $\mathcal{U}$ is the principal ultrafilter at $x$.
3. The point $x$ lies in the closure of the chosen square $Q$, and the closure has the diameter $\sqrt{2} \cdot 2^{-k}$. So each point of $Q$ is within the distance $\sqrt{2} \cdot 2^{-k} < r$ of $x$.
:::

## Exercises

::: solution exr:fil-directed-which
1. Yes, as each totally ordered set.
2. No. The sets $\{ 1, 2 \}$ and $\{ 3 \}$ have no upper bound with at most two elements.
3. No. The sets $(0, 1)$ and $(2, 3)$ have no nonempty open set inside both.
4. Yes. The relation is reflexive and transitive, and $x$ or $y$, whichever has the larger absolute value, is an upper bound of both. It is not antisymmetric, since $1 \le -1$ and $-1 \le 1$.
:::

::: solution exr:fil-tails
1. The sets that contain $\{ 1/m : m \ge n \}$ for some $n$. It converges to $0$.
2. The principal filter $\langle \{ 5 \} \rangle$ of the sets that hold $5$. It converges to $5$.
3. Each tail is $\{ 0, 1 \}$, so the filter is $\langle \{ 0, 1 \} \rangle$. It does not converge: the neighbourhood $(-\tfrac12, \tfrac12)$ of $0$ does not contain $\{ 0, 1 \}$, and $(\tfrac12, \tfrac32)$ does the same for $1$, and other points have neighbourhoods that miss both. The points $0$ and $1$ are its cluster points.
:::

::: solution exr:fil-finite-nbhd
The least open set about $a$ is $\{ a \}$, about $b$ it is $\{ a, b \}$, and about $c$ it is $X$. So $\mathcal{N}(a) = \langle \{ a \} \rangle$, $\mathcal{N}(b) = \langle \{ a, b \} \rangle$ and $\mathcal{N}(c) = \langle X \rangle = \{ X \}$. The principal ultrafilter at $a$ is $\langle \{ a \} \rangle$. It contains all three filters, so it converges to $a$, to $b$ and to $c$. This agrees with @thm:fil-closure-filters, since $X$ is not a Hausdorff space.
:::

::: solution exr:fil-open-nets
Let $U$ be open and $x_d \to x \in U$. Then $U$ is a neighbourhood of $x$, so the net is eventually in $U$. Conversely, let $U$ not be open. Then some $x \in U$ has no neighbourhood inside $U$, so each $N \in \mathcal{N}(x)$ holds a point $x_N \notin U$. As in @thm:fil-closure-nets, $x_N \to x$, and the net is never in $U$.

Let $f \colon X \to Y$ keep the limits of nets, and let $V$ be open in $Y$. If $x_d \to x \in f^{-1}(V)$, then $f(x_d) \to f(x) \in V$, so $f(x_d)$ is eventually in $V$, and $x_d$ is eventually in $f^{-1}(V)$. So $f^{-1}(V)$ is open, and $f$ is continuous.
:::

::: solution exr:fil-unique-limit
Let $x_d \to x$ and $x_d \to y$ with $x \ne y$ in a Hausdorff space. Take disjoint open sets $U \ni x$ and $V \ni y$. The net is eventually in $U$ and eventually in $V$, so it is eventually in $U \cap V = \emptyset$, which is false.

In $\mathbb{R}_c$, a neighbourhood $N$ of $0$ and a neighbourhood $M$ of $1$ contain open sets with countable complements, so $N \cap M$ is not empty. Choose $z_{(N, M)} \in N \cap M$. As in the proof of @thm:fil-hausdorff-nets, this net indexed by $\mathcal{N}(0) \times \mathcal{N}(1)$ converges to $0$ and to $1$.
:::

::: solution exr:fil-image-ultra
The image $f(\mathcal{U})$ is a filter by @eq:fil-image-filter. Let $B \subseteq Y$. Since $\mathcal{U}$ is an ultrafilter, it contains $f^{-1}(B)$ or $X \setminus f^{-1}(B) = f^{-1}(Y \setminus B)$. So $f(\mathcal{U})$ contains $B$ or $Y \setminus B$. If $\mathcal{U}$ is the principal ultrafilter at $a$, then $B \in f(\mathcal{U})$ exactly when $a \in f^{-1}(B)$, that is, when $f(a) \in B$.
:::

::: solution exr:fil-riemann
1. Let $m_i$ be the midpoint of $[t_{i-1}, t_i]$ and $\Delta_i = t_i - t_{i-1}$. Then $\sum_i m_i \Delta_i = \sum_i \tfrac12 (t_i^2 - t_{i-1}^2) = \tfrac12$. So $|S(P) - \tfrac12| \le \sum_i |s_i - m_i| \Delta_i \le \sum_i \tfrac12 \Delta_i^2 \le \tfrac12 \max_i \Delta_i \sum_i \Delta_i = \tfrac12 \max_i \Delta_i$.
2. Let $\varepsilon > 0$, and let $P_0$ have all its intervals shorter than $2 \varepsilon$. A partition $Q \ge P_0$ has all the points of $P_0$, so its intervals are shorter too, and $|S(Q) - \tfrac12| < \varepsilon$ by part 1.
3. Each interval holds rational and irrational points. So after each partition $P$ there are two partitions with the points of $P$, one with rational tags and sum $1$, and one with irrational tags and sum $0$. If the net had a limit $L$, then from some $P_1$ on all sums would be within $\tfrac12$ of $L$, and the two partitions after $P_1$ would give $|1 - 0| < 1$.
:::

::: solution exr:fil-cocountable-net
The family $D$ is not empty, since $\emptyset \in D$, and the union of two countable sets is countable, so $D$ is directed. The point $x_C$ exists, since $[0, 1]$ is not countable. Let $y \in \mathbb{R}$ and let $U$ be an open set that holds $y$. Then $C_0 = \mathbb{R} \setminus U$ is countable. For $C \supseteq C_0$ the point $x_C$ is not in $C$, so not in $C_0$, and $x_C \in U$. So $x_C \to y$. With $y = 2$, the net is a net in $[0, 1]$ that converges to $2$, and so $2 \in \overline{[0, 1]}$ by @thm:fil-closure-nets.
:::

::: solution exr:fil-universal-sequence
Let $(x_n)$ be universal. If the sequence takes some value $a$ for infinitely many $n$, then the sequence is not eventually in $X \setminus \{ a \}$, so it is eventually in $\{ a \}$, and it is constant from some index on. Otherwise it takes each value finitely often, and we can choose indices $n_1 < n_2 < \dots$ whose values are all distinct. Let $A = \{ x_{n_1}, x_{n_3}, x_{n_5}, \dots \}$. The sequence is in $A$ at each $n_{2k+1}$, so it is not eventually in $X \setminus A$. It is outside $A$ at each $n_{2k}$, since the values are distinct, so it is not eventually in $A$. This contradicts universality.
:::

::: solution exr:fil-lean
In Mathlib the limit of a sequence is `Tendsto u atTop (𝓝 a)`, and `f ≤ 𝓟 s` says that $s \in \mathcal{U}$.

```lean
import Mathlib

open Filter Topology

example {X : Type*} [TopologicalSpace X] [T2Space X] (u : ℕ → X) (a b : X)
    (ha : Tendsto u atTop (𝓝 a)) (hb : Tendsto u atTop (𝓝 b)) : a = b :=
  tendsto_nhds_unique ha hb

example {X : Type*} [TopologicalSpace X] (s : Set X)
    (h : ∀ f : Ultrafilter X, (f : Filter X) ≤ 𝓟 s → ∃ x ∈ s, (f : Filter X) ≤ 𝓝 x) :
    IsCompact s :=
  isCompact_iff_ultrafilter_le_nhds.mpr h
```
:::

::: solution exr:fil-nets-filters-proof
1. Let $(x_{\varphi(e)})_{e \in E}$ be a subnet of $(x_d)_{d \in D}$, and let $T_d$ be a tail of the net. Some $e_0$ has $\varphi(e) \ge d$ for $e \ge e_0$, so the tail of the subnet at $e_0$ lies in $T_d$. So each set that contains a tail of the net contains a tail of the subnet.

2. Each tail $T_d$ of the net is in $\mathcal{G}$. Let $(d_1, A_1)$ and $(d_2, A_2)$ be in $E$, and let $d_3$ be an upper bound of $d_1$ and $d_2$. The set $A_1 \cap A_2 \cap T_{d_3}$ is in $\mathcal{G}$, so it is not empty, and it gives a $d \ge d_3$ with $x_d \in A_1 \cap A_2$. Then $(d, A_1 \cap A_2)$ is an upper bound in $E$. For $d_0 \in D$ the pair $(d_0, X)$ is in $E$, and each pair after it has its first entry after $d_0$. So $y$ is a subnet.

The tail of $y$ at $(d, A)$ lies in $A$, since a later pair $(d', A')$ has $x_{d'} \in A' \subseteq A$. It contains $A \cap T_d$, since for $d' \ge d$ with $x_{d'} \in A$ the pair $(d', A)$ is in $E$ and comes after $(d, A)$. Each $A \in \mathcal{G}$ meets $T_d$ for any $d$, so some $(d, A)$ is in $E$, and $A$ contains a tail of $y$. Each tail of $y$ contains a set $A \cap T_d$ of $\mathcal{G}$. So the filter of tails of $y$ is $\mathcal{G}$.
:::

::: solution exr:fil-compact-proof
Let $\mathcal{C}$ be a nonempty family of closed sets with the finite intersection property. The finite intersections of its members are not empty, and the intersection of two of them is a third. So they form a filter base. Let $\mathcal{U}$ be an ultrafilter that contains its filter (@thm:club-ultrafilter-exists). By statement 3, $\mathcal{U} \to x$ for some $x$, so $x$ is a cluster point of $\mathcal{U}$. Each $C \in \mathcal{C}$ is in $\mathcal{U}$, so $x \in \overline{C} = C$. Thus $x \in \bigcap \mathcal{C}$, and $X$ is compact by @thm:tcpt-fip. (The empty family has the intersection $X$, which is not empty unless $X = \emptyset$, and the empty space is compact.)
:::

::: solution exr:fil-universal-subnet
Let $\mathcal{F}$ be the filter of tails of a net. By @thm:club-ultrafilter-exists some ultrafilter $\mathcal{U}$ contains $\mathcal{F}$. By part 2 of @exr:fil-nets-filters-proof the net has a subnet with the filter of tails $\mathcal{U}$, and this subnet is universal.

Let $X$ be compact. The filter of tails of a universal net is an ultrafilter, so it converges by @thm:fil-compact-ultrafilters, and so does the net, by part 1 of @thm:fil-nets-filters. Conversely, let each universal net converge, and let $\mathcal{U}$ be an ultrafilter. The net of $\mathcal{U}$ has the filter of tails $\mathcal{U}$, so it is universal, and it converges. By part 3 of @thm:fil-nets-filters, $\mathcal{U}$ converges, and $X$ is compact by @thm:fil-compact-ultrafilters.
:::

::: solution exr:fil-arens
1. The sets $\emptyset$ and $X$ satisfy both conditions. A union of sets that satisfy them satisfies them, since each condition speaks of points of one set. If $U$ and $V$ satisfy them and $a_n \in U \cap V$, then each of $U$ and $V$ holds $a_{n, m}$ for all large $m$, and so does $U \cap V$. The same holds for $\infty$ and the points $a_n$.

2. An open set about $\infty$ holds some $a_n$, so it holds some $a_{n, m}$, and $\infty \in \overline{A}$. Let $(s_k)$ be a sequence in $A$. If infinitely many terms lie in one column $\{ a_{n, m} : m \ge 1 \}$, then the set $U$ of all points outside this column and other than $a_n$ is open, holds $\infty$, and misses these terms. Otherwise each column holds finitely many terms, and the set $U$ of all points that are not terms is open and holds $\infty$. In both cases the sequence is not eventually in $U$.

3. Let $F$ be sequentially closed. Each $a_{n, m}$ is isolated. If $a_n \notin F$, then $F$ holds only finitely many $a_{n, m}$, since otherwise these points form a sequence that converges to $a_n$. So $\{ a_n \} \cup \{ a_{n, m} : m \ge k \}$ misses $F$ for a large $k$, and it is open. If $\infty \notin F$, then $F$ holds only finitely many $a_n$, since a sequence of distinct points $a_n$ converges to $\infty$. Take $n_0$ above them. The set of $\infty$, of the $a_n$ with $n \ge n_0$, and of the $a_{n, m}$ with $n \ge n_0$ that are not in $F$ is open, and it misses $F$. So $X \setminus F$ is a neighbourhood of each of its points, and $F$ is closed.

4. If $X$ were first countable, then by @thm:sax-sequence-lemma a sequence of $A$ would converge to $\infty$, against part 2.
:::

::: solution exr:fil-product-convergence
1. Each $p_i$ is continuous, so $x_d \to x$ gives $p_i(x_d) \to p_i(x)$ by @thm:fil-continuity-nets. Conversely, a neighbourhood of $x$ contains a basic open set $\prod_i U_i$ with $U_i = X_i$ for $i$ outside a finite set $K$. For each $k \in K$ some $d_k$ has $p_k(x_d) \in U_k$ for $d \ge d_k$. A common upper bound $d_0$ of the finitely many $d_k$ gives $x_d \in \prod_i U_i$ for $d \ge d_0$.
2. One direction is part 2 of @thm:fil-closure-filters. Conversely, for the basic open set above, each $U_k$ is in $\mathcal{N}(p_k(x)) \subseteq p_k(\mathcal{F})$, so $p_k^{-1}(U_k) \in \mathcal{F}$, and $\prod_i U_i = \bigcap_{k \in K} p_k^{-1}(U_k)$ is in $\mathcal{F}$. Each neighbourhood of $x$ contains such a set, so $\mathcal{N}(x) \subseteq \mathcal{F}$.
:::

::: solution exr:fil-moore-smith
Moore and Smith take a set of indices with a transitive relation in which any two indices have a common successor. This is @def:fil-directed-set without the reflexive property, which the theory of limits does not use.

For the Cauchy test, let $x_d \to L$. For $\varepsilon > 0$ some $d_0$ has $|x_d - L| < \varepsilon / 2$ for $d \ge d_0$, and then $|x_d - x_e| < \varepsilon$ for $d, e \ge d_0$. Conversely, choose $d_1 \le d_2 \le \dots$ such that $|x_d - x_e| < 1/k$ for $d, e \ge d_k$; take $d_{k+1}$ as an upper bound of $d_k$ and an index that works for $1/(k + 1)$. The sequence $x_{d_k}$ is a Cauchy sequence, so it has a limit $L$, as $\mathbb{R}$ is complete. For $d \ge d_k$ and $j \ge k$, both $d$ and $d_j$ come after $d_k$, so $|x_d - x_{d_j}| < 1/k$. Let $j \to \infty$: then $|x_d - L| \le 1/k$ for $d \ge d_k$, and $x_d \to L$.
:::

::: solution exr:fil-cartan
Cartan's filter is a family of nonempty sets that contains each superset of a member and the intersection of two members. This is @def:club-filter. A filter converges to $x$ when each neighbourhood of $x$ belongs to it, as in @def:fil-filter-limit.

Let $X$ be compact and $f \colon X \to Y$ continuous, and let $Z = f(X)$. Let $\mathcal{V}$ be an ultrafilter on $Z$. The sets $f^{-1}(B)$ with $B \in \mathcal{V}$ are not empty, since $f$ maps onto $Z$, and they are closed under intersections. So they form a filter base on $X$, and some ultrafilter $\mathcal{U}$ contains its filter. By @thm:fil-compact-ultrafilters, $\mathcal{U} \to x$ for some $x$. Then $f(\mathcal{U}) \to f(x)$ by part 2 of @thm:fil-closure-filters, applied to $f$ as a map into $Z$. Each $B \in \mathcal{V}$ has $f^{-1}(B) \in \mathcal{U}$, so $\mathcal{V} \subseteq f(\mathcal{U})$. Both are ultrafilters (@prop:fil-image-ultrafilter), and an ultrafilter is a maximal filter, so $\mathcal{V} = f(\mathcal{U})$ converges to $f(x)$. So each ultrafilter on $Z$ converges, and $Z$ is compact.
:::
