---
title: Computing with matrices as permutations
---

A computer can store a group of permutations by a short chain of stabilizers, see @alg:alt-schreier-sims. To use this for a group of matrices over $\mathbb{F}_q$, we let the matrices act on a finite set. The points of the projective space are a good choice.

::: algorithm alg:pslq-points (The order of a group of matrices)
*Input:* a field $\mathbb{F}_q$ and matrices $g_1, \dots, g_k \in \mathrm{GL}_n(q)$, which generate a group $H$.

*Output:* the order of $H$ and the order of its image $\bar{H}$ in $\mathrm{PGL}_n(q)$.

1. List the points of $\mathbb{F}_q^n$. Represent each point by its vector whose last nonzero coordinate is 1.
2. For each $g_i$ and each point $\langle v \rangle$ compute $g_iv$, and divide it by its last nonzero coordinate. This gives a permutation $\pi_i$ of the points.
3. Compute the order of the permutation group $\langle \pi_1, \dots, \pi_k \rangle$ with @alg:alt-schreier-sims. This is $|\bar{H}|$.
4. Do the steps 2 and 3 with the nonzero vectors in place of the points, without the division. This gives $|H|$.
:::

The algorithm is correct. A matrix that fixes all vectors is 1, so $H$ acts faithfully on the vectors. By @lem:pslq-points a matrix that fixes all points is scalar, so the group in step 3 is the image of $H$ in $\mathrm{PGL}_n(q)$. The quotient $|H|/|\bar{H}|$ is the number of scalar matrices in $H$.

Step 4 is more expensive, because there are $q - 1$ times as many vectors as points. For $\mathrm{SL}_3(4)$ there are 63 vectors and 21 points, with the orders $60480$ and $20160$. In our Go program the elements of $\mathbb{F}_q$ are the numbers $0, \dots, q - 1$, and `f.Mul` is the multiplication table. Steps 1 and 2 are the following lines.

```go file=examples/A15/linear/points.go region=points
points, at := f.Points(len(ms[0])), map[int]int{}
for i, v := range points {
    at[f.code(v)] = i
}
for _, m := range ms {
    g := make(perm.Perm, len(points))
    for i, v := range points {
        w := f.Apply(m, v)
        last := len(w) - 1
        for w[last] == 0 {
            last--
        }
        c := f.Inv(w[last])
        for k := range w {
            w[k] = f.Mul[c][w[k]]
        }
        g[i] = at[f.code(w)]
    }
    gens = append(gens, g)
}
```

::: example ex:pslq-chain (A chain of stabilizers)
We follow the algorithm of Schreier and Sims for $G = \mathrm{PSL}_3(4)$ on the 21 points. The group is transitive, and the stabilizer of $\langle e_1 \rangle$ is transitive on the other 20 points, because $G$ is 2-transitive.

Let $c$ be a vector outside the plane $\langle e_1, e_2 \rangle$. The matrix with the columns $se_1, e_2, c$ has determinant 1 for a suitable $s$. So the stabilizer of $\langle e_1 \rangle$ and $\langle e_2 \rangle$ is transitive on the $21 - 5 = 16$ points outside the line through these two points. The stabilizer of the three points $\langle e_i \rangle$ comes from the diagonal matrices of determinant 1. There are 9 of them, and 3 are scalar. So
$$
|G| = 21 \cdot 20 \cdot 16 \cdot 3 = 20160 .
$$
This is the number of @eq:pslq-orders. The last group moves $\langle e_1 + e_2 + e_3 \rangle$ to three different points, so only 1 fixes all four points. An element of $G$ is determined by the images of these four points.
:::

## Random pairs that generate

How do we find small sets of generators? For a simple group we can try random elements.

::: example ex:pslq-random (How often two elements generate the group)
For a prime $p$ let $\pi(p)$ be the share of the pairs $(g, h)$ in $\mathrm{PSL}_2(p)$ that generate the group. A program finds it by a complete count. By symmetry it tests only one $g$ from each conjugacy class, and one $h$ from each orbit of the centralizer of $g$.

| $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\pi(p)$ | 0.500 | 0.667 | 0.633 | 0.679 | 0.770 | 0.907 | 0.925 | 0.918 | 0.949 | 0.957 | 0.959 |

For $p = 5$ the exact value is $19/30$, or 2280 of 3600 pairs. There is a jump between $p = 11$ and $p = 13$. For $p = 5, 7, 11$ there are subgroups of the small index $p$ by @thm:pslq-galois, and two elements lie easily in one of them. But $\pi(19) < \pi(17)$, so the numbers do not always grow.
:::

If each trial succeeds with probability $\pi$, then we need $1/\pi$ trials on average. For $p = 7$ this is about 1.5. To test a pair we compute the order of the group that it generates with @alg:pslq-points, and compare it with @eq:pslq-orders.

The share $\pi(p)$ tends to 1 when $p$ grows, and this holds in much greater generality. Kantor and Lubotzky proved this in 1990 for the classical simple groups, when the order goes to infinity [@kantorlubotzky1990]. The groups $\mathrm{PSL}_n(q)$ are among them. Their proof uses the classification of the finite simple groups, and we only state the result. The corresponding statement for the groups $A_n$ is a theorem of Dixon, see [@dixon1969].

::: check chk:pslq-computing
1. How many points and how many nonzero vectors does @alg:pslq-points use for $\mathrm{SL}_4(3)$? What is the quotient of the two orders?
2. The vectors $(1, 2, 0)$ and $(3, 1, 0)$ over $\mathbb{F}_5$ are given. Which representatives does step 1 of @alg:pslq-points use for their points?
3. Two random elements generate $\mathrm{PSL}_2(13)$ with probability $0.907$. What is the probability that two independent trials both fail?
:::
