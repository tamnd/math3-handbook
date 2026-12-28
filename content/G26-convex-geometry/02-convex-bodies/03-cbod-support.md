---
title: The support function
---

## Support functions, sums and widths

In this section $K$ and $L$ are convex bodies in $\mathbb{R}^n$. A body is compact, so each linear function has a largest value on it.

::: definition def:cbod-support-function (Support function) {lean="none: Mathlib has no support function of a convex body"}
The **support function of a convex body** $K$ is the function $h_K : \mathbb{R}^n \to \mathbb{R}$ with
$$ h_K(x) = \max_{y \in K} \langle y, x \rangle . $$
For $u \ne 0$ the set $F(K, u) = \{ y \in K : \langle y, u \rangle = h_K(u) \}$ is the *face* of $K$ in the direction $u$.
:::

For a unit vector $u$ the hyperplane $\{ y : \langle y, u \rangle = h_K(u) \}$ supports $K$, and $F(K, u)$ is the set where it touches $K$ (@fig:cbod-support). The number $h_K(u)$ is the signed distance of this hyperplane from the origin. It is negative when $K$ lies in the open half-space $\{ y : \langle y, u \rangle < 0 \}$.

::: figure fig:cbod-support {fig=g26-cbod-support width=0.8}
A plane body $K$, a unit vector $u$ and the two supporting lines orthogonal to $u$. The upper line is $\langle y, u \rangle = h_K(u)$ and touches $K$ in the face $F(K, u)$. The lower line is $\langle y, u \rangle = -h_K(-u)$. The distance of the two lines is the width $w_K(u)$.
:::

Each function $y \mapsto \langle y, x \rangle$ is linear in $x$. A maximum of such functions has two properties. For $\lambda \ge 0$ we have $h_K(\lambda x) = \lambda h_K(x)$. For all $x$ and $z$ we have $\langle y, x + z \rangle \le h_K(x) + h_K(z)$ for each $y \in K$, so $h_K(x + z) \le h_K(x) + h_K(z)$. Thus $h_K$ is sublinear (@def:cbod-sublinear). If $K \subseteq RB$, then $\langle y, x \rangle \le \langle y, z \rangle + R|x - z|$ for $y \in K$, so
$$ |h_K(x) - h_K(z)| \le R \, |x - z| \qquad \text{for all } x, z \in \mathbb{R}^n . $$ {#eq:cbod-support-lipschitz}

::: definition def:cbod-minkowski-sum (Minkowski sum) {lean="none: Mathlib has it as the pointwise sum of sets, Set.add"}
The **Minkowski sum** of two sets $A, C \subseteq \mathbb{R}^n$ is $A + C = \{ a + c : a \in A, \ c \in C \}$. For $\lambda \in \mathbb{R}$ we put $\lambda A = \{ \lambda a : a \in A \}$ and $-A = (-1)A$.
:::

The sum $K + L$ is the image of the compact set $K \times L$ under the continuous map $(y, z) \mapsto y + z$, so it is compact. If $y, y' \in K$ and $z, z' \in L$, then $(1 - t)(y + z) + t(y' + z')$ is the sum of a point of $K$ and a point of $L$. So $K + L$ is a convex body, and so is $\lambda K$. The ball $B(x, r)$ is $x + rB$, and $K + rB$ is the set of points at distance at most $r$ from $K$.

::: definition def:cbod-width (Width and mean width) {lean="none: Mathlib has no width of a convex body"}
Let $u$ be a unit vector. The **width of a convex body** $K$ in the direction $u$ is $w_K(u) = h_K(u) + h_K(-u)$. The **mean width** of $K$ is the mean of $w_K$ over the sphere,
$$ w(K) = \frac{1}{\omega_n} \int_{S^{n-1}} w_K \, d\sigma = \frac{2}{\omega_n} \int_{S^{n-1}} h_K \, d\sigma , $$ {#eq:cbod-mean-width}
with the surface measure $\sigma$ of @def:cvar-surface-measure.
:::

The second form in @eq:cbod-mean-width holds since $u \mapsto -u$ keeps $\sigma$. A ball of radius $r$ has the width $2r$ in each direction, so its mean width is $2r$. In the plane $\omega_2 = 2\pi$, and we write $h_K(\theta)$ for $h_K(\cos\theta, \sin\theta)$. Then $w(K) = \frac{1}{\pi} \int_0^{2\pi} h_K(\theta) \, d\theta$, and @sec:cbod-width shows that this is the perimeter of $K$ divided by $\pi$.

## Support functions of some bodies

::: example ex:cbod-support-examples (Six support functions)
1. A point: $h_{\{a\}}(x) = \langle a, x \rangle$.
2. A segment $[-a, a]$: the maximum of $\langle ta, x \rangle$ over $-1 \le t \le 1$ is $|\langle a, x \rangle|$.
3. The cube $C = [-1, 1]^n$: $\langle y, x \rangle = \sum_i y_i x_i$ is largest when $y_i$ is the sign of $x_i$, so $h_C(x) = \sum_i |x_i|$.
4. The cross-polytope $C^\circ = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$: a linear function has the same maximum on a finite set as on its convex hull. So $h_{C^\circ}(x) = \max_i |x_i|$.
5. The ellipsoid $E = \{ y : \sum_i y_i^2 / a_i^2 \le 1 \}$ with $a_i > 0$: it is $AB$ for the diagonal matrix $A$ with entries $a_i$, and @prop:cbod-support-rules below gives $h_E(x) = h_B(Ax) = \big(\sum_i a_i^2 x_i^2\big)^{1/2}$.
6. The half-disc $D^+ = \{ y \in \mathbb{R}^2 : |y| \le 1, \ y_2 \ge 0 \}$: if $u_2 \ge 0$ and $u \ne 0$, then $u / |u| \in D^+$ gives the maximum $|u|$ of $\langle y, u \rangle$ over the disc. If $u_2 < 0$, then $\langle y, u \rangle \le y_1 u_1 \le |u_1|$ on $D^+$, with equality at $y = (\pm 1, 0)$. So $h_{D^+}(u) = |u|$ for $u_2 \ge 0$ and $h_{D^+}(u) = |u_1|$ for $u_2 < 0$.
:::

The two formulas for the half-disc agree on the line $u_2 = 0$, as they must, since $h_{D^+}$ is continuous. The cube has the width $w_C(u) = 2 \sum_i |u_i|$, which is $2$ in the directions of the axes and $2\sqrt{n}$ in the directions of the diagonals.

## Sublinear functions are support functions

::: theorem thm:cbod-support (Sublinear functions are support functions) {lean="none: Mathlib does not have the support function of a convex body"}
A function $h : \mathbb{R}^n \to \mathbb{R}$ is the support function of a convex body if and only if it is sublinear. This body is unique, and it is
$$ K = \{ x \in \mathbb{R}^n : \langle x, v \rangle \le h(v) \text{ for all } v \in \mathbb{R}^n \} . $$ {#eq:cbod-body-of-h}
:::

::: proof
We saw above that a support function is sublinear. Let $h$ be sublinear, and define $K$ by @eq:cbod-body-of-h. The rule $h(\lambda v) = \lambda h(v)$ with $\lambda = 0$ gives $h(0) = 0$. For $0 \le t \le 1$,
$$ h((1 - t)x + ty) \le h((1 - t)x) + h(ty) = (1 - t)h(x) + t h(y) , $$
so $h$ is convex. By @thm:cbod-lipschitz it is continuous, and it has a maximum $M$ on the compact sphere.

The set $K$ is an intersection of closed half-spaces, so it is closed and convex. For $x \in K$ with $x \ne 0$ we have $|x| = \langle x, x/|x| \rangle \le h(x/|x|) \le M$. So $K \subseteq MB$, and $K$ is bounded.

Fix $u \in \mathbb{R}^n$. By @thm:cbod-subgradient there is a vector $a$ with $h(y) \ge h(u) + \langle a, y - u \rangle$ for all $y$. With $y = 0$ this gives $\langle a, u \rangle \ge h(u)$. With $y = 2u$ it gives $2h(u) \ge h(u) + \langle a, u \rangle$, so $\langle a, u \rangle \le h(u)$. Thus $\langle a, u \rangle = h(u)$, and the inequality becomes $h(y) \ge \langle a, y \rangle$ for all $y$. So $a \in K$. Hence $K$ is not empty, $K$ is a convex body, and $h_K(u) \ge \langle a, u \rangle = h(u)$. The definition of $K$ gives $h_K(u) \le h(u)$, so $h_K = h$.

For the uniqueness let $L$ be a convex body with $h_L = h$. Each point $x \in L$ satisfies $\langle x, v \rangle \le h_L(v)$ for all $v$, so $L \subseteq K$. If $x \notin L$, then by @thm:cvxh-separation a hyperplane separates $x$ strictly from $L$. So there is a vector $v$ with $\langle x, v \rangle > h_L(v)$, and $x \notin K$. Thus $L = K$.
:::

The last paragraph says that a convex body is the intersection of its supporting half-spaces, as in @cor:cvxh-halfspaces. The theorem turns each statement about bodies into a statement about sublinear functions. The next proposition is a list of such translations.

::: proposition prop:cbod-support-rules (Rules for support functions) {lean="none: Mathlib does not have the support function of a convex body"}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$, let $\lambda \ge 0$, let $t \in \mathbb{R}^n$, and let $A$ be a real $m \times n$ matrix. Then for all $x \in \mathbb{R}^n$ and $z \in \mathbb{R}^m$:

1. $h_{K + L}(x) = h_K(x) + h_L(x)$, $h_{\lambda K}(x) = \lambda h_K(x)$ and $h_{-K}(x) = h_K(-x)$.
2. $h_{K + t}(x) = h_K(x) + \langle t, x \rangle$.
3. $h_{AK}(z) = h_K(A^{\mathsf T} z)$.
4. $K \subseteq L$ if and only if $h_K \le h_L$.
5. If $E$ is a linear subspace and $K|E$ is the orthogonal projection of $K$ onto $E$, then $h_{K|E}(x) = h_K(x)$ for $x \in E$.
:::

::: proof
1. For $y \in K$ and $y' \in L$ we have $\langle y + y', x \rangle \le h_K(x) + h_L(x)$, with equality when $y$ and $y'$ are maximizers. The other two rules follow from $\langle \lambda y, x \rangle = \lambda \langle y, x \rangle$ and $\langle -y, x \rangle = \langle y, -x \rangle$.
2. This is part 1 with $L = \{t\}$ and the first example of @ex:cbod-support-examples.
3. The set $AK$ is the image of $K$ under $y \mapsto Ay$, and $\langle Ay, z \rangle = \langle y, A^{\mathsf T} z \rangle$.
4. If $K \subseteq L$, then the maximum over $K$ is at most the maximum over $L$. If $h_K \le h_L$, then each point of $K$ lies in the body @eq:cbod-body-of-h for $h = h_L$, and this body is $L$ by @thm:cbod-support.
5. Let $P$ be the matrix of the orthogonal projection onto $E$. Then $P^{\mathsf T} = P$ and $Px = x$ for $x \in E$, so part 3 gives $h_{K|E}(x) = h_K(Px) = h_K(x)$.
:::

::: corollary cor:cbod-cancellation (Cancellation) {lean="none: Mathlib does not have the support function of a convex body"}
Let $K$, $L$ and $M$ be convex bodies. If $K + M \subseteq L + M$, then $K \subseteq L$. In particular $K + M = L + M$ gives $K = L$.
:::

::: proof
By @prop:cbod-support-rules, $h_K + h_M \le h_L + h_M$. All values are finite, so $h_K \le h_L$, and part 4 gives $K \subseteq L$.
:::

::: pitfall pit:cbod-cancellation-convex
Cancellation needs convex sets. In $\mathbb{R}$ we have $\{0, 1\} + [0, 1] = [0, 2] = [0, 1] + [0, 1]$, but $\{0, 1\} \ne [0, 1]$. The proof fails since a support function does not determine a set that is not convex: $\{0, 1\}$ and $[0, 1]$ have the same support function.
:::

## Two sums in the plane

Sums of plane bodies are easy to draw with @prop:cbod-support-rules, since support functions add (@fig:cbod-sum).

::: example ex:cbod-square-disc (A square plus a disc)
Let $Q = [0, 1]^2$ and $r > 0$. The sum $Q + rB$ is the set of points at distance at most $r$ from $Q$. It is the union of $Q$, four rectangles of size $1 \times r$ on the sides, and four quarter discs of radius $r$ at the corners. These pieces meet only on their boundaries, so
$$ \operatorname{vol}(Q + rB) = 1 + 4r + \pi r^2 . $$ {#eq:cbod-square-disc}
Its support function is $h_Q(u) + r|u|$, with $h_Q(u) = \max(u_1, 0) + \max(u_2, 0)$. The coefficient $4$ of $r$ is the perimeter of $Q$, and @sec:cbod-width explains this.
:::

::: example ex:cbod-triangle-hexagon (A triangle plus its reflection)
Let $T = \operatorname{conv}\{0, e_1, e_2\}$ in $\mathbb{R}^2$. Each point of $T - T = T + (-T)$ is a difference $y - y'$ of two points of $T$, and $\langle y - y', x \rangle$ is largest when $y$ and $y'$ are corners. So $T - T$ is the convex hull of the differences of corners, which is the hexagon with the corners $\pm(1, 0)$, $\pm(0, 1)$ and $\pm(1, -1)$. Its six edges are the three edges of $T$ and the three edges of $-T$, each one time, in the order of their directions. The hexagon has the area $3$, which is $6$ times the area $1/2$ of $T$.
:::

::: figure fig:cbod-sum {fig=g26-cbod-sum width=0.95}
Left: the unit square $Q$, the disc $rB$ with $r = 0.3$, and the sum $Q + rB$, a square with round corners of area $1 + 4r + \pi r^2$. Right: the triangle $T$, its reflection $-T$ and the hexagon $T - T$. Each edge of the hexagon is parallel to an edge of $T$ or of $-T$ and has the same length.
:::

For two convex polygons the edges of the sum come from the edges of the summands in this way. @cor:cbod-face-sum gives the reason: the face of $K + L$ in a direction is the sum of the faces of $K$ and $L$. The program below adds two polygons by this rule. Its tests check the area $3$ of the hexagon and the area @eq:cbod-square-disc, with polygons of many sides in place of the disc.

```go file=examples/G26/support/support.go region=sum
// Sum returns the Minkowski sum of the convex polygons P and Q. From the
// lowest corner of each, the edges of P and Q are taken in the order of
// their directions; an edge of the sum is an edge of P, an edge of Q, or
// the sum of two parallel edges.
func Sum(P, Q []Point) []Point {
    i, j := lowest(P), lowest(Q)
    n, m := len(P), len(Q)
    edge := func(R []Point, k int) Point {
        return R[(k+1)%len(R)].Sub(R[k%len(R)])
    }
    out := []Point{P[i].Add(Q[j])}
    for a, b := 0, 0; a < n || b < m; {
        var e Point
        switch c := edge(P, i+a).Cross(edge(Q, j+b)); {
        case b == m || (a < n && c > 0):
            e, a = edge(P, i+a), a+1
        case a == n || c < 0:
            e, b = edge(Q, j+b), b+1
        default: // parallel edges
            e = edge(P, i+a).Add(edge(Q, j+b))
            a, b = a+1, b+1
        }
        out = append(out, out[len(out)-1].Add(e))
    }
    return out[:len(out)-1]
}
```

::: check chk:cbod-support
1. Find $h_C(u)$ for the square $C = [-1, 1]^2$ and $u = (3/5, 4/5)$.
2. Of which body is $h(x) = |x_1| + 2|x_2|$ the support function?
3. Find the widths of the half-disc $D^+$ in the directions $e_1$ and $e_2$.
:::
