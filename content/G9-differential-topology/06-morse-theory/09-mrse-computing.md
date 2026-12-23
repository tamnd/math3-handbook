---
title: Computing
---

A computer can use this chapter in two ways. For a function with a formula it can find all critical points with their indices. For a function that is known only on the vertices of a grid there are no derivatives, but there is a gradient made of arrows, and a complex of critical cells.

## All critical points of a function on the torus

Let $f$ be a trigonometric polynomial on $\mathbb{R}^2/(2\pi\mathbb{Z})^2$, a sum of terms $a \cos(jx + ky + \varphi)$. The second and third derivatives of one term are at most $|a|(j^2 + k^2)$ and $|a|(j^2 + k^2)^{3/2}$ in norm. Let $B$ and $L$ be the sums of these bounds over all terms. So $\nabla f$ has the Lipschitz constant $B$, and the Hessian matrix $H$ has the Lipschitz constant $L$ in the operator norm. We write $s(m)$ for the smallest absolute value of an eigenvalue of $H(m)$.

::: algorithm alg:mrse-critical-points (Critical points of a trigonometric polynomial)
Input: $f$ and a largest depth. Start with the square $[0, 2\pi]^2$.

1. Let $m$ be the centre of the square and $R$ the distance from $m$ to a corner. If $|\nabla f(m)| > BR$, drop the square.
2. If $s(m) > 6LR$, let $T(x) = x - H(m)^{-1}\nabla f(x)$. If $|T(m) - m| > \frac32 R$, drop the square. If not, iterate $T$ from $m$, add the limit $p$ to the list unless it is there already, and store the index of $H(m)$.
3. In all other cases cut the square into four and treat each of them. If the depth is used up, stop with an error.

Output: the critical points with their indices. Test: $c_0 - c_1 + c_2 = 0$.
:::

*Why it is correct.* If the square contains a critical point $q$, then $|\nabla f(m)| \leq B|m - q| \leq BR$, so step 1 drops no critical point. In step 2 let $x$ be in the disc of radius $3R$ around $m$. There $\lVert H(x) - H(m) \rVert \leq 3LR < \frac12 s(m)$. So the derivative of $T$, which is $I - H(m)^{-1}H(x)$, has norm less than $\frac12$. The fixed points of $T$ are the critical points of $f$. If the square contains one, say $q$, then
$$ |T(m) - m| \leq |T(m) - T(q)| + |q - m| \leq \tfrac12 R + R . $$
So the second test drops no critical point. If $|T(m) - m| \leq \frac32 R$, then $T$ maps the disc into itself, since $|T(x) - m| \leq \frac12 \cdot 3R + \frac32 R$. So by the contraction principle there is exactly one critical point $p$ in the disc, and the error is halved in each step. The Hessian has no eigenvalue $0$ in the disc, so its index is the same at $p$ and at $m$.

*Why it ends.* Let $f$ be a Morse function that is not constant. Then $\nabla f$ and $s$ have no common zero. So the maximum of $|\nabla f|/B$ and $s/(6L)$ has a positive minimum on the torus, and squares with a smaller $R$ are not cut again. The function $\cos x$ has circles of critical points, and the program stops with an error.

```go file=examples/G9/morse/trig.go region=critical
// CriticalPoints returns all critical points of f on the torus. It fails if
// a square of the given depth passes neither test.
func (f TrigPoly) CriticalPoints(depth int) ([]Critical, error) {
    b2, l3 := f.bounds()
    var list []Critical
    var search func(x, y, h float64, depth int) error
    search = func(x, y, h float64, depth int) error {
        r := h * math.Sqrt2
        g1, g2, a, b, c := f.jet(x, y)
        if math.Hypot(g1, g2) > b2*r {
            return nil // no critical point in the square
        }
        if smin(a, b, c) > 6*l3*r {
            det := a*c - b*b
            step := func(u, v float64) (float64, float64) {
                g1, g2, _, _, _ := f.jet(u, v)
                return u - (c*g1-b*g2)/det, v - (a*g2-b*g1)/det
            }
            u, v := step(x, y)
            if math.Hypot(u-x, v-y) > 1.5*r {
                return nil
            }
            for i := 0; i < 50; i++ {
                u, v = step(u, v)
            }
            list = add(list, Critical{u, v, f.Value(u, v), index(a, b, c)})
            return nil
        }
        if depth == 0 {
            return ErrDegenerate
        }
        for _, s := range [4][2]float64{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}} {
            if err := search(x+s[0]*h/2, y+s[1]*h/2, h/2, depth-1); err != nil {
                return err
            }
        }
        return nil
    }
    err := search(math.Pi, math.Pi, math.Pi, depth)
    return list, err
}
```

For $\cos x + \cos y$ the program finds the numbers $1, 2, 1$. For the ring of @ex:mrse-torus with $R = 1$ and $r = 0.4$ it finds the four values of the table for $\sin\alpha = 0.15$, $0.7$ and $1$, with an error below $10^{-12}$. The computation uses rounded numbers, so it is not a proof. The test with $\chi$ would find a single lost point.

## A gradient made of arrows

Now let $K$ be a finite cell complex, for example a surface made of squares, with the cellular chain groups $C_k$ and their bases of $k$-cells. For a $k$-cell $\sigma$ and a $(k-1)$-cell $\tau$ let $[\sigma : \tau]$ be the coefficient of $\tau$ in $\partial\sigma$.

::: definition def:mrse-discrete (Discrete gradient) {lean="none: Mathlib has no discrete Morse theory"}
A **discrete gradient** on $K$ is a set of pairs $(\tau, \sigma)$ of cells with $\dim\sigma = \dim\tau + 1$ and $[\sigma : \tau] = \pm 1$. Each cell is in at most one pair, and there is no closed path. A *path* is a sequence of different pairs $(\tau_1, \sigma_1), (\tau_2, \sigma_2), \dots, (\tau_l, \sigma_l)$ of the set with $[\sigma_i : \tau_{i+1}] \neq 0$ for all $i$, and it is *closed* if $l \geq 2$ and $[\sigma_l : \tau_1] \neq 0$. A cell in no pair is *critical*.
:::

We draw a pair as an arrow from $\tau$ into $\sigma$, as in @fig:mrse-discrete. A path follows the arrows, and it goes down.

::: figure fig:mrse-discrete {fig=g9-mrse-discrete width=0.95}
(a) A grid of $6 \times 6$ squares on the torus with a discrete gradient. Opposite sides belong together. The critical cells are one vertex, two edges and one square. (b) From the critical square two paths lead to each critical edge. Their signs are opposite, so the boundary is $0$.
:::

For a critical $k$-cell $\sigma$ and a critical $(k-1)$-cell $\tau$ consider all paths with $[\sigma : \tau_1] \neq 0$ and $[\sigma_l : \tau] \neq 0$, and also the empty path if $[\sigma : \tau] \neq 0$. Let $n(\sigma, \tau) \in \mathbb{Z}$ be the sum of their weights
$$ [\sigma : \tau_1] \cdot \prod_{i=1}^{l} \bigl( -[\sigma_i : \tau_i] \, [\sigma_i : \tau_{i+1}] \bigr) , \qquad \tau_{l+1} = \tau , $$ {#eq:mrse-path-weight}
where the empty path has the weight $[\sigma : \tau]$.

::: theorem thm:mrse-discrete (The complex of critical cells) {lean="none: Mathlib has no discrete Morse theory"}
Let $M_k$ be the free abelian group on the critical $k$-cells. The maps $\sigma \mapsto \sum_\tau n(\sigma, \tau)\, \tau$ make $M$ a chain complex, and $H_k(M) \cong H_k(K; \mathbb{Z})$ for all $k$.
:::

::: proof
Let $L_k$ be spanned by the $k$-cells that are the lower cell of a pair, and $U_k$ by those that are the upper cell. So $C_k = M_k \oplus U_k \oplus L_k$. Let $A \colon U_{k+1} \to L_k$ be $\partial$ followed by the projection to $L_k$, and let $P \colon L_k \to U_{k+1}$ be $P(\tau) = [\sigma : \tau]\, \sigma$ for each pair $(\tau, \sigma)$. Then
$$ AP(\tau) = \tau - N(\tau) , \qquad N(\tau) = -\sum_{\tau' \neq \tau} [\sigma : \tau] \, [\sigma : \tau'] \, \tau' , $$
where $\tau'$ runs over the lower cells. A term of $N^i(\tau)$ belongs to a path of $i + 1$ pairs. There is no closed path, so the pairs of a path are all different, and $N^i = 0$ for large $i$. Hence $AP$ is invertible. The map $P$ is invertible too, and $A^{-1} = P \sum_i N^i$.

Let $E_k = U_k + \partial U_{k+1} \subseteq C_k$. This is a subcomplex of $C$. We claim that $C_k = M_k \oplus E_k$ and that $E$ has no homology. Given $x \in C_k$, subtract $\partial A^{-1}(l)$, where $l$ is the part of $x$ in $L_k$. The rest lies in $M_k \oplus U_k$. So $C_k = M_k + E_k$. If $u + \partial u' \in M_k$ with $u \in U_k$ and $u' \in U_{k+1}$, then its part in $L_k$ is $A(u') = 0$. So $u' = 0$, and $u \in M_k \cap U_k$ is $0$. For the homology let $u + \partial u' \in E_k$ be a cycle. Then $\partial u = 0$, so $A(u) = 0$ and $u = 0$. The cycle $\partial u'$ is a boundary in $E$.

By the long exact sequence $C \to C/E$ induces isomorphisms of the homology. The critical cells are a basis of $C/E$. For a critical $\sigma$ let $l$ be the part of $\partial\sigma$ in $L$. Modulo $E$, $\partial\sigma$ is the part in $M$ of $\partial\sigma - \partial P\sum_i N^i(l)$. When we write out this expression, each term belongs to one path, and its coefficient is @eq:mrse-path-weight.
:::

So the number of critical cells satisfies the inequalities of @thm:mrse-inequalities, with the same proof. For a regular CW complex Forman proved more: $K$ is homotopy equivalent to a CW complex with one $k$-cell for each critical $k$-cell [@forman1998]. We do not prove this.

## A discrete gradient from heights

Let $K$ be a closed surface made of squares. The four corners of each square are different, and two vertices are joined by at most one edge. Let $h$ be a function on the vertices with different values. Each edge and each square belongs to its highest vertex. For each vertex $v$ we treat the edges and squares that belong to it.

::: algorithm alg:mrse-discrete-gradient (Pairs from the values at the vertices)
Input: a surface $K$ made of squares as above, and different numbers $h(v)$ for its vertices. Do the following for each vertex $v$.

1. If no edge belongs to $v$, then $v$ stays critical. If not, pair $v$ with the edge to its lowest neighbour, and call this edge *done*.
2. While some square of $v$ without a partner has exactly one edge that belongs to $v$ and is not done: pair it with this edge, and call the edge done.
3. If an edge of $v$ is not done, take the one with the lowest other end. It stays critical. Call it done and go to step 2.

Output: the pairs. The squares without a partner are critical.
:::

*Why there is no closed path.* The cell $\tau_{i+1}$ lies in $\sigma_i$, and $\sigma_i$ and $\tau_i$ belong to the same vertex. So the highest vertex cannot go up along a path. In a closed path all cells would belong to one vertex $v$. The path cannot use the pair of $v$ and its edge, since the other end of this edge is lower. When a square of $v$ gets its partner $\tau$, its other edge at $v$ is already done. So along a path the edges were done earlier and earlier, and the path cannot close.

The edges at $v$ that go down fall into groups: two neighbouring edges are in the same group if their square belongs to $v$. If all edges and squares around $v$ belong to $v$, there is one critical square, the discrete form of a maximum. If there are $g \geq 1$ groups and not all squares belong to $v$, there are $g - 1$ critical edges. A usual saddle has $g = 2$, and the monkey saddle has $g = 3$. The numbers of critical cells give $\chi(K)$, as for a Morse function.

The next function computes $\partial\sigma$ in the complex of critical cells. It is the proof of @thm:mrse-discrete as a program: as long as a lower cell $\tau$ occurs, it subtracts a multiple of the boundary of the partner of $\tau$.

```go file=examples/G9/morse/discrete.go region=boundary
// Boundary returns the boundary of the critical cell s in the complex of the
// critical cells: the signed numbers of paths to each critical cell.
func (k *Complex) Boundary(pair []int, s int) map[int]int {
    chain := map[int]int{} // the coefficients that wait
    var queue []int
    push := func(cell, times int) {
        for _, f := range k.Bd[cell] {
            chain[f.Cell] += times * f.Sign
            queue = append(queue, f.Cell)
        }
    }
    push(s, 1)
    for len(queue) > 0 {
        t := queue[0]
        queue = queue[1:]
        c, up := chain[t], pair[t]
        if c == 0 || up < 0 {
            continue
        }
        if k.Dim[up] < k.Dim[t] {
            delete(chain, t) // t is the upper cell of a pair
            continue
        }
        for _, f := range k.Bd[up] {
            if f.Cell == t {
                push(up, -c*f.Sign) // now the coefficient of t is 0
                break
            }
        }
    }
    for t, c := range chain {
        if c == 0 {
            delete(chain, t)
        }
    }
    return chain
}
```

The tests take random heights on a torus of $20 \times 20$ squares, on a Klein bottle and on the surface of a box. There are many critical cells: in the first example $73$ vertices, $118$ edges and $45$ squares. The homology from their complex has the Betti numbers $1, 2, 1$ for the torus and $1, 0, 1$ for the box, as it must be. For the Klein bottle they are $1, 2, 1$ over $\mathbb{Z}/2$ and $1, 1, 0$ over $\mathbb{Z}/3$. For the smooth height $\cos x + 1.1\cos y$, a little shifted, on $40 \times 40$ squares only four cells are critical.

::: check chk:mrse-computing
1. In step 2 of @alg:mrse-critical-points the test $s(m) > 6LR$ could be replaced by $s(m) > 0$. What could go wrong?
2. A circle is made of $n$ vertices and $n$ edges. Describe a discrete gradient with one critical vertex and one critical edge. Why can there not be one without critical cells?
3. Two vertices of a grid have the same height. How can you use @alg:mrse-discrete-gradient all the same?
:::
