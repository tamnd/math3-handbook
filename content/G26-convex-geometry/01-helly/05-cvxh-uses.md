---
title: What Helly's theorem finds
---

Helly's theorem turns a question about all sets of a family into a question about $n + 1$ of them. This section shows three uses: a centre point of finitely many points, the least ball around a set of given diameter, and a line through many segments. A fourth use, Kirchberger's theorem, separates two finite sets.

## Centre points

The median of $N$ numbers has at least $N/2$ of the numbers on each side, if we count the numbers equal to it on both sides. In $\mathbb{R}^n$ we ask for the same with half-spaces. A closed half-space is a set $\{x : \langle u, x \rangle \ge a\}$ with $u \ne 0$, and an open half-space is a set $\{x : \langle u, x \rangle > a\}$ with $u \ne 0$. The complement of a closed half-space is an open half-space.

Let $x_1, \dots, x_N$ be points of $\mathbb{R}^n$, where repeated points are allowed and count with their number. The depth of a point $q$ is the least number of indices $i$ with $x_i \in H$, over all closed half-spaces $H$ that contain $q$. A **centre point** of the points is a point of depth at least $N/(n + 1)$.

Take the corners $x_1 = (0, 0)$, $x_2 = (2, 0)$, $x_3 = (0, 2)$ and $x_4 = (2, 2)$ of a square. Its centre $(1, 1)$ is the midpoint of $x_1 x_4$ and of $x_2 x_3$. If a closed half-space $H$ contains the midpoint of two points, then it contains one of the two points. So $H$ contains at least two corners, and the half-plane $\{x_1 \ge 1\}$ contains exactly two. The depth of the centre is $2 \ge 4/3$.

::: theorem thm:cvxh-centerpoint (Centre points exist) {lean="none: Mathlib does not have centre points"}
Let $x_1, \dots, x_N$ be points of $\mathbb{R}^n$ with $N \ge 1$, and let repeated points be allowed. Then there is a point $c \in \operatorname{conv}\{x_1, \dots, x_N\}$ such that each closed half-space that contains $c$ contains $x_i$ for at least $N/(n + 1)$ indices $i$.
:::

::: proof
For a set $U \subseteq \mathbb{R}^n$ let $m(U)$ be the number of indices $i$ with $x_i \in U$, and let $C_U = \operatorname{conv}\{x_i : x_i \in U\}$. Let $\mathcal{U}$ consist of $\mathbb{R}^n$ and of all open half-spaces $U$ with $m(U) > nN/(n + 1)$. The set $C_U$ depends only on the indices in $U$, so the sets $C_U$ with $U \in \mathcal{U}$ are finitely many, at most $2^N$. We list them as $C_1, \dots, C_k$ and add copies of $C_{\mathbb{R}^n}$ until $k \ge n + 1$.

Each $n + 1$ of these sets meet. Let $U_1, \dots, U_{n+1} \in \mathcal{U}$. Each $U_j$ misses fewer than $N - nN/(n + 1) = N/(n + 1)$ of the indices. So fewer than $N$ indices are missed by some $U_j$, and some index $i$ has $x_i$ in all $U_j$. Then $x_i$ lies in all $C_{U_j}$. By @thm:cvxh-helly some point $c$ lies in all the sets $C_U$. In particular $c \in C_{\mathbb{R}^n} = \operatorname{conv}\{x_1, \dots, x_N\}$.

Let $H$ be a closed half-space with $c \in H$, and let $U$ be its complement, an open half-space. Suppose that $m(U) > nN/(n + 1)$. Then $U \in \mathcal{U}$, and $c \in C_U \subseteq U$, since $U$ is convex. This is false, so $m(U) \le nN/(n + 1)$. Hence $H$ contains $x_i$ for at least $N - nN/(n + 1) = N/(n + 1)$ indices.
:::

The bound $N/(n + 1)$ can be the best one. Take nine points in three clusters:
$$A = \{(0, 0), (1, 0), (0, 1)\}, \quad B = \{(12, 0), (11, 0), (11, 1)\}, \quad C = \{(6, 10), (5, 9), (7, 9)\}.$$
The theorem gives a point of depth at least $9/3 = 3$. No point has depth $4$. Indeed, the points of $A \cup C$ satisfy $10x - 7y \le 10$, the points of $B \cup C$ satisfy $10x + 7y \ge 110$, and the points of $A \cup B$ satisfy $y \le 1$. No point $q$ satisfies all three inequalities, since $y \le 1$ gives $10x \le 17$ and $10x \ge 103$. Say that $q$ has $10x - 7y > 10$. Then the closed half-plane where $10x - 7y$ is at least its value at $q$ contains $q$ and only the three points of $B$. The other two cases are the same. So the largest depth is exactly $3$.

The program computes depths in the plane in exact arithmetic. It turns a line about $q$, because the count changes only when the line passes a point. To search for a point of large depth, it tests the given points and the crossing points of lines through two of them.

```go file=examples/G26/helly/helly.go region=centerpoint
// Centerpoint returns a candidate of largest depth and its depth. The
// set of points of depth at least k is an intersection of closed
// half-planes whose edges pass through two of the points, so when it is
// not empty one of its corners is a candidate.
func Centerpoint(pts []Vec) (Vec, int) {
    var best Vec
    d := -1
    for _, q := range Candidates(pts) {
        if e := Depth(q, pts); e > d {
            best, d = q, e
        }
    }
    return best, d
}
```

For the nine points its best depth is $3$, the number that we found by proof. For the square it finds depth $2$.

## Jung's theorem

A set of diameter $D$ lies in a ball of radius $D$ about each of its points. Jung's theorem gives a smaller radius. The diameter of a nonempty bounded set $A$ is $\operatorname{diam} A = \sup\{\lVert x - y \rVert : x, y \in A\}$.

::: theorem thm:cvxh-jung (Jung's theorem) {lean="none: Mathlib does not have this theorem"}
Let $A \subseteq \mathbb{R}^n$ be nonempty and bounded with $\operatorname{diam} A = D$. Then $A$ lies in a closed ball of radius
$$R_n = D\sqrt{\frac{n}{2(n + 1)}}.$$
If $A$ is the set of vertices of a simplex of dimension $n$ whose edges all have the length $D$, then no closed ball of smaller radius contains $A$.
:::

This is **Jung's theorem**. The factor $\sqrt{n/(2(n + 1))}$ is $0.5$ for $n = 1$, $0.5774$ for $n = 2$, $0.6124$ for $n = 3$ and $0.6742$ for $n = 10$. It grows to $\sqrt{1/2} \approx 0.7071$. For $n = 1$ the theorem says that a set of diameter $D$ on the line lies in an interval of length $D$.

::: proof
The plan has four steps.

1. A finite set has a least ball around it.
2. The centre of this ball lies in the hull of the points on its boundary.
3. One sum of squares gives the bound for a finite set.
4. Helly's theorem for balls gives the bound for $A$.

Steps 1 to 3. Let $F = \{x_1, \dots, x_m\}$ be a finite set with $\lVert x_i - x_j \rVert \le D$ for all $i, j$. Put $r(z) = \max_i \lVert z - x_i \rVert$, a continuous function. By @thm:extreme-value-rn it has a least value on the closed ball about $x_1$ of radius $D$, at a point $c$. Outside this ball $r(z) \ge \lVert z - x_1 \rVert > D \ge r(x_1)$, so $R = r(c)$ is the least value of $r$ on $\mathbb{R}^n$. Let $S$ be the set of the $i$ with $\lVert c - x_i \rVert = R$, and $K = \operatorname{conv}\{x_i : i \in S\}$.

We show that $c \in K$. Suppose not. The set $K$ is compact by @cor:cvxh-hull-compact, so it has a point $p$ nearest to $c$, by @thm:extreme-value-rn. Let $y \in K$ and $t \in (0, 1]$. The point $p + t(y - p)$ lies in $K$, so
$$\lVert c - p \rVert^2 \le \lVert c - p - t(y - p) \rVert^2 = \lVert c - p \rVert^2 - 2t\langle c - p, y - p \rangle + t^2 \lVert y - p \rVert^2.$$
We divide by $t$ and let $t \to 0$. This gives $\langle c - p, y - p \rangle \le 0$. Put $v = p - c \ne 0$. Then for all $y \in K$
$$\langle v, y - c \rangle = \langle v, p - c \rangle - \langle c - p, y - p \rangle \ge \lVert v \rVert^2.$$
For $s \in (0, 2)$ and $i \in S$ this gives
$$\lVert c + sv - x_i \rVert^2 = R^2 - 2s\langle v, x_i - c \rangle + s^2 \lVert v \rVert^2 \le R^2 - s(2 - s)\lVert v \rVert^2 < R^2.$$
For $i \notin S$ we have $\lVert c - x_i \rVert < R$, and this stays true at $c + sv$ for small $s$. So $r(c + sv) < R$ for small $s > 0$. This is impossible, and so $c \in K$.

By @thm:cvxh-caratheodory we can write $c = \sum_{i \in S'} \lambda_i x_i$ with $S' \subseteq S$, all $\lambda_i > 0$, $\sum_i \lambda_i = 1$, and affinely independent points. So $S'$ has $s \le n + 1$ elements. Fix $j \in S'$. Since $\sum_{i \in S'} \lambda_i (x_i - c) = 0$ and $\lVert x_i - c \rVert = R$ for $i \in S'$,
$$\sum_{i \in S'} \lambda_i \lVert x_i - x_j \rVert^2 = \sum_{i \in S'} \lambda_i \big(\lVert x_i - c \rVert^2 - 2\langle x_i - c, x_j - c \rangle + \lVert x_j - c \rVert^2\big) = 2R^2.$$
The term with $i = j$ is $0$, and the others are at most $\lambda_i D^2$. So $2R^2 \le (1 - \lambda_j)D^2$. The sum over the $s$ elements $j \in S'$ gives $2sR^2 \le (s - 1)D^2$. Since $(s - 1)/s$ grows with $s$ and $s \le n + 1$,
$$R^2 \le \frac{s - 1}{2s} D^2 \le \frac{n}{2(n + 1)} D^2.$$
So $F$ lies in the closed ball about $c$ of radius $R_n$.

Step 4. For $x \in A$ let $B_x$ be the closed ball about $x$ of radius $R_n$. A point $z$ lies in all $B_x$ exactly when $A$ lies in the closed ball about $z$ of radius $R_n$. If $A$ is finite, Step 3 applies to $F = A$. Otherwise the balls $B_x$ form an infinite family of compact convex sets. For each $n + 1$ points $y_0, \dots, y_n$ of $A$, Step 3 applied to $F = \{y_0, \dots, y_n\}$ gives a point in $B_{y_0} \cap \dots \cap B_{y_n}$. So @cor:cvxh-helly-infinite gives a point in all $B_x$.

Equality. Let $v_0, \dots, v_n$ be the vertices, with $\lVert v_i - v_j \rVert = D$ for $i \ne j$, and $g = \frac{1}{n+1}\sum_i v_i$. Since $\sum_i (v_i - g) = 0$,
$$\sum_{i, j} \lVert v_i - v_j \rVert^2 = \sum_{i, j} \big(\lVert v_i - g \rVert^2 + \lVert v_j - g \rVert^2 - 2\langle v_i - g, v_j - g \rangle\big) = 2(n + 1)\sum_i \lVert v_i - g \rVert^2.$$
The left side is $n(n + 1)D^2$, so $\sum_i \lVert v_i - g \rVert^2 = nD^2/2$. In the same way $\sum_i \lVert v_i - q \rVert^2 = (n + 1)\lVert q - g \rVert^2 + nD^2/2$ for each point $q$. If the ball about $q$ of radius $r$ contains all $v_i$, then $(n + 1)r^2 \ge nD^2/2$, and so $r \ge R_n$.
:::

Such a simplex exists in $\mathbb{R}^n$. The points $(D/\sqrt{2})e_i$ with $i = 1, \dots, n + 1$ have the distance $D$ from each other. They lie in the set $a + W$, where $a = (D/\sqrt{2})e_1$ and $W = \{x \in \mathbb{R}^{n+1} : x_1 + \dots + x_{n+1} = 0\}$ has the dimension $n$. By @cor:orth-basis-exists the space $W$ has an orthonormal basis $w_1, \dots, w_n$. The map $a + w \mapsto (\langle w, w_1 \rangle, \dots, \langle w, w_n \rangle)$ from $a + W$ to $\mathbb{R}^n$ keeps all distances.

## Lines through segments

::: proposition prop:cvxh-transversal (Common lines of parallel segments) {lean="none: Mathlib does not have this statement"}
Let $S_1, \dots, S_m$ be finitely many vertical segments $S_i = \{a_i\} \times [b_i, c_i]$ in $\mathbb{R}^2$ with $b_i \le c_i$. Two of them may lie on one vertical line. Suppose that each three of them meet a common line. Then one line meets all of them.
:::

::: proof
If all $a_i$ are equal, the vertical line $x = a_1$ meets all segments. If $m \le 2$, the line through a point of $S_1$ and a point of $S_2$ works. So let $m \ge 3$, and let not all $a_i$ be equal.

A line that is not vertical has the form $y = sx + t$. It meets $S_i$ exactly when $(s, t)$ lies in
$$Q_i = \{(s, t) \in \mathbb{R}^2 : b_i \le a_i s + t \le c_i\}.$$
Each $Q_i$ is convex, as the set between two parallel lines. We show that each three sets $Q_i, Q_j, Q_k$ meet. A common line $L$ of $S_i$, $S_j$ and $S_k$ exists. If $L$ is not vertical, it gives a point of $Q_i \cap Q_j \cap Q_k$. If $L$ is vertical, then $a_i = a_j = a_k = a$, and there is an index $l$ with $a_l \ne a$. A common line of $S_i$, $S_j$ and $S_l$ is not vertical, so it meets the line $x = a$ in one point, and this point lies in $S_i \cap S_j$. So the three intervals $[b_i, c_i]$, $[b_j, c_j]$ and $[b_k, c_k]$ meet two by two. By @prop:cvxh-intervals they have a common point $y_0$, and $(0, y_0) \in Q_i \cap Q_j \cap Q_k$. Now @thm:cvxh-helly in $\mathbb{R}^2$ gives a point $(s, t)$ in all $Q_i$. The line $y = sx + t$ meets all segments.
:::

For example, the segments $S_1 = \{0\} \times [0, 1]$, $S_2 = \{1\} \times [1, 2]$ and $S_3 = \{2\} \times [3, 4]$ give the conditions $t \in [0, 1]$, $s + t \in [1, 2]$ and $2s + t \in [3, 4]$. The point $(s, t) = (1.5, 0)$ satisfies them, so the line $y = 1.5x$ meets all three. Add $S_4 = \{3\} \times [0, 1]$. A line through $S_2$ and $S_3$ has a slope at least $3 - 2 = 1$. At $x = 3$ it has a height at least $3 + 1 = 4 > 1$. So $S_2$, $S_3$ and $S_4$ have no common line, as the proposition predicts for four segments with no common line.

## Kirchberger's theorem

Two sets $P$ and $Q$ in $\mathbb{R}^n$ are strictly separated by a hyperplane $\{x : \langle u, x \rangle = c\}$ with $u \ne 0$ if $\langle u, p \rangle < c$ for all $p \in P$ and $\langle u, q \rangle > c$ for all $q \in Q$. If $Q$ is empty and $P$ is finite, a hyperplane far away always does this.

::: theorem thm:cvxh-kirchberger (Kirchberger's theorem) {lean="none: Mathlib does not have this theorem"}
Let $P$ and $Q$ be nonempty finite sets in $\mathbb{R}^n$. Suppose that for each set $T \subseteq P \cup Q$ with at most $n + 2$ points, the sets $T \cap P$ and $T \cap Q$ are strictly separated by a hyperplane. Then $P$ and $Q$ are strictly separated by a hyperplane.
:::

This is **Kirchberger's theorem**.

::: proof
If $P \cup Q$ has at most $n + 2$ points, take $T = P \cup Q$. Otherwise, for $p \in P$ and $q \in Q$ consider the sets
$$U_p = \{(u, c) \in \mathbb{R}^{n+1} : \langle u, p \rangle - c < 0\}, \qquad V_q = \{(u, c) \in \mathbb{R}^{n+1} : \langle u, q \rangle - c > 0\}.$$
Each of them is an open half-space of $\mathbb{R}^{n+1}$, so it is convex. Take $n + 2$ of these sets, and let $T$ be the set of their points $p$ and $q$. Then $T$ has at most $n + 2$ points, and a hyperplane $\{\langle u, x \rangle = c\}$ that strictly separates $T \cap P$ and $T \cap Q$ gives a point $(u, c)$ in the $n + 2$ sets. So @thm:cvxh-helly in $\mathbb{R}^{n+1}$ gives a point $(u, c)$ in all the sets $U_p$ and $V_q$. If $u = 0$, then $-c < 0$ by a point of $P$ and $-c > 0$ by a point of $Q$, which is impossible. So $u \ne 0$, and the hyperplane $\{\langle u, x \rangle = c\}$ strictly separates $P$ and $Q$.
:::

The number $n + 2$ cannot be lowered. On the line take $P = \{0, 2\}$ and $Q = \{1\}$. Each two of the three points are strictly separated, but $P$ and $Q$ are not, since $1$ lies between $0$ and $2$.

::: check chk:cvxh-uses

1. Find the depth of the corner $(2, 2)$ of the square in the text.
2. A set in the plane has the diameter $2$. Find the radius that @thm:cvxh-jung gives.
3. Show that no line meets the three segments $\{0\} \times [0, 1]$, $\{1\} \times [0, 1]$ and $\{2\} \times [5, 6]$.
:::
