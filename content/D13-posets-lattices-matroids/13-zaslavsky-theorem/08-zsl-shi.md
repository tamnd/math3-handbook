---
title: The Shi arrangement
---

By @eq:zsl-shi-regions the Shi arrangement $\mathcal{S}_n$ has $(n + 1)^{n-1}$ regions. For $n = 3$ this is $16$. This section finds the same number in two other places: in cars that park on a one-way street, and in trees. Then it states a labelling of the regions by the parking functions.

## Parking functions

::: definition def:zsl-parking (Parking function) {lean="none: Mathlib has `List.SortedLE` and `Finset.card` but no parking functions; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $n \ge 1$. A **parking function** of length $n$ is a sequence $(a_1, \dots, a_n)$ of positive integers whose increasing rearrangement $b_1 \le b_2 \le \dots \le b_n$ has $b_i \le i$ for $1 \le i \le n$. The set of the parking functions of length $n$ is $\mathrm{PF}_n$.
:::

So $b_1 = 1$, and each entry is at most $n$. The set $\mathrm{PF}_1$ has the one element $(1)$, and $\mathrm{PF}_2 = \{ (1, 1), (1, 2), (2, 1) \}$. We write the sequences of $\mathrm{PF}_3$ as words:
$$ 111, \ 112, \ 121, \ 211, \ 113, \ 131, \ 311, \ 122, \ 212, \ 221, \ 123, \ 132, \ 213, \ 231, \ 312, \ 321 . $$
These are $16$ words. Stanley's notes list the same words [@stanley2007, Definition 6.15].

The name comes from a street. A one-way street has the parking places $1, \dots, n$ in this order, and $n$ cars arrive one after the other. Car $i$ drives to the place $a_i$ and parks at the first empty place from there on. All cars park exactly when $(a_1, \dots, a_n)$ is a parking function [@stanley2007, Section 6.2]. We do not use this form. The proof below parks the cars on a round place, where each car finds a place.

::: theorem thm:zsl-parking (Number of parking functions) {lean="none: Mathlib has `Finset.card` but no parking functions; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
For each $n \ge 1$, $\lvert \mathrm{PF}_n \rvert = (n + 1)^{n-1}$.
:::

::: proof
The proof is due to Pollak [@stanley2007, Proposition 6.20]. Put $n + 1$ places $1, \dots, n + 1$ on a circle, in this order, with the place $1$ after the place $n + 1$. Let $w = (w_1, \dots, w_n)$ with each $w_i \in \{1, \dots, n + 1\}$; there are $(n + 1)^n$ such sequences. The cars $1, \dots, n$ arrive in this order. Car $i$ drives to the place $w_i$, goes on around the circle, and parks at the first empty place that it meets. There are more places than cars, so each car parks, and at the end exactly one place is empty. Call it $e(w)$.

Step 1: rotation. For $k \in \mathbb{Z}$ let $w + k$ be the sequence of the numbers $w_i + k$, each taken modulo $n + 1$ in $\{1, \dots, n + 1\}$. The turn of the circle by $k$ places maps each step of the parking for $w$ to the step for $w + k$. So $e(w + k) = e(w) + k$ modulo $n + 1$. The $n + 1$ sequences $w + k$ with $0 \le k \le n$ are different, since their first entries differ. So the $(n + 1)^n$ sequences fall into classes of $n + 1$, and in each class exactly one sequence has $e = n + 1$. So exactly $(n + 1)^{n-1}$ sequences have $e(w) = n + 1$.

Step 2: if $e(w) = n + 1$, then $w$ is a parking function. A car that reaches the place $n + 1$ parks there, since this place is never taken. So no car reaches it. So each $w_i \le n$, and each car parks at a place $\ge w_i$. The $n$ cars fill the places $1, \dots, n$. For each $i$, the places $1, \dots, i$ hold $i$ cars, and each of them has $w \le i$. So at least $i$ entries of $w$ are at most $i$, that is, $b_i \le i$.

Step 3: if $w$ is a parking function, then $e(w) = n + 1$. Each entry is at most $n$. Suppose that some car reaches the place $n + 1$, and let $c$ be the first such car. Up to then, each car moved from its place $w_i$ upward, inside $\{1, \dots, n\}$. When car $c$ reaches $n + 1$, the places $w_c, \dots, n$ are full. Let $j$ be the smallest number such that the places $j, \dots, n$ are full at this time. Then $j \le w_c$. If $j = 1$, then $n$ cars are parked and car $c$ is one more, a contradiction. Let $j \ge 2$. The place $j - 1$ is empty, and it was empty before. So no car parked at a place $\ge j$ came from a place $< j$. So these $n - j + 1$ cars and car $c$ have entries $\ge j$. Then at most $j - 2$ entries are at most $j - 1$, so $b_{j-1} \ge j$. This contradicts $b_{j-1} \le j - 1$.

By Steps 2 and 3, $\mathrm{PF}_n$ is the set of the sequences $w$ with $e(w) = n + 1$. Step 1 counts them.
:::

The number was first found by Konheim and Weiss, as Stanley's notes record [@stanley2007, Section 6.2]. By @thm:cayley-formula there are also $(n + 1)^{n-1}$ trees with the vertex set $\{0, 1, \dots, n\}$, for each $n \ge 1$. So three families have the same size: the regions of $\mathcal{S}_n$, the parking functions of length $n$, and these trees. Several bijections between the parking functions and the trees are known [@stanley2007, Section 6.2]; we do not need them.

## The labelling of Pak and Stanley

A bijection between the regions and the parking functions explains the first equality. Let $R_0$ be the region of $\mathcal{S}_n$ with
$$ x_1 > x_2 > \dots > x_n > x_1 - 1 , $$
so $0 < x_i - x_j < 1$ for all $i < j$ on $R_0$. A hyperplane *separates* two regions if they lie on different sides of it. For a region $R$ of $\mathcal{S}_n$, let $\lambda(R) = (\lambda_1, \dots, \lambda_n)$ be the sequence that we get from $(0, \dots, 0)$ in this way. Each hyperplane $x_i = x_j$ with $i < j$ that separates $R$ from $R_0$ adds $1$ to $\lambda_j$. Each hyperplane $x_i - x_j = 1$ with $i < j$ that separates $R$ from $R_0$ adds $1$ to $\lambda_i$. So $\lambda(R_0) = (0, \dots, 0)$.

::: theorem thm:zsl-pak-stanley (Labelling of Pak and Stanley) {lean="none: stated here and proved in an exercise of this chapter; Mathlib has no arrangements"}
For each $n \ge 1$, the map $R \mapsto \lambda(R) + (1, \dots, 1)$ is a bijection from the set of the regions of $\mathcal{S}_n$ onto $\mathrm{PF}_n$.
:::

This form is Theorem 6.23 of Stanley's notes [@stanley2007]. The labelling was proposed by Pak [@stanley1998, Section 2]. Stanley first stated the theorem without a proof [@stanley1996, Theorem 5.1], with the roles of $i$ and $j$ exchanged and with places that start at $0$. He then proved it, also for the arrangements with the hyperplanes $x_i - x_j = -k + 1, \dots, k$ [@stanley1998, Theorem 2.1]. This section states the theorem; @exr:zsl-pak-stanley leads through a proof. @fig:zsl-shi shows the labels for $n = 3$, made by a program.

::: figure fig:zsl-shi {fig=d13-zsl-shi width=0.8}
The Shi arrangement $\mathcal{S}_3$ in the plane $x_1 + x_2 + x_3 = 0$. The thick lines are $x_i = x_j$, and the thin lines are $x_i - x_j = 1$. Each region $R$ carries the word $\lambda(R) + (1, 1, 1)$. The $16$ words are the parking functions of length $3$. The $4$ shaded regions are the relatively bounded regions.
:::

In the figure, the region $R_0$ carries $111$. A step across one wall, away from $R_0$, adds $1$ to one letter. The sum of the letters of $\lambda(R)$ is the number of hyperplanes that separate $R$ from $R_0$.

::: check chk:zsl-shi

1. Find the three regions of $\mathcal{S}_2$ in $\mathbb{R}^2$ and their labels $\lambda(R) + (1, 1)$.
2. Run the round parking of the proof of @thm:zsl-parking for $n = 2$ and $w = (3, 3)$. Which place stays empty, and which $k$ makes $w + k$ a parking function?
:::
