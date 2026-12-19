---
title: The Vitali covering lemma
---

To bound the measure of a union of balls, we want disjoint balls, whose measures add. From a family of overlapping balls we pick disjoint ones, and pay with a constant. The **Vitali covering lemma** below does this. For a ball $B = B(x, r)$ write $3B = B(x, 3r)$, so that $m(3B) = 3^n m(B)$ by @prop:omeas-dilation.

::: theorem thm:ldiff-vitali-lemma (Vitali covering lemma)
1. Let $B_1, \dots, B_k$ be open balls in $\mathbb{R}^n$. Some of them, $B_{i_1}, \dots, B_{i_j}$, are disjoint and satisfy
$$ \bigcup_{i=1}^{k} B_i \subseteq \bigcup_{l=1}^{j} 3 B_{i_l} , \qquad m\Big( \bigcup_{i=1}^{k} B_i \Big) \le 3^n \sum_{l=1}^{j} m(B_{i_l}) . $$ {#eq:ldiff-vitali}
2. Let $\mathcal{F}$ be any family of open balls in $\mathbb{R}^n$ whose radii are bounded. Then $\mathcal{F}$ has a countable subfamily $\mathcal{G}$ of disjoint balls with $\bigcup_{B \in \mathcal{F}} B \subseteq \bigcup_{B \in \mathcal{G}} 5B$.
:::

The proof of part 1 is a greedy choice. @alg:ldiff-vitali states it, and @fig:ldiff-vitali shows it at work.

::: algorithm alg:ldiff-vitali (Greedy choice of disjoint balls)
1. given open balls $B_1, \dots, B_k$
2. sort them so that the radii decrease, and start with no chosen ball
3. for each ball in this order: choose it if it meets no ball chosen so far
4. return the chosen balls
:::

```go file=examples/N6/maximal/maximal.go region=vitali
for _, i := range order {
    ok := true
    for _, j := range chosen {
        if balls[i].Meets(balls[j]) {
            ok = false
            break
        }
    }
    if ok {
        chosen = append(chosen, i)
    }
}
```

::: figure fig:ldiff-vitali {fig=n6-ldiff-vitali width=0.8}
Twelve discs in the plane (grey). The greedy choice keeps the four discs in accent, which are disjoint. The discs with three times their radii (dashed) cover all twelve discs.
:::

::: proof
For part 1, the chosen balls are disjoint by step 3. Let $B = B(x, r)$ be a ball that was not chosen. It meets a chosen ball $B' = B(x', r')$ that came before it, so $r' \ge r$. For $y \in B$ and a point $z \in B \cap B'$,
$$ |y - x'| \le |y - x| + |x - z| + |z - x'| < 2r + r' \le 3r' , $$
so $B \subseteq 3B'$. Each chosen ball lies in its own triple, so the union of all the balls lies in the union of the triples. Then
$$ m\Big( \bigcup_i B_i \Big) \le \sum_l m(3 B_{i_l}) = 3^n \sum_l m(B_{i_l}) . $$
Part 2 is @exr:ldiff-vitali-proof.
:::

The algorithm compares each ball with the chosen ones, so it takes at most $k^2$ tests after sorting. The radius order matters. A small ball chosen first may block a large ball, and the large ball need not lie in the triple of the small one. In part 2 the radii must be bounded: the balls $B(0, k)$ for $k = 1, 2, \dots$ meet each other, so $\mathcal{G}$ has one ball, and $5B$ is bounded.

::: check chk:ldiff-vitali-lemma
1. Apply @alg:ldiff-vitali to the intervals $(0, 2)$, $(1, 4)$ and $(3.5, 4.5)$ of $\mathbb{R}$. Which does it choose? Check @eq:ldiff-vitali.
2. On $\mathbb{R}$, give two intervals $I \subseteq J$ for which choosing $I$ first breaks the inclusion of $J$ in $3I$.
:::
