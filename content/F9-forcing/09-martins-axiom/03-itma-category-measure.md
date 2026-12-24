---
title: Unions of small sets of reals
---

Analysis has two notions of a small set of reals. A [[meagre-set|meagre]] set is a countable union of [[nowhere-dense-set|nowhere dense]] sets (@def:baire-meagre). A set of [[measure-zero|measure zero]] has covers by open intervals with an arbitrarily small total length (@def:leb-measure-zero). Both notions are closed under countable unions, and the whole line is small in neither sense (@thm:baire-category, @thm:leb-interval-not-null). Under $\mathrm{MA}(\kappa)$ they are closed under unions of $\kappa$ sets.

## A cover for $\kappa$ points

We first finish the example of Section 9.1. Let $\varepsilon > 0$ and let $\mathbb{I}_\varepsilon$ be the set of all finite unions of open intervals with rational end points whose total length is less than $\varepsilon$, with $p \le q$ if and only if $p \supseteq q$. The largest condition is $\emptyset$.

::: example ex:itma-intervals (The open set of the finite unions)
The poset $\mathbb{I}_\varepsilon$ is countable, so it has the ccc. Assume $\mathrm{MA}(\kappa)$, and let $X$ be a set of at most $\kappa$ reals. For $x \in X$ the set $D_x = \{p : x \in p\}$ is dense. Let $G$ be a filter that meets each $D_x$, and let $U = \bigcup G$. Then $U$ is open and $X \subseteq U$.

What else does $U$ cover? For a *compact* set $C$ of measure zero the set $D_C = \{p : C \subseteq p\}$ is dense too. We cover $C$ by open intervals of small total length, and finitely many of them are enough. So we can cover $\kappa$ compact sets of measure zero at the same time. But let $N$ be a set of measure zero that is dense in $\mathbb{R}$, as $\mathbb{Q}$ is. No condition contains $N$, since a finite union of intervals that contains a dense set has infinite total length. For $N = \mathbb{Q}$ this does no harm, since we can treat the points one by one. For a set $N$ with $2^{\aleph_0}$ points this is not allowed: there are too many sets $D_x$.
:::

So for general sets of measure zero we need larger conditions. We take infinite unions of intervals. The poset is then not countable, and the ccc needs a proof.

## Measure

For an open set $p \subseteq \mathbb{R}$ and $\varepsilon > 0$ we say that $p$ is *$\varepsilon$-small* if it can be covered by open intervals $J_0, J_1, \dots$ with $\sum_k |J_k| < \varepsilon$. (Empty intervals are allowed.) In the words of measure theory, the Lebesgue measure of $p$ is less than $\varepsilon$. We need only covers.

::: lemma lem:itma-open-sets (Open sets with small covers)
Let $\varepsilon > 0$, and let $\mathbb{A}_\varepsilon$ be the set of all $\varepsilon$-small open sets, with $p \le q$ if and only if $p \supseteq q$.

1. $\mathbb{A}_\varepsilon$ has the ccc.
2. If $G$ is a filter on $\mathbb{A}_\varepsilon$, then $U = \bigcup G$ can be covered by open intervals of total length at most $\varepsilon$.
:::

::: proof
*Part 1.* Let $(p_\alpha)_{\alpha < \omega_1}$ be a family of conditions. For each $\alpha$ choose a cover $(J^\alpha_k)_{k \in \omega}$ of $p_\alpha$ with total length less than $\varepsilon$. We can make the intervals a little longer, so we can suppose that their end points are rational. For each $n$ the first $n$ intervals have a total length $\ell_n < \varepsilon$. As $n$ grows, $\varepsilon - \ell_n$ stays above a positive number, and the total length of the other intervals tends to $0$. So there is an $n = n_\alpha$ with
$$ \sum_{k \ge n} |J^\alpha_k| < \tfrac{1}{2} \Bigl( \varepsilon - \sum_{k < n} |J^\alpha_k| \Bigr) . $$
The finite list $(J^\alpha_k)_{k < n_\alpha}$ consists of intervals with rational end points. There are only countably many such lists. So there are $\alpha \ne \beta$ with the same list. Let $\ell$ be its total length. The open set $p_\alpha \cup p_\beta$ is covered by this list, the rest for $\alpha$ and the rest for $\beta$. The total length is less than
$$ \ell + \tfrac{1}{2} (\varepsilon - \ell) + \tfrac{1}{2} (\varepsilon - \ell) = \varepsilon . $$
So $p_\alpha \cup p_\beta$ is a condition, and $p_\alpha$ and $p_\beta$ are compatible.

*Part 2.* The open set $U$ is the union of countably many pairwise disjoint open intervals $I_0, I_1, \dots$, its components. We show $\sum_{i < n} |I_i| \le \varepsilon$ for each $n$. Then the $I_i$ are the cover that we want.

Let $K_i \subset I_i$ be a closed bounded interval, for $i < n$. The compact set $K = \bigcup_{i < n} K_i$ is covered by the open sets in $G$. So finitely many of them cover it. Since $G$ is a filter, some $p \in G$ contains these finitely many sets. So $K \subseteq p$, and $K$ has a cover by open intervals $J_0, J_1, \dots$ with total length less than $\varepsilon$. We claim $\sum_{i < n} |K_i| < \varepsilon$. Let $[a, b]$ be the least closed interval that contains $K$. It is covered by the $J_k$ and by the open gaps between neighbouring sets $K_i$. By @thm:leb-interval-not-null the sum of these lengths is at least $b - a$, and $b - a$ is the sum of the $|K_i|$ and of the gaps. The gaps cancel, and the claim follows. The $K_i$ can have lengths as near to $|I_i|$ as we want (or as large as we want, if $I_i$ is unbounded). So $\sum_{i < n} |I_i| \le \varepsilon$.
:::

The rest of the cover, after the finite list, can be as long as half of the free length. This is why the two rests fit together. @fig:itma-null shows two conditions with the same list.

::: figure fig:itma-null {fig=f9-itma-null width=0.95}
Two conditions with total length less than $\varepsilon$. They share the long intervals, which come from a countable set of lists. The short rests are different. Each rest is shorter than half of the free length, so the union of the two conditions is again a condition.
:::

::: theorem thm:itma-null (MA and measure zero)
Assume $\mathrm{MA}(\kappa)$. Then the union of $\kappa$ sets of reals of measure zero has measure zero.
:::

::: proof
Let $N_\xi$ with $\xi < \kappa$ have measure zero, and let $\varepsilon > 0$. For $\xi < \kappa$ let
$$ D_\xi = \{p \in \mathbb{A}_\varepsilon : N_\xi \subseteq p\} . $$
This set is dense. Let $q \in \mathbb{A}_\varepsilon$ have a cover of total length $t < \varepsilon$. Since $N_\xi$ has measure zero, it has a cover by open intervals with total length less than $\varepsilon - t$. Let $r$ be the union of these intervals. Then $q \cup r$ is a condition below $q$, and it is in $D_\xi$.

By @lem:itma-open-sets the poset $\mathbb{A}_\varepsilon$ has the ccc. So $\mathrm{MA}(\kappa)$ gives a filter $G$ that meets each $D_\xi$. The set $U = \bigcup G$ contains each $N_\xi$, and it can be covered by open intervals of total length at most $\varepsilon$. This holds for each $\varepsilon > 0$. So $\bigcup_\xi N_\xi$ has measure zero.
:::

A set with one point has measure zero. So under $\mathrm{MA}(\kappa)$ each set of $\kappa$ reals has measure zero, and question 1 of Section 9.1 has the answer yes under MA and not CH. The theorem answers question 2.

## Category

For nowhere dense sets the promises are of another kind. We build countably many dense open sets $U_0, U_1, \dots$. A condition says that certain intervals belong to certain $U_n$, and it promises that some $U_n$ will never meet certain closed sets.

::: theorem thm:itma-meager (MA and category)
Assume $\mathrm{MA}(\kappa)$. Then the union of $\kappa$ meagre sets of reals is meagre.
:::

::: proof
The closure of a nowhere dense set is nowhere dense. So each meagre set is contained in a countable union of closed nowhere dense sets. Since $\kappa \cdot \aleph_0 = \kappa$, it is enough to show: if $N_\xi$ with $\xi < \kappa$ are closed nowhere dense sets, then $\bigcup_\xi N_\xi$ is contained in a meagre set.

Let $B_0, B_1, \dots$ be a list of the nonempty open intervals with rational end points. A condition is a pair $p = (s, F)$. Here $s$ is a finite set of pairs $(n, m)$ of natural numbers, and $F$ is a finite set of pairs $(n, \xi)$ with $n \in \omega$ and $\xi < \kappa$, such that
$$ \text{if } (n, m) \in s \text{ and } (n, \xi) \in F, \text{ then } B_m \cap N_\xi = \emptyset . $$ {#eq:itma-promise}
The pair $(n, m) \in s$ says "$B_m$ is a part of $U_n$". The pair $(n, \xi) \in F$ says "$U_n$ does not meet $N_\xi$". Let $(s', F') \le (s, F)$ if $s \subseteq s'$ and $F \subseteq F'$. The largest condition is $(\emptyset, \emptyset)$.

*The ccc.* If $(s, F)$ and $(s, F')$ are conditions with the same $s$, then $(s, F \cup F')$ is a condition, and it extends both. There are only countably many finite sets $s$. So among uncountably many conditions two are compatible.

*Each $N_\xi$ gets a promise.* For $\xi < \kappa$ let $D_\xi$ be the set of the conditions $(s, F)$ with $(n, \xi) \in F$ for some $n$. It is dense: given $(s, F)$, take an $n$ that does not occur in $s$, and add $(n, \xi)$ to $F$. Then @eq:itma-promise asks nothing new.

*Each $U_n$ is dense.* For $n, k \in \omega$ let $E_{n, k}$ be the set of the conditions $(s, F)$ with $(n, m) \in s$ and $B_m \subseteq B_k$ for some $m$. It is dense. Given $(s, F)$, let $\xi_1, \dots, \xi_r$ be the ordinals with $(n, \xi_i) \in F$. The set $N_{\xi_1}$ is closed and nowhere dense, so $B_k \setminus N_{\xi_1}$ is open and not empty. We go on with $N_{\xi_2}$, and after $r$ steps $B_k \setminus (N_{\xi_1} \cup \dots \cup N_{\xi_r})$ is open and not empty. So it contains some $B_m$, and $(s \cup \{(n, m)\}, F)$ is a condition.

Let $G$ be a filter that meets these $\kappa + \aleph_0 = \kappa$ dense sets. Let $U_n$ be the union of all $B_m$ such that $(n, m) \in s$ for some $(s, F) \in G$. It is open, and it is dense because $G$ meets each $E_{n, k}$. Let $\xi < \kappa$. Then there is an $(s, F) \in G$ with $(n, \xi) \in F$ for some $n$. We claim $U_n \cap N_\xi = \emptyset$. Let $(n, m) \in s'$ with $(s', F') \in G$. A common extension of $(s, F)$ and $(s', F')$ contains both pairs, so $B_m \cap N_\xi = \emptyset$ by @eq:itma-promise.

So each $N_\xi$ is contained in one of the sets $\mathbb{R} \setminus U_n$. These are countably many closed nowhere dense sets, and their union is meagre.
:::

The proof uses only that $\mathbb{R}$ has a countable base of open sets. So the theorem is true in every metric space with a countable base, for example in $2^\omega$ and $\omega^\omega$.

::: remark rem:itma-baire (A stronger category theorem)
By @thm:baire-category the line is not meagre. So under $\mathrm{MA}(\kappa)$ the line is not the union of $\kappa$ meagre sets, and the intersection of $\kappa$ dense open sets of reals is dense. (Apply the theorem to the complements, and then look at an interval.) This cannot go on to $2^{\aleph_0}$, since the line is the union of $2^{\aleph_0}$ points. We find again that $\kappa < 2^{\aleph_0}$.
:::

::: check chk:itma-category-measure
1. Where does the proof that $\mathbb{A}_\varepsilon$ has the ccc fail if we take the full covers, and not only finite lists, as the common part?
2. In the proof of @thm:itma-meager, why do we not build one dense open set $U$ that misses every $N_\xi$?
3. Assume $\mathrm{MA}(\kappa)$. Let $X$ be a set of $\kappa$ reals. Which of these are true: $X$ is meagre; $X$ is nowhere dense; $X$ has measure zero; $\mathbb{R} \setminus X$ is dense?
4. In the proof of part 1 of @lem:itma-open-sets, what goes wrong in the last sum without the factor $\frac{1}{2}$?
:::
