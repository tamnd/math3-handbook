---
title: Colours and Tverberg's theorem
---

Radon's theorem cuts $n + 2$ points into two parts whose hulls meet. Tverberg's theorem cuts more points into $r$ parts. We prove it with a coloured form of Carathéodory's theorem.

## The colourful Carathéodory theorem

Colour the points of $A_0, \dots, A_n \subseteq \mathbb{R}^n$ with $n + 1$ colours. A rainbow set has one point of each colour. In @fig:cvxh-colourful each class of three points has the origin in its hull. Of the $27$ rainbow triangles, exactly $9$ contain the origin.

::: figure fig:cvxh-colourful {fig=g26-cvxh-colourful width=0.9}
Three triangles in three colours, each with the origin inside. The thick rainbow triangle contains the origin, and the dashed one does not.
:::

::: theorem thm:cvxh-colourful (Colourful Carathéodory theorem) {lean="none: we found no form of it in Mathlib"}
Let $A_0, \dots, A_n \subseteq \mathbb{R}^n$, and let $q \in \operatorname{conv} A_i$ for each $i$. Then there are points $a_i \in A_i$ with $q \in \operatorname{conv}\{a_0, \dots, a_n\}$.
:::

This is the **colourful Carathéodory theorem**. With $A_0 = \dots = A_n = A$ it gives @thm:cvxh-caratheodory in $\mathbb{R}^n$.

::: proof
Move $q$ to $0$. By @thm:cvxh-caratheodory there are finite sets $B_i \subseteq A_i$ with $0 \in \operatorname{conv} B_i$. There are finitely many rainbow sets $R = \{b_0, \dots, b_n\}$ with $b_i \in B_i$. Each $\operatorname{conv} R$ is compact by @cor:cvxh-hull-compact. Choose $R$ with the least distance $\delta$ from $0$ to $\operatorname{conv} R$, and suppose $\delta > 0$.

Let $p$ be the point of $\operatorname{conv} R$ nearest to $0$. By @prop:cvxh-nearest, $\langle p, y \rangle \ge \lVert p \rVert^2$ for all $y \in \operatorname{conv} R$. Write $p = \sum_i \lambda_i b_i$ with $\lambda_i \ge 0$. The average of the numbers $\langle p, b_i \rangle$ with the weights $\lambda_i$ is $\lVert p \rVert^2$, and none is smaller. So each $b_i$ with $\lambda_i > 0$ lies in the hyperplane $H = \{x : \langle p, x \rangle = \lVert p \rVert^2\}$. Then $p \in \operatorname{conv}(R \cap H)$, and $\operatorname{aff}(R \cap H)$ has dimension at most $n - 1$. By @thm:cvxh-caratheodory, $p$ is a convex combination of at most $n$ points of $R$. So $p \in \operatorname{conv}(R \setminus \{b_j\})$ for some colour $j$.

Since $0 \in \operatorname{conv} B_j$ and $\langle p, 0 \rangle = 0$, some $b \in B_j$ has $\langle p, b \rangle \le 0$. Put $b$ in the place of $b_j$. The new rainbow set $R'$ has $p$ and $b$ in its hull. For $0 < t \le 1$,
$$\lVert p + t(b - p) \rVert^2 = \lVert p \rVert^2 + 2t\langle p, b - p \rangle + t^2\lVert b - p \rVert^2,$$
and $\langle p, b - p \rangle \le -\lVert p \rVert^2 < 0$. For small $t$ the value is less than $\delta^2$, which contradicts the choice of $R$. So $\delta = 0$, and $0 \in \operatorname{conv} R$ since this hull is closed.
:::

## Tverberg's theorem

A partition of the points $x_1, \dots, x_N$ into $r$ parts is a Tverberg partition when the hulls of the parts have a common point. The seven points
$$x_1 = (1, 5),\ x_2 = (2, 2),\ x_3 = (4, 1),\ x_4 = (6, 1),\ x_5 = (6, 4),\ x_6 = (5, 6),\ x_7 = (4, 7)$$
of @fig:cvxh-tverberg have the parts $\{x_1, x_4, x_6\}$, $\{x_2, x_5\}$ and $\{x_3, x_7\}$. The point $(4, 3)$ is in all three hulls:
$$(4, 3) = \tfrac{1}{2}x_2 + \tfrac{1}{2}x_5 = \tfrac{2}{3}x_3 + \tfrac{1}{3}x_7 = \tfrac{1}{21}(8x_1 + 11x_4 + 2x_6).$$
For the last sum, $8 + 66 + 10 = 84 = 4 \cdot 21$ and $40 + 11 + 12 = 63 = 3 \cdot 21$.

::: figure fig:cvxh-tverberg {fig=g26-cvxh-tverberg width=0.9}
Seven points of the plane in three parts: a triangle and two segments. The three hulls meet at the point $(4, 3)$.
:::

::: theorem thm:cvxh-tverberg (Tverberg's theorem) {lean="none: we found no form of it in Mathlib"}
Let $r \ge 1$ and $N = (r - 1)(n + 1) + 1$. Any points $x_1, \dots, x_N$ of $\mathbb{R}^n$, with repeats allowed, have a partition of the indices into $r$ nonempty parts $I_1, \dots, I_r$ such that the sets $\operatorname{conv}\{x_i : i \in I_j\}$ have a common point.
:::

This is **Tverberg's theorem**. For $r = 1$ it is trivial, and for $r = 2$ it is @thm:cvxh-radon, since $N = n + 2$.

The proof has four steps.

1. Lift each $x_i$ to $y_i = (x_i, 1)$ in $\mathbb{R}^{n + 1}$.
2. Choose $r$ vectors $w_j$ in $\mathbb{R}^{r - 1}$ whose only linear relations have equal coefficients.
3. Apply @thm:cvxh-colourful to the $N$ classes $\{y_i \otimes w_j : 1 \le j \le r\}$.
4. Read the parts and the common point from the coloured choice.

::: proof
Let $r \ge 2$. For $y \in \mathbb{R}^{n + 1}$ and $w \in \mathbb{R}^{r - 1}$ let $y \otimes w$ be the matrix with the entries $y_k w_l$. We view these matrices as points of $\mathbb{R}^m$ with $m = (n + 1)(r - 1) = N - 1$. The map $(y, w) \mapsto y \otimes w$ is linear in each argument. Let $e_1, \dots, e_{r - 1}$ be the standard basis, $w_j = e_j$ for $j < r$ and $w_r = -(e_1 + \dots + e_{r - 1})$. If $\sum_j c_j w_j = 0$, then $\sum_{j < r}(c_j - c_r)e_j = 0$, so all $c_j$ are equal.

Let $A_i = \{y_i \otimes w_j : 1 \le j \le r\}$ for $i = 1, \dots, N$. Since $\sum_j w_j = 0$, the average of $A_i$ is $y_i \otimes 0 = 0$, so $0 \in \operatorname{conv} A_i$. These are $m + 1$ sets in $\mathbb{R}^m$. By @thm:cvxh-colourful there are indices $j(i)$ and numbers $\lambda_i \ge 0$ with $\sum_i \lambda_i = 1$ and
$$0 = \sum_{i = 1}^{N} \lambda_i\, y_i \otimes w_{j(i)} = \sum_{j = 1}^{r} z_j \otimes w_j, \quad z_j = \sum_{i \in I_j} \lambda_i y_i,$$
where $I_j = \{i : j(i) = j\}$. For each row $k$ this says $\sum_j (z_j)_k w_j = 0$, so the numbers $(z_j)_k$ do not depend on $j$. Hence $z_1 = \dots = z_r$.

The last coordinate of $z_j$ is $s = \sum_{i \in I_j} \lambda_i$, the same for all $j$. The sum over $j$ is $rs = 1$, so $s = 1/r > 0$. So no part $I_j$ is empty. The first $n$ coordinates of $r z_j$ give one point
$$p = \sum_{i \in I_j} r\lambda_i\, x_i \in \operatorname{conv}\{x_i : i \in I_j\}$$
for every $j$, since the weights $r\lambda_i$ with $i \in I_j$ add to $1$.
:::

In the example $n = 2$, $r = 3$ and $N = 7$. The program tries the partitions in order and tests the corners of the common part. It finds the partition above. For the first six points alone it finds no partition into three parts.

```go file=examples/G26/helly/helly.go region=tverberg
// Tverberg searches the partitions of pts into r nonempty parts and
// returns the first one whose hulls have a common point, with that point.
// Labels run as a counter in base r, the last point fastest; a labelling
// is used only when the labels first appear in the order 0, 1, ..., r-1.
// The hulls meet in a convex polygon whose corners are candidates.
func Tverberg(pts []Vec, r int) ([][]int, Vec, bool) {
    n := len(pts)
    cand := Candidates(pts)
    lab := make([]int, n)
    for {
        if parts := canonical(lab, r); parts != nil {
            for _, q := range cand {
                all := true
                for _, part := range parts {
                    s := make([]Vec, len(part))
                    for i, j := range part {
                        s[i] = pts[j]
                    }
                    if !InHull(q, s) {
                        all = false
                        break
                    }
                }
                if all {
                    return parts, q, true
                }
            }
        }
        i := n - 1
        for i >= 0 && lab[i] == r-1 {
            lab[i] = 0
            i--
        }
        if i < 0 {
            return nil, nil, false
        }
        lab[i]++
    }
}
```

A common point $p$ of $r$ hulls has depth at least $r$. Indeed, a closed half-space $H$ with $p \in H$ meets each part, or else the open half-space outside $H$ contains that hull and $p$. For $N$ points, $r = \lceil N/(n + 1) \rceil$ satisfies $(r - 1)(n + 1) + 1 \le N$. So Tverberg's theorem gives a second proof of @thm:cvxh-centerpoint.

::: check chk:cvxh-tverberg
1. Cut the numbers $1, 2, 3, 4, 5$ on the line into three parts whose hulls have a common point.
2. Let $A_0 = \{-2, 1\}$ and $A_1 = \{-1, 3\}$ in $\mathbb{R}$. Which rainbow pairs have $0$ in their hull?
3. In the proof, why is it important that $s > 0$?
:::
