---
title: Computing
---

A surface at rest can be found by a computer: start with any surface with the right boundary, and move it so that its area falls. We do this for networks of segments and for surfaces made of triangles. In both cases a shape is a list of corners $p_1, \dots, p_N \in \mathbb{R}^3$ and a list of cells, which are pairs or triples of corners. Some corners are fixed.

## The gradient

Let $A(p_1, \dots, p_N)$ be the sum of the lengths or areas of the cells. Its gradient is the first variation of the shape for fields that are linear on each cell. A segment from $a$ to $b$ contributes
$$ \frac{\partial |b - a|}{\partial a} = - \frac{b - a}{|b - a|} , \qquad \frac{\partial |b - a|}{\partial b} = \frac{b - a}{|b - a|} . $$ {#eq:vrfd-edge-gradient}
For a triangle with the corners $a, b, c$ let $N = \frac{(b - a) \times (c - a)}{|(b - a) \times (c - a)|}$. When $a$ moves, the area changes like the height over the side from $b$ to $c$, so
$$ \frac{\partial \operatorname{area}}{\partial a} = \tfrac12 N \times (c - b) . $$ {#eq:vrfd-triangle-gradient}
This vector lies in the plane of the triangle, is orthogonal to the opposite side, and points away from it. For a node of a network the gradient is $- \sum_i u_i$. So the gradient is $0$ if and only if each free node is in balance. A free node with three segments then has angles of $120°$.

::: algorithm alg:vrfd-gradient (Descent for length or area)
Input: corners $p$, some of them fixed, a list of cells, and numbers $\varepsilon > 0$ and $\sigma > 0$.
Output: corners $p$ with $|\nabla A(p)| \le \varepsilon$, or a report that a cell became too small.

1. Set $t = 1$.
2. Compute $A(p)$ and $g = \nabla A(p)$, and set $g = 0$ at the fixed corners.
3. If a cell has a length or area less than $\sigma$, report this and stop. If $|g| \le \varepsilon$, return $p$.
4. Let $q = p - t g$. While $A(q) > A(p) - \frac t2 |g|^2$, replace $t$ by $\frac t2$ and compute $q$ again.
5. Set $p = q$ and $t = 2t$. Go to step 2.
:::

For small $t$ we have $A(p - tg) = A(p) - t|g|^2 + O(t^2)$, so the loop of step 4 ends. If all cells stay larger than a fixed size, then the second derivatives of $A$ are bounded along the way, and all steps $t$ stay above a positive number. The sum of the numbers $\frac t2 |g|^2$ is at most the length or area at the start. So $|g|$ tends to $0$, and the algorithm ends. The limit has balance. It need not be the shortest network, and the list of cells never changes.

```go file=examples/N20/varifolds/varifolds.go region=descend
// Descend moves the free corners against the gradient until its length is at
// most tol. It stops with done = false if a cell gets smaller than tiny, or
// after the given number of steps.
func (s *Shape) Descend(tol, tiny float64, steps int) (total float64, done bool) {
    total, grad, least := s.Measure(s.P)
    for t := 1.0; steps > 0 && least >= tiny; steps-- {
        g2 := 0.0
        for _, g := range grad {
            g2 += dot(g, g)
        }
        if g2 <= tol*tol {
            return total, true
        }
        for {
            q := make([]Vec, len(s.P))
            for i := range q {
                q[i] = add(s.P[i], grad[i], -t)
            }
            if m, g, l := s.Measure(q); m <= total-t*g2/2 {
                s.P, total, grad, least = q, m, g, l
                break
            }
            t /= 2
        }
        t *= 2
    }
    return total, false
}
```

A tolerance near $10^{-8}$ is the limit for this rule. Then $\frac t2 |g|^2$ is smaller than the rounding error of $A$, and step 4 cannot tell a fall from noise.

## Networks

::: example ex:vrfd-networks (Four fixed points)
Take the corners of a rectangle with the width $w$ and the height $1$. Two free nodes are joined to each other, the first one to the two left corners and the second one to the two right corners.

For $w = 1$ the program ends with the length $2.7321$, which is $1 + \sqrt3$ as in @eq:vrfd-square-network. The angles are $120°$, with an error of less than $10^{-5}$ in the cosine. @fig:vrfd-network shows the start and the end.

For $w = \frac12$ this shape has no balance. The two triple points would need the distance $w - \frac{1}{\sqrt3} < 0$. The program moves them towards each other and stops when their distance is less than $\sigma = 10^{-3}$. Now the network is nearly the two diagonals. They are in balance, by @ex:vrfd-junctions. But a different list of cells, with one node for the upper and one for the lower side, gives the shorter length $1 + \frac{\sqrt3}{2} = 1.8660$. The diagonals have $\sqrt5 = 2.2361$. The program does not make this change. A person or another program has to do it.
:::

::: figure fig:vrfd-network {fig=n20-vrfd-network width=0.95}
(a) The network at the start (dashed) and after the descent, for the unit square. (b) A rectangle of the width $\frac12$. The two triple points meet, and the program stops. (c) The same four points with the other list of cells. This network has balance and is shorter.
:::

## A surface between two circles

Take two unit circles in parallel planes at the distance $h$, with their centers on one axis. A catenoid $\{ |(x_1, x_2)| = c \cosh \frac{x_3}{c} \}$ meets both circles if $c \cosh \frac{h}{2c} = 1$. The function $c \mapsto c \cosh \frac{h}{2c}$ is convex, so this has two, one or no solutions. There is a solution up to the distance $h = 1.3255$. For a larger $h$ no catenoid joins the circles.

::: example ex:vrfd-descent-catenoid (Triangles and a catenoid)
For $h = 1$ the larger solution is $c = 0.8483$. The area of the catenoid is $\pi c (h + c \sinh \frac hc) = 5.9918$. The cylinder between the circles has the area $2\pi = 6.2832$. The program starts with a cylinder that has $j + 1$ circles of $k$ corners each. The descent gives

| $k$ | $j$ | area | difference from $5.9918$ |
| --- | --- | --- | --- |
| $12$ | $4$ | $5.9546$ | $0.0372$ |
| $24$ | $8$ | $5.9828$ | $0.0090$ |

Half the size of the triangles divides the difference by about $4$. The area is too small, since a polygon in the circle replaces the circle. For $h = 1.4$ the neck gets thinner until a triangle is smaller than $\sigma$, and the program stops. A soap film breaks at this moment and leaves two discs.
:::

Better methods for triangulated surfaces solve a linear equation in each step, whose coefficients are the cotangents of the angles [@pinkallpolthier1993].

::: check chk:vrfd-computing
1. Add the three gradients @eq:vrfd-triangle-gradient for the corners of one triangle. Why must the sum be $0$?
2. What does the algorithm do if the start is the pair of diagonals with one free node in the center?
3. Why does the program not find the two discs for $h = 1.4$?
:::
