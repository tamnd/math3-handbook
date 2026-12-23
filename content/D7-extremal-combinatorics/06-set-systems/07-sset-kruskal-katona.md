---
title: The theorem of Kruskal and Katona
---

The first $m$ sets in colex order have a small shadow, because they use few elements. J. B. Kruskal and G. O. H. Katona found independently that no other family does better.

::: theorem thm:sset-kruskal-katona (Kruskal; Katona)
Let $k \ge 1$ and $m \ge 0$, and let $\mathcal{F}$ be a family of $m$ sets of size $k$. Then
$$ \lvert \partial \mathcal{F} \rvert \ge \partial_k(m) . $$ {#eq:sset-kk}
The first $m$ sets of size $k$ in colex order reach the bound.
:::

This is the **Kruskal-Katona theorem**. We follow a short proof by P. Frankl. The plan: shifts toward the element 1 do not make the shadow larger. When they stop, the members without 1 have a shadow that is already present in the members with 1. Then we split the family by the element 1 and use induction.

## Shifts and shadows

::: lemma lem:sset-shift-shadow
Let $\mathcal{F}$ be a family of $k$-sets, with $k \ge 1$ and $i < j$. Then $\partial(S_{ij}(\mathcal{F})) \subseteq S_{ij}(\partial \mathcal{F})$. So $\lvert \partial(S_{ij}(\mathcal{F})) \rvert \le \lvert \partial \mathcal{F} \rvert$.
:::

::: proof
As in @eq:sset-shift-rule, $A^*$ is the set $A$ with $i$ and $j$ exchanged. If $A$ is $F$ without one element, then $A^*$ is $F^*$ without one element.

Let $A \in \partial(S_{ij}(\mathcal{F}))$, so $A = G \setminus \{x\}$ with $G \in S_{ij}(\mathcal{F})$ and $x \in G$. By @eq:sset-shift-rule at least one of $G$ and $G^*$ is in $\mathcal{F}$, so $A \in \partial\mathcal{F}$ or $A^* \in \partial \mathcal{F}$.

*If $i \in A$ and $j \notin A$*, this is enough for $A \in S_{ij}(\partial \mathcal{F})$.

*If $A$ contains both or none of $i$ and $j$*, then $A = A^*$, so $A \in \partial\mathcal{F}$, and this is enough.

*If $j \in A$ and $i \notin A$*, we need both $A$ and $A^*$ in $\partial \mathcal{F}$. If $x \ne i$, then $j \in G$ and $i \notin G$. So $G$ and $G^*$ are both in $\mathcal{F}$, and $A, A^* \in \partial \mathcal{F}$. If $x = i$, then $G = A \cup \{i\}$ contains $i$ and $j$. So $G = G^* \in \mathcal{F}$, and both $A = G \setminus \{i\}$ and $A^* = G \setminus \{j\}$ are in $\partial \mathcal{F}$.

The last statement holds because a shift keeps the number of sets.
:::

Now let $\mathcal{F}$ be a family of $k$-sets with $k \ge 2$ that is stable under all shifts $S_{1j}$ with $j \ge 2$. We split it into
$$ \mathcal{F}_0 = \{ F \in \mathcal{F} : 1 \notin F \} \quad \text{and} \quad \mathcal{F}_1 = \{ F \setminus \{1\} : 1 \in F \in \mathcal{F} \} . $$ {#eq:sset-split}

::: lemma lem:sset-stable-split
If $\mathcal{F}$ is stable under all $S_{1j}$, then $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$ and $\lvert \partial \mathcal{F} \rvert = \lvert \mathcal{F}_1 \rvert + \lvert \partial \mathcal{F}_1 \rvert$.
:::

::: proof
Let $F \in \mathcal{F}_0$ and $j \in F$. Since $\mathcal{F}$ is stable under $S_{1j}$, the set $(F \setminus \{j\}) \cup \{1\}$ is in $\mathcal{F}$. So $F \setminus \{j\} \in \mathcal{F}_1$. This is the first statement.

The sets in $\partial \mathcal{F}$ without 1 are the sets of $\mathcal{F}_1$ and of $\partial \mathcal{F}_0$, so they are the sets of $\mathcal{F}_1$. The sets in $\partial \mathcal{F}$ with 1 are the sets $H \cup \{1\}$ with $H \in \partial \mathcal{F}_1$.
:::

## The proof

We write $\mathcal{I}$ for the family of the first $m$ sets of size $k$ in colex order. By @prop:sset-first-sets its shadow has $\partial_k(m)$ sets. If we add sets to a family, its shadow does not get smaller. So $\partial_k(m)$ does not decrease when $m$ grows. We use this fact several times.

The family $\mathcal{I}$ is stable under all $S_{1j}$: a set becomes earlier in colex order when a larger element is replaced by 1. So @lem:sset-stable-split holds for $\mathcal{I}$, and we write $\mathcal{I}_0$ and $\mathcal{I}_1$ for its parts. If we remove the element 1 from all members of a list in colex order that contain it, the order stays the same. So $\mathcal{I}_1$ and $\mathcal{I}_0$ consist of the first $\lvert \mathcal{I}_1 \rvert$ sets of size $k - 1$ and the first $\lvert \mathcal{I}_0 \rvert$ sets of size $k$ in colex order on the ground set $\{2, 3, \dots\}$. The bound of the theorem holds for this ground set too, since only the names of the elements change.

::: proof {of=thm:sset-kruskal-katona}
We use induction on $k$, and for fixed $k$ on $m$. For $m = 0$ the bound is 0. For $k = 1$ and $m \ge 1$ the shadow is $\{\emptyset\}$ and $\partial_1(m) = 1$. Let $k \ge 2$ and $m \ge 1$.

*Reduction.* We may rename the elements, so $\mathcal{F}$ lies in some $\mathcal{P}([n])$. We apply shifts $S_{1j}$ that change the family, as long as there are any. By @prop:sset-shift this stops, and the number of sets stays $m$. By @lem:sset-shift-shadow the shadow does not grow. So it is enough to prove the bound for a family $\mathcal{F}$ that is stable under all $S_{1j}$. Since $m \ge 1$, some member contains 1, so $\lvert \mathcal{F}_1 \rvert \ge 1$.

*Case 1: $\lvert \mathcal{F}_1 \rvert \ge \lvert \mathcal{I}_1 \rvert$.* By the induction hypothesis for $k - 1$ we have $\lvert \partial \mathcal{F}_1 \rvert \ge \partial_{k-1}(\lvert \mathcal{F}_1 \rvert) \ge \partial_{k-1}(\lvert \mathcal{I}_1 \rvert) = \lvert \partial \mathcal{I}_1 \rvert$. With @lem:sset-stable-split for both families,
$$ \lvert \partial \mathcal{F} \rvert = \lvert \mathcal{F}_1 \rvert + \lvert \partial \mathcal{F}_1 \rvert \ge \lvert \mathcal{I}_1 \rvert + \lvert \partial \mathcal{I}_1 \rvert = \lvert \partial \mathcal{I} \rvert = \partial_k(m) . $$

*Case 2: $\lvert \mathcal{F}_1 \rvert < \lvert \mathcal{I}_1 \rvert$.* We show that this is impossible. Both families have $m$ members, so $\lvert \mathcal{F}_0 \rvert \ge \lvert \mathcal{I}_0 \rvert + 1$. Let $\mathcal{J}$ consist of $\mathcal{I}_0$ and one more set $G$, the next $k$-set in $\{2, 3, \dots\}$ in colex order. We claim that
$$ \mathcal{I}_1 \subseteq \partial \mathcal{J} . $$ {#eq:sset-next-shadow}
Let $H \in \mathcal{I}_1$, and let $y \ge 2$ be the smallest number with $y \notin H$. Then $H \cup \{y\}$ is a $k$-set without 1. We compare it with $G$, which is not in $\mathcal{I}$. Since $H \cup \{1\}$ is in $\mathcal{I}$ and $G$ is not, $H \cup \{1\} < G$. Let $z$ be the largest element in which these two sets differ. It lies in $G$, so $z \notin H$, and $z \ne 1$. So $z \ge y$. If $z > y$, then $H \cup \{y\}$ and $G$ also differ first at $z$, and $H \cup \{y\} < G$. If $z = y$, then $G$ contains $y$, the elements $2, \dots, y - 1$ are the only elements below $y$ that $G$ can have, and $G$ and $H \cup \{y\}$ agree above $y$. They have the same size and $H$ contains all of $2, \dots, y - 1$, so $G = H \cup \{y\}$. In both cases $H \cup \{y\} \in \mathcal{J}$, so $H \in \partial \mathcal{J}$. This proves the claim.

The family $\mathcal{F}_0$ has fewer than $m$ members, since $\mathcal{F}_1$ is not empty. So we can use the induction hypothesis for $\mathcal{F}_0$. The family $\mathcal{J}$ has the first $\lvert \mathcal{I}_0 \rvert + 1$ sets, so
$$ \lvert \partial \mathcal{F}_0 \rvert \ge \lvert \partial \mathcal{J} \rvert \ge \lvert \mathcal{I}_1 \rvert > \lvert \mathcal{F}_1 \rvert . $$
But $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$. This is a contradiction.
:::

The bound is exact for each $m$, but $\partial_k(m)$ is not easy to use in a formula. L. Lovász gave a weaker bound that is easy to use. For real $x$ and an integer $k \ge 0$ let $\binom{x}{k} = \frac{x (x-1) \cdots (x-k+1)}{k!}$. For $k \ge 1$ this function increases on $x \ge k - 1$ from 0 to infinity. So for each $m \ge 1$ there is exactly one real number $x \ge k$ with $m = \binom{x}{k}$.

::: corollary cor:sset-lovasz-form (The form of Lovász)
Let $k \ge 1$, let $x \ge k$ be a real number, and let $\mathcal{F}$ be a family of $\binom{x}{k}$ sets of size $k$. Then $\lvert \partial \mathcal{F} \rvert \ge \binom{x}{k-1}$.
:::

::: proof
We use the same induction, on $k$ and then on $m = \binom{x}{k}$. For $k = 1$ the shadow has $1 = \binom{x}{0}$ member. Let $k \ge 2$. As before we can assume that $\mathcal{F}$ is stable under all $S_{1j}$. By the rule of Pascal, which holds for real $x$, we have $\binom{x}{k} = \binom{x-1}{k} + \binom{x-1}{k-1}$.

*Case 1: $\lvert \mathcal{F}_1 \rvert \ge \binom{x-1}{k-1}$.* Let $\lvert \mathcal{F}_1 \rvert = \binom{x'}{k-1}$ with $x' \ge k - 1$. Then $x' \ge x - 1$, and $\lvert \partial \mathcal{F}_1 \rvert \ge \binom{x'}{k-2} \ge \binom{x-1}{k-2}$ by the induction hypothesis. So $\lvert \partial \mathcal{F} \rvert \ge \binom{x-1}{k-1} + \binom{x-1}{k-2} = \binom{x}{k-1}$.

*Case 2: $\lvert \mathcal{F}_1 \rvert < \binom{x-1}{k-1}$.* Then $\lvert \mathcal{F}_0 \rvert > \binom{x-1}{k}$. Since $\mathcal{F}_0$ has a member, $\lvert \mathcal{F}_0 \rvert = \binom{x'}{k}$ with $x' \ge k$. Also $x' > x - 1$: for $x - 1 < k$ this follows from $x' \ge k$, and otherwise the function increases. By the induction hypothesis for $\mathcal{F}_0$, which has fewer than $m$ members, $\lvert \partial \mathcal{F}_0 \rvert \ge \binom{x'}{k-1} \ge \binom{x-1}{k-1} > \lvert \mathcal{F}_1 \rvert$. This contradicts $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$.
:::

::: example ex:sset-seven-triples (Seven triples)
Let $k = 3$ and $m = 7$. The cascade is $7 = \binom{4}{3} + \binom{3}{2}$, so the shadow has at least $\binom{4}{2} + \binom{3}{1} = 9$ pairs. In the form of Lovász we solve $\binom{x}{3} = 7$ and get $x \approx 4.572$. Then $\binom{x}{2} \approx 8.17$, and since the shadow has an integer number of pairs, the bound is again 9. For $m = 5$ the exact bound is 8. Here $x \approx 4.214$ and $\binom{x}{2} \approx 6.77$, so the form of Lovász gives only 7.
:::

@fig:sset-kruskal-katona compares the two bounds for all $m \le 35$.

::: figure fig:sset-kruskal-katona {fig=d7-sset-kruskal-katona width=1}
The smallest shadow of $m$ triples, for $0 \le m \le 35$. The points are the exact values $\partial_3(m)$. The curve is the bound of Lovász, $\binom{x}{2}$ with $m = \binom{x}{3}$. It meets the points at $m = 1, 4, 10, 20, 35$, where $x$ is an integer. At $m = 4, 10, 20, 35$ a flat step ends, and the next triple needs a new element.
:::

## A second proof for intersecting families

The bound in @thm:sset-ekr follows from the theorem of Kruskal and Katona. This was seen by D. E. Daykin. Let $\mathcal{F}$ be an intersecting family of $k$-sets in $[n]$ with $n \ge 2k$. Suppose that $\lvert \mathcal{F} \rvert \ge \binom{n-1}{k-1} + 1$. The complements of the members form a family $\mathcal{G}$ of $(n-k)$-sets with at least $\binom{n-1}{n-k}$ members. Two members of $\mathcal{F}$ meet, so no member of $\mathcal{F}$ is a subset of a member of $\mathcal{G}$.

We take the shadow $n - 2k$ times and come from size $n - k$ to size $k$. A family with at least $\binom{n-1}{r}$ sets of size $r$ has a shadow with at least $\binom{n-1}{r-1}$ sets, by @cor:sset-lovasz-form with $x = n - 1$ for a part of the family. At the end we have at least $\binom{n-1}{k}$ sets of size $k$, and none of them is in $\mathcal{F}$. Together with $\mathcal{F}$ there are at least
$$ \binom{n-1}{k} + \binom{n-1}{k-1} + 1 = \binom{n}{k} + 1 $$
sets of size $k$ in $[n]$. This is a contradiction.

::: check chk:sset-kruskal-katona
1. How many edges does a graph with 12 triangles have at least?
2. The first 6 triples in colex order have a shadow of 9 pairs. Find 6 other triples in $[5]$ with the same shadow that are not these triples up to the names of the elements.
3. Where does the proof of the theorem use that $\mathcal{F}_1$ is not empty?
:::
