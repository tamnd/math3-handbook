---
title: Solutions
---

## Check yourself

::: answer chk:itma-opening
1. Add three intervals of length $\frac{1}{16}$ around the three points, for example $(2 - \frac{1}{32}, 2 + \frac{1}{32})$ around $2$. The total length is $\frac{3}{4} + \frac{3}{16} = \frac{15}{16} < 1$.
2. Let $p_n = (0, 1 - 2^{-n})$ for $n \ge 1$, and $p_0 = \emptyset$. A lower bound would contain the whole interval $(0, 1)$, and then its total length would be at least $1$.
3. For a given $g$ the function $g + 1$ is larger than $g$ at every place.
4. No three times. Under CH, $\aleph_1$ is the size of the continuum. So we can take the set of all reals, all sets with one point, and all functions.
:::

::: answer chk:itma-axiom
1. It is used when we say that $g = \bigcup G$ is a function. Two conditions of $G$ have a common extension, so they do not give two values at the same place.
2. It is at least $\aleph_6$, by part 3 of @prop:itma-bounds.
3. $\mathbb{Q}$ is a subset of $\mathbb{P}$, so it is countable, however many dense sets there are. For a countable $\mathbb{P}$ the lemma says nothing new, since we can take $\mathbb{Q} = \mathbb{P}$.
4. Yes. Let $a$ be one of the incompatible conditions. It has no extension but itself, so each dense set contains $a$. The filter $\{a, \mathbb{1}\}$ meets them all. The poset does not have the ccc, so the ccc is not necessary for such a filter.
:::

::: answer chk:itma-category-measure
1. There are uncountably many infinite lists of intervals with rational end points. So it can happen that no two of the $\aleph_1$ conditions have the same cover.
2. The union of the $N_\xi$ can be dense, for example if they are the sets $\{q\}$ with $q \in \mathbb{Q}$. Then no nonempty open set misses them all. In the proof, a condition with one $U$ and with $B_m \subseteq U$ could not promise to miss an $N_\xi$ that meets $B_m$.
3. The first, the third and the fourth are true. For the fourth, each open interval has $2^{\aleph_0} > \kappa$ points. The second one can be false: $X$ may contain $\mathbb{Q}$.
4. Then we know only that the two rests together are shorter than $2 (\varepsilon - \ell)$. The sum $\ell + 2 (\varepsilon - \ell)$ is larger than $\varepsilon$.
:::

::: answer chk:itma-consequences
1. The first pair is not compatible. A common extension $(s, F)$ would have $4 \in s$, and $4 \in B_0$ is not in $\{1\}$. The second pair is compatible, and $(\{1, 3\}, \{B_0\})$ is a common extension.
2. The first difference is at the place $k = 3$. So there are $k + 1 = 4$ common elements: $\emptyset$, $0$, $00$ and $001$.
3. In the proof that $D_\alpha$ is dense. In a tree that is not normal a node can have no nodes above it on higher levels.
4. No. The conditions $\{(0, \alpha)\}$ with $\alpha < \omega_1$ are pairwise incompatible. This poset does not have the ccc.
:::

::: answer chk:itma-two-step
1. Only $(p, \check{a}_0)$. The condition $p$ does not decide whether $a_1$ is in the second poset, and it forces that $a_2$ is not in it.
2. No. A common extension $(r, \dot{q})$ would force that $\dot{q}$ is below $a_0$ and below $a_1$. These two are in different components, and no element is below both.
3. In @lem:itma-often, which gives $\beta$, and in the step "$K$ is uncountable in $M[G]$", since the ccc preserves $\omega_1$.
4. Otherwise the pairs would form a proper class. An element of a poset in $M[G]$ has a proper class of names.
:::

::: answer chk:itma-iteration
1. $\operatorname{supp}(p) = \{0, 5\}$. The restriction $p \restriction 5$ has the value $\check{s}$ with $s = \{(3, 1)\}$ at $0$, and the largest element at $1, 2, 3, 4$.
2. In the choice of $\beta < \alpha$ with $R \subseteq \beta$. If $\alpha = \beta' + 1$, then $\beta'$ can be in $R$.
3. For $\kappa = \omega$ the union $S$ of countably many finite supports can be all of $\omega$. So it need not be bounded. In @ex:itma-cohen-iteration with length $\omega$, take the real whose $n$-th entry is the first entry of the $n$-th Cohen real. It is in no model $M[G_n]$.
4. Both functions agree on $\beta$. For $\beta \le \gamma < \alpha$ we have $\gamma \notin \operatorname{supp}(p)$, so $p(\gamma) = \dot{\mathbb{1}}_\gamma$. This is the value of $i_{\beta\alpha}(p \restriction \beta)$ at $\gamma$.
:::

::: answer chk:itma-model
1. MA in $M[G]$ speaks about all ccc posets of $M[G]$, and most of them are not in $M$. Also a ccc poset of $M$ can lose the ccc on the way, like the poset of a Suslin tree.
2. At the turn $\alpha$ we need the ccc in $M[G_\alpha]$. Only then the value of $\dot{\le}_\alpha$ is $R$. We get it from the ccc in $M[G]$.
3. The hypothesis $2^{<\omega_1} = \omega_1$ says that CH is true in $M$. Then the theorem gives an extension with CH and MA. This is nothing new, since CH implies MA.
4. No, $\omega_\omega$ is not regular. By @cor:itma-regular no other method can give this value under MA. Yes: $\kappa = \omega_{\omega + 1}^M$ is regular, and by GCH $2^{<\kappa} = 2^{\aleph_\omega} = \kappa$ in $M$.
:::

::: answer chk:itma-characteristics
1. The set $\{2^j : j \in \omega\}$. For given $m$ only the elements $2^j$ with $j < m$ are outside $B_m$.
2. We know something about two consecutive elements $a < a'$: the gap is large. Between $n$ and the first element $a$ above $n$ there can be a gap of length $1$. So $a$ says nothing about $f_\alpha(n)$, but the next element is larger than $f_\alpha(a) \ge f_\alpha(n)$.
3. No, since $\mathfrak{b} \le 2^{\aleph_0}$. In the Cohen model $\mathfrak{b} = \aleph_1$, so $\mathfrak{p} = \mathfrak{t} = \aleph_1$ by @eq:itma-inequalities.
4. Only $\mathrm{MA}$. PFA and MM imply $\mathrm{MA}(\aleph_1)$, and so $2^{\aleph_0} > \aleph_1$.
:::

::: answer chk:itma-computing
1. For $t = 30$ we have $m = 5$ and $j = 5$, so the task is $(5, 5)$. The task $(5, 2)$ is treated at turn $25 + 10 - 2 = 33$.
2. Yes. With $d = \beta + \gamma$ the turn of $(\beta, \gamma)$ is $d (d + 1) / 2 + \beta \ge \beta$.
3. $11 = 2 \cdot 5 + 1$, $5 = 2 \cdot 2 + 1$ and $2 = 2 \cdot 0 + 2$. So $11$ is the node $100$. It lies on each branch that begins with $1, 0, 0$. If the branch goes on with zeros, its next node is $23$.
:::

## Exercises

::: solution exr:itma-smaller
1. A set of at most $\lambda$ dense sets has at most $\kappa$ elements. So the filter that $\mathrm{MA}(\kappa)$ gives is good for $\mathrm{MA}(\lambda)$.
2. Let $\mathbb{Q} = \{q : q \le p\}$, with the largest condition $p$. Two elements of $\mathbb{Q}$ that are compatible in the given poset have a common extension there, and it is in $\mathbb{Q}$. So $\mathbb{Q}$ has the ccc. For $D \in \mathcal{D}$ the set $D \cap \mathbb{Q}$ is dense in $\mathbb{Q}$. Let $H$ be a filter on $\mathbb{Q}$ that meets all these sets. The set of all conditions above some element of $H$ is a filter. It contains $p$, and it meets each $D$.
:::

::: solution exr:itma-collapse
For $n \in \omega$ let $E_n$ be the set of the conditions that are defined at $n$. For $\alpha < \omega_1$ let $D_\alpha$ be the set of the conditions that have the value $\alpha$ at some place. These sets are dense, since a finite function can be extended at a free place by any value. There are $\aleph_0 + \aleph_1 = \aleph_1$ of them.

If a filter $G$ met them all, then $\bigcup G$ would be a function from $\omega$ onto $\omega_1$. But $\omega_1$ is not countable. The missing hypothesis is the ccc: the conditions $\{(0, \alpha)\}$ with $\alpha < \omega_1$ form an uncountable antichain.
:::

::: solution exr:itma-four
There are six pairs of elements of $\{1, 2, 3, 4\}$. Let the numbers $0, 1, \dots, 5$ stand for the pairs $12, 13, 14, 23, 24, 34$. For $i = 1, 2, 3, 4$ let $P_i$ be the set of all $k \ge 6$ that have the remainder $i - 1$ after division by $4$. Let $A_i$ consist of $P_i$ and of the three numbers whose pair contains $i$. So
$$ A_1 \supseteq \{0, 1, 2\}, \quad A_2 \supseteq \{0, 3, 4\}, \quad A_3 \supseteq \{1, 3, 5\}, \quad A_4 \supseteq \{2, 4, 5\} . $$
The sets $P_i$ are pairwise disjoint, so $A_i \cap A_j$ consists of the number of the pair $ij$. A number less than $6$ is in only two of the sets, so no three have a common element.

Let $X = P_3 \cup P_4$. It meets $A_3$ and $A_4$ in infinite sets, and $A_1$ and $A_2$ in the empty set.
:::

::: solution exr:itma-aleph-one
The set $f[X]$ has at most $\aleph_1$ elements. A set with one point has measure zero and is nowhere dense. Since $\aleph_1 < \mathfrak{c}$, we have $\mathrm{MA}(\aleph_1)$. So by @thm:itma-null and @thm:itma-meager the union of the at most $\aleph_1$ sets $\{y\}$ with $y \in f[X]$ has measure zero and is meagre. The function $f$ can be as wild as we like.
:::

::: solution exr:itma-closed
1. Let $\mathcal{D} = \{D_\alpha : \alpha < \omega_1\}$. We choose $p_\alpha$ for $\alpha < \omega_1$ by recursion, with $p_\beta \le p_\alpha$ for $\alpha < \beta$. Let $p_0 = \mathbb{1}$. Let $p_{\alpha + 1} \le p_\alpha$ be an element of $D_\alpha$. If $\alpha$ is a limit, then it is countable, so there are $\alpha_0 < \alpha_1 < \dots$ with supremum $\alpha$. Let $p_\alpha$ be a lower bound of the sequence $p_{\alpha_0} \ge p_{\alpha_1} \ge \dots$. Then $p_\alpha$ is below each $p_\beta$ with $\beta < \alpha$. The set $G = \{q : p_\alpha \le q \text{ for some } \alpha < \omega_1\}$ is a filter, and it contains $p_{\alpha + 1} \in D_\alpha$ for each $\alpha$.
2. Let $\mathbb{P}$ be the set of all countable partial functions from $\omega_1$ to $\omega_2$, ordered by $\supseteq$. The union of a sequence $p_0 \subseteq p_1 \subseteq \dots$ of conditions is a condition, so $\mathbb{P}$ has the property. For $\xi < \omega_1$ the conditions that are defined at $\xi$ are dense. For $\alpha < \omega_2$ the conditions that have the value $\alpha$ are dense, since a countable function has a free place in $\omega_1$. A filter that meets all these $\aleph_2$ sets gives a function from $\omega_1$ onto $\omega_2$. There is no such function.

So for this property the case of $\aleph_1$ dense sets is a theorem of ZFC, and the case of $\aleph_2$ dense sets is false. There is no room for a new axiom of this form.
:::

::: solution exr:itma-boolean
By @lem:itma-small we may take a ccc poset $\mathbb{P}$ with $|\mathbb{P}| \le \kappa$ and a set $\mathcal{D}$ of at most $\kappa$ dense subsets. Let $\mathbb{B}$ be the complete Boolean algebra and $e: \mathbb{P} \to \mathbb{B} \setminus \{0\}$ the dense embedding of @thm:fpos-completion.

*The ccc.* Let $(b_\xi)$ be an antichain in $\mathbb{B} \setminus \{0\}$. Choose $p_\xi$ with $e(p_\xi) \le b_\xi$. A common extension $r$ of $p_\xi$ and $p_\eta$ would give $e(r) \le b_\xi, b_\eta$. So the $p_\xi$ are pairwise incompatible, and there are only countably many.

*Dense sets.* For $D \in \mathcal{D}$ let $D^*$ be the set of all $b \ne 0$ with $b \le e(p)$ for some $p \in D$. Given $b$, take $q$ with $e(q) \le b$, and then $p \le q$ in $D$. So $e(p) \in D^*$ is below $b$. For $p, p' \in \mathbb{P}$ let $E_{p, p'}$ be the set of all $b \ne 0$ with

- $b \wedge e(p) = 0$, or $b \wedge e(p') = 0$, or $b \le e(r)$ for some common extension $r$ of $p$ and $p'$.

This set is dense. Given $b$, suppose that no $b' \le b$ is of the first two kinds. Take $q$ with $e(q) \le b$. Then $e(q) \wedge e(p) \ne 0$, so $q$ and $p$ have a common extension $q_1$. In the same way $q_1$ and $p'$ have a common extension $r$. Then $e(r) \le e(q) \le b$ is of the third kind.

*The filter.* These are at most $\kappa$ sets. Let $H$ be a filter on $\mathbb{B} \setminus \{0\}$ that meets them all, and let $G = \{p : e(p) \in H\}$. It is closed upwards. If $b \in H \cap D^*$, then $b \le e(p)$ for some $p \in D$, so $p \in G \cap D$. Let $p, p' \in G$, and let $b \in H \cap E_{p, p'}$. Since $H$ is a filter, $b$ is compatible with $e(p)$ and with $e(p')$. So $b \le e(r)$ for a common extension $r$ of $p$ and $p'$, and $r \in G$. Hence $G$ is a filter that meets each $D \in \mathcal{D}$.
:::

::: solution exr:itma-centered
1. Choose pairwise different $p_\alpha \in Y$ for $\alpha < \omega_1$. By @lem:itma-knaster there are a filter $G$ and an uncountable $K \subseteq \omega_1$ with $p_\alpha \in G$ for all $\alpha \in K$. Let $Z = \{p_\alpha : \alpha \in K\}$. Finitely many elements of a filter have a common extension.
2. By @thm:itma-product and induction the product of finitely many ccc posets has the ccc. Let $(p_\xi)_{\xi < \omega_1}$ be a family of conditions of the finite support product. By @lem:cnch-delta-system there are an uncountable $J \subseteq \omega_1$ and a finite $R$ such that $\operatorname{dom}(p_\xi) \cap \operatorname{dom}(p_\eta) = R$ for all $\xi \ne \eta$ in $J$. The functions $p_\xi \restriction R$ are elements of the finite product of the $\mathbb{P}_i$ with $i \in R$. So there are $\xi \ne \eta$ in $J$ for which $p_\xi \restriction R$ and $p_\eta \restriction R$ have a common extension $r$. Let $q$ be the function that is $r$ on $R$, $p_\xi$ on $\operatorname{dom}(p_\xi) \setminus R$ and $p_\eta$ on $\operatorname{dom}(p_\eta) \setminus R$. It is a common extension of $p_\xi$ and $p_\eta$.
:::

::: solution exr:itma-dominate
Let $(s', E') \le (s, E)$ if $s \subseteq s'$, $E \subseteq E'$, and $s'(n) \ge f(n)$ for all $f \in E$ and all $n \in \operatorname{dom}(s') \setminus \operatorname{dom}(s)$. The set $E$ is a promise: from now on the sequence stays above the functions in $E$.

*The ccc.* $(s, E \cup E')$ extends $(s, E)$ and $(s, E')$, and there are only countably many finite sequences $s$.

*Dense sets.* For $f \in F$ the set of the conditions with $f \in E$ is dense. For $n \in \omega$ the set of the conditions with $n \in \operatorname{dom}(s)$ is dense: add places one after the other, and at a new place $k$ write the largest $f(k)$ with $f \in E$, or $0$ if $E = \emptyset$.

Let $G$ be a filter that meets these at most $\kappa$ sets. The sequences $s$ of the conditions in $G$ fit together, and their union is a function $g: \omega \to \omega$. Let $f \in F$, and let $(s, E) \in G$ with $f \in E$. Let $n \notin \operatorname{dom}(s)$. Take $(s', E') \in G$ with $n \in \operatorname{dom}(s')$, and a common extension $(s'', E'')$ of the two. Then $g(n) = s''(n) \ge f(n)$. So $f \le^* g$.
:::

::: solution exr:itma-check-product
1. The check name is $\check{\mathbb{Q}} = \{(\check{q}, \mathbb{1}) : q \in \mathbb{Q}\}$, so its domain is $\{\check{q} : q \in \mathbb{Q}\}$, and every $p$ forces $\check{q} \in \check{\mathbb{Q}}$. So the map is onto. It is one-to-one, since $\check{q}$ has the value $q$. The name of the order is the check name of the order of $\mathbb{Q}$. So $p' \Vdash \check{q}' \le \check{q}$ if and only if $q' \le q$. Hence $(p', \check{q}') \le (p, \check{q})$ if and only if $p' \le p$ and $q' \le q$.
2. As in part 1 the map keeps the order in both directions. Let $(r, \dot{q})$ be any condition of $\mathbb{P} * \dot{\mathbb{Q}}$. Then $r \Vdash \dot{q} \in \check{\mathbb{Q}}$. By @lem:fnam-decide there are an $r' \le r$ and a $q \in \mathbb{Q}$ with $r' \Vdash \dot{q} = \check{q}$. So $(r', \check{q}) \le (r, \dot{q})$. This shows that the image is dense. It also shows that the map keeps incompatibility: if $(r, \dot{q})$ extends the images of $(p_1, q_1)$ and $(p_2, q_2)$, then $(r', q)$ extends $(p_1, q_1)$ and $(p_2, q_2)$.

   The map is not onto if the domain of $\dot{\mathbb{Q}}$ contains a name whose value is not decided. For example, let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, and let $\dot{q}$ be a name with the value $q_0$ if the generic real begins with $0$, and $q_1$ if it begins with $1$. Then $(\mathbb{1}, \dot{q})$ is not in the image.
:::

::: solution exr:itma-limit-cohen
Two functions $p, p' \subseteq c$ have the common extension $p \cup p'$, so the set is a filter. Let $D \in M$ be dense in $\operatorname{Fn}(\omega, 2)$. We show that $c$ extends an element of $D$.

Let $p \in \mathbb{P}_\omega$. We look for a $q \le p$ that forces this. Let $n$ be so large that $\operatorname{supp}(p) \subseteq n$. The finite sequence $c \restriction n$ is in $M[G_n]$, since $c(j)$ depends on $G_{j + 1}$. So there are an $r \le p \restriction n$ in $\mathbb{P}_n$ and an $s \in 2^n$ such that $r$ forces that $s$ is the beginning of $c$. Take $t_0 \in D$ with $t_0 \supseteq s$, and extend it to a finite sequence $t \in 2^m$ with $m \ge n$.

Now we go on from $r_n = r$. Let $n \le j < m$, and suppose that $r_j \in \mathbb{P}_j$ is given. By @lem:itma-names there are an $r_j' \le r_j$ and a $\dot{q}_j \in \operatorname{dom}(\dot{\mathbb{Q}}_j)$ such that $r_j'$ forces $\dot{q}_j = \dot{a}_j$ if $t(j) = 1$, and $\dot{q}_j = \dot{b}_j$ if $t(j) = 0$. Let $r_{j + 1}$ be $r_j'$ with the further value $\dot{q}_j$ at $j$. After the last step let $q = i_{m\omega}(r_m)$. Since $\operatorname{supp}(p) \subseteq n$ and $q \restriction n \le p \restriction n$, we have $q \le p$.

Let $q \in G$. Then $c \restriction n = s$. Let $n \le j < m$. If $t(j) = 1$, then the value of $\dot{a}_j$ is in $H_j$, so $c(j) = 1$. If $t(j) = 0$, then the value of $\dot{b}_j$ is in $H_j$. The value of $\dot{a}_j$ is incompatible with it, so it is not in $H_j$, and $c(j) = 0$. So $c \supseteq t \supseteq t_0 \in D$.

The conditions $q$ that force "$c$ extends an element of $D$" are therefore dense, and $G$ contains one of them.
:::

::: solution exr:itma-not-maximal
1. Let $A_0, A_1, \dots$ be the members, without repetition. The set $A_n \setminus (A_0 \cup \dots \cup A_{n - 1})$ is infinite, since $A_n \cap A_i$ is finite for $i < n$. So we can choose $k_0 < k_1 < \dots$ with $k_n$ in this set. Let $X = \{k_n : n \in \omega\}$. If $n > i$, then $k_n \notin A_i$. So $X \cap A_i$ is finite for each $i$. Hence $X$ is a new member.
2. Let $\mathcal{A}$ be an infinite almost disjoint family with $|\mathcal{A}| < \mathfrak{c}$. Let $\mathcal{F}$ be the family of the sets $\omega \setminus A$ with $A \in \mathcal{A}$. It has the strong finite intersection property. For let $A_1, \dots, A_n \in \mathcal{A}$. There is a further member $A$, and $A \setminus (A_1 \cup \dots \cup A_n)$ is infinite. By @prop:itma-ma-characteristics $|\mathcal{F}| < \mathfrak{p}$, so $\mathcal{F}$ has a pseudo-intersection $X$. It is infinite, and $X \cap A$ is finite for each $A \in \mathcal{A}$. So $\mathcal{A}$ is not maximal. An almost disjoint family on $\omega$ has at most $\mathfrak{c}$ members, so a maximal one has exactly $\mathfrak{c}$.
:::

::: solution exr:itma-weak-power
1. $2^{<\mathfrak{c}}$ is the supremum of the $2^\lambda$ with $\lambda < \mathfrak{c}$. For infinite $\lambda$ this power is $\mathfrak{c}$ by @cor:itma-regular, and for finite $\lambda$ it is finite.
2. Let $M[G]$ be the extension. It has the same cardinals as $M$. By @cor:itma-regular $\kappa = 2^{\aleph_0}$ is regular in $M[G]$. If $M$ had a function from a smaller ordinal to $\kappa$ with an unbounded range, then it would be in $M[G]$. So $\kappa$ is regular in $M$.

   Let $\lambda < \kappa$ be an infinite cardinal. Suppose that $2^\lambda > \kappa$ in $M$, and let $\nu$ be the cardinal after $\kappa$. Then $M$ has a one-to-one function from $\nu$ into $\mathcal{P}(\lambda)$, and it is in $M[G]$. By part 1 $\mathcal{P}(\lambda)$ has size $\kappa$ in $M[G]$. So $\nu$ is not a cardinal in $M[G]$, a contradiction. Hence $2^\lambda \le \kappa$ in $M$ for each $\lambda < \kappa$, and $2^{<\kappa} \le \kappa$. The other direction holds by Cantor's theorem, since $2^\lambda > \lambda$ for each $\lambda < \kappa$.
:::

::: hint exr:itma-luzin
List the meagre sets of the special form as $N_\xi$ with $\xi < \mathfrak{c}$. Choose $x_\xi$ outside all the sets $N_\eta$ with $\eta \le \xi$. Why is there still a point left?
:::

::: solution exr:itma-luzin
A nowhere dense set has a nowhere dense closure. So each meagre set is contained in a meagre set that is a union of countably many closed sets. Let $(N_\xi)_{\xi < \mathfrak{c}}$ be a list of all meagre sets of this form. By recursion choose
$$ x_\xi \notin \bigcup_{\eta \le \xi} N_\eta \cup \{x_\eta : \eta < \xi\} . $$
This is possible. The set on the right is a union of fewer than $\mathfrak{c}$ meagre sets, so it is meagre by @thm:itma-meager. By @thm:baire-category it is not all of $\mathbb{R}$.

Let $X = \{x_\xi : \xi < \mathfrak{c}\}$. The $x_\xi$ are pairwise different, so $|X| = \mathfrak{c}$. Let $N$ be meagre. Then $N \subseteq N_\eta$ for some $\eta$, and $x_\xi \notin N_\eta$ for $\xi \ge \eta$. So $X \cap N \subseteq \{x_\xi : \xi < \eta\}$, and this set has fewer than $\mathfrak{c}$ elements.
:::

::: hint exr:itma-special
For part 2 use the Δ-system lemma for the domains, and thin out until the conditions agree on the root and look the same outside of it. For part 3 note that two nodes below the same node are comparable.
:::

::: solution exr:itma-special
1. For $t \in T$ let $D_t$ be the set of the $p \in \mathbb{S}$ with $t \in \operatorname{dom}(p)$. It is dense, since we can give $t$ a value that $p$ does not use. There are $\aleph_1$ nodes. So if $\mathbb{S}$ has the ccc, then $\mathrm{MA}(\aleph_1)$ gives a filter $G$ that meets each $D_t$. Then $f = \bigcup G$ is a function from $T$ to $\omega$. If $s <_T t$, then a common extension of two conditions in $G$ is defined at $s$ and $t$, so $f(s) \ne f(t)$. Hence each set $\{t : f(t) = n\}$ is an antichain, and $T$ is the union of these sets.
2. Let $(p_\alpha)_{\alpha < \omega_1}$ be pairwise incompatible conditions. By @lem:cnch-delta-system we can thin out the family, so that the domains form a Δ-system with a root $R$. There are countably many functions from $R$ to $\omega$, so we can also suppose that all $p_\alpha$ agree on $R$. We can suppose that all sets $\operatorname{dom}(p_\alpha) \setminus R$ have the same size $n$. Write them as $\{x^\alpha_1, \dots, x^\alpha_n\}$. They are pairwise disjoint. We have $n \ge 1$, since the $p_\alpha$ are different.

   Each level of $T$ is countable. So for each $\gamma < \omega_1$ only countably many of these sets have a node of height at most $\gamma$. Thus we can thin out once more, so that for $\alpha < \beta$ all nodes $x^\beta_j$ are higher than all nodes $x^\alpha_i$. Number the remaining conditions again by $\omega_1$.

   Let $\alpha < \beta$. The function $p_\alpha \cup p_\beta$ is not a condition. So it has the same value at two nodes $s <_T t$. These nodes are not both in $\operatorname{dom}(p_\alpha)$, and not both in $\operatorname{dom}(p_\beta)$. So one is an $x^\alpha_i$ and the other is an $x^\beta_j$. Because of the heights, $x^\alpha_i <_T x^\beta_j$.
3. Let $\alpha < \omega_1$. The set $\{\beta : \beta > \alpha\}$ is in $U$. By part 2 it is the union of the $n^2$ sets $\{\beta > \alpha : x^\alpha_i <_T x^\beta_j\}$. So one of them is in $U$, for some pair $(i, j)$ that depends on $\alpha$. There are only finitely many pairs. So there are fixed $i, j$ and an uncountable $K \subseteq \omega_1$ such that $\{\beta : x^\alpha_i <_T x^\beta_j\} \in U$ for all $\alpha \in K$.

   Let $\alpha, \alpha' \in K$. The two sets for $\alpha$ and $\alpha'$ are in $U$, so they have a common element $\beta$. Then $x^\alpha_i$ and $x^{\alpha'}_i$ are both below $x^\beta_j$, so they are comparable. Hence $\{x^\alpha_i : \alpha \in K\}$ is a chain. It is uncountable, since these nodes are pairwise different. But $T$ is an Aronszajn tree and has no uncountable chain. So $\mathbb{S}$ has the ccc, and $T$ is special by part 1.
:::

::: hint exr:itma-random
Two conditions are incompatible if and only if their intersection has measure zero. For part 2 take a maximal antichain of conditions below $p$ that decide $\dot{f}(n)$. It is countable, and finitely many of its members have almost the whole measure of $p$.
:::

::: solution exr:itma-random
1. Two conditions are incompatible if and only if their intersection has measure zero. If there were an uncountable antichain, then for some $n$ more than $n$ of its members would have a measure larger than $\frac{1}{n}$. Their intersections in pairs have measure zero, so their union would have a measure larger than $1$. This is false.

   A σ-algebra with $\aleph_2$ generators has at most $\aleph_2^{\aleph_0}$ elements, and this is $\aleph_2$ by GCH. The $\aleph_2$ sets $\{x : x(i) = 1\}$ for $i \in I$ are different conditions. So $|\mathbb{B}| = \aleph_2$.
2. We work in $M$. Let $n \in \omega$. The conditions $q \le p$ that decide $\dot{f}(n)$ are dense below $p$. Let $A_n$ be a maximal antichain of such conditions. It is countable. Up to a set of measure zero its union is $p$. Otherwise the rest would be a condition, and a deciding condition below it could be added to $A_n$. So there is a finite set $A_n' \subseteq A_n$ whose union $u_n \subseteq p$ satisfies $\mu(p \setminus u_n) \le 2^{-n - 2} \mu(p)$. Let $g(n)$ be the largest of the values that the members of $A_n'$ force for $\dot{f}(n)$. Let $q = \bigcap_n u_n$. Then
   $$ \mu(p \setminus q) \le \sum_n 2^{-n - 2} \mu(p) = \tfrac{1}{2} \mu(p) , $$
   so $q$ is a condition. Let $r \le q$ and $n \in \omega$. Since $r \subseteq u_n$, for some $a \in A_n'$ the set $r \cap a$ has positive measure. It is a condition below $r$ and forces $\dot{f}(n) \le g(n)$. So the conditions that force $\dot{f}(n) \le \check{g}(n)$ are dense below $q$, and $q$ forces it.
3. By part 1 the extension $M[G]$ has the same cardinals as $M$. Part 2 holds for each condition $p$, so the conditions $q$ of this kind are dense. So for each $f \in \omega^\omega$ of $M[G]$ there is a $g \in M$ with $f(n) \le g(n)$ for all $n$. By CH in $M$ there are $\aleph_1$ functions in $M$, so they form a dominating set of size $\aleph_1$. With @thm:itma-inequalities, $\mathfrak{d} = \aleph_1$.

   For $\alpha < \omega_2$ let $x_\alpha(n) = 1$ if and only if the condition $\{x : x(\alpha, n) = 1\}$ is in $G$. Let $\alpha \ne \beta$. The set of all $x \in 2^I$ with $x(\alpha, n) = x(\beta, n)$ for all $n$ has measure zero. So for each condition $p$ there is an $n$ such that the part of $p$ where $x(\alpha, n) \ne x(\beta, n)$ has positive measure. This part forces $x_\alpha \ne x_\beta$. Hence $\mathfrak{c} \ge \aleph_2$ in $M[G]$. By the ccc there are at most $\aleph_2^{\aleph_0} = \aleph_2$ nice names for subsets of $\omega$. So $\mathfrak{c} = \aleph_2$.
:::

::: hint exr:itma-tower
For part 2 let $f_B(n)$ be the least element of $C_n \cap B$ that is at least $n$, and take a $g$ that bounds all $f_B$. For part 3 keep the induction hypothesis that $A_\alpha \cap B$ is infinite for each $B \in \mathcal{F}$.
:::

::: solution exr:itma-tower
1. Add all intersections of finitely many members. The new family has size $\aleph_1$ again, and it has the strong finite intersection property. A pseudo-intersection of it would be one of $\mathcal{F}$.
2. For $B \in \mathcal{F}$ and $n \in \omega$ let $f_B(n)$ be the least $k \ge n$ in $C_n \cap B$. We have $|\mathcal{F}| = \aleph_1 < \mathfrak{t} \le \mathfrak{b}$ by @thm:itma-inequalities. So there is a $g$ with $f_B \le^* g$ for all $B \in \mathcal{F}$. Let
   $$ C = \bigcup_{n \in \omega} \{k \in C_n : n \le k \le g(n)\} . $$
   Let $m \in \omega$. If $k \in C \setminus C_m$, then $k$ comes from a set with $n < m$, since $C_n \subseteq C_m$ for $n \ge m$. These are finitely many finite sets, so $C \subseteq^* C_m$. Let $B \in \mathcal{F}$. For almost all $n$ we have $n \le f_B(n) \le g(n)$, so $f_B(n) \in C \cap B$. Since $f_B(n) \ge n$, the set $C \cap B$ is infinite.
3. We build the sequence by recursion, and we keep the hypothesis that $A_\alpha \cap B$ is infinite for each $B \in \mathcal{F}$. Let $A_0 = \omega$ and $A_{\alpha + 1} = A_\alpha \cap B_\alpha$. Then $A_{\alpha + 1} \cap B = A_\alpha \cap (B_\alpha \cap B)$ is infinite, since $B_\alpha \cap B \in \mathcal{F}$. Let $\alpha < \omega_1$ be a limit, and let $\alpha_0 < \alpha_1 < \dots$ have the supremum $\alpha$. Let $C_n = A_{\alpha_0} \cap \dots \cap A_{\alpha_n}$. This set differs from $A_{\alpha_n}$ only by a finite set, so $C_n \cap B$ is infinite for each $B \in \mathcal{F}$. Let $A_\alpha$ be the set $C$ of part 2. For $\beta < \alpha$ there is an $n$ with $\beta < \alpha_n$, so $A_\alpha \subseteq^* C_n \subseteq A_{\alpha_n} \subseteq^* A_\beta$.

   Since $\omega_1 < \mathfrak{t}$, the sequence $(A_\alpha)_{\alpha < \omega_1}$ is not a tower. So it has a pseudo-intersection $A$. For each $\alpha$ we have $A \subseteq^* A_{\alpha + 1} \subseteq B_\alpha$. So $A$ is a pseudo-intersection of $\mathcal{F}$, a contradiction. Hence $\mathfrak{t} \le \aleph_1$, and $\mathfrak{t} = \aleph_1$ by @thm:itma-inequalities.
4. For $\mathfrak{p} = \aleph_2$ the sequence must have the length $\omega_2$. Then there are limits $\alpha$ of cofinality $\omega_1$. For them we need part 2 for a decreasing sequence of length $\omega_1$. The proof of part 2 puts $C$ together from countably many finite pieces, one for each $C_n$, and this does not work for uncountably many sets. The theorem of Malliaris and Shelah needs other methods.
:::

::: solution exr:itma-wait
1. By @eq:itma-turn the task $(\beta, \gamma)$ waits $\gamma^2$ steps if $\beta \le \gamma$, and $\beta^2 + \beta - \gamma$ steps if $\beta > \gamma$. For side $n$ the first number is at most $(n - 1)^2$. The second is largest for $\beta = n - 1$ and $\gamma = 0$. So the longest wait is $(n - 1)^2 + (n - 1) = n (n - 1)$, for the task $(n - 1, 0)$.

   The first $n^2$ turns treat exactly the tasks with $\beta, \gamma < n$. The average turn is $\frac{1}{2} (n^2 - 1)$, and the average of $\beta$ is $\frac{1}{2} (n - 1)$. So the average wait is
   $$ \tfrac{1}{2} (n^2 - 1) - \tfrac{1}{2} (n - 1) = \tfrac{1}{2} n (n - 1) , $$
   half of the longest wait. For $n = 100$ the two numbers are $9900$ and $4950$. The function `LongestWait` in `examples/F9/martin` gives $9900$ for the task $(99, 0)$.
2. Let $d = \beta + \gamma$. Before the diagonal of $d$ there are $1 + 2 + \dots + d$ tasks. So the turn is $\frac{1}{2} d (d + 1) + \beta$, and the wait is $\frac{1}{2} d (d + 1)$. It is largest for $(99, 99)$, where $d = 198$. This gives $99 \cdot 199 = 19701$ steps.
:::

::: solution exr:itma-lean
```lean
import Mathlib.Data.Set.Finite.Range
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Data.List.Basic
import Mathlib.Order.Interval.Finset.Nat

/-- The branch of `x` in the binary tree: the set of its finite beginnings. -/
def branch (x : ℕ → Bool) : Set (List Bool) :=
  Set.range fun n => (List.range n).map x

theorem branch_infinite (x : ℕ → Bool) : (branch x).Infinite := by
  refine Set.infinite_range_of_injective fun m n h => ?_
  simpa using congrArg List.length h

theorem branch_inter_finite {x y : ℕ → Bool} (h : x ≠ y) :
    (branch x ∩ branch y).Finite := by
  obtain ⟨k, hk⟩ := Function.ne_iff.mp h
  refine ((Set.finite_Iic k).image fun n => (List.range n).map x).subset ?_
  rintro _ ⟨⟨n, rfl⟩, ⟨m, hm⟩⟩
  have hmn : m = n := by simpa using congrArg List.length hm
  subst hmn
  refine ⟨m, ?_, rfl⟩
  by_contra hn
  have hkm : k < m := not_le.mp hn
  exact hk ((List.map_inj_left.mp hm k (List.mem_range.mpr hkm)).symm)
```

The set `branch x` is the set $A_x$ of @lem:itma-branches. The first theorem says that it is infinite: lists of different lengths are different. For the second one let $k$ be a place where $x$ and $y$ differ. A list in both branches has some length $m$. If $k < m$, then the two lists differ at the place $k$. So $m \le k$, and there are only finitely many such lists.
:::
