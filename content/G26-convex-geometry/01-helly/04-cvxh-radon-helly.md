---
title: Radon and Helly
---

Four points in the plane can lie in two ways (@fig:cvxh-radon). Take the square $x_1 = (0, 0)$, $x_2 = (2, 0)$, $x_3 = (0, 2)$ and $x_4 = (2, 2)$. Its affine relation is $x_1 - x_2 - x_3 + x_4 = 0$. The points with a positive coefficient are $x_1$ and $x_4$, and the others are $x_2$ and $x_3$. So the diagonals meet: $\frac12(x_1 + x_4) = (1, 1) = \frac12(x_2 + x_3)$. Now take the triangle $x_1 = (0, 0)$, $x_2 = (3, 0)$, $x_3 = (1, 3)$ with the point $x_4 = (1, 1)$ inside it. The affine relation is
$$4x_1 + 2x_2 + 3x_3 - 9x_4 = 0, \qquad 4 + 2 + 3 - 9 = 0.$$
Here one side has only one point, and $x_4 = \frac49 x_1 + \frac29 x_2 + \frac13 x_3$.

::: figure fig:cvxh-radon {fig=g26-cvxh-radon width=0.9}
The two kinds of Radon partition of four points in the plane. Left: the corners of a square split into the two diagonals, which meet at $(1, 1)$. Right: the point $x_4 = (1, 1)$ inside the triangle $x_1 x_2 x_3$ is the only point on its side.
:::

::: theorem thm:cvxh-radon (Radon's theorem) {lean="none: Mathlib has it as Convex.radon_partition"}
Let $x_1, \dots, x_m$ be points of $\mathbb{R}^n$ with $m \ge n + 2$, and let repeated points be allowed. Then there is a partition $\{1, \dots, m\} = I \cup J$ into two disjoint sets with
$$\operatorname{conv}\{x_i : i \in I\} \cap \operatorname{conv}\{x_j : j \in J\} \ne \varnothing.$$
Let $m = n + 2$, and let each $n + 1$ of the points be affinely independent. Then the pair $\{I, J\}$ and the common point of the two hulls are unique.
:::

The partition is a **Radon partition**, and a common point of the two hulls is a Radon point. The theorem is **Radon's theorem**.

::: proof
By @lem:cvxh-affine-relation the points have an affine relation $(\mu_i)$ with not all $\mu_i = 0$. Let $I$ be the set of the $i$ with $\mu_i > 0$, and $J$ the rest. Since $\sum_i \mu_i = 0$ and $\mu \ne 0$, the set $I$ is not empty, and $s = \sum_{i \in I} \mu_i > 0$. The relation says $\sum_{i \in I} \mu_i x_i = \sum_{j \in J} (-\mu_j) x_j$, and $\sum_{j \in J} (-\mu_j) = s$. So the point
$$p = \sum_{i \in I} \frac{\mu_i}{s} x_i = \sum_{j \in J} \frac{-\mu_j}{s} x_j$$
lies in both hulls.

Now let $m = n + 2$ with the hypothesis on $n + 1$ points. The map $\mu \mapsto \sum_i \mu_i (x_i, 1)$ from $\mathbb{R}^{n+2}$ to $\mathbb{R}^{n+1}$ is linear. Its image contains $n + 1$ linearly independent vectors, so its kernel has the dimension $1$ by @thm:rank-nullity-maps. The kernel is the set of affine relations. A relation $\mu \ne 0$ has all $\mu_i \ne 0$, since otherwise $n + 1$ of the points would have a relation. Let $\{I', J'\}$ be a Radon partition with a common point $q = \sum_{I'} \alpha_i x_i = \sum_{J'} \beta_j x_j$, two convex combinations. Put $\nu_i = \alpha_i$ for $i \in I'$ and $\nu_j = -\beta_j$ for $j \in J'$. Then $\nu$ is an affine relation, and $\nu \ne 0$, so $\nu = c\mu$ with $c \ne 0$. Hence all $\nu_i \ne 0$, and $I'$ is the set where $c\mu_i > 0$. So $I' = I$ or $I' = J$, and the coefficients $\alpha_i$ are $\mu_i/s$ or $-\mu_j/s$. Thus $q = p$.
:::

Without the hypothesis on $n + 1$ points the partition need not be unique. The points $0$, $0$, $1$ and $1$ on a line allow the partitions $\{x_1, x_3\} \cup \{x_2, x_4\}$ and $\{x_1, x_2, x_3\} \cup \{x_4\}$.

The program finds the relation as in @sec:cvxh-caratheodory and splits by the signs.

```go file=examples/G26/helly/helly.go region=radon
// Radon returns a partition of the indices of pts into pos and rest and a
// point p in the hulls of both parts. The indices i with c_i > 0 form
// pos, and p = sum_{c_i>0} c_i pts[i] / sum_{c_i>0} c_i. It returns
// ok = false when the points are affinely independent.
func Radon(pts []Vec) (pos, rest []int, p Vec, ok bool) {
    c := AffineRelation(pts)
    if c == nil {
        return nil, nil, nil, false
    }
    s := new(big.Rat)
    p = make(Vec, len(pts[0]))
    for j := range p {
        p[j] = new(big.Rat)
    }
    for i, ci := range c {
        if ci.Sign() <= 0 {
            rest = append(rest, i)
            continue
        }
        pos = append(pos, i)
        s.Add(s, ci)
        for j := range p {
            p[j].Add(p[j], new(big.Rat).Mul(ci, pts[i][j]))
        }
    }
    for j := range p {
        p[j].Quo(p[j], s)
    }
    return pos, rest, p, true
}
```

For the square it finds the point $(1, 1)$ again, and for the triangle with its inner point it finds $(1, 1)$ as the only point on its side.

## Helly's theorem

Look at four convex sets $C_1, \dots, C_4$ in the plane, of which each three meet. For each $i$ choose a point $x_i$ in the three sets $C_j$ with $j \ne i$. The four points have a Radon partition, say $\{x_1, x_3\}$ and $\{x_2, x_4\}$, and a Radon point $p$ (@fig:cvxh-helly). Both $x_1$ and $x_3$ lie in $C_2$ and in $C_4$, so the segment between them lies there too, and $p \in C_2 \cap C_4$. In the same way $p \in C_1 \cap C_3$. So $p$ lies in all four sets.

::: figure fig:cvxh-helly {fig=g26-cvxh-helly width=0.6}
The proof of Helly's theorem for four sets in the plane. The point $x_i$ lies in each set except perhaps $C_i$. The four triangles are the sets $\operatorname{conv}\{x_j : j \ne i\}$, the least convex sets that the proof allows. The Radon point $p$ of the four points lies in all of them.
:::

::: theorem thm:cvxh-helly (Helly's theorem) {lean="none: Mathlib has it as Convex.helly_theorem"}
Let $C_1, \dots, C_m$ be convex sets in $\mathbb{R}^n$ with $m \ge n + 1$. Suppose that each $n + 1$ of them have a common point. Then all $m$ of them have a common point.
:::

This is **Helly's theorem on convex sets**. The sets need not be closed or bounded.

::: proof
We use induction on $m$. For $m = n + 1$ the claim is the hypothesis. Let $m \ge n + 2$. Each $m - 1$ of the sets satisfy the hypothesis, so they have a common point by induction. For each $i$ choose a point
$$x_i \in \bigcap_{j \ne i} C_j.$$
Some of these points may be equal. By @thm:cvxh-radon there is a partition $I \cup J$ of the indices and a point $p$ in both hulls. Fix $k$. If $k \notin I$, then $x_i \in C_k$ for all $i \in I$, and $p \in \operatorname{conv}\{x_i : i \in I\} \subseteq C_k$, since $C_k$ is convex. If $k \in I$, then $k \notin J$, and in the same way $p \in C_k$. So $p$ lies in all the sets.
:::

Each hypothesis is needed.

- Convexity: the sets $\{0, 1\}$, $\{1, 2\}$ and $\{0, 2\}$ in $\mathbb{R}$ meet two by two, but not all three.
- Finitely many sets: the closed half-lines $[k, \infty)$ with $k = 1, 2, \dots$ are convex, and each finitely many of them meet, but no point lies in all of them.
- Closed sets: the intervals $(0, 1/k]$ are bounded and convex, and again each finitely many meet, but all of them have no common point.

For infinite families, one compact set and closed other sets are enough.

::: corollary cor:cvxh-helly-infinite (Helly's theorem for infinite families) {lean="none: Mathlib has the compact form as Convex.helly_theorem_compact"}
Let $\mathcal{F}$ be a family of closed convex sets in $\mathbb{R}^n$ with at least $n + 1$ members, and let one member $K$ be compact. Suppose that each $n + 1$ members of $\mathcal{F}$ have a common point. Then all members of $\mathcal{F}$ have a common point.
:::

::: proof
Each finite subfamily has a common point. If it has at least $n + 1$ members, this is @thm:cvxh-helly. If it has fewer, we add other members until there are $n + 1$, and these meet.

Suppose that no point lies in all members. Then each $x \in K$ lies outside some member $C$. So the sets $K \setminus C$ with $C \in \mathcal{F}$ cover $K$. They are open in $K$, since each $C$ is closed. The set $K$ is sequentially compact, so it is compact for open covers by @thm:cpt-sequential-equivalence. Hence finitely many of these sets cover $K$, say $K \setminus C_1, \dots, K \setminus C_p$. Then $K \cap C_1 \cap \dots \cap C_p = \varnothing$. This contradicts the first paragraph.
:::

Closedness of the other sets is needed here too. Take $K = [0, 1]$ and the sets $(0, 1/k]$. Each finitely many of them meet, but all of them have no common point.

::: check chk:cvxh-radon-helly

1. Find an affine relation of the points $0$, $2$ and $5$ on the line, the Radon partition and the Radon point.
2. The three sides of a triangle are convex sets, and each two of them meet. Why does this not contradict @thm:cvxh-helly?
3. Why do the half-lines $[k, \infty)$ not contradict @cor:cvxh-helly-infinite?
:::
