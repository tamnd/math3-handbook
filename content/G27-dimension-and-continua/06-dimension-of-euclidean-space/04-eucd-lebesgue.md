---
title: "Lebesgue's covering theorem"
---

A cube cannot be covered by finitely many small closed sets so that no point lies in $n + 1$ of them. We prove this with the KKM lemma of Chapter 1.

## The theorem

In this section a *face condition* on a family of subsets of $I^n$ means that no member meets two opposite faces $A_i$ and $B_i$.

::: theorem thm:eucd-lebesgue (Lebesgue's covering theorem) {lean="none: Mathlib has no order of a family of sets and no KKM lemma; not yet tied"}
Let $n \ge 1$, and let $\mathcal{F} = (F_1, \dots, F_m)$ be a finite cover of $I^n$ by closed sets. Suppose that no $F_k$ meets both $A_i$ and $B_i$, for any $i$. Then some point of $I^n$ lies in at least $n + 1$ members of $\mathcal{F}$. That is, $\operatorname{ord} \mathcal{F} \ge n$ (@def:covd-order).
:::

This is **Lebesgue's covering theorem**. Engelking derives it from @thm:eucd-faces [@engelking1978, Theorem 1.8.15], and Hurewicz and Wallman prove it with partitions as well [@hurewicz1941, Chapter IV, Theorem IV 2]. We give a different proof, from @lem:pean-kkm. Here is its plan in four steps.

1. Sort the members into $n + 1$ groups $0, 1, \dots, n$. A member of group $j \ge 1$ misses $B_j$, and a member of group $0$ misses every $A_i$.
2. Map the simplex $\Delta^n$ onto $I^n$ so that the facet $t_j = 0$ goes into $B_j$, and each point where $t_0$ is not the largest coordinate goes into some face $A_i$.
3. Pull back the unions of the groups. The closed sets that we get satisfy the condition of the KKM lemma.
4. A common point of these sets gives a point of $I^n$ in a member of each group.

::: proof
*Groups.* Let $F$ be a member of $\mathcal{F}$. If $F$ meets none of $A_1, \dots, A_n$, we put $F$ in group $0$. Otherwise, let $j$ be the least index with $F \cap A_j \ne \varnothing$, and put $F$ in group $j$. By the face condition, $F \cap B_j = \varnothing$. For $j = 0, 1, \dots, n$ let $K_j$ be the union of the members in group $j$, with $K_j = \varnothing$ when the group is empty. Each $K_j$ is a finite union of closed sets, so it is closed. The sets $K_0, \dots, K_n$ cover $I^n$, and
$$ K_j \cap B_j = \varnothing \quad (j = 1, \dots, n), \qquad K_0 \cap A_i = \varnothing \quad (i = 1, \dots, n) . $$

*The map.* For $t = (t_0, \dots, t_n) \in \Delta^n$ let $m(t) = \max \{ t_0, \dots, t_n \}$. The coordinates of $t$ add up to $1$, so $m(t) \ge \frac{1}{n+1} > 0$. Define $\psi \colon \Delta^n \to I^n$ by
$$ \psi(t) = \Bigl( 1 - \frac{t_1}{m(t)}, \; \dots, \; 1 - \frac{t_n}{m(t)} \Bigr) . $$
The map $m$ is continuous and positive, so $\psi$ is continuous. Its values lie in $I^n$, since $0 \le t_j \le m(t)$. It has two properties.

(a) If $j \ge 1$ and $t_j = 0$, then $\psi(t)_j = 1$, so $\psi(t) \in B_j$.

(b) If $t_0 < m(t)$, then $m(t) = t_i$ for some $i \ge 1$. So $\psi(t)_i = 0$ and $\psi(t) \in A_i$.

*The KKM condition.* Put $C_j = \psi^{-1}(K_j)$ for $j = 0, \dots, n$. These sets are closed in $\Delta^n$, because $\psi$ is continuous and $K_j$ is closed. Let $t \in \Delta^n$ and $x = \psi(t)$. We find a $j$ in the carrier $\chi(t)$ with $t \in C_j$. The sets $K_j$ cover $I^n$. If $x \in K_j$ for some $j \ge 1$, then $x \notin B_j$, so $t_j > 0$ by (a), and this $j$ serves. Otherwise $x$ lies only in $K_0$. Then $x$ lies in no face $A_i$, so $t_0 = m(t) > 0$ by (b), and $j = 0$ serves.

*Conclusion.* By @lem:pean-kkm there is a point $t \in C_0 \cap C_1 \cap \dots \cap C_n$. The point $x = \psi(t)$ lies in $K_j$ for each $j$, so it lies in a member of group $j$ for each $j$. The groups have no common members. So $x$ lies in $n + 1$ distinct members of $\mathcal{F}$.
:::

Each hypothesis enters at one place. The members are closed and finitely many, so the sets $K_j$ and $C_j$ are closed. The KKM lemma needs closed sets: its proof takes a limit of points of $C_i$ and needs the limit in $C_i$. Compactness enters inside the KKM lemma, where a sequence of fully labelled simplices in the compact set $\Delta^n$ has a convergent subsequence. The face condition gives the two equations for the $K_j$, which are exactly what the KKM condition uses.

No hypothesis can be dropped. Take $n = 1$.

- The cover of $I$ by $[0, \frac12)$ and $[\frac12, 1]$ meets the face condition and has order $0$. The first set is not closed.
- The cover of $I$ by the singletons $\{ x \}$, $x \in I$, is closed and meets the face condition, and it has order $0$. It is infinite.
- The cover $\{ I \}$ is finite and closed, and it has order $0$. Its only member meets both $A_1 = \{ 0 \}$ and $B_1 = \{ 1 \}$.

The bound $n$ is the best possible. Take $N \ge 2$. The nonempty sets $I^n \cap \frac1N B_k$ of the proof of @thm:eucd-fundamental form a finite closed cover of order at most $n$. Each of them lies in a product of intervals of length $\frac1N < 1$, so it meets the face condition. By @thm:eucd-lebesgue, its order is exactly $n$.

## The map from the simplex

The set $\Delta_0 = \{ t \in \Delta^n : t_0 = m(t) \}$ is the part of the simplex where $t_0$ is the largest coordinate. The map $\psi$ sends $\Delta_0$ bijectively onto $I^n$. Indeed, given $x \in I^n$, the point $t$ of $\Delta_0$ with $\psi(t) = x$ must have $t_j = (1 - x_j) t_0$ for $j \ge 1$. The sum of the coordinates is $1$, so
$$ t_0 = \frac{1}{1 + (1 - x_1) + \dots + (1 - x_n)} , \qquad t_j = (1 - x_j) \, t_0 . $$
They give $0 \le t_j \le t_0$, so $t \in \Delta_0$, and they define a continuous inverse. So $\psi$ maps $\Delta_0$ homeomorphically onto $I^n$. The vertex $e_0$ goes to the corner $(1, \dots, 1)$. The rest of the simplex is squeezed into the faces $A_i$: the part where $t_i$ is the largest coordinate goes into $A_i$. For $n = 2$ the set $\Delta_0$ is the kite with the corners $e_0$, $\frac12(e_0 + e_1)$, $\frac12(e_0 + e_2)$ and the centre $\frac13(e_0 + e_1 + e_2)$. These go to the corners $(1, 1)$, $(0, 1)$, $(1, 0)$ and $(0, 0)$ of the square.

So the proof reads a cover of the cube as a labelling of the simplex. A point of the kite gets the label of the group that covers its image. A point outside the kite lies over a face $A_i$, and the face condition gives it a label in its carrier.

## A cover of the square

::: example ex:eucd-four-sets (Four rectangles)
Cover $I^2$ by the four closed rectangles
$$ \begin{aligned} F_1 &= [0, \tfrac23] \times [0, \tfrac12], & F_2 &= [\tfrac23, 1] \times [0, \tfrac12], \\ F_3 &= [0, \tfrac13] \times [\tfrac12, 1], & F_4 &= [\tfrac13, 1] \times [\tfrac12, 1]. \end{aligned} $$
@fig:eucd-lebesgue shows this cover. No rectangle is as wide or as high as the square, so the face condition holds. The points $(\frac13, \frac12)$ and $(\frac23, \frac12)$ lie in three members each: the first in $F_1, F_3, F_4$, the second in $F_1, F_2, F_4$. No point lies in all four, since $F_2 \cap F_3 = \varnothing$. So $\operatorname{ord} \mathcal{F} = 2$, as @thm:eucd-lebesgue demands.

We follow the proof. The rectangle $F_1$ meets $A_1$, so it goes to group $1$. The rectangle $F_2$ misses $A_1$ and meets $A_2$, so it goes to group $2$. The rectangle $F_3$ meets $A_1$ and goes to group $1$. The rectangle $F_4$ meets neither $A_1$ nor $A_2$, so it goes to group $0$. Hence
$$ K_0 = F_4, \qquad K_1 = F_1 \cup F_3, \qquad K_2 = F_2 , $$
and $K_0 \cap K_1 \cap K_2 = \{ (\frac23, \frac12) \}$. The point of $\Delta_0$ over it is $t = (\frac{6}{11}, \frac{2}{11}, \frac{3}{11})$, by the formulas above. The other triple point $(\frac13, \frac12)$ lies in no member of group $2$, so the proof does not find it.
:::

::: figure fig:eucd-lebesgue {fig=g27-eucd-lebesgue width=0.6}
The cover of @ex:eucd-four-sets. No rectangle meets two opposite sides. The two marked points each lie in three rectangles, and no point lies in four.
:::

@fig:eucd-colouring shows the proof at work for this cover. We subdivide $\Delta^2$ into small triangles and give each vertex $t$ the least label $j \in \chi(t)$ with $\psi(t) \in K_j$. The KKM condition says that such a label exists, so this is a Sperner labelling (@thm:pean-sperner). Exactly one small triangle has all three labels, and it lies near $(\frac{6}{11}, \frac{2}{11}, \frac{3}{11})$.

::: figure fig:eucd-colouring {fig=g27-eucd-colouring width=0.6}
The labelling of $\Delta^2$, with $12$ parts on each side, for the cover of @ex:eucd-four-sets. Black dots have label $0$, coloured dots label $1$ and hollow dots label $2$. The dashed lines bound the kite $\Delta_0$. The shaded triangle is the only one with all three labels.
:::

## Small covers

A set of diameter less than $1$ cannot meet two opposite faces of $I^n$, since these faces are at distance $1$. So @thm:eucd-lebesgue has a form with no faces in it.

::: corollary cor:eucd-small-covers (Small closed covers of the cube) {lean="none: Mathlib has no order of a family of sets; not yet tied"}
Let $n \ge 1$. Each finite cover of $I^n$ by closed sets of diameter less than $1$ has order at least $n$.
:::

::: proof
A closed set of diameter less than $1$ meets at most one of $A_i$ and $B_i$, because $\lvert x_i - y_i \rvert = 1$ for $x \in A_i$ and $y \in B_i$. Apply @thm:eucd-lebesgue.
:::

The corollary gives a second proof that $\dim I^n \ge n$, with Sperner's lemma in place of Brouwer's theorem. The cube is compact, so finitely many open sets $I^n \cap B(x, \frac13)$ cover it. If $\dim I^n \le n - 1$, part 5 of @lem:covd-shrink-order gives a finite closed refinement of order at most $n - 1$. Its members lie in balls of radius $\frac13$, so they have diameter at most $\frac23 < 1$. This contradicts @cor:eucd-small-covers.

So a cube is not covered by small closed sets of order less than $n$. Lebesgue's bricks show that order $n$ can be reached with closed sets as small as we wish.

::: check chk:eucd-lebesgue
1. Let $n = 1$. Show directly that in a finite closed cover of $I$ with the face condition, two members meet.
2. In @ex:eucd-four-sets, find the point $t \in \Delta_0$ with $\psi(t) = (\frac13, \frac12)$. Which of the sets $C_0, C_1, C_2$ contain it?
3. The two rectangles $[0, 1] \times [0, \frac12]$ and $[0, 1] \times [\frac12, 1]$ cover $I^2$, and the cover has order $1$. Why does this not contradict @thm:eucd-lebesgue?
:::
