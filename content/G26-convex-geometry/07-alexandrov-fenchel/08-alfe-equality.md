---
title: Equality
---

## A cube with a cut corner

In @thm:mixv-first, equality for bodies with interior points holds only for homothetic bodies. For the Alexandrov-Fenchel inequality this is false. The next example shows the reason.

::: example ex:alfe-cut-cube (A cube with a cut corner)
Let $Q = [0, 1]^3$, let $0 < c \le 1$, and let $L = \{x \in Q : x_1 + x_2 + x_3 \ge c\}$, the cube without the corner at $0$. @fig:alfe-cut-cube shows the two bodies. The cut corner is a simplex with three edges of length $c$, so $\operatorname{vol}(L) = 1 - c^3/6$. We use @prop:mixv-facet-formula. The facets of $Q$ are unit squares, and $h_L(e_k) = 1$ and $h_L(-e_k) = 0$, so
$$ 3V(Q, Q, L) = \sum_{u \in U(Q)} h_L(u) \operatorname{area} F(Q, u) = 3 . $$
The facets of $L$ are the three unit squares in the planes $x_k = 1$, where $h_Q = 1$, the three faces in the planes $x_k = 0$, where $h_Q = 0$, and the triangle with the normal $-(1, 1, 1)/\sqrt 3$, where $h_Q = 0$. So $3V(L, L, Q) = 3$. Thus $V(Q, Q, L) = V(Q, L, L) = 1$, and
$$ \operatorname{vol}(aQ + bL) = a^3 + 3a^2 b + 3ab^2 + b^3 \big( 1 - \tfrac{c^3}{6} \big) = (a + b)^3 - \tfrac{c^3}{6} b^3 . $$
With $C_3 = Q$ we get equality: $V(Q, L, Q)^2 = 1 = V(Q, Q, Q) \, V(L, L, Q)$. But $L$ is not homothetic to $Q$. With $C_3 = L$ the inequality is strict: $V(Q, L, L)^2 = 1 > V(Q, Q, L) \, V(L, L, L) = 1 - c^3/6$.
:::

::: figure fig:alfe-cut-cube {fig=g26-alfe-cut-cube width=0.9}
(a) The cube $Q = [0, 1]^3$. (b) The body $L$, the cube without the corner at $0$, cut off by the plane $x_1 + x_2 + x_3 = c$. The shaded triangle is the new facet. Its normal is inside the normal cone of the vertex $0$ of $Q$.
:::

The program below finds the same numbers in another way. It computes the volumes of the convex hulls of $aQ + bL$ for four pairs $(a, b)$, and solves for the two mixed volumes. For $c = 0.5$ it finds $\operatorname{vol}(2Q + 3L) = 124.4375$, and for $c = 1$ it finds $120.5$. Both agree with the formula above.

```go file=examples/G26/alexandrov/alexandrov.go region=cutcube
// CutCube returns the corners of Q = [0, 1]^3 and of L, the cube with the
// corner at 0 cut off by the plane x + y + z = c, for 0 < c <= 1.
func CutCube(c float64) (Q, L [][3]float64) {
    for i := 0; i < 8; i++ {
        x, y, z := float64(i&1), float64(i>>1&1), float64(i>>2&1)
        p := [3]float64{x, y, z}
        Q = append(Q, p)
        if i != 0 {
            L = append(L, p)
        }
    }
    L = append(L, [3]float64{c, 0, 0}, [3]float64{0, c, 0})
    L = append(L, [3]float64{0, 0, c})
    return Q, L
}

// MixedVolumes3 returns V(K, K, L) and V(K, L, L) from the volumes of
// aK + bL for (a, b) = (1, 0), (0, 1), (1, 1) and (2, 1).
func MixedVolumes3(K, L [][3]float64) (vKKL, vKLL float64) {
    sum := func(a, b float64) [][3]float64 {
        var S [][3]float64
        for _, p := range K {
            for _, q := range L {
                var v [3]float64
                for k := range v {
                    v[k] = a*p[k] + b*q[k]
                }
                S = append(S, v)
            }
        }
        return S
    }
    vK, vL := HullVolume3(K), HullVolume3(L)
    // With B = V(K, K, L) and C = V(K, L, L): s = 3B + 3C, r = 12B + 6C.
    s := HullVolume3(sum(1, 1)) - vK - vL
    r := HullVolume3(sum(2, 1)) - 8*vK - vL
    vKKL = (r - 2*s) / 6
    vKLL = s/3 - vKKL
    return vKKL, vKLL
}
```

Here is the reason for the equality. The sum for $3V(Q, Q, L)$ uses only the normals of $Q$. In the sum for $3V(L, L, Q)$ the only new normal is the normal of the triangle. It lies inside the normal cone of the vertex $0$ of $Q$, where $h_Q = 0$, so the triangle adds nothing to $3V(L, L, Q)$. The cut changes $L$ only in directions where $Q$ has a vertex.

## What is known

We state the next results without proof. For $n = 3$, Shenfeld and van Handel [@shenfeldvanhandel2023, Theorem 14.6 and Definition 14.4] describe all cases of equality when the third body has interior points. Call a unit vector $u$ a $1$-extreme normal of $M$ if there is no boundary point of $M$ with three linearly independent normals $u_1, u_2, u_3$ and $u = u_1 + u_2 + u_3$.

::: theorem thm:alfe-equality-three (Equality in dimension three) {lean="none: Mathlib has no mixed volumes"}
Let $K$, $L$ and $M$ be convex bodies in $\mathbb{R}^3$, let $M$ have interior points, and let $V(K, L, M) > 0$. Then $V(K, L, M)^2 = V(K, K, M) \, V(L, L, M)$ if and only if there are $a > 0$ and $v \in \mathbb{R}^3$ with $h_K(u) = h_{aL + v}(u)$ for every $1$-extreme normal $u$ of $M$. This is stated without proof, from [@shenfeldvanhandel2023, Theorem 14.6].
:::

For $M = Q$, the sums of three independent normals at a vertex are exactly the vectors in the eight open orthants. So a unit vector is a $1$-extreme normal of $Q$ exactly when one of its coordinates is $0$. In @ex:alfe-cut-cube, $h_L$ and $h_Q$ differ only in the open orthant where all coordinates are negative. So the theorem predicts the equality that we found.

For general $n$ the same paper proves more. If $C_3, \dots, C_n$ are smooth, that is, each boundary point has only one unit normal, then equality with $V(K, L, C_3, \dots, C_n) > 0$ holds exactly when $K = aL + v$ [@shenfeldvanhandel2023, Theorem 14.6]. Alexandrov proved this case for bodies of class $C^2_+$, that is, with a support function of class $C^2$ and positive curvature [@shenfeldvanhandel2019, Section 6.2]. For polytopes $C_3, \dots, C_n$ the answer is again a condition on supporting hyperplanes in the extreme normal directions of the polytopes, which can be infinitely many, as for $Q$ above. When some of the bodies have small dimension, extra terms appear [@shenfeldvanhandel2023, Theorem 2.13]; when all sums of $k$ of them have dimension at least $k + 2$, there are no extra terms [@shenfeldvanhandel2023, Corollary 2.16].

For linear extensions, Shenfeld and van Handel prove that for $1 < i < n$ with $N_i > 0$, the equality $N_i^2 = N_{i-1} N_{i+1}$ holds if and only if $N_{i-1} = N_i = N_{i+1}$ [@shenfeldvanhandel2023, Theorem 15.3]. They also give a test in terms of the order, which a computer can run fast. Chan and Pak proved that for the general inequality there is probably no such test. Under a standard assumption on complexity classes, the equality in @thm:alfe-main for polytopes with integer data cannot be checked in polynomial time. The same holds for Stanley's inequality when two more elements have fixed places [@chanpak2024, Theorems 1.1 and 1.3].

::: check chk:alfe-equality

1. In @ex:alfe-cut-cube, compute $\operatorname{vol}(Q + L)$ for $c = 1$.
2. Is the vector $(1, 0, 0)$ a $1$-extreme normal of $Q$? Is $(1, 1, 1)/\sqrt 3$ one?
3. Let no two elements of $P$ be comparable. Is there equality in @thm:alfe-stanley?
:::
